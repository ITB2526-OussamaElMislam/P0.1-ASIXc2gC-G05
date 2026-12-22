# Pruebas

Proyecto P0.1 · módulo 0379 · grupo 05

El enunciado pide dos pruebas: la operativa de la web y la caída de nodos redundantes. Se ejecutan con [`scripts/probar.py`](../../scripts/probar.py).

## Resultados del 2026-12-22 (VM de Isard, Ubuntu 24.04)

| Prueba | Qué se comprueba | Resultado |
|---|---|---|
| Operativa de la web | `GET /` devuelve la página | 200 |
| Operativa de la web | S6 sirve `style.css` | 200 |
| Operativa de la web | HTTPS en S1 (certificado autofirmado) para `extagram.itb` y `static.extagram.itb` | 200 |
| Operativa de la web | La web abre en Firefox por `https://extagram.itb` con estilos y formulario | Correcto (captura pendiente) |
| Operativa de la web | Se publica un texto con imagen: `POST /upload.php` | 302, y el texto aparece en la web |
| Operativa de la web | S5 sirve la imagen subida | 200 |
| Caída de nodos redundantes | Con S2 parado la web responde por S3 | 200 en 4 de 4 |
| Caída de nodos redundantes | Con S3 parado la web responde por S2 | 200 en 4 de 4 |

Capturas: pendientes de hacer en la VM.

## Pendiente (joc de proves de la rúbrica)

La rúbrica de P0.1 valora un conjunto de pruebas de **automatización, contingencia, monitorización y seguridad**. Con lo hecho hasta ahora:

| Tipo | Estado |
|---|---|
| Automatización | `preparar_vm.sh` y `actualizar.sh` probados en una VM limpia |
| Contingencia | Caída de S2 y de S3 probada |
| Monitorización | Pendiente de definir |
| Seguridad | Pendiente (se amplía en P0.2) |
