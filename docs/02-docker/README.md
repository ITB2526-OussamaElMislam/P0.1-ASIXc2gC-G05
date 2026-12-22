# Despliegue con Docker

Proyecto P0.1 · módulo 0379 · grupo 05

Todo el stack (S1 a S7) se define en el [`docker-compose.yml`](../../docker-compose.yml) de la raíz del repositorio. El estado de cada pieza está en el apartado 6.

## 1. Cómo se arranca

En una VM Ubuntu nueva, una sola vez:

```bash
sudo apt-get update && sudo apt-get install -y git
git clone https://github.com/ITB2526-OussamaElMislam/P0.1-ASIXc2gC-G05.git
cd P0.1-ASIXc2gC-G05
sudo ./scripts/preparar_vm.sh          # instala Docker, Docker Compose y Git
# cerrar sesión y volver a entrar para que el grupo docker se aplique
./scripts/actualizar.sh                # git pull + docker compose up -d --build
```

Para actualizar después de que alguien suba cambios: `./scripts/actualizar.sh`.

## 2. Qué es cada servicio

| Servicio | Contenedor | Imagen | Qué monta del repositorio |
|---|---|---|---|
| `s1` | `s1-proxy` | `nginx:alpine` | `deploy/s1-proxy/default.conf` |
| `s2` | `s2-php` | `extagram-php` (`deploy/php/Dockerfile`) | `src/php/extagram.php` |
| `s3` | `s3-php` | `extagram-php` | `src/php/extagram.php` |
| `s4` | `s4-upload` | `extagram-php` | `src/php/upload.php` y el volumen `uploads` |
| `s5` | `s5-images` | `nginx:alpine` | el volumen `uploads` (solo lectura) |
| `s6` | `s6-static` | `nginx:alpine` | `src/static/` |
| `s7` | `s7-mysql` | `mysql:8.0` | `sql/extagram_db.sql` (se carga en el primer arranque) y el volumen `mysql_data` |

## 3. Por qué los ficheros se montan y no se copian a la imagen

Los ficheros de configuración y el código se montan desde el repositorio (*bind mounts*). Al hacer `git pull`, el contenedor ya ve el fichero nuevo y no hay que reconstruir la imagen; basta con recargar el servicio (`docker compose restart s1`). La única imagen que se construye es la de PHP, porque `php:fpm` no trae la extensión `mysqli` que necesitan `extagram.php` y `upload.php`. Esa imagen solo se reconstruye si cambia `deploy/php/Dockerfile`.

En Git van el compose, las configuraciones, el código y los Dockerfile. No van las imágenes ni los datos de los volúmenes (`mysql_data`, `uploads`).

## 4. Cómo viaja una petición

1. El navegador entra por el puerto 80 de **S1**.
2. `/` y `/extagram.php` se reparten con *round-robin* entre **S2** y **S3** por FastCGI (puerto 9000).
3. `/upload.php` va a **S4**, que guarda la imagen en el volumen `uploads`.
4. La página pide `static.extagram.itb` (CSS y SVG, servidos por **S6**) y `storage.extagram.itb` (imágenes, servidas por **S5**). S1 distingue los tres nombres por la cabecera `Host`.
5. S2, S3 y S4 consultan `db.extagram.itb`, que es el alias de red de **S7** dentro de Docker.

## 5. HTTPS, nombres y cómo abrir la web en el navegador

**Certificado.** El código del enunciado carga el CSS, el SVG y las imágenes por `https://`, así que S1 escucha también en el puerto 443 con un **certificado autofirmado**. Lo genera `scripts/generar_cert.sh` (que ejecuta `actualizar.sh`) en `deploy/s1-proxy/certs/`, con los nombres `extagram.itb`, `static.extagram.itb`, `storage.extagram.itb` y `localhost`. La carpeta está en `.gitignore`: la clave privada no se sube al repositorio y cada VM genera la suya. Al ser autofirmado, el navegador mostrará un aviso de seguridad (es lo esperado en este proyecto; en P0.2 se puede sustituir por uno de confianza).

**Nombres.** `db.extagram.itb` solo lo usa PHP dentro de Docker, y se resuelve con el alias de la red. En cambio `static.extagram.itb` y `storage.extagram.itb` los usa el **navegador**, así que el equipo desde el que se abre la web debe resolver los tres nombres hacia la VM. En el fichero `hosts` (en Linux `/etc/hosts`; en Windows `C:\Windows\System32\drivers\etc\hosts`):

```
<IP de la VM>  extagram.itb static.extagram.itb storage.extagram.itb
```

Si se abre el navegador **dentro de la propia VM**, la IP es `127.0.0.1`.

**Pasos en el navegador** (una sola vez por nombre, porque cada nombre tiene su propia excepción):

1. Abrir `https://static.extagram.itb/style.css`, pulsar *Avanzado* y *Aceptar el riesgo y continuar*.
2. Hacer lo mismo con `https://storage.extagram.itb/`.
3. Abrir `https://extagram.itb/` y aceptar el riesgo.

Si se salta el paso 1 o el 2, la página principal se verá sin estilos o sin imágenes, porque el navegador bloquea en silencio los recursos de un nombre con certificado no aceptado.

## 6. Estado

Probado el 2026-12-22 en una VM de Isard (Ubuntu 24.04.3 limpio, sin Docker ni Git), siguiendo exactamente los pasos del apartado 1.

| Pieza | Resultado |
|---|---|
| `scripts/preparar_vm.sh` | Instala Docker, Docker Compose y Git en la VM limpia |
| `./scripts/actualizar.sh` | Descarga las imágenes y levanta los 7 servicios (S1 a S7) |
| Web principal (`GET /`) y por HTTPS (`https://extagram.itb`) | 200 |
| Estáticos de S6, también por HTTPS | 200 |
| Subida con imagen (`POST /upload.php`) | 302, y el texto aparece en la web |
| Imagen servida por S5 | 200 |
| Caída de S2 y caída de S3 (por separado) | 200 en los 4 intentos de cada una |

Las pruebas se repiten con `python3 scripts/probar.py` (solo usa la librería estándar de Python).

### Fallos encontrados al probar y cómo se corrigieron

1. **S1 no pasaba los parámetros a PHP.** El `include /etc/nginx/fastcgi_params` estaba a nivel de `server`; NGINX no lo hereda en un `location` que define su propio `fastcgi_param`. PHP respondía 200 con cuerpo vacío. Se movió el `include` dentro de cada `location`.
2. **El volumen `uploads` se creaba como `root`.** S5 (NGINX) lo montaba primero y Docker copiaba dentro los ficheros de su imagen, así que PHP (`www-data`) no podía guardar las imágenes. Se añadió el servicio `uploads-init`, que da el propietario correcto al volumen antes de arrancar S4 y S5.
3. **Un servidor caído tardaba en recuperarse.** NGINX mantiene marcado como caído durante 10 s al servidor que falla. Se redujo a 3 s (`fail_timeout=3s`) y se limitó el tiempo de conexión a 2 s.

### Pendiente

- Capturas de pantalla de la web en el navegador y de las pruebas.
- Probar la web desde un navegador de otro equipo, con el fichero `hosts` del apartado 5.
- Las pruebas de `scripts/probar.py` se hacen con peticiones HTTP/HTTPS desde la propia VM; la subida de una foto real desde el navegador se ha comprobado con el formulario de la web.
