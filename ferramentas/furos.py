"""Conta manchas pequenas de erva viva fechadas entre copas (furos da mata) e pixeis de erva soltos na calcada. uso: furos.py pasta"""
import json, sys
import numpy as np
from PIL import Image
from scipy import ndimage
from collections import Counter
src = sys.argv[1] + '/'; fot = json.load(open(src + 'fotos.json'))
nomes = [n for n, _ in fot if not n.endswith('_dentro') and not n.startswith(('43_', '47', '48', '44'))]
GR = [(112, 216, 168), (112, 208, 168)]
def cls(c):
    r, g, b = (int(v) for v in c)
    if abs(r - g) < 24 and abs(g - b) < 28 and r > 150: return 'calcada'
    if g > r + 20 and g > b + 30: return 'mata'
    if r > 180 and b < 160 and g > 150: return 'terra'
    return 'outro'
tot = Counter(); onde = {}
for n in nomes:
    a = np.array(Image.open(src + n + '.png').convert('RGB'))[:192]
    g = np.zeros(a.shape[:2], bool)
    for c in GR: g |= (a == np.array(c)).all(-1)
    lab, k = ndimage.label(g, structure=np.ones((3, 3))); tam = ndimage.sum(g, lab, range(1, k + 1))
    for i, sz in enumerate(tam, 1):
        if sz > 8: continue
        ys, xs = np.nonzero(lab == i); y0, y1, x0, x1 = ys.min(), ys.max(), xs.min(), xs.max()
        if y0 < 3 or y1 > 188 or x0 < 3 or x1 > 252: continue
        viz = Counter(cls(a[y, x]) for y in range(y0 - 1, y1 + 2) for x in range(x0 - 1, x1 + 2) if lab[y, x] != i)
        ctx, q = viz.most_common(1)[0]
        if q >= .75 * sum(viz.values()): tot[ctx] += 1; onde.setdefault(ctx, []).append((n, int(xs.mean()), int(ys.mean()), int(sz)))
print(len(nomes), 'fotografias;', dict(tot))
for ctx in ('mata', 'calcada', 'terra'):
    print(ctx, onde.get(ctx, [])[:14])
