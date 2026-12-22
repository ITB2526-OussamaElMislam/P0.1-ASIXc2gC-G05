#!/usr/bin/env python3
"""Genera 100 imágenes de relleno (degradados y formas) en demo/imagenes/.
Uso: python3 scripts/generar_imagenes_demo.py   (requiere: pip install pillow)"""
import colorsys, os, random
from PIL import Image, ImageDraw, ImageFont
N, S = 100, 600
out = os.path.join(os.path.dirname(__file__), "..", "demo", "imagenes")
os.makedirs(out, exist_ok=True)
try:
    font = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", 48)
except OSError:
    font = ImageFont.load_default()
for i in range(1, N + 1):
    r = random.Random(i)
    h1, h2 = r.random(), (r.random() + 0.3) % 1
    c1 = tuple(int(x * 255) for x in colorsys.hsv_to_rgb(h1, .6, .95))
    c2 = tuple(int(x * 255) for x in colorsys.hsv_to_rgb(h2, .7, .6))
    img = Image.new("RGB", (S, S))
    d = ImageDraw.Draw(img)
    for y in range(S):
        t = y / S
        d.line([(0, y), (S, y)], fill=tuple(int(a + (b - a) * t) for a, b in zip(c1, c2)))
    ov = Image.new("RGBA", (S, S), (0, 0, 0, 0))
    od = ImageDraw.Draw(ov)
    for _ in range(r.randint(4, 9)):
        x, y, s = r.randint(0, S), r.randint(0, S), r.randint(40, 200)
        col = (255, 255, 255, r.randint(40, 110))
        if r.random() < .5:
            od.ellipse([x - s, y - s, x + s, y + s], fill=col)
        else:
            od.rectangle([x - s, y - s // 2, x + s, y + s // 2], fill=col)
    img = Image.alpha_composite(img.convert("RGBA"), ov).convert("RGB")
    d = ImageDraw.Draw(img)
    d.text((S // 2, S // 2), f"Foto {i:03d}", font=font, fill="white", anchor="mm",
           stroke_width=3, stroke_fill=(0, 0, 0))
    img.save(os.path.join(out, f"foto_{i:03d}.jpg"), quality=80)
print(f"{N} imágenes en {os.path.abspath(out)}")
