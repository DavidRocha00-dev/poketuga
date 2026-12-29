"""Grelha de pixeis de uma zona de uma fase 3 nova: python3 g3.py nome x0,y0,x1,y1 [frame] [k=v ...]"""
import sys
sys.path.insert(0, '/home/claude/sprites')
import preview, fase3
from grid import NAMES, h


def show(name, box, frame=0, **kw):
    fase3.P.clear(); fase3.P.update(kw)
    ims, wh, ext, off = preview.fit(getattr(fase3, name))
    im = ims[frame]
    nm = NAMES[name[:-1]]
    x0, y0, x1, y1 = box
    print('   ' + ''.join(str((x // 10) % 10) for x in range(x0, x1)))
    print('   ' + ''.join(str(x % 10) for x in range(x0, x1)))
    for y in range(y0, y1):
        print('%2d ' % y + ''.join((nm.get(h(im.getpixel((x, y))), '?') if im.getpixel((x, y))[3] else '.') for x in range(x0, x1)))
    print('desloc:', off, ' tamanho', wh)


if __name__ == '__main__':
    a = sys.argv
    kw = {}
    for s in a[4:]:
        k, v = s.split('=')
        kw[k] = float(v)
    show(a[1], tuple(int(v) for v in a[2].split(',')), int(a[3]) if len(a) > 3 else 0, **kw)
