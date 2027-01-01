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
def seca(k=.55, alvo_=(188, 206, 118)):
    """verde-agua do HeartGold -> verde seco, amarelado."""
    def f(c):
        r, g, b = c
        if not (g > r + 12 and g > b - 4 and b > r - 40 and g > 90): return c
        v = g / 226; alvo = tuple(int(q * v) for q in alvo_); return tuple(int(a + (z - a) * k) for a, z in zip(c, alvo))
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
PAL_PARALELO = [(142, 138, 134), (128, 124, 122), (156, 152, 146), (112, 108, 110), (170, 166, 158), (86, 84, 90), (74, 72, 80), (134, 126, 116)] + [(0, 0, 0)] * 8
def paralelo():
    """cubos de granito em leque: fiadas em arco, cada cubo com um canto de luz. 32x32, repete."""
    import math
    g = [[5] * 32 for _ in range(32)]
    for y in range(32):
        for x in range(32):
            v = (y + 3.2 * math.sin(math.pi * (x % 16) / 16)) % 32; f = int(v // 4); dv = v - 4 * f; u = (x + (f % 2) * 2) % 32; k = int(u // 4); du = u - 4 * k; c = (0, 1, 2, 0, 7, 1)[_h(k, f, 9) % 6]
            if dv < 1 or du < 1: c = 5 if _h(x, y, 2) % 4 else 6
            elif dv < 2 and du < 2: c = 4 if c in (0, 2) else 2
            elif dv >= 3 and du >= 3: c = 3
            g[y][x] = c
    return g
def terra(m=(.82, .72, .6)):
    """areia do HeartGold -> terra mais escura."""
    return lambda c: tuple(int(a * b) for a, b in zip(c, m)) if c[0] >= c[1] - 4 and c[0] > c[2] + 24 and c[0] > 90 else c
PALHA = (212, 204, 118)
def tons(pk, k, m, alvo=(188, 206, 118), **q):
    """relva seca (k) e terra (m) nas mesmas texturas."""
    return tinge(pk, lambda c: seca(k, alvo)(terra(m)(c)), nomes=RELVA + [('cliff01gs', 'cliff01', 0)], **q)
def erva_seca(pk, m, mais=0):
    """erva alta com outro tom (m multiplica vermelho, verde e azul)."""
    return tinge(pk, lambda c: c if max(c) - min(c) < 24 else tuple(min(255, int(a * b + mais)) for a, b in zip(c, m)), nomes=[(n, n + '_pl', transparente(pk, n)) for n in ('egrass', 'egrass_u', 'egrass_v', 'egrass_ri', 'egrass_ro')])
def transparente(pk, nome):
    """1 se a cor 0 desta textura e transparente no pacote."""
    from nitro import btx_tex0, dict_read
    t = btx_tex0(pk, 0); _, _, pt = dict_read(pk, t.b + t.texinfo_off, 8); i = next(k for k, x in enumerate(t.tex) if x['name'] == nome); return struct.unpack_from('<H', pk, pt[i] + 2)[0] >> 13 & 1
def molha(cores, f):
    """rocha com outro tom."""
    return [tuple(min(255, int(v * a)) for v, a in zip(c, f)) for c in cores]
PAL_CARRIL = [(150, 134, 116), (134, 118, 102), (170, 154, 134), (112, 98, 86), (96, 66, 46), (124, 88, 60), (74, 52, 40), (196, 202, 210), (128, 134, 146), (80, 84, 96)] + [(0, 0, 0)] * 6
def carril():
    """via ferrea deitada de oeste a leste: balastro, travessas de madeira e dois carris. 32x32, repete em x."""
    g = [[(0, 0, 1, 2, 0, 3)[_h(x, y, 5) % 6] for x in range(32)] for y in range(32)]
    for x0 in (1, 9, 17, 25):
        for y in range(4, 28):
            for d in range(4): g[y][x0 + d] = (5, 4, 4, 6)[d] if y not in (4, 27) else 6
    for y0 in (8, 21):
        for x in range(32): g[y0][x], g[y0 + 1][x], g[y0 + 2][x] = 7, 8, 9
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
