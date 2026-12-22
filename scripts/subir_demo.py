#!/usr/bin/env python3
"""Sube las imágenes de demo/imagenes/ a Extagram (POST /upload.php) para llenar el feed.
Uso: python3 scripts/subir_demo.py [cuantas] [url]   (por defecto 100 y http://localhost)"""
import glob, http.client, os, sys, uuid
from urllib.parse import urlparse
n = int(sys.argv[1]) if len(sys.argv) > 1 else 100
u = urlparse(sys.argv[2] if len(sys.argv) > 2 else "http://localhost")
fotos = sorted(glob.glob(os.path.join(os.path.dirname(__file__), "..", "demo", "imagenes", "*.jpg")))[:n]
ok = 0
for f in fotos:
    b = uuid.uuid4().hex
    name = os.path.basename(f)
    body = (f'--{b}\r\nContent-Disposition: form-data; name="post"\r\n\r\nDemo {name}\r\n'
            f'--{b}\r\nContent-Disposition: form-data; name="photo"; filename="{name}"\r\n'
            f'Content-Type: image/jpeg\r\n\r\n').encode() + open(f, "rb").read() + f'\r\n--{b}--\r\n'.encode()
    c = http.client.HTTPConnection(u.hostname, u.port or 80, timeout=10)
    c.request("POST", "/upload.php", body, {"Content-Type": f"multipart/form-data; boundary={b}"})
    ok += c.getresponse().status == 302
    c.close()
print(f"{ok}/{len(fotos)} subidas correctamente")
