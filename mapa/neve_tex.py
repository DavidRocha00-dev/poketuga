"""Neve: chao, franja para a relva, arvores carregadas e calcada escura da Guarda. Desenhos nossos (as arvores sao as do jogo com outras cores)."""
import sys
sys.path.insert(0, '/home/claude/hg/calcada')
import aplicar, telha, zona_tex as ZT, rota3_tex
from rota3_tex import _h
PAL_NEVE = [(246, 249, 253), (238, 244, 251), (252, 253, 255), (224, 234, 246), (210, 223, 240), (255, 255, 255), (196, 212, 232)] + [(0, 0, 0)] * 9
def neve():
    """neve fofa: ondas largas muito claras, com sombras azuladas e um brilho de vez em quando. 32x32, repete."""
    import math
    g = [[0] * 32 for _ in range(32)]
    for y in range(32):
        for x in range(32):
            v = math.sin(2 * math.pi * (x + 5 * math.sin(2 * math.pi * y / 32)) / 32) + math.sin(2 * math.pi * (y * 2 + 3 * math.sin(2 * math.pi * x / 32)) / 32); c = 2 if v > 1.1 else 0 if v > -.5 else 1
            k = _h(x // 2, y, 5) % 100
            if v < -1.25 and k < 60: c = 3
            if k == 7: c = 4
            if k in (31, 62): c = 5
            g[y][x] = c
    for x, y in ((6, 9), (7, 9), (8, 10), (22, 24), (23, 24), (24, 25), (17, 4), (18, 4)): g[y][x] = 4; g[y - 1][x] = 5
    return g
PAL_FRANJA = [(255, 0, 255), (238, 244, 251), (214, 226, 242), (252, 253, 255)] + [(0, 0, 0)] * 12
def arvore(pk):
    """a arvore do jogo carregada de neve: as luzes passam a branco, as sombras a verde-azulado."""
    t, tx, pl = aplicar.ler(pk, 0, 'tree01_re', 'tree01_re'); g = [list(r) for r in aplicar.ler_grelha(pk, t, tx)]; c = [(0, 0, 0)] * 16
    for i, q in {5: (44, 58, 72), 6: (50, 70, 80), 7: (58, 84, 90), 8: (74, 106, 106), 9: (104, 136, 138), 10: (168, 192, 210), 11: (200, 216, 232), 12: (222, 232, 244), 13: (238, 244, 250), 14: (248, 250, 254), 15: (255, 255, 255)}.items(): c[i] = q
    n, w = len(g), len(g[0]); o = [list(r) for r in g]
    for y in range(1, n):
        for x in range(w):
            if g[y][x] in (7, 8, 9) and g[y - 1][x] and g[y - 1][x] < g[y][x] and _h(x, y, 3) % 4: o[y][x] = 11 if g[y][x] > 7 else 10      # neve pousada em cada ramo
    return o, c
def pe(pk):
    """o chao debaixo das arvores, com neve a volta do tronco."""
    t, tx, pl = aplicar.ler(pk, 0, 'tree01_un', 'tree01_un'); g = aplicar.ler_grelha(pk, t, tx); c = list(t.colors(pl, 16)); c[1:6] = [(246, 249, 253), (224, 234, 246), (196, 212, 232), (168, 190, 216), (134, 158, 190)]; c[11] = (104, 128, 160); return g, c
def texturas(pk):
    """chao e franja de neve no lugar da terra batida; arvores e pes no lugar de bridge_b e bridge_c."""
    a, ca = arvore(pk); b, cb = pe(pk); return {('pond_edge', 'pond_edge'): (lambda: a, ca, 1), ('pond_un', 'beach_sub_pl'): (lambda: b, cb, 0)}
def chao(): return {('cliff01gs', 'cliff01'): (neve, PAL_NEVE, 0), ('road01_sub', 'road01_sub_pl'): (telha.franja, PAL_FRANJA, 1)}
def molde(m, erva=False, onde='pond_line'):
    """bridge_b fica com as marcas do material das copas (recortado, 64 x 64) e bridge_c com as do pe das arvores."""
    from nsbmd import Modelo
    M_ = Modelo(m); d = bytearray(m)
    for de, para in (('tree01_re', 'bridge_b'), ('tree01_un', 'bridge_c'), ('tree01_re', onde))[:3 if erva else 2]: o, p = M_.mat_off[M_.mat_nomes.index(de)], M_.mat_off[M_.mat_nomes.index(para)]; d[p + 4:p + 44] = m[o + 4:o + 44]
    return bytes(d)
ERVAS = ('egrass', 'egrass_u', 'egrass_v', 'egrass_ri', 'egrass_ro')
GELADA = {(40, 128, 96): (92, 138, 138), (24, 104, 72): (58, 94, 104), (40, 120, 88): (76, 120, 124), (72, 176, 120): (206, 224, 236), (48, 144, 88): (122, 164, 160), (88, 200, 128): (248, 251, 254), (64, 160, 96): (166, 196, 202), (112, 216, 168): (246, 249, 253), (80, 168, 96): (186, 210, 218), (120, 120, 120): (176, 192, 214)}
def erva_gelada(pk):
    """as cinco pecas da erva alta do jogo, com neve em cima, num so quadro de 64 x 64 (uma peca por canto de 16 x 16)."""
    cs = [(255, 0, 255)] + list(GELADA.values()); g = [[0] * 64 for _ in range(64)]
    for k, n in enumerate(ERVAS):
        t, tx, pl = aplicar.ler(pk, 0, n, n + '_pl'); q = aplicar.ler_grelha(pk, t, tx); c = [tuple(v) for v in t.colors(pl, 16)]; tr = ZT.transparente(pk, n)
        for y in range(16):
            for x in range(16): v = q[y][x]; g[y][16 * k % 64 + x] if False else g[16 * (k // 4) + y].__setitem__(16 * (k % 4) + x, 0 if tr and v == 0 else 1 + list(GELADA).index(min(GELADA, key=lambda u: sum((a - b) ** 2 for a, b in zip(u, c[v])))))
    return g, cs + [(0, 0, 0)] * (16 - len(cs))
def erva_neve(m, n, vs):
    """parte uma face de erva alta em mosaicos e aponta cada um para a sua peca no quadro."""
    from genmapa import orientar
    k = ERVAS.index(m); U, V_ = 256 * (k % 4), 256 * (k // 4); s0, s1, t0, t1 = min(v[3] for v in vs), max(v[3] for v in vs), min(v[4] for v in vs), max(v[4] for v in vs); X = lambda f: next(v[0] for v in vs if v[3] == f); Z = lambda f: next(v[2] for v in vs if v[4] == f); x0, x1, z0, z1, y = X(s0), X(s1), Z(t0), Z(t1), vs[0][1]; out = []
    if s1 - s0 <= 256 and s0 // 256 == (s1 - 1) // 256 and t0 // 256 == (t1 - 1) // 256: cs, ct = [s0, s1], [t0, t1]
    else: cs = [s0] + [q for q in range(-256, 4096, 256) if s0 < q < s1] + [s1]; ct = [t0] + [q for q in range(-256, 4096, 256) if t0 < q < t1] + [t1]
    px = lambda q: int(x0 + (x1 - x0) * (q - s0) / (s1 - s0)); pz = lambda q: int(z0 + (z1 - z0) * (q - t0) / (t1 - t0))
    for a, b in zip(cs, cs[1:]):
        for c, d in zip(ct, ct[1:]): u, w = a // 256 * 256, c // 256 * 256; out.append((n, orientar([(px(a), y, pz(d), U + a - u, V_ + d - w), (px(b), y, pz(d), U + b - u, V_ + d - w), (px(b), y, pz(c), U + b - u, V_ + c - w), (px(a), y, pz(c), U + a - u, V_ + c - w)], (0, 1, 0))))
    return out
TROCA = {'grass01': 'cliff01', 'tree01_re': 'bridge_b', 'tree01_un': 'bridge_c'}
PAL_GEL = [(112, 114, 124), (100, 102, 113), (124, 126, 135), (88, 90, 102), (142, 145, 155), (70, 72, 86), (58, 60, 74), (206, 218, 232), (172, 186, 206)] + [(0, 0, 0)] * 7
def calcada():
    """granito escuro em pedras redondas de tamanhos desiguais, com geada nas juntas. 32x32, repete."""
    n = 32; S = [(4, 4), (13, 3), (22, 5), (30, 11), (8, 12), (17, 13), (25, 18), (3, 20), (12, 21), (20, 24), (29, 27), (6, 29), (15, 30)]; g = [[0] * n for _ in range(n)]
    d = lambda a, b: min(abs(a - b), n - abs(a - b))
    for y in range(n):
        for x in range(n):
            L = sorted(((d(x, a) ** 2 + d(y, b) ** 2) ** .5, k) for k, (a, b) in enumerate(S)); r, k = L[0]; f = L[1][0] - r; a, b = S[k]; c = (0, 1, 2, 0, 1)[_h(k, 2, 7) % 5]
            dx, dy = (x - a + n + 16) % n - 16, (y - b + n + 16) % n - 16
            if f < 1.0: c = (5, 6, 6, 7, 5, 8)[_h(x, y, 4) % 6]
            elif f < 2.4: c = 4 if dx + dy < -1 else 3
            elif _h(x, y, 9) % 13 == 0: c = 3 if c != 1 else 0
            g[y][x] = c
    return g
if __name__ == '__main__':
    import genmapa as G
    from PIL import Image
    pk = G.narc_ler(open('/home/claude/hg/hg-engine/base/root/a/0/4/4', 'rb').read())[2]; a = arvore(pk); b = pe(pk); o = Image.new('RGB', (1560, 390), (90, 160, 110))
    for k, (g, p) in enumerate(((neve(), PAL_NEVE), (calcada(), PAL_GEL), a, b)):
        m = 64 // len(g); im = Image.new('RGB', (64, 64))
        for y in range(64):
            for x in range(64): v = g[y % len(g)][x % len(g[0])]; im.putpixel((x, y), p[v] if v or k != 2 else (246, 249, 253))
        o.paste(im.resize((384, 384), 0), (k * 390, 0))
    o.save('/tmp/neve.png')
