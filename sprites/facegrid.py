"""Grande plano com grelha e coordenadas de uma zona de um sprite gen/<nome>.png: python3 facegrid.py nome x0 y0 x1 y1 [out]"""
import sys
from PIL import Image, ImageDraw
n, x0, y0, x1, y1 = sys.argv[1], *map(int, sys.argv[2:6])
out = sys.argv[6] if len(sys.argv) > 6 else f'/tmp/fg_{n}.png'
im = Image.open(n if '/' in n else f'gen/{n}.png').convert('RGBA'); n = n.split('/')[-1].replace('.png', '')
if len(sys.argv) <= 6:
    out = f'/tmp/fg_{n}.png'
S = int(__import__("os").environ.get("S", 22))
W = Image.new('RGB', ((x1 - x0) * S + 30, (y1 - y0) * S + 20), (210, 225, 235))
d = ImageDraw.Draw(W)
for y in range(y0, y1):
    for x in range(x0, x1):
        p = im.getpixel((x, y))
        if p[3]:
            d.rectangle([30 + (x - x0) * S, 20 + (y - y0) * S, 30 + (x - x0 + 1) * S - 1, 20 + (y - y0 + 1) * S - 1], fill=p[:3])
for x in range(x0, x1):
    d.line([30 + (x - x0) * S, 20, 30 + (x - x0) * S, W.height], fill=(120, 120, 120))
    d.text((32 + (x - x0) * S, 4), str(x), fill=(0, 0, 0))
for y in range(y0, y1):
    d.line([30, 20 + (y - y0) * S, W.width, 20 + (y - y0) * S], fill=(120, 120, 120))
    d.text((4, 24 + (y - y0) * S), str(y), fill=(0, 0, 0))
W.save(out)
print(out, im.getbbox())
