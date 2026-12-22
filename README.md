# P0.1 · Desplegament de l'aplicació extagram

Módulo 0379 · grupo 05 · equipo: Oussama y Raul

Despliegue de **extagram**, una aplicación PHP para subir imágenes y publicarlas, con alta disponibilidad y escalabilidad: proxy inverso con balanceo de carga, servidores PHP-FPM redundantes, servidores estáticos separados y base de datos MySQL, todo en contenedores Docker.

## Estructura

| Carpeta | Contenido |
|---|---|
| [docs/00-analisis](docs/00-analisis/README.md) | Análisis del proyecto, necesidades y tecnologías |
| [docs/01-arquitectura](docs/01-arquitectura/README.md) | Arquitectura S1 a S7, nombres y red |
| [docs/02-docker](docs/02-docker/README.md) | Despliegue con Docker (Sprints 2 y 3) |
| [docs/03-pruebas](docs/03-pruebas/README.md) | Operativa de la web y caída de nodos redundantes |
| [docs/04-control-versiones](docs/04-control-versiones/README.md) | Git y GitHub, clave SSH y plan B |
| [actas](actas/README.md) | Actas de sprint planning y sprint review, con captura de ProofHub |
| [sprints](sprints/README.md) | Planificación, review y retrospectiva de cada sprint |
| `deploy/` | Configuración de S1 y Dockerfile de PHP |
| `scripts/` | `preparar_vm.sh`, `actualizar.sh`, `generar_cert.sh` y `probar.py` |
| `src/` | Código de la aplicación del enunciado |
| `sql/` | Esquema de la base de datos del enunciado |
| `diagramas/` | Esquema de red (Packet Tracer o similar) |

## Sprints

| Sprint | Fechas | Objetivo |
|---|---|---|
| [Sprint 1](sprints/sprint-1.md) | 15/12/2026 - 19/01/2027 | Análisis y versión mínima en una sola máquina que ya sube imágenes |
| [Sprint 2](sprints/sprint-2.md) | 19/01/2027 - 27/01/2027 | Segregar la aplicación en contenedores Docker en local |
| [Sprint 3](sprints/sprint-3.md) | 02/02/2027 - 10/02/2027 | Proxy inverso y balanceo completos, esquema de red, pruebas y documentación |

## Nota sobre el código del enunciado

`src/php/extagram.php` es el código del enunciado con una única corrección: el atributo `value=”Publish”` traía comillas tipográficas en el documento y se ha cambiado por comillas normales para que PHP/HTML lo interprete bien.

## Estado

Stack S1 a S7 desplegado y probado en una VM de Isard (web, subida de imágenes y caída de S2 o S3). Ver [docs/02-docker](docs/02-docker/README.md) y [docs/03-pruebas](docs/03-pruebas/README.md). Incluye HTTPS con certificado autofirmado. Pendiente: capturas y prueba desde otro equipo.

## Imágenes de demo

`demo/imagenes/` contiene 100 fotos de relleno (degradados con formas, generadas con `scripts/generar_imagenes_demo.py`) para probar la subida y llenar el feed. `python3 scripts/subir_demo.py 20` sube las 20 primeras a `http://localhost` (el primer argumento es cuántas subir).
