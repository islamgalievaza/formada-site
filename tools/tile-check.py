# -*- coding: utf-8 -*-
# Проверка плиток статей (/og/tile-*.png, 1200×630). На сайте их режут по центру почти в квадрат,
# поэтому весь лаймовый текст должен быть внутри центральной зоны x 320–880.
# Запуск после сборки:      python3 tools/tile-check.py dist        (читает dist/og/tile-*.png)
# Или с живого dev-сервера: python3 tools/tile-check.py http://localhost:4401 .
# Нужна библиотека Pillow (uv run --with pillow python tools/tile-check.py dist). Код выхода 1 — есть проблемы.
import re, sys, glob, io, os, urllib.request
from PIL import Image

def lime_outside(data):
    im = Image.open(io.BytesIO(data)).convert('RGB'); W, H = im.size; px = im.load(); out = 0
    for y in range(0, H, 2):
        for x in list(range(0, 318, 2)) + list(range(884, W, 2)):
            r, g, b = px[x, y]
            if r > 170 and g > 200 and b < 140 and g - b > 90: out += 1
    return out

src = sys.argv[1] if len(sys.argv) > 1 else 'dist'
items = []
if src.startswith('http'):
    root = sys.argv[2] if len(sys.argv) > 2 else '.'
    for f in glob.glob(root + '/src/content/articles/**/*.md*', recursive=True):
        fm = open(f, encoding='utf-8').read().split('---')[1]
        lang = re.search(r'^lang:\s*["\']?(\w+)', fm, re.M); slug = re.search(r'^slug:\s*["\']?([\w-]+)', fm, re.M)
        if lang and slug:
            n = f"tile-{lang.group(1)}-{slug.group(1)}"
            items.append((n, lambda n=n: urllib.request.urlopen(f"{src}/og/{n}.png", timeout=120).read()))
else:
    for f in glob.glob(os.path.join(src, 'og', 'tile-*.png')):
        items.append((os.path.basename(f)[:-4], lambda f=f: open(f, 'rb').read()))
bad = []
for n, get in sorted(items):
    try:
        o = lime_outside(get())
        if o > 6: bad.append(f"{n}: текст за краем зоны ({o})")
    except Exception as e:
        bad.append(f"{n}: ошибка {e}")
print('плитки: проверено', len(items), '— проблем', len(bad))
for b in bad: print(' ', b)
sys.exit(1 if bad or not items else 0)
