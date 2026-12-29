"""Folha rapida: python3 vercaras.py a,b,c [zoom] -> /tmp/caras.png (ampliado + tamanho real)"""
import sys
from PIL import Image
ns = sys.argv[1].split(','); Z = int(sys.argv[2]) if len(sys.argv) > 2 else 5
W = Image.new('RGB', (len(ns) * (80 * Z + 10), 80 * Z + 100), (222, 232, 240))
for i, n in enumerate(ns):
    im = Image.open(f'gen/{n}.png').convert('RGBA')
    b = im.resize((80 * Z, 80 * Z), Image.NEAREST)
    W.paste(b, (i * (80 * Z + 10) + 5, 5), b)
    W.paste(im, (i * (80 * Z + 10) + 5 + 40 * Z - 40, 80 * Z + 12), im)
W.save('/tmp/caras.png')
