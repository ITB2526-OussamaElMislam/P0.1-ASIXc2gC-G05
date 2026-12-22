#!/usr/bin/env python3
"""Prueba funcional del stack extagram (solo usa la librería estándar de Python).

Uso, en la VM con el stack arrancado:   python3 scripts/probar.py
(si el usuario aún no está en el grupo docker:  sg docker -c "python3 scripts/probar.py")

Comprueba: web principal, estáticos (S6), subida (S4), imagen (S5), reparto entre S2 y S3
y la caída de un nodo redundante. Para la prueba de caída para y arranca S2 y S3.
"""
import http.client, re, ssl, subprocess, time, uuid

def req(method="GET", path="/", host="localhost", body=None, headers=None):
    c = http.client.HTTPConnection("127.0.0.1", 80, timeout=8)
    h = {"Host": host}; h.update(headers or {})
    try:
        c.request(method, path, body=body, headers=h); r = c.getresponse()
        return r.status, r.read().decode("utf-8", "replace")
    except Exception as e:
        return "ERR", str(e)

def req_https(path="/", host="extagram.itb"):
    # El certificado es autofirmado: se comprueba que responde, sin validar la cadena de confianza
    ctx = ssl.create_default_context(); ctx.check_hostname = False; ctx.verify_mode = ssl.CERT_NONE
    try:
        c = http.client.HTTPSConnection("127.0.0.1", 443, timeout=8, context=ctx)
        c.request("GET", path, headers={"Host": host}); r = c.getresponse(); r.read(); return r.status
    except Exception as e:
        return "ERR " + str(e)

def sh(cmd):
    return subprocess.run(cmd, shell=True, capture_output=True, text=True).stdout.strip()

print("== Esperando a MySQL")
for _ in range(30):
    if sh("docker inspect -f '{{.State.Health.Status}}' s7-mysql") == "healthy":
        break
    time.sleep(3)
print("mysql:", sh("docker inspect -f '{{.State.Health.Status}}' s7-mysql"))

print("== 1. Web principal         GET / ->", req()[0])
print("== 2. Estáticos (S6)        GET style.css ->", req(path="/style.css", host="static.extagram.itb")[0])

print("== 2b. HTTPS (S1, certificado autofirmado)  extagram.itb ->", req_https(),
      "| static ->", req_https("/style.css", "static.extagram.itb"))

b = uuid.uuid4().hex
png = b"\x89PNG\r\n\x1a\n" + b"0" * 64
texto = "prueba " + time.strftime("%H:%M:%S")
body = (f'--{b}\r\nContent-Disposition: form-data; name="post"\r\n\r\n{texto}\r\n'
        f'--{b}\r\nContent-Disposition: form-data; name="photo"; filename="t.png"\r\n'
        f'Content-Type: image/png\r\n\r\n').encode() + png + f"\r\n--{b}--\r\n".encode()
print("== 3. Subida (S4)           POST /upload.php ->",
      req("POST", "/upload.php", body=body, headers={"Content-Type": "multipart/form-data; boundary=" + b})[0],
      "(esperado 302)")
page = req()[1]
print("   el texto aparece en la web:", texto in page)

ids = re.findall(r"storage\.extagram\.itb/([a-z0-9]+)", page)
if ids:
    print("== 4. Imagen (S5)           última imagen", ids[-1], "->", req(path="/" + ids[-1], host="storage.extagram.itb")[0])
else:
    print("== 4. Imagen (S5)           no hay imágenes en la web")

print("== 5. Reparto S2/S3         peticiones acumuladas  S2:",
      sh("docker logs s2-php 2>&1 | grep -c GET"), " S3:", sh("docker logs s3-php 2>&1 | grep -c GET"))

for s in ("s2-php", "s3-php"):
    sh(f"docker stop {s}")
    print(f"== 6. Cae {s}:", [req()[0] for _ in range(4)], "(esperado 200 en todas)")
    sh(f"docker start {s}")
    time.sleep(6)
print("FIN")
