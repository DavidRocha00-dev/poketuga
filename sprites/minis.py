"""Icones e seguidores de 32x32, tirados dos mesmos modelos 3D: frente (icone), baixo, cima e lado, dois frames cada."""
import sys
sys.path.insert(0, '/home/claude/sprites')
from PIL import Image, ImageOps
from engine import setup
import r3d
from backs import SRC

MB = 40
VIEWS = {'icone': dict(pitch=12), 'baixo': dict(yaw=90, pitch=14), 'cima': dict(yaw=270, pitch=14, far=-1),
         'lado': dict(yaw=18, pitch=10)}
FILL = {1: 26, 2: 29, 3: 31}          # as fases crescem dentro do quadro de 32


def _raw(key, st, fr, zoom, **view):
    r3d.VIEW.clear()
    r3d.VIEW.update(zoom=zoom, cull=True, mini=True, sh=0.15, smax=5, **view)
    px = int(110 * zoom) + 2 * MB
    setup(px=px, ox=-MB, oy=-MB, frame=fr)
    try:
        im = SRC[(key, st)]()
    finally:
        setup(px=80, ox=0, oy=0, frame=0)
        r3d.VIEW.clear()
    return im


def mini(key, st, view, fill=None):
    """Dois frames 32x32 da vista pedida, assentes em baixo e centrados."""
    fill = fill or FILL[st]
    v = VIEWS[view]
    zoom = 0.4
    for _ in range(3):
        ims = [_raw(key, st, 0, zoom, **v), _raw(key, st, 1, zoom, **v)]
        bx = [im.getbbox() for im in ims]
        x0, y0 = min(b[0] for b in bx), min(b[1] for b in bx)
        x1, y1 = max(b[2] for b in bx), max(b[3] for b in bx)
        w, h = x1 - x0, y1 - y0
        if max(w, h) <= 32 and max(w, h) >= fill - 1:
            break
        zoom *= (fill - 0.5) / max(w, h)
    out = []
    for im in ims:
        o = Image.new('RGBA', (32, 32), (0, 0, 0, 0))
        o.paste(im, ((32 - w) // 2 - x0, 31 - y1))
        out.append(o)
    return out, (w, h, round(zoom, 3))


def sheet(path, keys=None, Z=5):
    keys = keys or list(SRC)
    names = ['icone', 'baixo', 'cima', 'lado']
    sh = Image.new('RGB', (len(names) * (32 * Z + 6) + 6, len(keys) * (32 * Z + 6) + 6), '#f3f1ea')
    for r, k in enumerate(keys):
        for c, n in enumerate(names):
            ims, wh = mini(k[0], k[1], n)
            x, y = 6 + c * (32 * Z + 6), 6 + r * (32 * Z + 6)
            big = ims[0].resize((32 * Z, 32 * Z), Image.NEAREST)
            sh.paste(Image.new('RGB', big.size, '#ffffff'), (x, y))
            sh.paste(big, (x, y), big)
        print(k, wh)
    sh.save(path)


if __name__ == '__main__':
    a = sys.argv
    keys = [(s[:-1], int(s[-1])) for s in a[2].split(',')] if len(a) > 2 and a[2] != 'all' else None
    sheet(a[1], keys, int(a[3]) if len(a) > 3 else 5)
