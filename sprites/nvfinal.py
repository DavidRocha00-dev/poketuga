"""Sprite final de um novo Pokemon = modelo 3D (nv/<nome>.py) + retoque ao pixel (nv/px/<nome>.py, opcional).
O retoque so vale para o modelo com que foi feito: o ficheiro guarda a caixa (bbox) esperada e falha se o modelo mudar.
Formato de nv/px/<nome>.py:  BBOX = (w, h);  OPS = [(frames, 'p', x, y, cor), (frames, 'l', x0, y0, x1, y1, cor),
(frames, 'r', x0, y0, x1, y1, cor), (frames, 'e', x, y)]  com frames = 0, 1 ou 2 (os dois); 'e' apaga o pixel."""
import sys, os, importlib, runpy
sys.path.insert(0, '/home/claude/sprites')
from PIL import Image, ImageDraw
import preview


def final(name):
    import novos
    importlib.reload(novos)
    ims, (w, h), ext, off = preview.fit(getattr(novos, name))
    p = f'/home/claude/sprites/nv/px/{name}.py'
    if os.path.exists(p):
        d = runpy.run_path(p)
        assert tuple(d['BBOX']) == (w, h), f'{name}: o modelo mudou ({w}x{h}) desde o retoque {d["BBOX"]}'
        for fr, kind, *a in d['OPS']:
            for k in ((0, 1) if fr == 2 else (fr,)):
                dr = ImageDraw.Draw(ims[k])
                if kind == 'p':
                    ims[k].putpixel((a[0], a[1]), _c(a[2]))
                elif kind == 'l':
                    dr.line(a[:4], fill=_c(a[4]))
                elif kind == 'r':
                    dr.rectangle(a[:4], fill=_c(a[4]))
                elif kind == 'e':
                    ims[k].putpixel((a[0], a[1]), (0, 0, 0, 0))
    return ims, (w, h)


def _c(h):
    h = h.lstrip('#')
    return (int(h[0:2], 16), int(h[2:4], 16), int(h[4:6], 16), 255)


def grid(name, path, Z=8, frame=0, box=None):
    """Vista ampliada com grelha e coordenadas (x da esquerda, y de cima, na grelha 80x80) para ditar retoques."""
    ims, (w, h) = final(name)
    im = ims[frame]
    x0, y0, x1, y1 = box or im.getbbox()
    x0, y0, x1, y1 = max(0, x0 - 1), max(0, y0 - 1), min(80, x1 + 1), min(80, y1 + 1)
    c = im.crop((x0, y0, x1, y1))
    M = 22
    s = Image.new('RGB', (c.size[0] * Z + M, c.size[1] * Z + M), '#ffffff')
    s.paste(Image.new('RGB', (c.size[0] * Z, c.size[1] * Z), '#d4dee4'), (M, M))
    big = c.resize((c.size[0] * Z, c.size[1] * Z), Image.NEAREST)
    s.paste(big, (M, M), big)
    d = ImageDraw.Draw(s)
    for x in range(x0, x1 + 1):
        if x % 5 == 0:
            X = M + (x - x0) * Z
            d.line((X, M, X, s.size[1]), fill='#8a96a0' if x % 10 == 0 else '#b8c2ca')
            d.text((X + 1, 4), str(x), fill='#000000')
    for y in range(y0, y1 + 1):
        if y % 5 == 0:
            Y = M + (y - y0) * Z
            d.line((M, Y, s.size[0], Y), fill='#8a96a0' if y % 10 == 0 else '#b8c2ca')
            d.text((2, Y + 1), str(y), fill='#000000')
    s.save(path)
    pal = sorted({'#%02x%02x%02x' % px[:3] for px in im.getdata() if px[3]})
    print(name, 'bbox', (w, h), 'janela', (x0, y0, x1, y1), 'cores', len(pal), ' '.join(pal))


if __name__ == '__main__':
    a = sys.argv
    box = tuple(int(v) for v in a[4].split(',')) if len(a) > 4 else None
    grid(a[1], a[2], int(a[3]) if len(a) > 3 else 8, 0, box)
