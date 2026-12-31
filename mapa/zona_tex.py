"""Chaos proprios das zonas do motor comum e o tom da relva (seca em Tras-os-Montes). Desenhos nossos; o tom muda so as paletas."""
import sys, struct
sys.path.insert(0, '/home/claude/hg/calcada')
import aplicar, rota3_tex
from rota3_tex import _h
RELVA = [('grass01gs', 'grass01', 0), ('road01_r', 'road01_r', 1), ('tree01_un', 'tree01_un', 0), ('road01_sub', 'road01_sub_pl', 1), ('pond_line', 'pond_line', 1)]
def tinge(pk, f, nomes=RELVA, mais=None):
    """copia estas texturas com f(cor) aplicada a cada cor da paleta."""
    out = {}
    for tex, pal, tr in nomes:
        t, tx, pl = aplicar.ler(pk, 0, tex, pal); g = aplicar.ler_grelha(pk, t, tx); n = max(max(r) for r in g) + 1; c = [f(q) for q in t.colors(pl, max(n, 4))]; c += [(0, 0, 0)] * (16 - len(c))
        if mais and tex in mais: c = mais[tex](c)
        out[(tex, pal)] = ((lambda g=g: g), c[:16], tr)
    return out
def seca(k=.55):
    """verde-agua do HeartGold -> verde seco, amarelado."""
    def f(c):
        r, g, b = c
        if not (g > r + 12 and g > b - 4 and b > r - 40 and g > 90): return c
        v = g / 226; alvo = (int(188 * v), int(206 * v), int(118 * v)); return tuple(int(a + (z - a) * k) for a, z in zip(c, alvo))
    return f
PAL_GASTA = [(150, 142, 132), (138, 130, 122), (162, 154, 142), (120, 112, 106), (176, 168, 154), (98, 92, 90), (84, 78, 80), (128, 134, 104)] + [(0, 0, 0)] * 8
def pedra_gasta():
    """lajes velhas, escuras e irregulares, com cantos roidos e musgo nas juntas. 32x32, repete."""
    n = 32; S = [(4, 5), (17, 3), (28, 8), (9, 15), (22, 16), (2, 25), (14, 26), (27, 27)]; g = [[0] * n for _ in range(n)]; dono = [[0] * n for _ in range(n)]
    for y in range(n):
        for x in range(n): dono[y][x] = min((min(abs(x - a), n - abs(x - a)) * 1.0 + min(abs(y - b), n - abs(y - b)) * 1.15 + max(min(abs(x - a), n - abs(x - a)), min(abs(y - b), n - abs(y - b))), k) for k, (a, b) in enumerate(S))[1]
    for y in range(n):
        for x in range(n):
            k = dono[y][x]; c = (0, 1, 2, 0, 1)[_h(k, 3, 5) % 5]
            if _h(x, y, 8) % 11 == 0: c = {0: 1, 1: 3, 2: 0}[c]
            if dono[(y + 1) % n][x] != k: c = 6 if _h(x, y, 3) % 5 else 7
            elif dono[y][(x + 1) % n] != k: c = 5
            elif dono[(y - 1) % n][x] != k: c = 4
            elif dono[y][(x - 1) % n] != k: c = 2
            g[y][x] = c
    return g
PAL_XISTO = [(124, 118, 112), (110, 104, 102), (138, 130, 120), (94, 90, 92), (152, 142, 128), (74, 70, 76), (142, 122, 98), (62, 60, 66)] + [(0, 0, 0)] * 8
def xisto():
    """laminas de xisto deitadas, compridas e finas, castanho-acinzentadas. 32x32, repete."""
    g = [[0] * 32 for _ in range(32)]; y = 0
    for k, h in enumerate((5, 4, 6, 4, 5, 4, 4)):
        x = _h(k, 1, 2) % 9; L = []
        while sum(L) < 32: L.append(7 + _h(k, len(L), 4) % 9)
        L[-1] -= sum(L) - 32
        if L[-1] < 3: L[-2] += L[-1]; L.pop()
        for i, w in enumerate(L):
            b = (0, 1, 2, 6, 0)[_h(k, i, 6) % 5]
            for dy in range(h):
                for dx in range(w):
                    c = b
                    if _h(x + dx, y + dy, 5) % 10 == 0: c = 3
                    if dy == 0: c = 4 if _h(x + dx, k, 1) % 4 else 2
                    if dy == h - 1: c = 5 if _h(x + dx, k, 7) % 5 else 7
                    elif dx == w - 1: c = 5
                    g[y + dy][(x + dx) % 32] = c
            x += w
        y += h
    return g
def bordo(cores):
    """rebordo da calcada com o miolo e o lancil destas cores."""
    def f(c): c = list(c); c[10], c[11], c[12] = cores[0], cores[1], cores[2]; c[2], c[3] = cores[4], cores[5]; return c
    return f
def ver(L, saida):
    from PIL import Image
    o = Image.new('RGB', (400 * len(L), 400))
    for k, (f, p) in enumerate(L):
        g = f(); im = Image.new('RGB', (64, 64)); [im.putpixel((x, y), p[g[y % len(g)][x % len(g[0])]]) for y in range(64) for x in range(64)]; o.paste(im.resize((384, 384), 0), (k * 400, 0))
    o.save(saida)
if __name__ == '__main__': ver([(pedra_gasta, PAL_GASTA), (xisto, PAL_XISTO)], '/tmp/ztex.png')
