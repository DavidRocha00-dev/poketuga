"""Mostra arte ASCII (cabecas desenhadas a mao) ampliada. uso: artview.py modulo NOME [NOME2...] saida.png"""
import sys, importlib
sys.path.insert(0, '/home/claude/sprites/nv/art')
from PIL import Image


def img(rows, pal):
    w = max(len(r) for r in rows)
    im = Image.new('RGBA', (w, len(rows)), (0, 0, 0, 0))
    for y, r in enumerate(rows):
        for x, ch in enumerate(r):
            if ch != '.':
                h = pal[ch].lstrip('#')
                im.putpixel((x, y), (int(h[0:2], 16), int(h[2:4], 16), int(h[4:6], 16), 255))
    return im


if __name__ == '__main__':
    mod = importlib.import_module(sys.argv[1])
    names, out = sys.argv[2:-1], sys.argv[-1]
    ims = [img(getattr(mod, n), mod.PAL) for n in names]
    Z = 10
    W = sum(i.size[0] * Z + 12 for i in ims) + 12 + 60
    H = max(i.size[1] for i in ims) * Z + 24
    s = Image.new('RGB', (W, H), '#d4dee4')
    x = 12
    for i in ims:
        b = i.resize((i.size[0] * Z, i.size[1] * Z), Image.NEAREST)
        s.paste(b, (x, 12), b)
        x += b.size[0] + 12
    s.paste(ims[0], (x, 12), ims[0])
    s.save(out)
    for n, i in zip(names, ims):
        print(n, i.size, set(len(r) for r in getattr(mod, n)))
