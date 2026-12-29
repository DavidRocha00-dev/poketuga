"""Ampliacao rapida das fases 3 novas: python3 z3.py nome saida [Z] [frame] [k=v ...]"""
import sys
sys.path.insert(0, '/home/claude/sprites')
from PIL import Image
import preview, fase3


def shot(name, path, Z=8, frames=(0,), **kw):
    fase3.P.clear(); fase3.P.update(kw)
    fn = getattr(fase3, name)
    raw = [preview.free(fn, fr) for fr in (0, 1)]
    bx = [im.getbbox() for im in raw]
    x0, y0 = min(b[0] for b in bx), min(b[1] for b in bx)
    x1, y1 = max(b[2] for b in bx), max(b[3] for b in bx)
    wh = (x1 - x0, y1 - y0)
    cells = [raw[fr].crop((x0 - 1, y0 - 1, x1 + 1, y1 + 1)) for fr in frames]
    cw, ch = cells[0].size
    sheet = Image.new('RGB', (len(cells) * (cw * Z + 8) + 8, ch * Z + 16), '#f3f1ea')
    for i, c in enumerate(cells):
        big = c.resize((cw * Z, ch * Z), Image.NEAREST)
        sheet.paste(Image.new('RGB', big.size, '#ffffff'), (8 + i * (cw * Z + 8), 8))
        sheet.paste(big, (8 + i * (cw * Z + 8), 8), big)
    sheet.save(path)
    print(name, wh, 'FORA DO LIMITE' if (wh[0] > 80 or wh[1] > 79) else 'ok', path)
    return wh


if __name__ == '__main__':
    a = sys.argv
    kw = {}
    for s in a[5:]:
        k, v = s.split('=')
        kw[k] = float(v)
    fr = tuple(int(c) for c in a[4]) if len(a) > 4 else (0,)
    shot(a[1], a[2], int(a[3]) if len(a) > 3 else 8, fr, **kw)
