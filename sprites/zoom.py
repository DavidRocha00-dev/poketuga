"""Ampliacoes para critica: um ou mais sprites a Z vezes, com fundo claro ou escuro."""
import sys
sys.path.insert(0, '/home/claude/sprites')
import numpy as np
from PIL import Image
import designs, designs3d, preview

MODS = {}


def fn(name):
    import designs3d as d3
    return getattr(d3, name) if hasattr(d3, name) else getattr(designs, name)


def zoom(names, path, Z=12, frame=0, box=None, bg='#ffffff'):
    cells = []
    for n in names:
        ims, wh, ext, off = preview.fit(fn(n))
        im = ims[frame]
        if box:
            im = im.crop(box)
        else:
            im = im.crop(im.getbbox())
        cells.append(im)
    W = sum(c.size[0] * Z + 12 for c in cells) + 12
    H = max(c.size[1] for c in cells) * Z + 24
    sheet = Image.new('RGB', (W, H), '#f3f1ea')
    x = 12
    for c in cells:
        big = c.resize((c.size[0] * Z, c.size[1] * Z), Image.NEAREST)
        sheet.paste(Image.new('RGB', big.size, bg), (x, 12))
        sheet.paste(big, (x, 12), big)
        x += big.size[0] + 12
    sheet.save(path)
    print(path, sheet.size)


if __name__ == '__main__':
    zoom(sys.argv[1].split(','), sys.argv[2], int(sys.argv[3]) if len(sys.argv) > 3 else 12,
         int(sys.argv[4]) if len(sys.argv) > 4 else 0)
