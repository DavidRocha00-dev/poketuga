"""Texturas do chao de Vila Real (pacote 107): blocos de granito cinzento em vez da calcada de losangos, tabuas dos passadicos, asfalto e meta do circuito, rocha das escarpas. Desenhos nossos."""
import sys
sys.path.insert(0, '/home/claude/hg/calcada')
import aplicar, rota3_tex
from rota3_tex import _h
PAL_GRAN = [(178, 178, 180), (166, 166, 170), (190, 189, 188), (152, 152, 158), (204, 203, 200), (134, 135, 144), (118, 119, 130), (172, 168, 162)] + [(0, 0, 0)] * 8
def granito():
    """cubos e lajes de granito em fiadas desencontradas: junta escura em baixo e a direita, aresta clara em cima. 32x32, repete."""
    g = [[0] * 32 for _ in range(32)]; F = ((0, 8, ((0, 10), (10, 11), (21, 11))), (8, 8, ((5, 11), (16, 9), (25, 12))), (16, 8, ((0, 12), (12, 9), (21, 11))), (24, 8, ((6, 10), (16, 11), (27, 11))))
    for k, (y0, h, L) in enumerate(F):
        for i, (x0, w) in enumerate(L):
            b = (0, 1, 2, 0, 7)[_h(k, i, 6) % 5]
            for y in range(h):
                for x in range(w):
                    c = b
                    if _h(x0 + x, y0 + y, 4) % 13 == 0: c = {0: 1, 1: 3, 2: 0, 7: 0}[b]
                    if y == 0: c = 4 if x % 5 else 2
                    if y == h - 1: c = 6 if _h(x, k, 2) % 4 else 5
                    elif x == w - 1: c = 5
                    elif y == h - 2 and x < w - 1: c = 3
                    g[y0 + y][(x0 + x) % 32] = c
    return g
PAL_TAB = [(182, 136, 88), (168, 122, 76), (198, 152, 102), (140, 98, 60), (104, 72, 46), (212, 170, 120), (84, 58, 40)] + [(0, 0, 0)] * 9
def tabuas():
    """soalho de tabuas atravessadas (uma tabua por cada 8 linhas), com pregos."""
    g = [[0] * 32 for _ in range(32)]
    for y in range(32):
        k, r = y // 8, y % 8
        for x in range(32):
            c = (0, 1, 2, 0)[k]
            if _h(x // 3, y, 7) % 7 == 0: c = {0: 1, 1: 3, 2: 0}[c]
            if r == 0: c = 5
            if r == 6: c = 3
            if r == 7: c = 4
            if r == 3 and x % 16 in (2, 13): c = 6
            g[y][x] = c
    return g
PAL_ASF = [(110, 112, 122), (102, 104, 114), (118, 120, 130), (232, 230, 220), (206, 204, 196), (92, 94, 104), (24, 24, 30), (244, 244, 246), (212, 70, 60)] + [(0, 0, 0)] * 7
def asfalto():
    g = [[(0, 0, 1, 2, 0, 1)[_h(x, y, 3) % 6] for x in range(32)] for y in range(32)]
    for x in range(32):
        g[0][x] = g[31][x] = 5; g[1][x] = g[30][x] = 4 if _h(x, 1, 1) % 5 == 0 else 3
        if x % 16 < 9: g[15][x] = 3; g[16][x] = 4
    return g
def meta():
    """xadrez da meta (cantos) e lancil vermelho e branco."""
    return [[6 if (x // 4 + y // 4) % 2 else 7 for x in range(32)] if y < 24 else [8 if (x // 8) % 2 else 7 for x in range(32)] for y in range(32)]
PAL_TM = PAL_TAB[:7] + [(0, 0, 0)] * 5 + PAL_ASF[6:9] + [(0, 0, 0)]      # tabuas e meta, na mesma paleta
def bordas(pk):
    """o mesmo rebordo da calcada, com o miolo e o lancil em granito."""
    t, tex, pal = aplicar.ler(pk, 0, 'road01_r', 'road01_r'); g = aplicar.ler_grelha(pk, t, tex); c = list(t.colors(pal, 16)); c[10], c[11], c[12] = PAL_GRAN[0], PAL_GRAN[1], PAL_GRAN[2]; c[2], c[3] = (206, 205, 202), (128, 129, 138); return g, c
def novas(pk):
    g, c = bordas(pk)
    return {('road01', 'road01'): (granito, PAL_GRAN, 0), ('road01_r', 'road01_r'): (lambda: g, c, 1), ('slope', 'slope_pl'): (rota3_tex.rocha, rota3_tex.PAL_ROCHA, 0),
            ('beach_sub', 'beach_sub_pl'): (tabuas, PAL_TM, 0), ('pond_edge', 'pond_edge'): (asfalto, PAL_ASF, 0), ('pond_un', 'beach_sub_pl'): (lambda: [[v + 6 for v in l] for l in meta()], PAL_TM, 0)}      # materiais sea_rock, bridge_b e bridge_c (os da erva alta ficam como sao)
if __name__ == '__main__':
    from PIL import Image
    o = Image.new('RGB', (4 * 400, 400))
    for k, (f, p) in enumerate(((granito, PAL_GRAN), (tabuas, PAL_TAB), (asfalto, PAL_ASF), (meta, PAL_ASF))): g = f(); im = Image.new('RGB', (64, 64)); [im.putpixel((x, y), p[g[y % 32][x % 32]]) for y in range(64) for x in range(64)]; o.paste(im.resize((384, 384), 0), (k * 400, 0))
    o.save('/tmp/vtex.png')
