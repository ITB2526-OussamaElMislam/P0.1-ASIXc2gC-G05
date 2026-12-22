#!/bin/bash
# Genera un certificado autofirmado para S1 (extagram.itb, static.extagram.itb y storage.extagram.itb).
# Se guarda en deploy/s1-proxy/certs/ (carpeta ignorada por Git: la clave privada no se sube al repositorio).
# Si ya existe, no hace nada. Para regenerarlo: rm -r deploy/s1-proxy/certs && ./scripts/generar_cert.sh
# Necesita openssl:  sudo apt-get install -y openssl
set -eu

cd "$(dirname "$0")/.."
DIR=deploy/s1-proxy/certs

if [ -f "$DIR/extagram.crt" ] && [ -f "$DIR/extagram.key" ]; then
  echo "Certificado ya existente en $DIR (no se regenera)."
  exit 0
fi

command -v openssl >/dev/null || { echo "Falta openssl: sudo apt-get install -y openssl"; exit 1; }

mkdir -p "$DIR"
openssl req -x509 -newkey rsa:2048 -nodes -days 365 \
  -keyout "$DIR/extagram.key" -out "$DIR/extagram.crt" \
  -subj "/C=ES/O=ASIX G05/CN=extagram.itb" \
  -addext "subjectAltName=DNS:extagram.itb,DNS:static.extagram.itb,DNS:storage.extagram.itb,DNS:localhost" 2>/dev/null
chmod 644 "$DIR/extagram.crt"; chmod 600 "$DIR/extagram.key"
echo "Certificado autofirmado creado en $DIR (válido 365 días)."
