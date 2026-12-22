#!/bin/bash
# Trae los últimos cambios del repositorio y reconstruye/arranca lo que haya cambiado.
# Uso (desde cualquier carpeta):  ./scripts/actualizar.sh
set -eu

cd "$(dirname "$0")/.."

[ -f .env ] || { cp .env.example .env; echo "Creado .env desde .env.example (cambia la clave si quieres)."; }

echo "=== 1. git pull ==="
git pull --rebase

echo "=== 2. Certificado autofirmado de S1 ==="
./scripts/generar_cert.sh

echo "=== 3. docker compose up -d --build ==="
docker compose up -d --build

echo "=== 4. Estado ==="
docker compose ps
echo ""
echo "Si has cambiado solo un fichero de configuración montado, basta con: docker compose restart <servicio>"
