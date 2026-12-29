"""Compara sprites: antes (ficheiro PNG guardado) e agora, a 1x, 2x e 4x."""
import sys
sys.path.insert(0, '/home/claude/sprites')
from PIL import Image
import designs, designs3d, preview


def fn(name):
    return getattr(designs3d, name) if hasattr(designs3d, name) and name not in ('leao1', 'aguia1') else getattr(designs, name)


def cmp(names, path, frame=0, before='out/frente_%s.png'):
    rows = []
    for n in names:
        ims, wh, ext, off = preview.fit(fn(n))
        now = ims[frame]
        key, st = n[:-1], n[-1]
        try:
            old = Image.open('/home/claude/sprites/' + (before % ('%s_%s' % (key, st)))).convert('RGBA')
        except Exception:
            old = None
        rows.append((n, old, now, wh))
    W = 2 * (80 * 4 + 80 * 2 + 80 + 40) + 20
    H = len(rows) * (80 * 4 + 16) + 16
    sheet = Image.new('RGB', (W, H), '#ffffff')
    y = 8
    for n, old, now, wh in rows:
        x = 10
        for im in (old, now):
            if im is not None:
                for z in (4, 2, 1):
                    big = im.resize((80 * z, 80 * z), Image.NEAREST)
                    sheet.paste(big, (x, y + (80 * 4 - 80 * z)), big)
                    x += 80 * z + 10
            else:
                x += 80 * 7 + 30
            x += 10
        y += 80 * 4 + 16
        print(n, wh)
    sheet.save(path)


if __name__ == '__main__':
    cmp(sys.argv[1].split(','), sys.argv[2], int(sys.argv[3]) if len(sys.argv) > 3 else 0)
