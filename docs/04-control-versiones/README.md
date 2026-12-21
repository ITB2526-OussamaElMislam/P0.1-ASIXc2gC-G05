# Control de versiones (Git y GitHub)

Proyecto P0.1-ASIXc2gC-G05 · módulo 0379 · responsable: Oussama

Toda la documentación y las configuraciones del proyecto viven en un repositorio de GitHub. Cada miembro documenta su parte en la carpeta que le corresponde.

## 1. Repositorio

| Dato | Valor |
|---|---|
| Nombre | `P0.1-ASIXc2gC-G05` |
| Propietario | `ITB2526-OussamaElMislam` |
| Rama | `main` |
| Equipo | Oussama y Raul |

## 2. Estructura

| Carpeta | Contenido |
|---|---|
| `docs/00-analisis` | Análisis del proyecto, necesidades y tecnologías |
| `docs/01-arquitectura` | Arquitectura S1 a S7, red y diagrama |
| `docs/02-docker` | Despliegue con Docker (Sprints 2 y 3) |
| `docs/03-pruebas` | Operativa de la web y caída de nodos redundantes |
| `docs/04-control-versiones` | Este documento |
| `actas/` | Actas de sprint planning y sprint review, con captura de ProofHub |
| `sprints/` | Planificación, review y retrospectiva de cada sprint |
| `src/` | Código de la aplicación (`extagram.php`, `upload.php`, `style.css`, `preview.svg`) |
| `sql/` | Esquema de la base de datos |
| `diagramas/` | Esquema de red |

Las capturas de cada servicio van en una carpeta `img/` dentro de su carpeta de documentación.

## 3. Configuración inicial de Git

```bash
sudo apt install -y git
git config --global user.name "Oussama El Mislam"
git config --global user.email "<correo del usuario>"
git clone https://github.com/ITB2526-OussamaElMislam/P0.1-ASIXc2gC-G05.git
cd P0.1-ASIXc2gC-G05
```

## 4. Flujo de trabajo

Se trabaja directamente sobre `main`, con commits pequeños y un mensaje que diga qué se ha hecho. Antes de empezar y antes de subir cambios, se trae lo que hayan subido los demás para no pisar su trabajo.

```bash
git pull                           # traer lo último
git status                         # ver qué ha cambiado
git add docs/02-docker            # preparar los cambios (o git add -A)
git commit -m "Describe lo que has hecho"
git push origin main               # subir
git log --oneline -5               # comprobar el historial
```

Si el `push` se rechaza porque alguien ha subido antes, se hace `git pull` y se vuelve a intentar. Los ficheros pueden subirse también desde la web de GitHub (Add file → Upload files).

### Mensajes de commit

Ejemplos del formato:

- `Añadir acta del sprint planning 1`
- `Documenta el balanceo de carga de NGINX entre S2 y S3`
- `Añadir captura de la prueba de caída del nodo S2`

## 5. Qué se sube y qué no

- Se sube: documentación en Markdown, capturas, diagramas y ficheros de configuración.
- No se sube: contraseñas, claves privadas ni ficheros con datos sensibles. En la documentación, las contraseñas se sustituyen por `<contraseña>`.

## 6. Acceso por SSH a GitHub

El enunciado pide que el servidor se valide con GitHub por intercambio de clave pública y privada. Pasos (estado: pendiente de hacer en la máquina de P0.1):

```bash
sudo apt install -y git openssh-client
ssh-keygen -t ed25519 -C "P0.1-G05" -f ~/.ssh/id_ed25519 -N ""
cat ~/.ssh/id_ed25519.pub
```

1. La clave **privada** (`~/.ssh/id_ed25519`) se queda en la máquina y no se comparte nunca.
2. La clave **pública** (`id_ed25519.pub`) se añade en GitHub: Settings → SSH and GPG keys → New SSH key, tipo *Authentication Key*.
3. Se comprueba la conexión:

```bash
ssh -T git@github.com
```

Resultado esperado: `Hi <usuario>! You've successfully authenticated, but GitHub does not provide shell access.` (añadir aquí la captura al hacerlo).

La clave se genera con el mismo usuario que después usa Git; si se genera con otro usuario, `ssh -T` da `Permission denied (publickey)`.

Para usar el repositorio por SSH:

```bash
git clone git@github.com:ITB2526-OussamaElMislam/P0.1-ASIXc2gC-G05.git
```

Si el remoto ya estaba clonado por HTTPS: `git remote set-url origin git@github.com:ITB2526-OussamaElMislam/P0.1-ASIXc2gC-G05.git`.

## 7. Plan B: gestionar el repositorio sin Claude

Si Claude no está disponible, cualquiera del equipo puede subir todo con Git o desde la web de GitHub.

### 7.1 Con Git (Linux o PowerShell)

Instalar Git si no está: `sudo apt install -y git` en Ubuntu, o Git for Windows en Windows. Después, una sola vez:

```bash
git config --global user.name "Tu Nombre"
git config --global user.email "tu_correo"
git clone https://github.com/ITB2526-OussamaElMislam/P0.1-ASIXc2gC-G05.git
cd P0.1-ASIXc2gC-G05
```

Copiar los ficheros nuevos a su carpeta (por ejemplo, las capturas a `docs/02-docker/img/`) y subirlos:

```bash
git pull                                  # traer lo último antes de tocar nada
git status                                # ver qué hay de nuevo
git add -A                                # preparar todo (o git add docs/02-docker)
git commit -m "Describe lo que has hecho"
git push origin main
```

Al hacer `push`, GitHub pide usuario y contraseña. La contraseña es un **token de acceso personal** (GitHub → Settings → Developer settings → Personal access tokens), no la contraseña de la cuenta. Con una clave SSH configurada (apartado 6) no pide nada.

Para subir el repositorio entero desde cero a un repositorio vacío:

```bash
cd carpeta_del_proyecto
git init -b main
git add -A
git commit -m "Subida completa del proyecto P0.1 G05"
git remote add origin https://github.com/ITB2526-OussamaElMislam/P0.1-ASIXc2gC-G05.git
git push -u origin main
```

### 7.2 Desde la web de GitHub (sin instalar nada)

1. Abrir el repositorio y entrar en la carpeta donde va el fichero.
2. Pulsar **Add file → Upload files**.
3. Arrastrar los ficheros o las carpetas. Máximo 100 ficheros por subida y 25 MB cada uno.
4. Escribir un mensaje y pulsar **Commit changes**.

Para editar un fichero de texto: abrirlo, pulsar el lápiz, cambiarlo y confirmar el commit.

### 7.3 Problemas habituales

| Problema | Solución |
|---|---|
| `push` rechazado (`rejected`, `fetch first`) | Alguien ha subido antes: `git pull --rebase` y de nuevo `git push origin main` |
| `Please tell me who you are` | Falta `git config --global user.name` y `user.email` |
| Pide contraseña y la rechaza | Usar un token de acceso personal, no la contraseña de la cuenta |
| `This repository moved` | Es un aviso. Para quitarlo: `git remote set-url origin https://github.com/ITB2526-OussamaElMislam/P0.1-ASIXc2gC-G05.git` |
| Conflicto al hacer `pull` | Abrir el fichero, quedarse con el texto correcto, quitar las marcas `<<<<<<<`, `=======` y `>>>>>>>`, y luego `git add` y `git commit` |
| Un fichero no se sube | Comprobar que no pasa de 25 MB (web) o 100 MB (Git) y que no está en `.gitignore` |

### 7.4 Copia de seguridad antes de presentar

En la página del repositorio: **Code → Download ZIP**. Así se tiene una copia completa por si falla internet o GitHub durante la presentación. También sirve tener el repositorio clonado en una VM o en el portátil: `git clone` y `git pull` antes de empezar.

### 7.5 Comprobación final

- `git status` dice `nothing to commit, working tree clean` y `git log --oneline -5` muestra los últimos commits.
- En la web del repositorio se ven todas las carpetas (`docs`, `actas`, `sprints`, `src`, `sql`, `diagramas`) y los `README.md` se muestran con formato.
- Las capturas se ven en cada `README.md` (si aparece un icono roto, la ruta del `img/` es incorrecta).

## 8. Pendiente

- Crear la clave SSH en la máquina de P0.1, añadirla a GitHub y hacer la captura de `ssh -T git@github.com`.
- Probar `git clone` y `git pull` por SSH y añadir la captura.
