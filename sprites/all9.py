import sys
sys.path.insert(0, '/home/claude/sprites')
import numpy as np
from PIL import Image
import designs, designs3d, preview
from engine import colors_of
SRC = [(designs, 'leao1'), (designs3d, 'leao2'), (designs3d, 'leao3'), (designs3d, 'dragao1'), (designs3d, 'dragao2'),
       (designs3d, 'dragao3'), (designs, 'aguia1'), (designs3d, 'aguia2'), (designs3d, 'aguia3')]


def grid(path, Z=4, frame=0, sil=False):
    sheet = Image.new('RGB', (3 * (80 * Z + 8) + 8, 3 * (80 * Z + 8) + 8), '#f3f1ea')
    for i, (mod, name) in enumerate(SRC):
        ims, (w, h), ext, off = preview.fit(getattr(mod, name))
        n = len(colors_of(ims[0]) | colors_of(ims[1]))
        print('%-8s %dx%d cores=%d%s' % (name, w, h, n, '' if (w <= 80 and h <= 79 and n <= 15) else '  <-- FORA'))
        im = ims[frame]
        if sil:
            a = np.array(im); a[a[:, :, 3] > 0, :3] = (20, 20, 20); im = Image.fromarray(a, 'RGBA')
        big = im.resize((80 * Z, 80 * Z), Image.NEAREST)
        x, y = 8 + (i % 3) * (80 * Z + 8), 8 + (i // 3) * (80 * Z + 8)
        sheet.paste(Image.new('RGB', big.size, '#ffffff'), (x, y))
        sheet.paste(big, (x, y), big)
    sheet.save(path)


if __name__ == '__main__':
    grid(sys.argv[1], int(sys.argv[2]) if len(sys.argv) > 2 else 4, int(sys.argv[3]) if len(sys.argv) > 3 else 0,
         len(sys.argv) > 4)
