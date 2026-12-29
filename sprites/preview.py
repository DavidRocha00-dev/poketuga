"""Pre-visualizacao: desenha numa tela com margem (nada e cortado), mede o tamanho real e centra em 80x80."""
import sys
sys.path.insert(0, '/home/claude/sprites')
import importlib
from engine import setup, colors_of
from PIL import Image

M = 16


def free(fn, fr):
    setup(px=80 + 2 * M, ox=-M, oy=-M, frame=fr)
    im = fn()
    setup(px=80, ox=0, oy=0, frame=0)
    return im


def fit(fn, base=77):
    ims = [free(fn, 0), free(fn, 1)]
    bx = [im.getbbox() for im in ims]
    x0, y0 = min(b[0] for b in bx), min(b[1] for b in bx)
    x1, y1 = max(b[2] for b in bx), max(b[3] for b in bx)
    w, h = x1 - x0, y1 - y0
    dx = (80 - w) // 2 - x0
    dy = base - y1
    if y0 + dy < 1:
        dy = 1 - y0
    out = []
    for im in ims:
        o = Image.new('RGBA', (80, 80), (0, 0, 0, 0))
        o.paste(im, (dx, dy))
        out.append(o)
    return out, (w, h), (x0 - M, y0 - M, x1 - M, y1 - M), (dx + M, dy + M)


def show(names, path, Z=8, frame=0, box=None):
    import designs
    importlib.reload(designs)
    cells = []
    for name in names:
        ims, (w, h), ext, off = fit(getattr(designs, name))
        n = len(colors_of(ims[0]) | colors_of(ims[1]))
        flag = '' if (w <= 78 and h <= 78) else '  <-- GRANDE DEMAIS' if (w > 80 or h > 79) else '  (justo)'
        print('%-8s tamanho=%dx%d extensao=%s desloc=%s cores=%d%s' % (name, w, h, ext, off, n, flag))
        im = ims[frame]
        if box:
            im = im.crop(box)
        cells.append(im)
    W = sum(c.size[0] * Z + 10 for c in cells) + 10
    H = max(c.size[1] for c in cells) * Z + 20
    sheet = Image.new('RGB', (W, H), '#f3f1ea')
    x = 10
    for c in cells:
        big = c.resize((c.size[0] * Z, c.size[1] * Z), Image.NEAREST)
        sheet.paste(Image.new('RGB', big.size, '#ffffff'), (x, 10))
        sheet.paste(big, (x, 10), big)
        x += big.size[0] + 10
    sheet.save(path)


if __name__ == '__main__':
    names = sys.argv[1].split(',')
    Z = int(sys.argv[3]) if len(sys.argv) > 3 else 8
    fr = int(sys.argv[4]) if len(sys.argv) > 4 else 0
    show(names, sys.argv[2], Z, fr)
