# Arquitectura

Proyecto P0.1 · módulo 0379 · grupo 05

## Servidores

| Servidor | Imagen | Función | Recibe |
|---|---|---|---|
| S1 | `nginx:alpine` | Proxy inverso y balanceador | Todas las peticiones del navegador |
| S2 | `php:fpm` | Ejecuta `extagram.php` | Reparto desde S1 |
| S3 | `php:fpm` | Ejecuta `extagram.php` (réplica de S2) | Reparto desde S1 |
| S4 | `php:fpm` | Ejecuta `upload.php` y guarda en `/uploads` | Peticiones de subida |
| S5 | `nginx:alpine` | Sirve las imágenes de `/uploads` | `storage.extagram.itb` |
| S6 | `nginx:alpine` | Sirve `style.css` y `preview.svg` | `static.extagram.itb` |
| S7 | `mysql` | Base de datos `extagram_db` | `db.extagram.itb` |

## Nombres que usa el código

| Nombre | Quién lo usa | Apunta a |
|---|---|---|
| `db.extagram.itb` | `extagram.php` y `upload.php` | S7 |
| `static.extagram.itb` | `extagram.php` (CSS y SVG) | S6 |
| `storage.extagram.itb` | `extagram.php` (imágenes) | S5 |

## Esquema de red

_Pendiente (Sprint 3): diagrama hecho con Packet Tracer o similar en `diagramas/`._
