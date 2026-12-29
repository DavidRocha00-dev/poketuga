"""Costas dos nove iniciais, tiradas dos mesmos modelos 3D das frentes: camara por tras, mais perto, cortadas em baixo."""
import sys
sys.path.insert(0, '/home/claude/sprites')
from PIL import Image
from engine import setup
import r3d, designs3d, fase3

MB = 48          # margem da tela grande
SRC = {('leao', 1): designs3d.leao1, ('leao', 2): designs3d.leao2, ('leao', 3): fase3.leao3,
       ('dragao', 1): designs3d.dragao1, ('dragao', 2): designs3d.dragao2, ('dragao', 3): fase3.dragao3,
       ('aguia', 1): designs3d.aguia1, ('aguia', 2): designs3d.aguia2, ('aguia', 3): fase3.aguia3}
# por sprite: rotacao extra da camara, aproximacao, inclinacao, e onde fica o topo / o centro no quadro de 80x80
CFGB = {('leao', 1): dict(dyaw=195, zoom=1.35, pitch=18, sh=0.3, smax=8, top=3, cx=0),
        ('leao', 2): dict(dyaw=205, zoom=1.3, pitch=18, sh=0.3, smax=8, top=2, cx=0),
        ('leao', 3): dict(dyaw=195, zoom=1.25, pitch=16, sh=0.3, smax=8, top=1, cx=0),
        ('dragao', 1): dict(dyaw=200, zoom=1.35, pitch=18, sh=0.3, smax=8, top=3, cx=0),
        ('dragao', 2): dict(dyaw=210, zoom=1.3, pitch=18, sh=0.3, smax=8, top=2, cx=0),
        ('dragao', 3): dict(dyaw=190, zoom=1.25, pitch=16, sh=0.3, smax=8, top=1, cx=0),
        ('aguia', 1): dict(dyaw=180, zoom=1.35, pitch=18, sh=0.3, smax=8, top=3, cx=0),
        ('aguia', 2): dict(dyaw=180, zoom=1.3, pitch=18, sh=0.3, smax=8, top=2, cx=0),
        ('aguia', 3): dict(dyaw=180, zoom=1.25, pitch=16, sh=0.3, smax=8, top=1, cx=0)}


def raw(key, st, fr, **over):
    c = dict(CFGB[(key, st)]); c.update(over)
    r3d.VIEW.clear()
    r3d.VIEW.update(dyaw=c['dyaw'], zoom=c['zoom'], pitch=c['pitch'], cull=True, far=-1)
    for k in ('sh', 'smax'):
        if k in c:
            r3d.VIEW[k] = c[k]
    setup(px=80 + 2 * MB, ox=-MB, oy=-MB, frame=fr)
    try:
        im = SRC[(key, st)]()
    finally:
        setup(px=80, ox=0, oy=0, frame=0)
        r3d.VIEW.clear()
    return im


def back(key, st, **over):
    """Devolve os dois frames 80x80 das costas e o tamanho inteiro. Aproxima o mais possivel sem cortar dos lados;
    o que nao couber em altura sai por baixo do quadro, como nas costas do jogo."""
    c = dict(CFGB[(key, st)]); c.update(over)
    for attempt in range(3):
        ims = [raw(key, st, 0, **c), raw(key, st, 1, **c)]
        bx = [im.getbbox() for im in ims]
        x0, y0 = min(b[0] for b in bx), min(b[1] for b in bx)
        x1, y1 = max(b[2] for b in bx), max(b[3] for b in bx)
        w, h = x1 - x0, y1 - y0
        if w <= 80:
            break
        c['zoom'] *= 79.0 / w
    dx = (80 - w) // 2 - x0 + c['cx']
    dy = c['top'] - y0 if h > 80 - c['top'] else 80 - y1
    out = []
    for im in ims:
        o = Image.new('RGBA', (80, 80), (0, 0, 0, 0))
        o.paste(im, (dx, dy))
        out.append(o)
    return out, (w, h, round(c['zoom'], 3))


def sheet(path, keys=None, Z=3, frame=0, full=False, **over):
    keys = keys or list(SRC)
    cells = []
    for k in keys:
        if full:
            im = raw(k[0], k[1], frame, **over)
            im = im.crop(im.getbbox())
            wh = im.size
        else:
            ims, wh = back(k[0], k[1], **over)
            im = ims[frame]
        cells.append(im)
        print(k, wh)
    n = len(cells)
    cols = min(n, 3)
    rows = (n + cols - 1) // cols
    cw = max(c.size[0] for c in cells); ch = max(c.size[1] for c in cells)
    sh = Image.new('RGB', (cols * (cw * Z + 8) + 8, rows * (ch * Z + 8) + 8), '#f3f1ea')
    for i, c in enumerate(cells):
        x, y = 8 + (i % cols) * (cw * Z + 8), 8 + (i // cols) * (ch * Z + 8)
        big = c.resize((c.size[0] * Z, c.size[1] * Z), Image.NEAREST)
        sh.paste(Image.new('RGB', (cw * Z, ch * Z), '#ffffff'), (x, y))
        sh.paste(big, (x, y), big)
    sh.save(path)


if __name__ == '__main__':
    a = sys.argv
    keys = [(s[:-1], int(s[-1])) for s in a[2].split(',')] if len(a) > 2 and a[2] != 'all' else None
    kw = {}
    for s in a[5:]:
        k, v = s.split('=')
        kw[k] = float(v)
    sheet(a[1], keys, int(a[3]) if len(a) > 3 else 3, 0, bool(int(a[4])) if len(a) > 4 else False, **kw)
