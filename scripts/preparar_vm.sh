#!/bin/bash
# Prepara una VM Ubuntu limpia para extagram: instala Docker, Docker Compose y Git.
# Uso: sudo ./scripts/preparar_vm.sh <usuario>     (por defecto, el usuario que ejecuta sudo)
set -eu

USUARIO="${1:-${SUDO_USER:-$USER}}"

if [ "$(id -u)" -ne 0 ]; then
  echo "Ejecuta este script con sudo."; exit 1
fi

echo "=== 1. Instalando Git, OpenSSL, Docker y Docker Compose ==="
apt-get update -y
apt-get install -y git openssl curl docker.io docker-compose-v2

echo "=== 2. Activando Docker ==="
systemctl enable --now docker

echo "=== 3. Permitiendo a $USUARIO usar Docker sin sudo ==="
usermod -aG docker "$USUARIO"

echo ""
echo "Listo. Cierra la sesión y vuelve a entrar (o ejecuta 'newgrp docker') para que el grupo docker se aplique."
echo "Comprobación: docker --version && docker compose version"
