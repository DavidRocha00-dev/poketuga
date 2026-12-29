"""Verificacoes de limpeza: pixeis orfaos, cores, tamanho, por sprite e por frame."""
import sys
sys.path.insert(0, '/home/claude/sprites')
import numpy as np
import designs, designs3d, preview, fase3
from engine import colors_of

SRC = [(designs, 'leao1'), (designs3d, 'leao2'), (fase3, 'leao3'), (designs3d, 'dragao1'), (designs3d, 'dragao2'),
       (fase3, 'dragao3'), (designs, 'aguia1'), (designs3d, 'aguia2'), (fase3, 'aguia3')]


def orphans(im):
    a = np.array(im)
    N = a.shape[0]
    out = []
    for y in range(N):
        for x in range(N):
            if a[y, x, 3] == 0:
                continue
            c = tuple(a[y, x])
            same = 0
            for dy in (-1, 0, 1):
                for dx in (-1, 0, 1):
                    if (dx or dy) and 0 <= y + dy < N and 0 <= x + dx < N and tuple(a[y + dy, x + dx]) == c:
                        same += 1
            if same == 0:
                out.append((x, y, '#%02x%02x%02x' % c[:3]))
    return out


def report():
    ok = True
    for mod, name in SRC:
        ims, (w, h), ext, off = preview.fit(getattr(mod, name))
        n = len(colors_of(ims[0]) | colors_of(ims[1]))
        o0, o1 = orphans(ims[0]), orphans(ims[1])
        flag = '' if (w <= 80 and h <= 79 and n <= 15) else '  <-- FORA'
        ok = ok and not flag
        print('%-8s %2dx%2d cores=%2d  orfaos f1=%d f2=%d%s' % (name, w, h, n, len(o0), len(o1), flag))
        if '-v' in sys.argv:
            print('   ', o0)
    return ok


if __name__ == '__main__':
    report()
