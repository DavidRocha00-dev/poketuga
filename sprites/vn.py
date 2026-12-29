"""Folha de revisao dos novos Pokemon. uso: vn.py nome1,nome2 saida.png [Z]"""
import sys, importlib
sys.path.insert(0, '/home/claude/sprites')
from PIL import Image
import preview
from engine import colors_of


def sheet(names, path, Z=4):
    import novos
    importlib.reload(novos)
    cells = []
    for n in names:
        ims, (w, h), ext, off = preview.fit(getattr(novos, n))
        nc = len(colors_of(ims[0]) | colors_of(ims[1]))
        flag = '' if (w <= 80 and h <= 79 and nc <= 15) else '  <-- FORA DOS LIMITES'
        print('%-10s %dx%d cores=%d%s' % (n, w, h, nc, flag))
        cells.append(ims)
    W = len(cells) * (80 * Z + 8) + 8
    H = 80 * Z + 16 + 88
    s = Image.new('RGB', (W, H), '#cfd8dc')
    for i, ims in enumerate(cells):
        x = 8 + i * (80 * Z + 8)
        s.paste(Image.new('RGB', (80 * Z, 80 * Z), '#e8eef0'), (x, 8))
        big = ims[0].resize((80 * Z, 80 * Z), Image.NEAREST)
        s.paste(big, (x, 8), big)
        s.paste(ims[0], (x, 80 * Z + 12), ims[0])
        s.paste(ims[1], (x + 84, 80 * Z + 12), ims[1])
    s.save(path)


if __name__ == '__main__':
    sheet(sys.argv[1].split(','), sys.argv[2], int(sys.argv[3]) if len(sys.argv) > 3 else 4)
