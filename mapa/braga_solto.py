"""ENSAIO: a Arcada de Braga e os canteiros com volume a serio, como modelos soltos (ver solto.py). So com SOLTA=1 no ambiente."""
import math, struct
import genmapa as G, solto, braga_tex as T, redondo
from formas import Forma
from redondo import uni, i511
PAR, VA, VB, PED, LAJE, TEL, FLO, GRA, SOM = 'pt_par', 'pt_va', 'pt_vb', 'pt_ped', 'pt_laje', 'pt_tel', 'pt_flo', 'pt_gra', 'h_kage'; DEN = 'h_dentro'
MATS = [(PAR, PAR, PAR + '_pl', 31, 1), (PED, PED, PED + '_pl', 31, 1), (LAJE, LAJE, LAJE + '_pl', 31, 1), (TEL, TEL, TEL + '_pl', 31, 1), (VA, VA, VA + '_pl', 31, 0), (VB, VB, VB + '_pl', 31, 0), (FLO, FLO, FLO + '_pl', 31, 1), (GRA, GRA, GRA + '_pl', 31, 1), (DEN, 'h_kage', 'h_kage_pl', 16, 1), (SOM, 'h_kage', 'h_kage_pl', 9, 1)]
# ---------- texturas novas ----------
_f = lambda s: s.split('\n')
PAL_F = [(255, 0, 255), (40, 96, 52), (62, 138, 66), (98, 180, 86), (232, 62, 84), (176, 34, 62), (255, 150, 160), (252, 208, 72), (222, 154, 36), (250, 250, 252), (204, 204, 222), (186, 100, 216), (134, 62, 168), (228, 168, 246), (28, 70, 40), (255, 240, 160)]
def flores():
    """quatro filas de flores vistas de frente, uma cor por fila (32x64, repete ao longo da fila): folhagem escura em baixo, corolas soltas em cima, fundo transparente."""
    g = [[0] * 32 for _ in range(64)]; h = T._h
    for f, (a, b, c, m) in enumerate(((4, 5, 6, 7), (7, 8, 15, 5), (9, 10, 9, 7), (11, 12, 13, 7))):
        o = 16 * f
        for x in range(32):
            alt = 9 + (0, 1, 1, 0, -1, 0, 1, 0)[(x + 3 * f) % 8]
            for y in range(16 - alt, 16): g[o + y][x] = 14 if y > 12 else 1 if y > 10 or h(x, y, 5 + f) % 3 else 2
            g[o + 16 - alt][x] = 3
        for k in range(4):
            cx, cy = 4 + 8 * k, 4 + (k + f) % 2 * 3
            for dy, r in enumerate(('.cca.', 'caaab', 'aamab', 'aaabb', '.bbb.')):
                for dx, p in enumerate(r):
                    if p != '.': g[o + cy + dy - 2][(cx + dx - 2) % 32] = dict(a=a, b=b, c=c, m=m)[p]
    return g
PAL_G = [(255, 0, 255), (52, 56, 66), (92, 98, 112), (32, 34, 42)] + [(0, 0, 0)] * 12
def grade():
    """gradeamento de ferro (16x16, repete)."""
    d = ['2222222222222222', '3333333333333333', '.1......1......1'[:16], '.1..11..1..11...', '.1.1..1.1.1..1..', '.1.1..1.1.1..1..', '.1..11..1..11...', '.1...1..1...1...', '.1...1..1...1...', '.1..11..1..11...', '.1.1..1.1.1..1..', '.1.1..1.1.1..1..', '.1..11..1..11...', '2222222222222222', '3333333333333333', '................']
    return [[0 if c == '.' else int(c) for c in r.ljust(16, '.')] for r in d]
def texturas(pk):
    return [solto.desenho(PAR, T.paredes(), T.PAL_PAREDES, 0), solto.desenho(VA, T.vaos_a(), T.PAL_VAOS, 1), solto.desenho(VB, T.vaos_b(), T.PAL_VAOS, 1), solto.desenho(FLO, flores(), PAL_F, 1), solto.desenho(GRA, grade(), PAL_G, 1),
            solto.do_pacote(pk, 'wall01_g', PED, 'wall01_g'), solto.do_pacote(pk, 'wall01_d', LAJE, 'wall01_d'), solto.do_pacote(pk, 'beach_sub', TEL, 'beach_sub_pl')]
# ---------- pecas ----------
LUZ, FRENTE, LESTE, OESTE, ESC, MEIA = (0, .8, .6), (0, .35, .94), (.8, .5, .3), (-.8, .5, .3), (0, -.9, .1), (0, -.1, .9)
class S(Forma):
    def junta(self, mat, n, vs, fora): Forma.junta(self, {'wall01_g': PED, 'wall01_d': LAJE, 'sea_rock': TEL}.get(mat, mat), n, vs, fora) if mat not in ('wall01_g', 'wall01_d') or self.esc == 1 else Forma.junta(self, {'wall01_g': PED, 'wall01_d': LAJE}[mat], n, [tuple(v[:3]) + (int(v[3] * self.esc), int(v[4] * self.esc)) + tuple(v[5:]) for v in vs], fora)
    def f(self, mat, pts, uv, ns, fora): 
        ns = ns if isinstance(ns, list) else [ns] * 4
        Forma.junta(self, mat, i511(ns[0]), [(self.X(x), self.Y(h), self.Z(z), int(u), int(v), i511(uni(n))) for (x, h, z), (u, v), n in zip(pts, uv, ns)], fora)
    def pano(self, faixa, x0, x1, z, h0, h1, n=LUZ, n_cima=None):
        """parede virada a sul; n_cima: normal da aresta de cima (sombra do beiral)."""
        e = self.esc; a = h0
        while a < h1 - 1e-6:
            b = min(h1, a + 1 / e); u = int(x0 * e * 256) % 512; w = int((x1 - x0) * e * 256); v = faixa * 256; c = n_cima if n_cima and b > h1 - 1e-6 else n
            self.f(PAR, [(x0, b, z), (x1, b, z), (x1, a, z), (x0, a, z)], [(u, v + 6), (u + w, v + 6), (u + w, v + 6 + (b - a) * e * 244), (u, v + 6 + (b - a) * e * 244)], [c, c, n, n], (0, 0, 1)); a = b
    def faixa_lado(self, faixa, x, z0, z1, h0, h1, l, n=None):
        e = self.esc; w = int((z1 - z0) * e * 256); v = faixa * 256 + 6; a = h0; n = n or (LESTE if l else OESTE)
        while a < h1 - 1e-6:
            b = min(h1, a + 1 / e); t = (b - a) * e * 244; self.f(PAR, [(x, b, z0), (x, b, z1), (x, a, z1), (x, a, z0)], [(0, v), (w, v), (w, v + t), (0, v + t)], n, (1 if l else -1, 0, 0)); a = b
    def tampa(self, faixa, x0, x1, z0, z1, h, n=(0, 1, 0)):
        e = self.esc; w = int((x1 - x0) * e * 256); v = faixa * 256; self.f(PAR, [(x0, h, z0), (x1, h, z0), (x1, h, z1), (x0, h, z1)], [(0, v + 20), (w, v + 20), (w, v + 70), (0, v + 70)], n, (0, 1, 0))
    def bloco3(self, faixa, x0, x1, z0, z1, h0, h1, lados=True):
        """peca de cantaria saliente: frente, topo e lados, cada um com a sua luz."""
        e = self.esc; w = int((x1 - x0) * e * 256); t = min(200, int((h1 - h0) * e * 244)); v = faixa * 256 + 20; self.f(PAR, [(x0, h1, z1), (x1, h1, z1), (x1, h0, z1), (x0, h0, z1)], [(20, v), (20 + w, v), (20 + w, v + t), (20, v + t)], [LUZ, LUZ, MEIA, MEIA], (0, 0, 1)); self.tampa(faixa, x0, x1, z0, z1, h1)
        if lados: self.faixa_lado(faixa, x1, z0, z1, h0, h1, True); self.faixa_lado(faixa, x0, z0, z1, h0, h1, False)
    def moldura(self, x0, x1, z, h0, h1, o, lados=True):
        """cornija boleada."""
        L = int((x1 - x0) * self.esc * 256); d = h1 - h0; v = 3 * 256; pr = ((h1, 0, (0, 1, .1)), (h1 - .1 * d, o, (0, .8, .6)), (h1 - .55 * d, o, (0, .1, 1)), (h0, 0, (0, -.9, .3)))
        for (ha, oa, na), (hb, ob, nb) in zip(pr, pr[1:]): self.f(PAR, [(x0, ha, z + oa), (x1, ha, z + oa), (x1, hb, z + ob), (x0, hb, z + ob)], [(0, v + 20), (L, v + 20), (L, v + 60), (0, v + 60)], [na, na, nb, nb], (0, .1, 1))
    def coluna(self, x, z, r, h0, h1):
        """fuste redondo com base e capitel."""
        C = redondo.arco(x, z, r, 180, 0, 4); v = 3 * 256 + 20
        for p, q in zip(C, C[1:]): self.f(PAR, [(p[0], h1, p[1]), (q[0], h1, q[1]), (q[0], h0, q[1]), (p[0], h0, p[1])], [(30, v), (60, v), (60, v + 80), (30, v + 80)], [(p[2], .5, p[3]), (q[2], .5, q[3]), (q[2], .3, q[3]), (p[2], .3, p[3])], (p[2] + q[2], 0, p[3] + q[3]))
        for a, b in ((h0, h0 + .1), (h1 - .1, h1)): self.bloco3(3, x - r * 1.35, x + r * 1.35, z - r * 1.35, z + r * 1.35, a, b)
    def janela(self, a, b, z, h0, h1, folha=(4, 8, 20, 20), rec=.1, grade=False, frontao=True):
        """janela encastrada: vidro recuado, ombreiras, verga e peitoril de pedra salientes."""
        e = self.esc; u0, v0, u1, v1 = [k * 16 for k in folha]; k = .075; o = .06
        self.f(VA, [(a, h1, z - rec), (b, h1, z - rec), (b, h0, z - rec), (a, h0, z - rec)], [(u0, v0), (u1, v0), (u1, v1), (u0, v1)], [MEIA, MEIA, LUZ, LUZ], (0, 0, 1))
        self.faixa_lado(3, a, z - rec, z + o, h0, h1, True, (.9, .1, .1)); self.faixa_lado(3, b, z - rec, z + o, h0, h1, False, (-.9, .1, .1))
        for c, d, l in ((a - k, a, False), (b, b + k, True)): self.pano(3, c, d, z + o, h0, h1); self.faixa_lado(3, d if l else c, z, z + o, h0, h1, l)
        self.bloco3(3, a - k - .03, b + k + .03, z, z + (.13 if frontao else .08), h1, h1 + .08); self.tampa(3, a, b, z - rec, z, h0, (0, .7, .2)); self.bloco3(3, a - k - .03, b + k + .03, z, z + (.15 if frontao else .09), h0 - .07, h0)
        if frontao: m = (a + b) / 2; self.f(PAR, [(a - k, h1 + .1, z + .1), (b + k, h1 + .1, z + .1), (m + .07, h1 + .24, z + .1), (m - .07, h1 + .24, z + .1)], [(0, 800), (160, 800), (90, 770), (70, 770)], LUZ, (0, 0, 1))
def sombra(F, x0, z0, x1, z1, s, l):
    """sombra no chao como a das casas do HeartGold: uma tira a frente e a mancha a leste."""
    h = .045; q = lambda p: F.f(SOM, [(x, h, z) for x, z in p], [(0, 0), (120, 0), (120, 120), (0, 120)], (0, 1, 0), (0, 1, 0)); q([(x0 + .1, z1 - .05), (x1, z1 - .05), (x1 + l * .5, z1 + s), (x0 + .4, z1 + s)]); q([(x1, z0 + l * .8), (x1 + l, z0 + l * 1.6), (x1 + l * .5 + .001, z1 + s), (x1, z1 - .05)])
def arcada(F, x, y):
    zf = y + 4.8; W = 11; p = .5; SP, R, TOP = .86, .355, 1.42; e = F.esc
    # galeria: chao em sombra, parede do fundo com montras, e os dois topos
    for k in range(W): F.f(PAR, [(x + k, .07, zf - p), (x + k + 1, .07, zf - p), (x + k + 1, .07, zf + .28), (x + k, .07, zf + .28)], [(8, 776), (8 + e * 256, 776), (8 + e * 256, 776 + 210), (8, 776 + 210)], (0, 1, 0), (0, 1, 0))
    F.f(DEN, [(x + .1, .11, zf - p + .1), (x + W - .1, .11, zf - p + .1), (x + W - .1, .11, zf - .04), (x + .1, .11, zf - .04)], [(0, 0), (120, 0), (120, 120), (0, 120)], (0, 1, 0), (0, 1, 0))      # sombra dentro da galeria
    F.f(DEN, [(x + .1, 1.4, zf - p + .1), (x + W - .1, 1.4, zf - p + .1), (x + W - .1, .11, zf - p + .1), (x + .1, .11, zf - p + .1)], [(0, 0), (120, 0), (120, 120), (0, 120)], (0, 1, 0), (0, 0, 1))
    F.f(PAR, [(x, .07, zf + .28), (x + W, .07, zf + .28), (x + W, 0, zf + .28), (x, 0, zf + .28)], [(0, 800), (W * e * 256, 800), (W * e * 256, 830), (0, 830)], MEIA, (0, 0, 1))
    F.pano(2, x, x + W, zf - p, .07, 1.4, (0, -.3, .5), ESC)
    for k in range(W):
        u, v = ((0, 32) if k % 2 else (32, 0)) if k != 5 else (0, 0); F.f(VB, [(x + k + .2, 1.2, zf - p + .04), (x + k + .8, 1.2, zf - p + .04), (x + k + .8, .07, zf - p + .04), (x + k + .2, .07, zf - p + .04)], [(16 * u + 2, 16 * v + 2), (16 * u + 510, 16 * v + 2), (16 * u + 510, 16 * v + 510), (16 * u + 2, 16 * v + 510)], [ESC, ESC, (0, 0, 1), (0, 0, 1)], (0, 0, 1))
    A = [math.pi - math.pi * i / 6 for i in range(7)]
    for k in range(W + 1):                                             # pilares: frente, lados para dentro do arco, base e capitel
        a, b = max(x, x + k - .145), min(x + W, x + k + .145); F.pano(3, a, b, zf, 0, SP, FRENTE)
        if k < W: F.faixa_lado(3, b, zf - .3, zf, 0, SP + .2, True)
        if k: F.faixa_lado(3, a, zf - .3, zf, 0, SP + .2, False)
        F.bloco3(3, a - .02, b + .02, zf - .02, zf + .07, 0, .14); F.bloco3(3, a - .03, b + .03, zf - .02, zf + .07, SP - .07, SP + .03)
    for k in range(W):                                                 # arcos recortados, com arquivolta saliente
        m = x + k + .5; pt = lambda r, t: (m + r * math.cos(t), SP + r * math.sin(t))
        for a, b in ((x + k, m - R), (m + R, x + k + 1)): F.pano(2, a, b, zf, SP, TOP)      # cantos por cima dos pilares
        for i in range(6):
            (xa, ha), (xb, hb) = pt(R, A[i]), pt(R, A[i + 1]); a0, b0 = xa, xb
            F.f(PAR, [(a0, TOP, zf), (b0, TOP, zf), (xb, hb, zf), (xa, ha, zf)], [(a0 * e * 256 % 512, 520), (a0 * e * 256 % 512 + (b0 - a0) * e * 256, 520), (a0 * e * 256 % 512 + (xb - a0) * e * 256, 520 + (TOP - hb) * e * 244), (a0 * e * 256 % 512 + (xa - a0) * e * 256, 520 + (TOP - ha) * e * 244)], LUZ, (0, 0, 1))
            (xc, hc), (xd, hd) = pt(R + .1, A[i]), pt(R + .1, A[i + 1]); F.f(PAR, [(xc, hc, zf + .06), (xd, hd, zf + .06), (xb, hb, zf + .06), (xa, ha, zf + .06)], [(20, 790), (60, 790), (60, 830), (20, 830)], [(math.cos(A[i]) * .6, .6, .5), (math.cos(A[i + 1]) * .6, .6, .5), FRENTE, FRENTE], (0, 0, 1))
        F.bloco3(3, m - .06, m + .06, zf, zf + .11, SP + R - .03, SP + R + .15)
    # andar de cima, com janelas encastradas
    F.moldura(x - .05, x + W + .05, zf, 1.42, 1.64, .13); H0, H1 = 1.8, 2.44
    for a, b in ((x, x + 4), (x + 7, x + W)):
        F.pano(2, a, b, zf, 1.62, H0); F.pano(2, a, b, zf, H1, 2.66, LUZ, (0, -.4, .6)); n = int(b - a); us = [a] + [v for k in range(n) for v in (a + k + .23, a + k + .77)] + [b]
        for c, d in zip(us[::2], us[1::2]): F.pano(2, c, d, zf, H0, H1)
        for k in range(n): F.janela(a + k + .23, a + k + .77, zf, H0, H1, frontao=False)
    for X_, l in ((x + W, True), (x, False)): F.faixa_lado(2, X_, y + 2, zf, 0, 2.62, l); F.faixa_lado(3, X_ + (.05 if l else -.05), zf - .3, zf + .02, 0, 2.6, l); F.faixa_lado(3, X_ + (.05 if l else -.05), y + 2, zf, 1.42, 1.62, l)
    for a, b in ((x - .05, x + .22), (x + W - .22, x + W + .05)): F.pano(3, a, b, zf + .05, 1.62, 2.6)
    F.telhado_ew(x - .1, y + 1.9, x + W + .1, zf + .12, 2.6, 3.6)
    for c in (2.2, 8.8): F.chamine(x + c, y + 2.9, 3.0, 4.1, l=.42)
    # corpo do meio: portico de quatro colunas, varanda de ferro, tres janelas altas, frontao com relogio
    zc = zf + .42; F.pano(2, x + 3.9, x + 7.1, zc, 1.5, 1.86); T0, T1 = 1.86, 2.62; us = [x + 3.9, x + 4.3, x + 4.78, x + 5.26, x + 5.74, x + 6.22, x + 6.7, x + 7.1]
    for c, d in zip(us[::2], us[1::2]): F.pano(2, c, d, zc, T0, T1)
    F.pano(2, x + 3.9, x + 7.1, zc, T1, 3.12, LUZ, (0, .1, .9))
    for c, d in zip(us[1::2], us[2::2]): F.janela(c, d, zc, T0, T1)
    for X_, l in ((x + 7.1, True), (x + 3.9, False)): F.faixa_lado(2, X_, zf - .9, zc, 1.5, 3.12, l)
    for c in (3.98, 5.0, 6.0, 7.02): F.coluna(x + c, zc - .04, .1, .07, 1.46)
    for a, b in ((x + 3.86, x + 4.08), (x + 6.92, x + 7.14)): F.pano(3, a, b, zc + .05, 1.62, 3.1)
    F.moldura(x + 3.84, x + 7.16, zc, 1.42, 1.62, .1); F.bloco3(3, x + 4.0, x + 7.0, zc, zc + .3, 1.6, 1.68)
    F.f(GRA, [(x + 4.03, 1.98, zc + .27), (x + 6.97, 1.98, zc + .27), (x + 6.97, 1.68, zc + .27), (x + 4.03, 1.68, zc + .27)], [(0, 0), (2.94 * e * 256, 0), (2.94 * e * 256, 250), (0, 250)], LUZ, (0, 0, 1))
    F.moldura(x + 3.82, x + 7.18, zc, 3.0, 3.18, .14); F.empena_sul(x + 3.85, x + 7.15, zc + .02, 3.16, 3.86)
    F.f(VB, [(x + 5.25, 3.7, zc + .1), (x + 5.75, 3.7, zc + .1), (x + 5.75, 3.2, zc + .1), (x + 5.25, 3.2, zc + .1)], [(514, 514), (766, 514), (766, 766), (514, 766)], LUZ, (0, 0, 1))
    F.telhado_ns(x + 3.85, y + 2.9, x + 7.15, zc - .1, 3.12, 3.86, empena=False)
    sombra(F, x, y + 2, x + W, zf + .28, .3, .9)
def canteiro(F, a, b, a1, b1):
    """canteiro com volume: guarda de granito, terra escura e filas de flores em pe, inclinadas para a camara como as arvores do jogo."""
    x0, z0, x1, z1 = a + .08, b + .1, a1 + .92, b1 + .94; t = .16; F.caixa(x0, z0, x1, z1, .26, topo=False)
    for p in ((x0, z0, x1, z0 + t), (x0, z1 - t, x1, z1), (x0, z0 + t, x0 + t, z1 - t), (x1 - t, z0 + t, x1, z1 - t)): F.tampo('wall01_d', *p, .26)
    F.f(FLO, [(x0 + t, .2, z0 + t), (x1 - t, .2, z0 + t), (x1 - t, .2, z1 - t), (x0 + t, .2, z1 - t)], [(0, 220), (512, 220), (512, 236), (0, 236)], (0, .3, 0), (0, 1, 0))
    n = max(2, int(round((z1 - z0 - 2 * t) / .55))); P = (z1 - z0 - 2 * t) / n; xa, xb = x0 + t, x1 - t
    for i in range(n):
        z = z0 + t + P * (i + .95); s = (i % 2) * 64; f = (i * 3 + i // 4) % 4 * 256; L = (xb - xa) * 256
        F.f(FLO, [(xa, .82, z - .25), (xb, .82, z - .25), (xb, .16, z), (xa, .16, z)], [(s, f + 4), (s + L, f + 4), (s + L, f + 252), (s, f + 252)], [(0, 1, .3), (0, 1, .3), (0, .1, .4), (0, .1, .4)], (0, 1, 1))
    sombra(F, x0, z0, x1, z1, .12, .16)
# ---------- montagem ----------
def fazer(PB, no, CELULA=(1, 1)):
    """devolve (modelos {id: bytes}, registos do bloco, conjunto de canteiros feitos)."""
    q = next(q for q in PB.PREDIOS if q['tipo'] == 'arcada'); xo, zo = 32 * CELULA[0], 32 * CELULA[1]; mods, regs = {}, b''
    class B(S):
        def X(self, x): return super().X(x - xo)
    F = B(zo); s = q['w'] / 11; b = q['y'] + q['h']; F.escala(s, q['x'] - xo, b); F.ox = q['x'] - xo
    def X(x): return int(round((q['x'] + (x - q['x']) * s - xo - 16) * 1024))
    F.X = X; arcada(F, q['x'], b - 5); cx, cz = int(G.mx(q['x'] + 8.5 - xo)), int(G.mx(q['y'] + 4 - zo))
    mods[340], i = solto.modelo('br_arcada', MATS, solto.relativo(F.q, cx, cz), no); regs += solto.registo(340, cx, cz); print('arcada solta', i)
    F = B(zo); feitos = [j for j in PB.JARDINS if j in ((60, 55, 61, 59), (62, 63, 70, 64), (52, 59, 53, 64), (45, 59, 46, 64))]
    for j in feitos: canteiro(F, *j)
    cx, cz = int(G.mx(58 - xo)), int(G.mx(60 - zo)); mods[341], i = solto.modelo('br_canteiros', MATS, solto.relativo(F.q, cx, cz), no); regs += solto.registo(341, cx, cz); print('canteiros soltos', i)
    return mods, regs, feitos
