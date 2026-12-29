"""Converte as 21 ilustracoes geradas (gen/<nome>_thumb.jpg) em sprites 80x80 (gen/<nome>.png) com o tamanho certo para cada fase."""
import sys
sys.path.insert(0, '/home/claude/sprites')
from gen2sprite import convert

SIZE = {'encoberto': (80, 79), 'galo': (76, 76), 'baleia': (80, 76), 'lobo3': (78, 70), 'touro3': (78, 72), 'lobo1': (44, 46), 'lobo2': (62, 60),
        'touro1': (44, 46), 'touro2': (64, 60), 'cao1': (60, 62), 'cao2': (80, 79), 'lince1': (56, 62), 'lince2': (80, 79), 'ourico1': (54, 48),
        'ourico2': (70, 60), 'cegonha1': (48, 48), 'cegonha2': (64, 77), 'sardinha1': (48, 42), 'sardinha2': (76, 70), 'burro': (64, 68),
        'caravela': (72, 76)}

from retoque import retocar


def acento(im, src, n):
    """Repoe cores de acento que a paleta perdeu ou sujou (dourado do chocalho, branco e vermelho dos olhos): pinta os pixeis do sprite
    cuja zona na fonte e sobretudo dessa cor. ACENTO[n] = lista de (teste na fonte, cor clara, cor escura, limite de luminosidade)."""
    import numpy as np
    from PIL import Image
    from gen2sprite import background
    from retoque import _free
    regras = ACENTO[n]
    a = np.asarray(Image.open(src).convert('RGB')).astype(float)
    mag, bg = background(a)
    ys, xs = np.where(~mag)
    x0, x1, y0, y1 = xs.min(), xs.max() + 1, ys.min(), ys.max() + 1
    x, y, X, Y = im.getbbox()
    w, h = X - x, Y - y
    lum = a @ np.array([0.3, 0.59, 0.11])
    cols = {p[:3] for p in im.getdata() if p[3]}
    novas = {c for _, claro, escuro, _ in regras for c in (claro, escuro)} - cols
    if len(cols) + len(novas) > 15:
        _free(im, len(cols) + len(novas) - 15)
    px = im.load()
    xb = np.linspace(x0, x1, w + 1).round().astype(int)
    yb = np.linspace(y0, y1, h + 1).round().astype(int)
    for test, claro, escuro, lim in regras:
        m = test(a[..., 0], a[..., 1], a[..., 2]) & ~mag
        for j in range(h):
            for i in range(w):
                blk = m[yb[j]:yb[j + 1], xb[i]:xb[i + 1]]
                if blk.size and blk.mean() > 0.4 and px[x + i, y + j][3]:
                    l = lum[yb[j]:yb[j + 1], xb[i]:xb[i + 1]][blk].mean()
                    px[x + i, y + j] = (claro if l > lim else escuro) + (255,)


HOLES = {'dragao3', 'lobo3'}
INK = {'cao2': 1.0, 'lince2': 1.0}
# cor de acento que a paleta perdeu: (teste na fonte, cor clara, cor escura)
ACENTO = {'cao1': [(lambda r, g, b: (r > 185) & (g > 135) & (b < 80), (236, 178, 36), (176, 118, 20), 150)],
          'lince1': [(lambda r, g, b: (r > 236) & (g > 236) & (b > 236), (252, 250, 245), (252, 250, 245), 0),
                     (lambda r, g, b: (r > 150) & (g < 80) & (b < 80), (226, 30, 38), (150, 16, 28), 55)]}
LOTE3 = {'cao1', 'cao2', 'lince1', 'lince2', 'ourico1', 'ourico2', 'cegonha1', 'cegonha2', 'sardinha1', 'sardinha2', 'burro', 'caravela'}

if __name__ == '__main__':
    names = sys.argv[1].split(',') if len(sys.argv) > 1 else list(SIZE)
    for n in names:
        import os
        hi = next((p for p in (f'hi/{n}_cab.png', f'hi/{n}.png') if os.path.exists(p)), None)
        if hi:      # fonte em alta resolucao (PNG 1024 tirado do Figma com get_screenshot): amostragem por moda
            im = convert(hi, *SIZE[n], pure_holes=n in HOLES, mode=True, ink=INK.get(n, 1.3))
        else:
            im = convert(f'gen/{n}_thumb.jpg', *SIZE[n], pure_holes=n in HOLES, clean=n in LOTE3)
        if hi and n in ACENTO:
            acento(im, hi, n)
        retocar(im, n)
        im.save(f'gen/{n}.png')
        cols = {p[:3] for p in im.getdata() if p[3]}
        x0, y0, x1, y1 = im.getbbox()
        print('%-10s %dx%d cores=%d' % (n, x1 - x0, y1 - y0, len(cols)))
