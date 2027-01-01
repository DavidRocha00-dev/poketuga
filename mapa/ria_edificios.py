"""Edificios e barcos do litoral (Rota 9 e Aveiro): desenhos nossos inspirados nos sitios reais. Cantos boleados, molduras e sombra, como os outros."""
import math
import rota3_jogo as R3, volume as V, braga_jogo as BR, vreal_jogo as VR, edificios as ED, porto_edificios as PE
from formas import G as GRANITO, D as TOPO
from braga_jogo import CAL, CREME, SALMAO, SILHAR, JN, JCASA, SINO, ROSA, ARCO, PVERM, PVERDE, PMAD, RELOGIO, AZUL
BRANCO, AZ, VERM, VERDE, AMAR, PRETO, ROSA_, MENTA, SAL, SALS, MAD, MADE, TELHAZ, TELHAE, VIDRO, CREM = range(16)
T = V.tinta; pts = lambda r: [(r[0], r[2]), (r[1], r[2]), (r[1], r[3]), (r[0], r[3])]; P = lambda i: pts(T(i))
frente = lambda q: (q['x'], q['y'] + q['h'] + .15, q['w'])
dentro = lambda q: (q['x'], q['y'] + q['h'] - .82, q['w'])                     # casas onde se entra: a frente fica um mosaico atras da porta
def cx(F, c, *a, **k): F.caixa_de(V.COR, T(c), *a, **k)
def face(F, c, q, n, fora=None): V.f(F, V.COR, q, P(c), n, fora or n)
def jan(F, a, b, z, h0, h1, aro=BRANCO, vidro=VIDRO):
    """janela leve com aro de madeira pintada, pinazio e peitoril saido."""
    F.sul(V.COR, a, b, z + .07, h0, h1, uv=T(aro)); F.sul(V.COR, a + .1, b - .1, z + .09, h0 + .1, h1 - .1, uv=T(vidro)); m = (a + b) / 2; F.sul(V.COR, m - .035, m + .035, z + .11, h0 + .1, h1 - .1, uv=T(aro)); cx(F, aro, a - .06, z, b + .06, z + .18, .09, base=h0 - .09)
def porta_pintada(F, m, z, c, h=1.45, l=.5): F.sul(V.COR, m - l - .12, m + l + .12, z + .07, 0, h + .12, uv=T(BRANCO)); F.sul(V.COR, m - l, m + l, z + .09, 0, h, uv=T(c)); F.sul(V.COR, m - .03, m + .03, z + .11, .1, h, uv=T(PRETO))
def senhor_da_pedra(F, q):
    """Capela do Senhor da Pedra: capela de seis lados, caiada, em cima de um penedo na praia, com um lanco de escadas."""
    x, zf, w = frente(q); m, zc = x + w / 2, zf - 2.9
    rocha, R3.ROCHA = R3.ROCHA, V.ROC
    for a, b, r, s, h, k in ((0, .1, 2.75, 2.1, 1.05, 1), (-1.5, 1.2, 1.1, .8, .75, 2), (1.6, 1.15, 1.15, .8, .85, 4), (-2.0, -.6, .9, .9, .8, 5), (2.05, -.5, .9, .9, .7, 3)): R3.fraga(F, m + a, zc + b, r, s, h, k, n=8)
    R3.ROCHA = rocha; b0 = .98; r = 1.62; A = [math.pi / 2 - math.pi / 6 + math.pi / 3 * i for i in range(7)]; Q = lambda t, R, y: (m + R * math.cos(t), y, zc + R * .92 * math.sin(t))
    for i in range(6):
        t, s = A[i], A[i + 1]; k = (t + s) / 2; nx, nz = math.cos(k), math.sin(k)
        if nz < -.6: continue
        N_ = (nx * .8, .45, max(.1, nz)); face(F, BRANCO if nz > .5 else SALS, [Q(s, r, b0 + 2.3), Q(t, r, b0 + 2.3), Q(t, r, b0 - .1), Q(s, r, b0 - .1)], N_, (nx, 0, nz)); face(F, CREM, [Q(s, r + .1, b0 + .3), Q(t, r + .1, b0 + .3), Q(t, r + .1, b0 - .1), Q(s, r + .1, b0 - .1)], N_, (nx, 0, nz)); face(F, CREM, [Q(s, r + .14, b0 + 2.38), Q(t, r + .14, b0 + 2.38), Q(t, r + .14, b0 + 2.14), Q(s, r + .14, b0 + 2.14)], N_, (nx, 0, nz))
    for i in range(6):
        t, s = A[i], A[i + 1]; k = (t + s) / 2; V.f(F, V.TEL, [Q(s, .2, b0 + 3.35), Q(t, .2, b0 + 3.35), Q(t, r + .2, b0 + 2.34), Q(s, r + .2, b0 + 2.34)], [(128, 0), (150, 0), (420, 256), (0, 256)], (math.cos(k) * .7, .8, math.sin(k) * .7), (math.cos(k), 1, math.sin(k)))
    V.torno(F, m, zc, [(.3, b0 + 3.3), (.24, b0 + 3.55), (.06, b0 + 3.75)], V.PED, 6); cx(F, CREM, m - .04, zc - .04, m + .04, zc + .04, .62, base=b0 + 3.7); cx(F, CREM, m - .2, zc - .04, m + .2, zc + .04, .09, base=b0 + 4.05)
    zp = zc + r * .92 * math.cos(math.pi / 6); zp = zc + r * .92 * math.sin(math.pi / 2); zp = Q(A[0], r, 0)[2]; F.h0 += b0; porta_pintada(F, m, zp, AZ, 1.25, .36); V.anel(F, m, 1.62, .2, .2, .08, zp, .1, 0, 360, 8); F.h0 -= b0
    k = 6
    for i in range(k): h = b0 * (k - i) / k; F.caixa(m - .72, zp + .28 * i, m + .72, zp + .28 * i + .32, h)
    for a in (m - .86, m + .72): F.caixa(a, zp + .1, a + .14, zp + 1.2, b0 * .8)
    V.sombra(F, m - 2.4, zc - 1, m + 2.4, zc + 1.8, .2, .9)
def palheiro(c):
    """casa de pescadores as riscas: empena virada a rua, tabuas pintadas ao alto, varanda de madeira e a porta do jogo."""
    def f(F, q):
        x, zf, w = dentro(q); a, b = x + .35, x + w - .35; m = x + w / 2; z0 = zf - 3.2; h, H = 1.95, 3.75; n = 11; d = (b - a) / n; topo = lambda u: h + (H - h) * (1 - abs(u - m) / (m - a))
        for i in range(n):
            u, v = a + d * i, a + d * (i + 1); k = BRANCO if i % 2 == 0 else c; zz = zf + (.0 if i % 2 == 0 else .025)
            if u < m < v: face(F, k, [(u, topo(u), zz), (m, H, zz), (v, topo(v), zz), (v, 0, zz)], V.LUZ, (0, 0, 1)); face(F, k, [(u, topo(u), zz), (v, 0, zz), (u, 0, zz), (u, 0, zz)], V.LUZ, (0, 0, 1))
            else: face(F, k, [(u, topo(u), zz), (v, topo(v), zz), (v, 0, zz), (u, 0, zz)], V.LUZ, (0, 0, 1))
        for X, l in ((b, 1), (a, -1)):
            for j in range(8): z, t = z0 + .4 * j, z0 + .4 * j + .4; face(F, BRANCO if j % 2 else c, [(X, h, z), (X, h, t), (X, 0, t), (X, 0, z)], (l * .8, .5, .2), (l, 0, 0))
        F.telhado_ns(a - .22, z0 - .1, b + .22, zf + .22, h - .12, H + .12, empena=False)
        for s in (-1, 1):                                                    # tabua de beira branca, a acompanhar a empena
            e = m + s * (m - a + .24); q_ = [(m, H + .2, zf + .26), (e, h - .1, zf + .26), (e, h - .3, zf + .26), (m, H, zf + .26)]; face(F, BRANCO, q_ if s > 0 else q_[::-1], V.LUZ, (0, 0, 1))
        V.porta_casa(F, m, zf); jan(F, a + .28, a + 1.02, zf, .55, 1.35, BRANCO); jan(F, b - 1.02, b - .28, zf, .55, 1.35, BRANCO); jan(F, m - .42, m + .42, zf, 2.3, 3.0, BRANCO)
        cx(F, MAD, m - 1.05, zf, m + 1.05, zf + .42, .08, base=2.02)
        for k in range(8): u = m - 1.02 + k * .285; cx(F, BRANCO, u, zf + .36, u + .05, zf + .42, .34, base=2.1)
        cx(F, BRANCO, m - 1.05, zf + .34, m + 1.05, zf + .44, .06, base=2.42); F.caixa(a - .05, z0, b + .05, zf + .05, .12); V.sombra(F, a, z0, b, zf + .1, .22, .7)
    f.__name__ = 'palheiro'; f.chave = lambda q: 'palheiro %d' % c; return f
def castelo_feira(F, q):
    """Castelo da Feira: torre de menagem quadrada com quatro coruchéus em cone, muralha com ameias e porta em arco."""
    x, zf, w = frente(q); m = x + w / 2; a, b = x + .2, x + w - .2; z1 = zf - 2.2; ta, tb, t0, t1 = m - 3.2, m + 3.2, zf - 7.6, zf - 3.2
    F.caixa(ta, t0, tb, t1, 5.0); V.moldura(F, ta, tb, t1, 4.8, 5.0, .12); V.adarve(F, ta, tb, t0, t1, 5.0)
    for u in (m - 2.05, m - .42, m + 1.2): F.vao(ARCO, u, u + .84, t1, 3.2, 4.3)
    for u in (m - 1.2, m + 1.2): V.seteira(F, u, t1, 2.3)
    u = ta + .95
    while u < tb - 1.3: V.ameia(F, u, u + .5, t1 - .34, t1, 5.0); u += .92
    for X in (ta + .1, tb - .1):
        for Z_ in (t0 + .3, t1 - .1): V.torno(F, X, Z_, [(.5, 2.7 if Z_ > t0 + 1 else 4.6), (.72, 3.5 if Z_ > t0 + 1 else 4.9), (.72, 6.0)], V.PED, 9); V.torno(F, X, Z_, [(.88, 5.9), (.84, 6.05), (.5, 6.95), (.03, 8.0)], V.TEL, 9, [(0, 256), (200, 256), (150, 0), (50, 0)]); F.sul(V.MET, X - .09, X + .09, Z_ + .74, 5.0, 5.5, uv=PE.NEGRO)
    for p, r in ((a, m - 1.3), (m + 1.3, b)):                                   # barbaca: muralha baixa a frente, com cubelos nas pontas
        F.caixa(p, zf - 1.1, r, zf - .1, 1.9); u = p + .1
        while u < r - .4: V.ameia(F, u, u + .5, zf - .44, zf - .1, 1.9, .38); u += .88
    for X in (a + .55, b - .55): V.torno(F, X, zf - .75, [(.95, 0), (.86, .3), (.84, 2.5)], V.PED, 10, topo=V.LAJE); [V.ameia(F, X + d - .2, X + d + .2, zf - .35, zf - .05, 2.5, .36) for d in (-.5, .02, .54)]
    F.caixa(m - 1.45, zf - 1.4, m + 1.45, zf, 2.7); F.vao(PMAD, m - .8, m + .8, zf, 0, 1.7); V.anel(F, m, 1.05, .86, .74, .15, zf, .16); [V.ameia(F, m + d, m + d + .46, zf - .34, zf, 2.7) for d in (-1.4, -.6, .18, .94)]
    for X in (a + .2, b - .2): F.caixa(X - .3, zf - 6.5, X + .3, zf - 1, 1.5)
    V.sombra(F, a, zf - 6, b, zf + .05, .25, .9); V.sombra(F, ta, t0, tb, t1, .2, 1.2)
def variantes(f, cores): return {'%s%d' % (f.__name__, k): (lambda F, x, y, c=c: f(F, x, y, c)) for k, c in enumerate(cores)}
def barraca(F, x, y, c=None):
    """barraca de praia as riscas, de pano, com a entrada aberta."""
    c = (AZ, VERM, VERDE)[(x // 2 + y) % 3] if c is None else c; a, b, z0, z1, m = x + .1, x + 1.3, y + .1, y + 1.0, x + .7; n = 6; d = (b - a) / n; h, H = 1.25, 1.85
    for i in range(n):
        u, v = a + d * i, a + d * (i + 1); k = c if i % 2 else BRANCO; t = lambda u: h + (H - h) * (1 - abs(u - m) / (m - a))
        if not .25 < (i + .5) / n < .75: face(F, k, [(u, t(u), z1), (v, t(v), z1), (v, 0, z1), (u, 0, z1)], V.LUZ, (0, 0, 1))
        else: face(F, k, [(u, t(u), z1), (v, t(v), z1), (v, 1.05, z1), (u, 1.05, z1)], V.LUZ, (0, 0, 1))
    F.sul(V.COR, a + .25, b - .25, z1 - .25, 0, 1.2, uv=T(SALS))
    for s, X in ((1, b), (-1, a)):
        for j in range(4): z = z0 + .225 * j; t = z + .225; k = c if j % 2 else BRANCO; face(F, k, [(m, H, z), (m, H, t), (X, h, t), (X, h, z)], (s * .5, .8, .1), (s, 1, 0)); face(F, k, [(X, h, z), (X, h, t), (X, 0, t), (X, 0, z)], (s * .8, .45, .2), (s, 0, 0))
    V.sombra(F, a, z0, b, z1, .12, .45)
def espuma():
    """beira-mar: areia, areia molhada, risca de espuma e agua a mostrar-se por baixo. Ao longo da margem corre em v; em u vai da areia (0) ao mar (31)."""
    g = [[0] * 32 for _ in range(32)]; h = R3._h
    for y in range(32):
        o = 2.6 * math.sin(2 * math.pi * y / 32) + 1.4 * math.sin(4 * math.pi * y / 32 + 1)
        for x in range(32):
            v = x + o; c = 1 if v < 5 else 2 if v < 10 else 3 if v < 14 else 4 if v < 16 else 5 if v < 20 else 6 if v < 22 else 0
            if c == 1 and h(x, y, 3) % 7 == 0: c = 2
            if c in (5, 6) and h(x, y, 5) % 5 == 0: c = 4
            if c == 0 and 24 < v < 27 and h(x // 2, y // 3, 7) % 3: c = 7
            g[y][x] = c
    return g
def pal_espuma(m=(1, 1, 1)): return [(255, 0, 255)] + [tuple(int(a * b) for a, b in zip(c, m)) for c in ((230, 202, 142), (210, 178, 120), (186, 156, 108), (226, 234, 240), (252, 254, 255), (206, 228, 246))] + [(150, 192, 240)] + [(0, 0, 0)] * 8
def beira_mar(F, mat, agua, terra, x0, y0, nivel=-.44):
    """rampa de areia com espuma entre a areia e o mar. agua, terra: conjuntos de mosaicos; so as margens deste bloco (canto x0, y0)."""
    for (x, y) in sorted(terra):
        if not (x0 <= x < x0 + 32 and y0 <= y < y0 + 32): continue
        for dx, dy in ((-1, 0), (1, 0), (0, 1), (0, -1)):
            if (x + dx, y + dy) not in agua: continue
            a, b = .62, -.72                                                # quanto entra pela areia e pelo mar
            if dx: X = x + (1 if dx > 0 else 0); q = [(X - dx * a, .035, y), (X - dx * b, nivel, y), (X - dx * b, nivel, y + 1), (X - dx * a, .035, y + 1)]; v = y % 2 * 256; uv = [(0, v), (500, v), (500, v + 256), (0, v + 256)]
            else: Z_ = y + (1 if dy > 0 else 0); q = [(x, .035, Z_ - dy * a), (x, nivel, Z_ - dy * b), (x + 1, nivel, Z_ - dy * b), (x + 1, .035, Z_ - dy * a)]; v = x % 2 * 256; uv = [(0, v), (500, v), (500, v + 256), (0, v + 256)]
            F.junta(mat, (0, 511, 0), [(F.X(p), F.Y(h), F.Z(z), u, w) for (p, h, z), (u, w) in zip(q, uv)], (0, 1, 0))
def casco(F, mx, mz, L_, larg, alt, c, borda, fundo=-.45, n=10, int_=MAD):
    """casco de barco deitado de oeste a leste; larg(t) e alt(t) com t de -1 a 1."""
    for i in range(n):
        t, s = -1 + 2 * i / n, -1 + 2 * (i + 1) / n; X, Y = mx + L_ * t, mx + L_ * s
        face(F, c, [(X, alt(t), mz + larg(t)), (Y, alt(s), mz + larg(s)), (Y, fundo, mz + larg(s) * .6), (X, fundo, mz + larg(t) * .6)], (0, .55, .8), (0, .2, 1)); face(F, borda, [(X, alt(t) + .02, mz + larg(t) + .03), (Y, alt(s) + .02, mz + larg(s) + .03), (Y, alt(s) - .12, mz + larg(s) + .03), (X, alt(t) - .12, mz + larg(t) + .03)], V.LUZ, (0, 0, 1))
        face(F, int_, [(X, .16, mz - larg(t)), (Y, .16, mz - larg(s)), (Y, .16, mz + larg(s)), (X, .16, mz + larg(t))], (0, 1, 0)); face(F, borda, [(X, alt(t), mz - larg(t)), (Y, alt(s), mz - larg(s)), (Y, .14, mz - larg(s)), (X, .14, mz - larg(t))], V.LUZ, (0, .2, 1))
def barco(F, x, y, c=None):
    """barco de pesca da arte xavega em pequeno: bicos levantados, casco as cores e remos."""
    c = (VERM, AZ, VERDE)[(x + y) % 3] if c is None else c; mx, mz = x + 1.5, y + .55; casco(F, mx, mz, 1.5, lambda t: .48 * (1 - abs(t) ** 2.4) + .03, lambda t: .42 + .55 * abs(t) ** 2.6, c, BRANCO, 0, 8)
    for u in (-.55, .05, .6): cx(F, MADE, mx + u - .08, mz - .42, mx + u + .08, mz + .42, .05, base=.32)
    cx(F, MAD, mx - 1.0, mz + .1, mx + .9, mz + .16, .06, base=.44); V.sombra(F, mx - 1.3, mz - .3, mx + 1.3, mz + .5, .1, .25)
def moliceiro(F, x, y, c=None):
    """moliceiro: casco preto comprido, proa e re muito altas e recurvas, paineis pintados e bancos para passeio."""
    mx, mz = x + 2.5, y + .55; alt = lambda t: .36 + 1.05 * max(0, abs(t) - .5) ** 1.7 * 2.6; larg = lambda t: .62 * (1 - abs(t) ** 2.8) + .03; casco(F, mx, mz, 2.5, larg, alt, PRETO, AMAR, -.5, 14)
    for s in (-1, 1):                                                       # paineis da proa e da re
        for t0, t1, k in ((.62, .74, VERM), (.74, .86, AMAR), (.86, .97, AZ)):
            p, r = s * t0, s * t1; q = [(mx + 2.5 * p, alt(p) - .14, mz + larg(p) + .05), (mx + 2.5 * r, alt(r) - .14, mz + larg(r) + .05), (mx + 2.5 * r, alt(r) - .5, mz + larg(r) * .9 + .05), (mx + 2.5 * p, alt(p) - .46, mz + larg(p) * .9 + .05)]; face(F, k, q if s > 0 else [q[1], q[0], q[3], q[2]], V.LUZ, (0, 0, 1))
        V.torno(F, mx + s * 2.44, mz, [(.07, alt(1) - .1), (.1, alt(1) + .1), (.02, alt(1) + .3)], V.COR, 5, P(VERM))
    for s in (-1, 1):                                                       # cobertas da proa e da re, pintadas as faixas
        for t0, t1, k in ((.5, .6, BRANCO), (.6, .72, VERM), (.72, .84, AZ), (.84, .98, VERDE)):
            p, r = s * t0, s * t1; face(F, k, [(mx + 2.5 * p, alt(p) - .05, mz - larg(p) + .02), (mx + 2.5 * r, alt(r) - .05, mz - larg(r) + .02), (mx + 2.5 * r, alt(r) - .05, mz + larg(r) - .02), (mx + 2.5 * p, alt(p) - .05, mz + larg(p) - .02)], (0, 1, 0))
    for u in (-1.1, -.45, .2, .85): cx(F, BRANCO, mx + u - .12, mz - .46, mx + u + .12, mz + .46, .07, base=.3)
    cx(F, MADE, mx - 2.2, mz + .2, mx + .4, mz + .27, .06, base=.62)
def farol_barra(F, q):
    """Farol da Barra: o mais alto do pais, as faixas brancas e vermelhas, com a casa dos faroleiros em baixo."""
    x, zf, w = frente(q); m = x + w / 2; z = zf - 2.0; VR.corpo(F, CAL, x + .25, x + w - .25, zf - 3.6, zf, 1.9, .7); F.vao(PVERDE, m - .6, m + .6, zf, 0, 1.4)
    for u in (x + .6, x + w - 1.45): F.vao(JN, u, u + .85, zf, .55, 1.4)
    n = 7; h0 = 2.0; d = 1.05; r = lambda k: 1.12 - .07 * k
    for k in range(n): V.torno(F, m, z, [(r(k), h0 + d * k), (r(k + 1), h0 + d * (k + 1))], V.COR, 12, P(VERM if k % 2 == 0 else BRANCO))
    t = h0 + d * n; V.torno(F, m, z, [(r(n), t - .02), (.98, t + .12), (.98, t + .3)], V.PED, 12, topo=V.LAJE)
    for i in range(12): a = 2 * math.pi * i / 12; cx(F, BRANCO, m + .92 * math.cos(a) - .03, z + .92 * math.sin(a) - .03, m + .92 * math.cos(a) + .03, z + .92 * math.sin(a) + .03, .36, base=t + .3)
    V.torno(F, m, z, [(.96, t + .6), (.96, t + .68)], V.COR, 12, P(BRANCO)); V.torno(F, m, z, [(.46, t + .3), (.46, t + 1.15)], V.COR, 8, P(AMAR)); V.torno(F, m, z, [(.62, t + 1.12), (.5, t + 1.5), (.1, t + 1.75), (.03, t + 2.1)], V.COR, 10, P(VERM), tras=True)
    for k in (1.5, 3.5, 5.5): h = h0 + d * k; F.sul(V.COR, m - .13, m + .13, z + r(k) + .03, h - .2, h + .25, uv=T(PRETO))
    V.sombra(F, x + .25, zf - 3.6, x + w - .25, zf + .1, .25, 1.0)
def montes_de_sal(F, x, y):
    """dois cones de sal a secar, com a pa espetada."""
    for a, b, r, h in ((.55, .7, .62, .95), (1.35, 1.1, .45, .68)): V.torno(F, x + a, y + b, [(r, .05), (r * .72, h * .36), (r * .34, h * .76), (.04, h)], V.COR, 9, P(SAL)); V.f(F, V.COR, [(x + a + .02, h * .9, y + b + .1), (x + a + r * .7, .12, y + b + r * .72), (x + a + r * .2, .1, y + b + r), (x + a, h * .3, y + b + r * .76)], P(SALS), (.6, .5, .3), (.5, .5, 1))
    cx(F, MADE, x + 1.0, y + .5, x + 1.06, y + .56, 1.1); V.sombra(F, x + .1, y + .4, x + 1.0, y + 1.2, .1, .4)
def arte_nova(F, q):
    """casa Arte Nova: fachada cor-de-rosa com frontao curvo, janelas em ferradura, varanda de ferro e azulejo."""
    x, zf, w = dentro(q); a, b = x + .3, x + w - .3; m = x + w / 2; H = 3.5; z0 = zf - 3.5
    F.bloco(CREME, a, z0, b, zf, H, topo=False, acaba=True); F.telhado_ew(a - .05, z0 - .05, b + .05, zf - .35, H - .15, H + .55); F.sul(V.COR, a + .05, b - .05, zf + .03, 0, H, uv=T(ROSA_))
    for u in (a, b - .26): F.parede(SILHAR, u, u + .26, zf + .07, 0, H)
    F.sul(AZUL, a + .3, b - .3, zf + .06, 1.62, 1.95); V.moldura(F, a, b, zf + .03, H - .14, H + .06, .15)
    r = min(1.5, w * .27); n = 10; A = [math.pi * i / n for i in range(n + 1)]
    for t, s in zip(A, A[1:]): p = lambda k: (m + r * math.cos(k), H + .05 + r * .62 * math.sin(k)); face(F, ROSA_, [(m, H, zf + .02), p(t) + (zf + .02,), p(s) + (zf + .02,), p(s) + (zf + .02,)], V.LUZ, (0, 0, 1))
    V.anel(F, m, H + .05, r - .12, r * .62 - .1, .17, zf, .15, 0, 180, 10); V.anel(F, m, H + .36, .2, .2, .09, zf, .1, 0, 360, 8)
    def ferradura(u, h, l, al):
        F.sul(V.COR, u - l, u + l, zf + .08, h, h + al, uv=T(VIDRO)); [face(F, VIDRO, [(u, h + al, zf + .08), (u + l * math.cos(k), h + al + l * math.sin(k), zf + .08), (u + l * math.cos(k + .5236), h + al + l * math.sin(k + .5236), zf + .08), (u + l * math.cos(k + 1.0472), h + al + l * math.sin(k + 1.0472), zf + .08)], V.LUZ, (0, 0, 1)) for k in (0, 1.0472, 2.0944)]
        V.anel(F, u, h + al, l, l, .1, zf + .04, .1, 0, 180, 6); [V.bloco3(F, 3, u + s * (l + .05) - .05, u + s * (l + .05) + .05, zf, zf + .14, h, h + al, lados=False) for s in (-1, 1)]; cx(F, BRANCO, u - l - .14, zf, u + l + .14, zf + .2, .09, base=h - .09); F.sul(V.COR, u - .03, u + .03, zf + .1, h, h + al + l * .9, uv=T(MENTA))
    L = [m - w * .3, m + w * .3] if w >= 6 else []
    for u in L: ferradura(u, .5, .42, .45); ferradura(u, 2.25, .42, .45)
    if w < 6: [ferradura(m + s * 1.35, .5, .3, .5) for s in (-1, 1)]
    ferradura(m, 2.2, .5, .45); V.varanda(F, m - .85, m + .85, zf + .04, 2.06, .36); V.porta_casa(F, m, zf); V.sombra(F, a, z0, b, zf + .1, .22, .75)
def estaleiro(F, q):
    """ginasio de Aveiro: estaleiro de moliceiros em madeira, com telhado azul, rampa e um moliceiro pendurado no portal."""
    x, zf, w = dentro(q); m = x + w / 2; a, b = x + .4, x + w - .4; z0 = zf - 5.2; h, H = 2.7, 5.3
    n = 16; d = (b - a) / n
    for i in range(n): u = a + d * i; cx(F, MAD if i % 2 else CREM, u, zf - .1, u + d, zf + (.0 if i % 2 else .03), h)
    for X, l in ((b, 1), (a, -1)):
        for j in range(10): z = z0 + .52 * j; face(F, MAD if j % 2 else MADE, [(X, h, z), (X, h, z + .52), (X, 0, z + .52), (X, 0, z)], (l * .8, .5, .2), (l, 0, 0))
    k = 9; C = lambda i: (zf + .5 - (zf + .5 - (z0 + zf) / 2) * math.sin(math.pi / 2 * i / k), h - .15 + (H - h) * (1 - math.cos(math.pi / 2 * i / k)) ** .5 * .96) if False else (zf + .5 - (zf + .5 - (z0 + zf) / 2) * i / k, h - .15 + (H - h) * math.sin(math.pi / 2 * i / k) ** .9)
    for i in range(k):                                                     # telhado abaulado, em faixas de dois azuis, com nervuras
        (za, ha), (zb, hb) = C(i), C(i + 1); nm = (0, .55 + .4 * i / k, .8 - .6 * i / k)
        for j in range(7): u = a - .35 + (b - a + .7) * j / 7; v = a - .35 + (b - a + .7) * (j + 1) / 7; face(F, TELHAZ if (i + j) % 2 else TELHAE, [(u, hb, zb), (v, hb, zb), (v, ha, za), (u, ha, za)], nm, (0, 1, .6))
        for X, l in ((b + .35, 1), (a - .35, -1)): face(F, BRANCO, [(X, hb, zb), (X, ha, za), (X, ha - .3, za), (X, hb - .3, zb)], (l, .3, .2), (l, 0, 0))
    zc, hc = C(k); cx(F, BRANCO, a - .4, zc - .12, b + .4, zc + .12, .16, base=hc - .04); cx(F, BRANCO, a - .38, zf + .42, b + .38, zf + .56, .2, base=h - .3)
    for s in (-1, 1):
        for u in (2.0, 3.4, 4.8):
            jan(F, m + s * u - .5, m + s * u + .5, zf + .03, .8, 1.9, BRANCO)
    for s in (-1, 1): cx(F, MADE, m + s * 1.25 - .14, zf, m + s * 1.25 + .14, zf + .34, 2.5)
    cx(F, MADE, m - 1.45, zf, m + 1.45, zf + .34, .24, base=2.36); V.porta_casa(F, m, zf)
    F.h0 += 3.15; moliceiro(F, m - 2.5, zf + .1, 0); F.h0 -= 3.15
    for u in (m - 1.7, m + 1.7): cx(F, PRETO, u - .03, zf + .6, u + .03, zf + .66, 1.0, base=3.3)
    V.torno(F, a + .5, zf + .55, [(.26, 0), (.3, .3), (.26, .62)], V.POR, 7); V.torno(F, b - .5, zf + .55, [(.26, 0), (.3, .3), (.26, .62)], V.POR, 7); V.sombra(F, a, z0, b, zf + .3, .3, 1.1)
def goncalinho(F, q):
    """Capela de Sao Goncalinho: corpo de varios lados, caiado, com cunhais de pedra, cupula de telha e lanterna. Nas festas atiram-se cavacas la de cima."""
    x, zf, w = dentro(q); m = x + w / 2; r = 2.35; zc = zf - r * math.cos(math.pi / 8); n = 8; A = [math.pi / 2 - math.pi / 8 + math.pi / 4 * i for i in range(9)]; h = 2.9; Q = lambda t, R, y: (m + R * math.cos(t), y, zc + R * math.sin(t))
    for i in range(8):
        k = (A[i] + A[i + 1]) / 2; nx, nz = math.cos(k), math.sin(k)
        if nz < -.3: continue
        N_ = (nx * .75, .5, max(.1, nz)); [face(F, c, [Q(A[i + 1], r * f_, y1), Q(A[i], r * f_, y1), Q(A[i], r * f_, y0), Q(A[i + 1], r * f_, y0)], N_, (nx, 0, nz)) for c, f_, y0, y1 in ((BRANCO if nz > .5 else SALS, 1, 0, h), (CREM, 1.03, 0, .3), (CREM, 1.05, h - .22, h + .08))]
    for a in A[:8]:
        if math.sin(a) > -.35: V.torno(F, m + r * math.cos(a), zc + r * math.sin(a), [(.15, 0), (.15, h)], V.LAJE, 5); V.torno(F, m + r * math.cos(a), zc + r * math.sin(a), [(.16, h), (.2, h + .2), (.03, h + .6)], V.LAJE, 5)
    for (r0, h0), (r1, h1) in zip(((r + .15, h), (r * .86, h + .62), (r * .5, h + 1.15), (.35, h + 1.4)), ((r * .86, h + .62), (r * .5, h + 1.15), (.35, h + 1.4))):
        for i in range(8): k = (A[i] + A[i + 1]) / 2; V.f(F, V.TEL, [Q(A[i + 1], r1, h1), Q(A[i], r1, h1), Q(A[i], r0, h0), Q(A[i + 1], r0, h0)], [(60, 0), (200, 0), (256, 256), (0, 256)], (math.cos(k) * .7, .8, math.sin(k) * .7), (math.cos(k), 1, math.sin(k)))
    V.torno(F, m, zc, [(.36, h + 1.35), (.34, h + 1.95), (.44, h + 2.0), (.03, h + 2.5)], V.COR, 8, P(BRANCO)); [F.sul(V.COR, m - .1, m + .1, zc + .36, h + 1.45, h + 1.85, uv=T(PRETO)) for _ in (0,)]
    V.porta_casa(F, m, zf); F.vao(ROSA, m - .42, m + .42, zf + .02, 1.95, 2.72); V.sombra(F, m - r, zc - r + .6, m + r, zf + .1, .25, .9)
def mercado(F, q):
    """Mercado do Peixe: pavilhao de ferro e vidro, com frontoes e toldos."""
    x, zf, w = dentro(q); a, b = x + .3, x + w - .3; m = x + w / 2; z0 = zf - 4.3; h = 2.5; F.bloco(CAL, a, z0, b, zf, h, topo=False, acaba=True); F.telhado_ew(a - .15, z0 - .1, b + .15, zf + .2, h, h + 1.3)
    for i in range(3):
        for s in (-1, 1): u = m + s * (1.15 + 1.05 * i); jan(F, min(u, u + s * .85), max(u, u + s * .85), zf, .75, 2.15, MENTA)
    for s in (-1, 1):                                                      # toldos as riscas
        u0 = m + s * 1.1; u1 = m + s * 4.0; p, r = min(u0, u1), max(u0, u1); n = 8
        for k in range(n): t, v = p + (r - p) * k / n, p + (r - p) * (k + 1) / n; c = BRANCO if k % 2 else AZ; face(F, c, [(t, 2.32, zf + .05), (v, 2.32, zf + .05), (v, 1.95, zf + .7), (t, 1.95, zf + .7)], (0, .9, .5), (0, 1, .5)); F.sul(V.COR, t, v, zf + .7, 1.8, 1.95, uv=T(c))
    F.bloco(CAL, m - 1.15, zf - .8, m + 1.15, zf + .06, h + .25, topo=False); F.empena_sul(m - 1.35, m + 1.35, zf + .1, h + .25, h + 1.2); V.anel(F, m, h + .58, .2, .2, .08, zf + .1, .08, 0, 360, 8); V.porta_casa(F, m, zf + .06); F.sul(V.COR, m - .8, m + .8, zf + .1, 1.98, 2.45, uv=T(AZ)); [face(F, BRANCO, [(m - .4 + .0, 2.2, zf + .13), (m, 2.36, zf + .13), (m + .25, 2.22, zf + .13), (m, 2.08, zf + .13)], V.LUZ, (0, 0, 1)), face(F, BRANCO, [(m + .2, 2.22, zf + .13), (m + .45, 2.36, zf + .13), (m + .45, 2.08, zf + .13), (m + .45, 2.08, zf + .13)], V.LUZ, (0, 0, 1))]
    V.sombra(F, a, z0, b, zf + .1, .25, .8)
def santa_joana(F, q):
    """Museu de Santa Joana: convento comprido, com a igreja ao meio de frontao barroco e paineis de azulejo."""
    x, zf, w = dentro(q); m = x + w / 2; a, b = x + .25, x + w - .25
    for p, r in ((a, m - 1.9), (m + 1.9, b)):
        PE.corpo(F, CAL, p, r, zf - 3.8, zf, 2.9); n = max(1, int((r - p - .4) // 1.15)); e = (r - p) / n
        for k in range(n): c = p + e * (k + .5); F.vao(JCASA, c - .42, c + .42, zf, .35, 1.15); F.vao(JN, c - .46, c + .46, zf, 1.6, 2.6)
    F.caixa(m - 1.95, zf - 4.4, m + 1.95, zf + .1, 3.6, topo=False); F.telhado_ns(m - 2.05, zf - 4.5, m + 2.05, zf + .02, 3.6, 4.6, empena=False); F.empena_sul(m - 1.95, m + 1.95, zf + .13, 3.6, 4.85); z = zf + .1; V.porta_casa(F, m, z); V.moldura(F, m - 1.95, m + 1.95, z, 3.45, 3.65, .15)
    for s in (-1, 1): F.sul(AZUL, *sorted((m + s * .98, m + s * 1.7)), z + .05, .3, 1.55); V.coluna(F, m + s * 1.8, z + .1, .13, 0, 3.4)
    F.vao(ROSA, m - .55, m + .55, z, 2.05, 3.2); V.anel(F, m, 4.05, .24, .24, .1, z + .03, .1, 0, 360, 8); cx(F, CREM, m - .05, z - .1, m + .05, z, .6, base=4.8); cx(F, CREM, m - .2, z - .1, m + .2, z, .1, base=5.1); V.sombra(F, a, zf - 3.8, b, zf + .15, .25, .8)
def casa_ria(c):
    """casa baixa de Aveiro: cal com barra e cantos pintados de uma cor, e beiral de telha."""
    def f(F, q):
        x, zf, w = dentro(q); a, b = x + .3, x + w - .3; m = x + w / 2; z0 = zf - 3.1; h = 1.85; F.bloco(CAL, a, z0, b, zf, h, topo=False, acaba=False); F.telhado_ew(a - .15, z0 - .1, b + .15, zf + .2, h, h + 1.15)
        for u in (a, b - .24): F.sul(V.COR, u, u + .24, zf + .05, 0, h, uv=T(c))
        F.sul(V.COR, a + .24, b - .24, zf + .05, 0, .34, uv=T(c))
        for X, l in ((b + .03, 1), (a - .03, -1)): face(F, c, [(X, .34, z0), (X, .34, zf), (X, 0, zf), (X, 0, z0)], (l * .8, .5, .2), (l, 0, 0))
        V.porta_casa(F, m, zf)
        for p in (a + .36, b - 1.16): F.sul(V.COR, p - .08, p + .88, zf + .05, .5, 1.52, uv=T(c)); jan(F, p, p + .8, zf, .58, 1.42, BRANCO)
        F.chamine(b - .9, zf - 2.0, h + .4, h + 1.7); V.sombra(F, a, z0, b, zf + .1, .2, .7)
    f.__name__ = 'casa_ria'; f.chave = lambda q: 'casa ria %d' % c; return f
