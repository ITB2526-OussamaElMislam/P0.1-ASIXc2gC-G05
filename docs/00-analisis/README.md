# Análisis del proyecto

Proyecto P0.1 · módulo 0379 · grupo 05 · estado: borrador inicial a partir del enunciado

## 1. Qué se pide

Desplegar **extagram**, una aplicación PHP que permite subir imágenes y publicarlas, con alta disponibilidad y escalabilidad. Guarda el texto de cada publicación en MySQL y las imágenes en una carpeta (`/uploads`). El proyecto P0.2 evolucionará esta arquitectura con seguridad y automatización.

## 2. Necesidades

| Necesidad | Cómo se cubre |
|---|---|
| Que la web no caiga si falla un servidor | Dos servidores PHP-FPM iguales (S2 y S3) detrás de un balanceador (S1) |
| Repartir la carga | NGINX como proxy inverso con balanceo entre S2 y S3 |
| Separar lo dinámico de lo estático | Servidores NGINX distintos para imágenes (S5) y para CSS y SVG (S6) |
| Gestionar las subidas por separado | S4 ejecuta `upload.php` y escribe en `/uploads`, que S5 sirve |
| Guardar los datos | MySQL en S7 |
| Poder reproducir y escalar | Cada servidor es un contenedor Docker |

## 3. Tecnologías y justificación

| Tecnología | Uso | Por qué |
|---|---|---|
| NGINX (`nginx:alpine`) | Proxy inverso (S1) y servidores estáticos (S5, S6) | Ligero, rápido sirviendo estáticos y con balanceo `upstream` integrado |
| PHP-FPM (`php:fpm`) | Ejecutar `extagram.php` (S2, S3) y `upload.php` (S4) | Separa el servidor web del intérprete y permite varias réplicas |
| MySQL | Base de datos (S7) | Es la base de datos del enunciado y la que ya se ha usado en P0.0 |
| Docker y red puente | Entorno de los servidores | Permite simular los servidores en local y cambiarlos sin tocar el sistema |
| GitHub, ProofHub y Markdown | Control de versiones, gestión del sprint y documentación | Son las herramientas pedidas en el enunciado |

## 4. Puntos a decidir

- Entorno donde se despliega (una VM de Isard con Docker u otro).
- Cómo se resuelven `db.extagram.itb`, `static.extagram.itb` y `storage.extagram.itb`: alias de la red de Docker, `/etc/hosts` o un DNS.
- Estrategia de la imagen: carpeta compartida entre S4 y S5, y la copia en BBDD como `BLOB` que se pedirá en P0.2.

## 5. Lo que queda por documentar

Fuentes consultadas, comparación de alternativas (por ejemplo NGINX frente a Apache) y las decisiones finales, a medida que se tomen en el Sprint 1.
