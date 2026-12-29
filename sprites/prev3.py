import sys, time, importlib
sys.path.insert(0, '/home/claude/sprites')
from PIL import Image
import preview
from engine import colors_of


def show(mod, names, path, Z=8, frame=0, sil=False):
    import numpy as np
    cells = []
    for name in names:
        t = time.time()
        ims, (w, h), ext, off = preview.fit(getattr(mod, name))
        n = len(colors_of(ims[0]) | colors_of(ims[1]))
        print('%-8s %dx%d ext=%s cores=%d  %.1fs' % (name, w, h, ext, n, time.time() - t))
        cells.append(ims[frame])
        if sil:
            a = np.array(ims[frame]); a[a[:, :, 3] > 0, :3] = (20, 20, 20)
            cells.append(Image.fromarray(a, 'RGBA'))
    W = sum(c.size[0] * Z + 10 for c in cells) + 10
    sheet = Image.new('RGB', (W, 80 * Z + 20), '#f3f1ea')
    x = 10
    for c in cells:
        big = c.resize((c.size[0] * Z, c.size[1] * Z), Image.NEAREST)
        sheet.paste(Image.new('RGB', big.size, '#ffffff'), (x, 10))
        sheet.paste(big, (x, 10), big)
        x += big.size[0] + 10
    sheet.save(path)


if __name__ == '__main__':
    import designs3d
    show(designs3d, sys.argv[1].split(','), sys.argv[2], int(sys.argv[3]) if len(sys.argv) > 3 else 8,
         int(sys.argv[4]) if len(sys.argv) > 4 else 0, sil=len(sys.argv) > 5)
