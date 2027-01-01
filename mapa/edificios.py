"""Edificios feitos a medida para as zonas do motor comum: igrejas, solares, estacoes, ruinas, barragem, figuras. Desenhos nossos, inspirados nos sitios reais."""
import math
import rota3_jogo as R3, volume as V, braga_jogo as BR, vreal_jogo as VR
from formas import G as GRANITO, D as TOPO
from braga_jogo import CAL, SALMAO, CREME, SILHAR, JN, JCASA, SINO, ROSA, ARCO, PVERM, PVERDE, PMAD, RELOGIO, AZUL
BRANCO = [(8, 8), (60, 8), (60, 60), (8, 60)]; NEGRO = (160, 240, 170, 240); ESCURO = [(180, 190), (220, 190), (220, 230), (180, 230)]; CINZA = [(140, 20), (220, 20), (220, 100), (140, 100)]; VERM = [(20, 150), (100, 150), (100, 220), (20, 220)]; MAD = [(60, 80), (180, 80), (180, 210), (60, 210)]
frente = lambda q: (q['x'], q['y'] + q['h'] + .15, q['w'])
def paredes(F, faixa, a, z0, b, z1, h, **k):
    if faixa is None: F.caixa(a, z0, b, z1, h, topo=False)
    else: F.bloco(faixa, a, z0, b, z1, h, topo=False, acaba=True)
def igreja_torres(F, q, faixa=None, h=3.0, ht=4.8, coruchel=True, azul=False, rosa=True, relogio=False):
    """igreja com duas torres sineiras; faixa None = granito a vista."""
    x, zf, w = frente(q); lt = max(1.7, w * .24); a, b = x + .1, x + w - .1; m = x + w / 2; F_ = q['h'] - 2.2
    paredes(F, faixa, a + lt - .1, zf - F_, b - lt + .1, zf - .12, h); F.telhado_ns(a + lt - .2, zf - F_ - .1, b - lt + .2, zf - .1, h, h + 1.2, empena=False); F.empena_sul(a + lt - .05, b - lt + .05, zf - .08, h, h + 1.25)
    V.moldura(F, a + lt, b - lt, zf - .1, h - .2, h, .13); F.vao(PVERM, m - .75, m + .75, zf - .12, 0, 1.7); V.anel(F, m, 1.17, .8, .58, .12, zf - .12, .16)
    if rosa: F.vao(ROSA, m - .5, m + .5, zf - .1, 1.95, 2.9)
    if relogio: F.vao(RELOGIO, m - .34, m + .34, zf - .06, h + .15, h + .8)
    if azul: F.sul(AZUL, a + lt + .1, m - .9, zf - .08, .3, 1.5); F.sul(AZUL, m + .9, b - lt - .1, zf - .08, .3, 1.5)
    for u in (a, b - lt):
        paredes(F, faixa, u, zf - lt, u + lt, zf, ht); F.tampo(TOPO, u, zf - lt, u + lt, zf, ht); c = u + lt / 2
        if faixa is not None:
            for d in (0, lt - .28): F.parede(SILHAR, u + d, u + d + .28, zf + .06, 0, ht)
        F.vao(SINO, c - .5, c + .5, zf, ht - 1.3, ht - .15); F.vao(JCASA, c - .4, c + .4, zf, 1.0, 1.75)
        for h_ in (h - .5, ht - .06): V.moldura(F, u - .05, u + lt + .05, zf + .02, h_, h_ + .18, .13)
        if coruchel: F.piramide(u + .2, zf - lt + .2, u + lt - .2, zf - .2, ht + .1, ht + 1.5); [F.piramide(u + d - .15, zf - .32, u + d + .15, zf - .02, ht + .1, ht + .7) for d in (.2, lt - .2)]
        else: V.torno(F, c, zf - lt / 2, [(lt * .46, ht), (lt * .44, ht + .35), (lt * .3, ht + .7), (.1, ht + .92), (.07, ht + 1.3)], V.PED, 8)
    V.sombra(F, a + lt, zf - F_, b - lt, zf - lt - .1, .1, .8); V.sombra(F, a, zf - lt, b, zf + .1, .25, .8)
def solar(F, q, faixa=CAL, pisos=2, frontao=False, relogio=False, arco=False, brasao=False, h=None, porta=PMAD, jan=JN):
    """casa grande de dois pisos com molduras de granito."""
    x, zf, w = frente(q); m = x + w / 2; a, b = x + .15, x + w - .15; h = h or (2.9 if pisos == 2 else 1.9)
    if faixa is None: F.caixa(a, zf - 3.6, b, zf, h, topo=False); F.telhado_ew(a - .1, zf - 3.7, b + .1, zf + .1, h, h + .85); V.moldura(F, a, b, zf, h - .2, h, .12)
    else: VR.corpo(F, faixa, a, b, zf - 3.6, zf, h)
    n = int((w / 2 - 1.1) // 1.05); us = [m - 1.1 - .95 - 1.05 * k for k in range(n)] + [m + 1.1 + 1.05 * k + .05 for k in range(n)]
    for u in us:
        if pisos == 2: F.vao(JCASA, u, u + .92, zf, .4, 1.2); F.vao(jan, u, u + .92, zf, 1.6, 2.65)
        else: F.vao(jan, u, u + .92, zf, .5, 1.5)
    F.vao(ARCO if arco else porta, m - .65, m + .65, zf, 0, 1.4)
    if pisos == 2:
        V.moldura(F, a, b, zf + .02, 1.4, 1.52, .07)
        if brasao: V.anel(F, m, 2.1, .2, .26, .1, zf, .12, 0, 360, 8)
        else: F.vao(jan, m - .48, m + .48, zf, 1.62, 2.65); V.varanda(F, m - .7, m + .7, zf, 1.58, .34)
    if frontao: F.bloco(CAL if faixa is None else faixa, m - 1.4, zf - .8, m + 1.4, zf + .06, h + .1, topo=False); F.empena_sul(m - 1.6, m + 1.6, zf + .1, h + .1, h + .95); V.moldura(F, m - 1.5, m + 1.5, zf + .06, h - .1, h + .1, .13); F.vao(PMAD, m - .65, m + .65, zf + .06, 0, 1.45); F.vao(jan, m - .48, m + .48, zf + .06, 1.62, 2.65)
    if relogio: F.vao(RELOGIO, m - .34, m + .34, zf + .12, h + .12, h + .74)
    V.sombra(F, a, zf - 3.6, b, zf + .1, .22, .75)
def estacao(F, q, porta=True):
    """estacao de comboios: corpo central de dois pisos, alas baixas e paineis de azulejo a toda a largura."""
    x, zf, w = frente(q); m = x + w / 2; a, b = x + .2, x + w - .2
    for u, v in ((a, m - 2.2), (m + 2.2, b)):
        VR.corpo(F, CAL, u, v, zf - 3.2, zf, 1.95, .6); F.sul(AZUL, u + .32, v - .32, zf + .05, .24, .85); n = max(1, int((v - u - .5) // 1.1)); e = (v - u) / n
        for k in range(n): c = u + e * (k + .5); F.vao(JN, c - .42, c + .42, zf + .02, .9, 1.7)
    VR.corpo(F, CAL, m - 2.25, m + 2.25, zf - 3.5, zf + .1, 3.0, .8); zc = zf + .1; F.sul(AZUL, m - 1.95, m - .8, zc + .05, .24, 1.35); F.sul(AZUL, m + .8, m + 1.95, zc + .05, .24, 1.35); (F.vao(PVERDE, m - .65, m + .65, zc, 0, 1.4) if porta else V.porta_casa(F, m, zc))
    for u in (m - 1.8, m + .9): F.vao(JN, u, u + .9, zc, 1.7, 2.7)
    F.vao(RELOGIO, m - .42, m + .42, zc + .04, 1.75, 2.6); V.moldura(F, m - 2.25, m + 2.25, zc + .02, 1.42, 1.56, .1)
    V.sombra(F, a, zf - 3.2, b, zf + .15, .22, .7)
def torre_faces_velha(F, q, r=1.9, h=5.2, n=7):
    """torre de menagem com muitos lados (Freixo de Espada a Cinta)."""
    x, zf, w = frente(q); cx, cz = x + w / 2, zf - r + .05; V.torno(F, cx, cz, [(r * 1.06, 0), (r, .35), (r * .98, h)], V.PED, n * 2 if n < 8 else n); V.torno(F, cx, cz, [(r * .98, h), (r * 1.12, h + .15), (r * 1.12, h + .45)], V.PED, n * 2, topo=V.LAJE)
    for i in range(8): t = math.pi * (i + .5) / 8; F.caixa(cx + r * math.cos(t) - .18, cz + r * math.sin(t) - .16, cx + r * math.cos(t) + .18, cz + r * math.sin(t) + .1, .42, base=h + .45)
    F.vao(PMAD, cx - .55, cx + .55, zf - .02, 0, 1.4); V.anel(F, cx, .95, .6, .5, .12, zf - .02, .12); F.vao(JCASA, cx - .4, cx + .4, zf - .02, 2.6, 3.5); V.seteira(F, cx - 1.0, zf - .3, 1.8); V.seteira(F, cx + 1.0, zf - .3, 3.6); F.caixa(cx - .5, cz - .9, cx + .5, cz - .1, 1.0, base=h + .4); F.vao(SINO, cx - .4, cx + .4, cz - .1, h + .45, h + 1.35); F.piramide(cx - .55, cz - .95, cx + .55, cz - .05, h + 1.4, h + 1.9); V.sombra(F, cx - r, cz - r, cx + r, cz + r * .9, .25, 1.0)
def torre_faces(F, q, r=2.15, h=5.4, n=7):
    """torre do Galo (Freixo): prisma de sete faces planas, cada uma com o seu tom, cunhais marcados e sino no alto."""
    x, zf, w = frente(q); cx, cz = x + w / 2, zf - r * math.cos(math.pi / n) + .02; an = [math.pi / 2 - math.pi / n + 2 * math.pi * k / n for k in range(n + 1)]; P = lambda k, R, y: (cx + R * math.cos(an[k]), y, cz + R * math.sin(an[k]))
    for k in range(n):
        m = (an[k] + an[k + 1]) / 2; c = math.cos(m)
        if math.sin(m) < -.55: continue
        nm = (c * 1.0, .25 + .3 * max(0, -c), max(.05, math.sin(m)) * .9); L = int(2 * r * math.sin(math.pi / n) * 256)
        for R0, y0, R1, y1 in ((r * 1.08, 0, r * 1.04, .4), (r, .4, r, h), (r * 1.1, h, r * 1.1, h + .42)):
            V.f(F, V.PED, [P(k + 1, R1, y1), P(k, R1, y1), P(k, R0, y0), P(k + 1, R0, y0)], [(0, 0), (L, 0), (L, int((y1 - y0) * 256)), (0, int((y1 - y0) * 256))], [nm] * 4, (c, .1, math.sin(m)))
        for y0, R0 in ((.4, r * 1.04), (h + .42, r * 1.1)): V.f(F, V.LAJE, [(cx, y0, cz), P(k, R0, y0), P(k + 1, R0, y0), P(k + 1, R0, y0)], [(60, 60), (0, 0), (120, 0), (120, 0)], (0, 1, 0), (0, 1, 0))
        for t in (.22, .78): a, b = P(k, r * 1.02, 0), P(k + 1, r * 1.02, 0); u, v = a[0] + (b[0] - a[0]) * t, a[2] + (b[2] - a[2]) * t; F.caixa(u - .2, v - .16, u + .2, v + .12, .42, base=h + .42)
    for k in range(n):                                                      # cunhais claros nas arestas
        a = an[k]
        if math.sin(a) > -.35: X, Z_ = cx + (r + .02) * math.cos(a), cz + (r + .02) * math.sin(a); V.torno(F, X, Z_, [(.1, .4), (.1, h)], V.LAJE, 5)
    zp = cz + r * math.cos(math.pi / n) + .02; F.vao(PMAD, cx - .5, cx + .5, zp, 0, 1.35); V.anel(F, cx, .95, .55, .46, .11, zp, .1); F.vao(JCASA, cx - .38, cx + .38, zp, 2.7, 3.5); V.seteira(F, cx, zp, 4.3)
    F.caixa(cx - .55, cz - .9, cx + .55, cz - .1, 1.05, base=h + .42); F.vao(SINO, cx - .42, cx + .42, cz - .1, h + .48, h + 1.4); F.piramide(cx - .6, cz - .95, cx + .6, cz - .05, h + 1.45, h + 2.0); V.sombra(F, cx - r, cz - r, cx + r, zp, .25, 1.0)
def ruinas(F, q):
    """ruinas de castelo: panos de muralha partidos em degraus, uma torre fendida e pedras caidas."""
    x, zf, w = frente(q); a, b = x + .3, x + w - .3; k = 0; u = a
    while u < b - .2:
        d = min(1.15, b - u); h = (2.6, 2.2, 1.5, .8, 1.3, .5, .9, 1.7, 2.4, 1.9, 1.2)[k % 11]
        if not (abs(u + d / 2 - (x + w / 2)) < .7): F.caixa(u, zf - .7, u + d - .02, zf, h)
        u += d; k += 1
    m = x + w / 2; V.anel(F, m, 1.0, .72, .66, .14, zf - .1, .16); F.sul(V.MET, m - .6, m + .6, zf - .14, 0, 1.45, uv=NEGRO); F.caixa(m - .95, zf - .7, m + .95, zf - .15, 1.95)
    F.caixa(a + .1, zf - 4.4, a + 2.9, zf - 1.8, 4.6); F.caixa(a + .1, zf - 4.4, a + 1.4, zf - 2.9, 5.6); F.caixa(a + 1.4, zf - 4.4, a + 2.1, zf - 2.6, 5.1); V.seteira(F, a + 1.5, zf - 1.8, 2.8); F.vao(JCASA, a + 1.05, a + 1.95, zf - 1.8, 3.5, 4.3)
    F.caixa(b - .7, zf - 4.0, b, zf - .7, 1.4); F.caixa(b - .7, zf - 5.0, b, zf - 4.0, 2.3)
    for u, v, s in ((m + 1.6, zf - 2.0, .5), (m + 2.5, zf - 2.8, .36), (m + .6, zf - 3.2, .42), (m + 3.2, zf - 1.6, .3)): (F.caixa(u - s, v - s * .7, u + s, v + s * .7, s * .8), V.sombra(F, u - s, v - s * .7, u + s, v + s * .7, .12, .3))
    V.sombra(F, a, zf - .7, b, zf + .05, .2, .5)
def arco_muralha(F, q, h=2.2):
    """porta na muralha: arco no meio, panos com ameias dos lados. O vao e q['passa']."""
    x, y, w = q['x'], q['y'], q['w']; zf = y + q['h'] - .1; p0, p1 = min(q['passa']), max(q['passa']) + 1
    for a, b in ((x + .1, p0 + .02), (p1 - .02, x + w - .1)):
        if b - a < .3: continue
        F.caixa(a, zf - 1.0, b, zf, h); u = a + .1
        while u < b - .4: V.ameia(F, u, u + .5, zf - .34, zf, h, .38); u += .84
    F.caixa(p0, zf - .9, p1, zf, .5, base=h - .45); V.anel(F, (p0 + p1) / 2, h - .95, (p1 - p0) / 2, .6, .14, zf - .02, .1, 0, 180, 8)
def burro(F, x, y, vira=1):
    """burro de Miranda: castanho-escuro, felpudo, orelhas compridas e focinho branco."""
    cx, cz, s = x + .5, y + .55, vira
    for a in (-.34, .3):
        for b in (-.14, .14): F.caixa_de(V.POR, (60, 180, 80, 210), cx + a - .08, cz + b - .07, cx + a + .08, cz + b + .07, .5)
    V.moita(F, cx, cz, .56, .3, .56, .42, mat=V.POR, n=10, aneis=((.86, 0), (1, .35), (.92, .72), (.45, 1)))
    F.caixa_de(V.POR, (60, 180, 80, 210), cx + s * .52 - .13, cz - .12, cx + s * .52 + .13, cz + .14, .55, base=.72); F.caixa_de(V.POR, (60, 180, 80, 210), min(cx + s * .4, cx + s * .9), cz - .13, max(cx + s * .4, cx + s * .9), cz + .16, .3, base=1.08)
    V.torno(F, cx + s * .88, cz + .02, [(.13, 1.06), (.15, 1.2), (.1, 1.36)], V.MET, 6, BRANCO)
    for d in (-.09, .11): F.caixa_de(V.POR, (60, 180, 80, 210), cx + s * .5 - .05, cz + d - .04, cx + s * .5 + .05, cz + d + .05, .36, base=1.36)
    V.sombra(F, cx - .55, cz - .25, cx + .6, cz + .28, .1, .3)
def pombal(F, x, y):
    """pombal em ferradura: parede redonda de cal, telhado de uma agua e pinaculos."""
    cx, cz = x + 1, y + 1.15; V.torno(F, cx, cz, [(1.12, 0), (1.08, .2), (1.05, 1.75)], V.MET, 12, BRANCO); F.sul(V.MET, cx - .24, cx + .24, cz + 1.09, 0, .85, uv=NEGRO)
    V.torno(F, cx, cz, [(1.2, 1.7), (1.2, 1.86), (.62, 2.25)], V.TEL, 12, [(0, 0), (120, 0), (120, 120), (0, 120)]); V.disco(F, cx, cz, .64, 2.25, V.TEL, 12, ((0, 0), (60, 0), (60, 60), (0, 60)))
    for a in (-.85, .85): V.torno(F, cx + a, cz + .3, [(.12, 1.8), (.14, 2.3), (.03, 2.6)], V.MET, 6, BRANCO)
    V.sombra(F, x, y + .2, x + 2, y + 2.2, .2, .5)
def amendoeira(F, x, y):
    """amendoeira em flor: tronco escuro e copa cor-de-rosa."""
    cx, cz = x + 1, y + 1.4; V.torno(F, cx, cz, [(.3, 0), (.2, .4), (.18, 1.2), (.3, 1.7)], V.POR, 6, MAD)
    for a, b, r, s, h, y0 in ((-.62, -.05, .66, .52, .8, 1.35), (.62, -.1, .66, .52, .8, 1.4), (0, -.45, .8, .56, .95, 1.7), (.05, .15, .66, .44, .7, 1.4), (0, -.3, .52, .42, .7, 2.2)): V.moita(F, cx + a, cz + b, r, s, h, y0, mat=V.FLA, n=8)
    V.disco(F, cx, cz - .15, 1.0, 1.75, V.FLA, 8); V.sombra(F, cx - .4, cz - .3, cx + .5, cz + .3, .1, .3, .05)
def vela(F, cx, cz, w, h0, h1):
    """vela quadrada enfunada: pano em gomos, com costuras, sombra no fundo e a barriga puxada pelo vento."""
    N_, M_ = 8, 4; PANO = [(8, 8), (60, 8), (60, 60), (8, 60)]; CINZ = [(150, 30), (210, 30), (210, 90), (150, 90)]
    def p(i, j): t, u = i / N_ * 2 - 1, j / M_; b = (1 - t * t) * math.sin(math.pi * (.15 + .75 * u)); return (cx + w * t * (1 - .12 * u - .1 * math.sin(math.pi * u)), h1 + (h0 - h1) * u + .16 * (1 - t * t) * u, cz + .1 + .5 * b)
    for i in range(N_):
        for j in range(M_):
            t = (i + .5) / N_ * 2 - 1; u = (j + .5) / M_; nm = (t * .75, .55 - .75 * u, .75); V.f(F, V.MET, [p(i, j), p(i + 1, j), p(i + 1, j + 1), p(i, j + 1)], CINZ if (i in (2, 5) and False) or j == M_ - 1 else PANO, [nm] * 4, (0, .1, 1))
    for i in (2, 4, 6):
        for j in range(M_): a, b = p(i, j), p(i, j + 1); V.f(F, V.MET, [(a[0] - .025, a[1], a[2] + .015), (a[0] + .025, a[1], a[2] + .015), (b[0] + .025, b[1], b[2] + .015), (b[0] - .025, b[1], b[2] + .015)], CINZ, V.LUZ, (0, .1, 1))
    for s in (-1, 1): a = p(0 if s < 0 else N_, M_); V.f(F, V.POR, [(a[0] - .03, a[1], a[2]), (a[0] + .03, a[1], a[2]), (cx + s * 1.6 + .03, .75, cz + .1), (cx + s * 1.6 - .03, .75, cz + .1)], MAD, V.LUZ, (0, .1, 1))
def rabelo(F, x, y):
    """barco rabelo: casco comprido de madeira com a proa levantada, pipas, vela quadrada branca e a espadela a re. 5 mosaicos."""
    cx, cz = x + .5, y + .6; n = 10; L_ = 2.5; larg = lambda t: .62 * (1 - abs(t) ** 2.6) + .04; alt = lambda t: .42 + .7 * abs(t) ** 3
    for i in range(n):
        t0, t1 = -1 + 2 * i / n, -1 + 2 * (i + 1) / n; X0, X1 = cx + L_ * t0, cx + L_ * t1
        q = [(X0, alt(t0), cz + larg(t0)), (X1, alt(t1), cz + larg(t1)), (X1, -.5, cz + larg(t1) * .6), (X0, -.5, cz + larg(t0) * .6)]; V.f(F, V.POR, q, [(60, 80), (180, 80), (180, 210), (60, 210)], V.LUZ, (0, .3, 1))
        q = [(X0, .18, cz - larg(t0)), (X1, .18, cz - larg(t1)), (X1, .18, cz + larg(t1)), (X0, .18, cz + larg(t0))]; V.f(F, V.TER, q, [(0, 0), (120, 0), (120, 120), (0, 120)], (0, 1, 0), (0, 1, 0))
        q = [(X0, alt(t0), cz - larg(t0)), (X1, alt(t1), cz - larg(t1)), (X1, .16, cz - larg(t1)), (X0, .16, cz - larg(t0))]; V.f(F, V.POR, q, [(60, 80), (180, 80), (180, 210), (60, 210)], V.LUZ, (0, .3, 1))
    for u in (-1.3, -.8, .55, 1.05): pipa(F, cx + u, cz + .05, .2, .2)
    F.caixa_de(V.POR, (60, 180, 80, 210), cx - .06, cz - .06, cx + .06, cz + .06, 2.9, base=.2); vela(F, cx, cz + .06, 1.02, 1.2, 2.88)
    F.caixa_de(V.POR, (60, 180, 80, 210), cx - 1.0, cz - .04, cx + 1.0, cz + .08, .1, base=2.86); F.caixa_de(V.POR, (60, 180, 80, 210), cx - L_ - .9, cz + .1, cx - L_ + 1.0, cz + .2, .09, base=1.05)
def pipa(F, cx, cz, base=0, r=.24):
    """pipa de vinho deitada, de lado."""
    n = 8; pf = ((-.34, .8), (-.12, 1.0), (.12, 1.0), (.34, .8))
    for (a, r0), (b, r1) in zip(pf, pf[1:]):
        for i in range(n):
            t, s = 2 * math.pi * i / n, 2 * math.pi * (i + 1) / n; m = (t + s) / 2
            if math.sin(m) < -.5: continue
            p = lambda X, q, k: (cx + X, base + r + r * q * math.sin(k), cz + r * q * math.cos(k)); V.f(F, V.POR, [p(a, r0, s), p(b, r1, s), p(b, r1, t), p(a, r0, t)], MAD, (0, math.sin(m) + .4, math.cos(m)), (0, math.sin(m), math.cos(m)))
    for X in (-.22, .16):                                                    # aros de ferro
        for i in range(n):
            t, u = 2 * math.pi * i / n, 2 * math.pi * (i + 1) / n; m = (t + u) / 2
            if math.sin(m) < -.5: continue
            p = lambda a_, k: (cx + a_, base + r + r * 1.02 * math.sin(k), cz + r * 1.02 * math.cos(k)); V.f(F, V.MET, [p(X, u), p(X + .06, u), p(X + .06, t), p(X, t)], ESCURO, (0, math.sin(m) + .4, math.cos(m)), (0, math.sin(m), math.cos(m)))
def pipas(F, x, y):
    for u, b in ((0, 0), (.75, 0), (1.5, 0), (.38, .44), (1.12, .44), (.75, .88)): pipa(F, x - .25 + u, y + .6, b, .25)
    V.sombra(F, x - .6, y + .35, x + 1.6, y + .85, .1, .3)

def casa_pedra(F, q, k=0):
    """casa do planalto: pedra a vista, baixa, com varandim de madeira ou forno redondo ao lado. A porta e a do jogo."""
    x, zf = q['x'], q['y'] + q['h'] - .82; a, b = x + .15, x + q['w'] - .15; m = x + 2.5
    F.caixa(a, zf - 3.2, b, zf, 2.0, topo=False); F.telhado_ew(a - .1, zf - 3.3, b + .1, zf + .14, 2.0, 2.95); V.moldura(F, a, b, zf, 1.86, 2.02, .1); V.porta_casa(F, m, zf)
    for u in (a + .3, b - 1.2): F.vao(JCASA, u, u + .9, zf, .7, 1.45); F.caixa_de(V.POR, (60, 180, 80, 210), u - .06, zf, u + .96, zf + .14, .1, base=1.46)
    if k: V.torno(F, b - .5, zf - 1.0, [(.34, 2.3), (.34, 3.35), (.42, 3.4), (.42, 3.55)], V.PED, 8, topo=V.LAJE)
    else: F.caixa(a + .45, zf - 2.3, a + 1.05, zf - 1.7, 1.15, base=2.3)
    V.sombra(F, a, zf - 3.2, b, zf + .05, .22, .6)
def meda(F, x, y):
    """meda de feno com o pau espetado."""
    cx, cz = x + 1, y + 1.2; PA = [(24, 24), (120, 24), (120, 120), (24, 120)]; V.torno(F, cx, cz, [(.8, 0), (.92, .35), (.8, 1.0), (.45, 1.7), (.1, 2.1)], V.OUT, 10, PA); V.torno(F, cx, cz, [(.06, 2.0), (.05, 2.6)], V.POR, 5, MAD); V.sombra(F, cx - .85, cz - .7, cx + .85, cz + .75, .14, .4)
def candeeiro(F, x, y):
    """candeeiro de ferro com lanterna."""
    cx, cz = x + .5, y + .5; V.torno(F, cx, cz, [(.2, 0), (.16, .2), (.07, .3), (.06, 1.9), (.12, 1.98)], V.MET, 7, ESCURO); V.torno(F, cx, cz, [(.13, 2.0), (.22, 2.55)], V.OUT, 6, [(196, 40), (204, 40), (204, 48), (196, 48)]); V.torno(F, cx, cz, [(.22, 2.55), (.1, 2.68), (.03, 2.8)], V.MET, 6, ESCURO); V.sombra(F, cx - .2, cz - .15, cx + .2, cz + .15, .08, .3)
def banco(F, x, y):
    """banco de jardim: ripas de madeira em pes de pedra. 2 mosaicos."""
    for u in (.2, 1.5): F.caixa(x + u, y + .35, x + u + .3, y + .75, .36)
    F.caixa_de(V.POR, (60, 180, 80, 210), x + .05, y + .32, x + 1.95, y + .8, .1, base=.36); F.caixa_de(V.POR, (60, 180, 80, 210), x + .05, y + .3, x + 1.95, y + .4, .3, base=.55); V.sombra(F, x + .1, y + .3, x + 1.9, y + .8, .08, .2)
def poco(F, x, y):
    """poco de roda com balde. 2 mosaicos."""
    cx, cz = x + 1, y + 1.0; V.torno(F, cx, cz, [(.86, 0), (.8, .1), (.78, .75), (.86, .8), (.86, .95)], V.PED, 12); V.disco(F, cx, cz, .84, .95, V.PED, 12); V.disco(F, cx, cz, .56, .97, V.MET, 12, tuple(ESCURO))
    for u in (-.72, .72): F.caixa_de(V.POR, (60, 180, 80, 210), cx + u - .07, cz - .07, cx + u + .07, cz + .07, 1.35, base=.9)
    F.caixa_de(V.POR, (60, 180, 80, 210), cx - .85, cz - .08, cx + .85, cz + .08, .14, base=2.2); V.torno(F, cx, cz + .02, [(.14, 1.35), (.18, 1.7)], V.MET, 7, CINZA); F.caixa_de(V.MET, (180, 220, 190, 230), cx - .02, cz, cx + .02, cz + .04, .5, base=1.7); V.sombra(F, cx - .85, cz - .6, cx + .85, cz + .85, .12, .35)
def risco(F, P, z, e=.085):
    """traco claro picado na pedra: linha quebrada numa face virada a sul."""
    for (a, b), (c, d) in zip(P, P[1:]):
        n = math.hypot(c - a, d - b) or 1; ox, oy = -(d - b) / n * e / 2, (c - a) / n * e / 2;
        q = [(a + ox, b + oy, z), (c + ox, d + oy, z), (c - ox, d - oy, z), (a - ox, b - oy, z)]; V.f(F, V.MET, q, ESCURO, (0, .5, .8), (0, 0, 1))
def gravura(F, x, y, k=0):
    """laje de xisto lisa encostada a escarpa, com um auroque (0) ou um cavalo (1) gravado, como em Foz Coa."""
    z = y + .55; F.caixa(x - .5, z - .2, x + 1.5, z + .7, 1.75); F.caixa(x - .3, z - .35, x + 1.3, z + .5, .3, base=1.7); F.caixa(x + 1.4, z + .1, x + 1.95, z + .8, .6); F.caixa(x - .85, z + .25, x - .4, z + .8, .42)
    F.sul(V.MET, x - .4, x + 1.4, z + .735, .16, 1.62, uv=(150, 210, 30, 90))
    Z = z + .75; o = x - .28; A = lambda L: [(o + u, .3 + v) for u, v in L]
    if not k: P = [[(.05, .35), (.12, .75), (.45, .85), (1.0, .8), (1.3, 1.05), (1.5, .9), (1.32, .72), (1.2, .45), (1.15, .05)], [(1.0, .05), (.98, .42), (.5, .4), (.35, .05)], [(.2, .05), (.22, .4)], [(1.36, 1.0), (1.55, 1.2)], [(1.26, 1.02), (1.3, 1.24)]]
    else: P = [[(.02, .6), (.1, .8), (.5, .72), (.95, .82), (1.2, 1.15), (1.5, .98), (1.42, .88), (1.22, .9), (1.12, .5), (1.12, .05)], [(.98, .05), (.95, .45), (.5, .42), (.3, .05)], [(.15, .05), (.2, .45), (.1, .8)], [(.95, .9), (1.05, 1.12), (1.2, 1.2)]]
    for l in P: risco(F, A(l), Z)
    V.sombra(F, x - .5, z - .2, x + 1.95, z + .75, .12, .35)
def barragem(F, a, b, c, d, h):
    """paredao de betao com contrafortes, comportas, guardas e as casas das maquinas. (a,b)-(c,d): tabuleiro; h: altura ate a agua de baixo."""
    F.caixa_de(V.MET, (150, 210, 30, 90), a - .1, b, c + .1, d, h, base=-h); n = 6; e = (c - a) / n
    for k in range(n + 1):
        u = a + e * k
        if not 3.6 < u - a < c - a - 3.6: continue                          # contrafortes so no vao do rio: nas margens furavam a rocha
        F.caixa_de(V.MET, (170, 215, 60, 100), u - .24, d, u + .24, d + .5, h - .5, base=-h); F.piramide(u - .24, d, u + .24, d + .5, -.5, -.15)
    for k in range(n):
        u = a + e * (k + .5)
        if 3.5 < u - a < c - a - 3.5: F.sul(V.MET, u - .75, u + .75, d + .03, -h * .52, -h * .3, uv=NEGRO); V.moldura(F, u - .85, u + .85, d + .02, -h * .3, -h * .3 + .16, .14)
    for z in (b + .12, d - .02):
        for k in range(n): F.caixa(a + e * k + .1, z - .11, a + e * (k + 1) - .1, z + .11, .4, base=.07)
        for k in range(n + 1): F.caixa(a + e * k - .17, z - .17, a + e * k + .17, z + .17, .62, base=.07)
def cancela(F, x, y):
    """barreira de fronteira, as riscas vermelhas e brancas, e uma guarita. 1 x 2 mosaicos."""
    F.caixa(x + .3, y - .1, x + .7, y + .2, .95)
    for k in range(8): F.caixa_de(V.MET, (20, 100, 150, 220) if k % 2 else (8, 60, 8, 60), x + .42, y + .1 + k * .24, x + .58, y + .1 + (k + 1) * .24, .16, base=.8)
    F.caixa(x + .35, y + 1.85, x + .65, y + 2.0, .8)
def ponte_ferro(F, x0, x1, z0, z1, h=.07):
    """tabuleiro de pedra entre duas vigas de ferro em trelica, como as pontes da Regua. Corre de norte para sul."""
    FE = (170, 215, 60, 100); n = (z1 - z0) // 2
    for x in (x0 + .02, x1 - .02):
        for hh, e in ((h, .12), (1.5, .1)): F.caixa_de(V.MET, FE, x - .07, z0, x + .07, z1, e, base=hh)
        for k in range(n + 1): F.caixa_de(V.MET, FE, x - .1, z0 + 2 * k - .08, x + .1, z0 + 2 * k + .08, 1.55, base=h)
        for k in range(n):
            a, b = (h + .1, 1.5) if k % 2 else (1.5, h + .1); z = z0 + 2 * k
            for s in (-1, 1): X = x + s * .05; V.f(F, V.MET, [(X, a + .1, z), (X, b + .1, z + 2), (X, b - .04, z + 2), (X, a - .04, z)], CINZA, (s * .8, .6, 0), (s, .2, 0))
    for z in (z0 + 2.6, z1 - 2.4): F.caixa(x0 - .5, z - .4, x1 + .5, z + .4, 1.0, base=-.9)
def igreja_cal(F, q, azul=False):
    """igreja matriz caiada: uma torre sineira ao lado, molduras de granito, portal com frontao e oculo."""
    x, zf, w = frente(q); a, b = x + .15, x + w - 2.2; m = (a + b) / 2; F.bloco(CAL, a, zf - 5, b, zf, 3.0, topo=False, acaba=True); F.telhado_ns(a - .1, zf - 5.1, b + .1, zf - .05, 3.0, 4.2, empena=False); F.empena_sul(a, b, zf + .02, 3.0, 4.25); V.moldura(F, a - .04, b + .04, zf + .02, 2.86, 3.05, .13)
    for u in (a, b - .3): F.parede(SILHAR, u, u + .3, zf + .06, 0, 3.0)
    F.vao(PVERM, m - .6, m + .6, zf + .02, 0, 1.55); V.moldura(F, m - .85, m + .85, zf + .04, 1.58, 1.74, .16); F.empena_sul(m - .8, m + .8, zf + .14, 1.74, 2.12); V.anel(F, m, 3.42, .3, .3, .1, zf + .04, .1, 0, 360, 10); F.vao(ROSA, m - .28, m + .28, zf + .05, 3.14, 3.7)
    for u in (a + .45, b - 1.2): F.vao(JN, u, u + .75, zf + .02, 1.5, 2.5)
    if azul: F.sul(AZUL, a + .32, m - .9, zf + .05, .24, 1.2); F.sul(AZUL, m + .9, b - .32, zf + .05, .24, 1.2)
    t0, t1 = b - .02, x + w - .15; F.bloco(CAL, t0, zf - 2.1, t1, zf + .08, 4.6, acaba=True)
    for u in (t0, t1 - .28): F.parede(SILHAR, u, u + .28, zf + .14, 0, 4.6)
    c = (t0 + t1) / 2; F.vao(SINO, c - .5, c + .5, zf + .08, 3.3, 4.4); F.vao(RELOGIO, c - .38, c + .38, zf + .08, 2.2, 2.95); F.vao(JCASA, c - .4, c + .4, zf + .08, .8, 1.5)
    for h_ in (3.06, 4.5): V.moldura(F, t0 - .05, t1 + .05, zf + .1, h_, h_ + .18, .13)
    F.piramide(t0 + .15, zf - 1.95, t1 - .15, zf - .05, 4.7, 6.2); V.sombra(F, a, zf - 5, t1, zf + .15, .22, .8)
def _laje(F, cx, cz):
    """laje grande da anta: um penedo achatado, todo fechado (o material antigo tinha frestas)."""
    r, R3.ROCHA = R3.ROCHA, V.ROC; R3.fraga(F, cx, cz, 1.55, .85, .55, 1, base=1.3, n=11); R3.ROCHA = r; F.tampo(V.ROC, cx - 1.15, cz - .5, cx + 1.15, cz + .42, 1.72, uv=(0, 512, 0, 240))      # forro: as faces de cima deixavam um ou dois pixeis abertos
def anta(F, x, y):
    """anta: esteios de granito encostados uns aos outros e uma laje enorme por cima. 3 x 2 mosaicos."""
    cx, cz = x + 1.5, y + 1.0
    for a, b, w, h in ((-.95, .5, .3, 1.35), (-.75, -.2, .34, 1.5), (0, -.5, .36, 1.5), (.75, -.2, .34, 1.5), (.95, .52, .3, 1.3)): V.torno(F, cx + a, cz + b, [(w * 1.15, 0), (w, .5), (w * .75, h)], V.PED, 7)
    F.sul(V.MET, cx - .78, cx + .78, cz + .5, 0, 1.36, uv=NEGRO); _laje(F, cx + .05, cz - .02); V.torno(F, cx + 1.45, cz + .75, [(.2, 0), (.16, .3), (.05, .36)], V.PED, 6); V.sombra(F, cx - 1.25, cz - .6, cx + 1.3, cz + .8, .2, .5)
def tunel(F, x, y):
    """encosta de rocha que sai da mata e tapa a linha: o comboio passa-lhe por dentro."""
    for a, b, r, z, h, k in ((.7, 1.2, 1.0, 1.3, 2.3, 1), (2.1, 1.0, 1.1, 1.2, 2.9, 4), (.75, 3.2, .95, 1.4, 3.3, 2), (2.2, 3.0, 1.2, 1.5, 3.8, 5), (.8, 5.2, .9, 1.3, 2.6, 7), (2.1, 5.4, 1.0, 1.1, 2.9, 3), (3.3, 1.5, 1.0, 1.1, 2.4, 6), (1.0, -.7, .95, 1.2, 1.9, 3), (1.1, -2.3, .85, 1.1, 1.4, 5), (1.0, -3.7, .7, .8, .9, 2)): R3.fraga(F, x + a, y + b, r, z, h, k, n=8)
def boca_tunel(F):
    """boca do tunel: parede de granito enviesada, para se ver de sul, com arco de aduelas e o escuro la dentro."""
    P0, P1 = (46.75, 18.15), (48.55, 14.75); L = math.hypot(P1[0] - P0[0], P1[1] - P0[1]); nx, nz = (P0[1] - P1[1]) / L, (P1[0] - P0[0]) / L; p = lambda t, y, o=0: (P0[0] + (P1[0] - P0[0]) * t / L + nx * o, y, P0[1] + (P1[1] - P0[1]) * t / L + nz * o); nm = (nx, .3, nz); fo = (nx, .1, nz)
    q = lambda mat, a, uv: V.f(F, mat, a, uv, nm, fo)
    q(V.PED, [p(0, 3.1), p(L, 3.1), p(L, 0), p(0, 0)], [(0, 0), (900, 0), (900, 790), (0, 790)]); V.f(F, V.LAJE, [p(0, 3.1, -.5), p(L, 3.1, -.5), p(L, 3.1, .1), p(0, 3.1, .1)], [(0, 0), (900, 0), (900, 120), (0, 120)], (0, 1, 0), (0, 1, 0)); q(V.LAJE, [p(-.05, 3.1, .1), p(L + .05, 3.1, .1), p(L + .05, 2.85, .1), p(-.05, 2.85, .1)], [(0, 60), (900, 60), (900, 110), (0, 110)])
    c, r, h0, n = L / 2, 1.28, 1.15, 8; A = [(c - r * math.cos(math.pi * k / n), h0 + r * math.sin(math.pi * k / n)) for k in range(n + 1)]; O = [(c - (r + .28) * math.cos(math.pi * k / n), h0 + (r + .28) * math.sin(math.pi * k / n)) for k in range(n + 1)]; ES = [(200, 210)] * 4
    q(V.MET, [p(c - r, h0, .16), p(c + r, h0, .16), p(c + r, 0, .16), p(c - r, 0, .16)], ES)
    for k in range(1, n, 2): q(V.MET, [p(A[0][0], h0, .16), p(*A[k], .16), p(*A[k + 1], .16), p(*A[min(k + 2, n)], .16)], ES)
    for k in range(n): q(V.LAJE, [p(*O[k], .22), p(*O[k + 1], .22), p(*A[k + 1], .22), p(*A[k], .22)], [(10, 10), (100, 10), (100, 60), (10, 60)])
    for a, b in ((c - r - .28, c - r), (c + r, c + r + .28)): q(V.LAJE, [p(a, h0, .22), p(b, h0, .22), p(b, 0, .22), p(a, 0, .22)], [(10, 10), (80, 10), (80, 290), (10, 290)])
def lousa(F, x, y):
    """pilha de placas de lousa: lascas desencontradas, cinzento-azuladas, com um canto partido em cima."""
    F.caixa_de(V.POR, (60, 180, 80, 210), x + .08, y + .25, x + .92, y + .8, .1); AR, FI, CL = (392, 504, 392, 472), (150, 210, 30, 90), (392, 504, 264, 344)
    for k in range(6):
        o, w = ((k * 37) % 11 - 5) * .022, .44 - .025 * ((k * 5) % 4); a, b = x + .5 - w + o, x + .5 + w + o; F.caixa_de(V.MET, AR if k % 2 else CL, a, y + .2 + o * .5, b, y + .84 + o * .5, .1, base=.1 + .115 * k); F.sul(V.MET, a, b, y + .85 + o * .5, .185 + .115 * k, .205 + .115 * k, uv=FI)
    V.f(F, V.MET, [(x + .2, .82, y + .3), (x + .62, .86, y + .26), (x + .78, .84, y + .62), (x + .3, .8, y + .74)], [(400, 400), (500, 400), (500, 470), (400, 470)], (.2, .9, .3), (0, 1, 0)); V.sombra(F, x, y + .15, x + 1, y + .88, .1, .3)
def casa_lousa(F, q):
    """casa de Valongo: paredes de xisto, telhado de ardosia escura em fiadas e cumeeira de pedra."""
    x, zf = q['x'], q['y'] + q['h'] - .82; a, b = x + .15, x + q['w'] - .15; m = x + 2.5; AR, FI = (392, 504, 392, 476), (150, 210, 30, 90); n = 7
    F.caixa(a, zf - 3.2, b, zf, 2.0, topo=False); V.moldura(F, a, b, zf, 1.86, 2.02, .1)
    for k in range(n): z = zf + .2 - .26 * k; h = 1.98 + .15 * k; F.caixa_de(V.MET, AR, a - .14, z - .3, b + .14, z, .15, base=h); F.sul(V.MET, a - .14, b + .14, z + .01, h, h + .035, uv=FI)
    for k in range(n):                                                      # escamas: juntas escuras desencontradas e uma ou outra placa mais clara
        z, h = zf + .215 - .26 * k, 1.98 + .15 * k
        for u in range(9):
            X = a + .05 + u * .54 + .27 * (k % 2)
            if X < b: F.sul(V.MET, X, X + .035, z, h, h + .15, uv=(190, 210, 200, 220))
            if X + .5 < b and (u * 7 + k * 3) % 5 == 0: F.sul(V.MET, X + .04, X + .53, z, h + .03, h + .15, uv=(392, 504, 264, 344))
    F.caixa(a - .16, zf - 1.75, b + .16, zf - 1.55, .16, base=2.98); F.caixa_de(V.MET, AR, a - .1, zf - 3.3, b + .1, zf - 1.75, .1, base=2.9); V.porta_casa(F, m, zf)
    for u in (a + .3, b - 1.2): F.vao(JCASA, u, u + .9, zf, .7, 1.45); F.caixa_de(V.MET, AR, u - .06, zf, u + .96, zf + .14, .1, base=.58)
    F.caixa(b - .95, zf - 2.3, b - .35, zf - 1.7, .95, base=3.0); V.sombra(F, a, zf - 3.2, b, zf + .05, .22, .6)
def crestuma(F, x0, z0, z1):
    """barragem atravessada no rio, de norte para sul: torres de betao so do lado das comportas; o passadico fica corrido."""
    n = int((z1 - z0) // 2)
    for k in range(n + 1):
        z = z0 + (z1 - z0) * k / n; F.caixa_de(V.MET, (150, 210, 30, 90), x0 - 1.0, z - .32, x0 - .02, z + .32, 2.5, base=-1.0); F.caixa_de(V.MET, (170, 215, 60, 100), x0 - 1.1, z - .42, x0 + .02, z + .42, .16, base=1.5); F.caixa_de(V.MET, (20, 100, 150, 220), x0 - .72, z - .16, x0 - .34, z + .16, .3, base=1.66)
        if k < n: F.caixa_de(V.MET, (392, 504, 264, 344), x0 - .62, z + .32, x0 - .42, z + (z1 - z0) / n - .32, 1.3, base=-.9); F.caixa_de(V.MET, (150, 210, 30, 90), x0 - .8, z + .32, x0 - .24, z + (z1 - z0) / n - .32, .14, base=1.2)
