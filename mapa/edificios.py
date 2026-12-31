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
    V.sombra(F, a, zf - F_, b, zf + .1, .25, .8)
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
def estacao(F, q, corpo2=True):
    """estacao de comboios: corpo central de dois pisos, alas baixas e paineis de azulejo a toda a largura."""
    x, zf, w = frente(q); m = x + w / 2; a, b = x + .2, x + w - .2
    for u, v in ((a, m - 2.2), (m + 2.2, b)):
        VR.corpo(F, CAL, u, v, zf - 3.2, zf, 1.95, .6); F.sul(AZUL, u + .32, v - .32, zf + .05, .24, .85); n = max(1, int((v - u - .5) // 1.1)); e = (v - u) / n
        for k in range(n): c = u + e * (k + .5); F.vao(JN, c - .42, c + .42, zf + .02, .9, 1.7)
    VR.corpo(F, CAL, m - 2.25, m + 2.25, zf - 3.5, zf + .1, 3.0, .8); zc = zf + .1; F.sul(AZUL, m - 1.95, m - .8, zc + .05, .24, 1.35); F.sul(AZUL, m + .8, m + 1.95, zc + .05, .24, 1.35); F.vao(PVERDE, m - .65, m + .65, zc, 0, 1.4)
    for u in (m - 1.8, m + .9): F.vao(JN, u, u + .9, zc, 1.7, 2.7)
    F.vao(RELOGIO, m - .42, m + .42, zc + .04, 1.75, 2.6); V.moldura(F, m - 2.25, m + 2.25, zc + .02, 1.42, 1.56, .1)
    V.sombra(F, a, zf - 3.2, b, zf + .15, .22, .7)
def torre_faces(F, q, r=1.9, h=5.2, n=7):
    """torre de menagem com muitos lados (Freixo de Espada a Cinta)."""
    x, zf, w = frente(q); cx, cz = x + w / 2, zf - r + .05; V.torno(F, cx, cz, [(r * 1.06, 0), (r, .35), (r * .98, h)], V.PED, n * 2 if n < 8 else n); V.torno(F, cx, cz, [(r * .98, h), (r * 1.12, h + .15), (r * 1.12, h + .45)], V.PED, n * 2, topo=V.LAJE)
    for i in range(8): t = math.pi * (i + .5) / 8; F.caixa(cx + r * math.cos(t) - .18, cz + r * math.sin(t) - .16, cx + r * math.cos(t) + .18, cz + r * math.sin(t) + .1, .42, base=h + .45)
    F.vao(PMAD, cx - .55, cx + .55, zf - .02, 0, 1.4); V.anel(F, cx, .95, .6, .5, .12, zf - .02, .12); F.vao(JCASA, cx - .4, cx + .4, zf - .02, 2.6, 3.5); V.seteira(F, cx - 1.0, zf - .3, 1.8); V.seteira(F, cx + 1.0, zf - .3, 3.6); F.caixa(cx - .5, cz - .9, cx + .5, cz - .1, 1.0, base=h + .4); F.vao(SINO, cx - .4, cx + .4, cz - .1, h + .45, h + 1.35); F.piramide(cx - .55, cz - .95, cx + .55, cz - .05, h + 1.4, h + 1.9); V.sombra(F, cx - r, cz - r, cx + r, cz + r * .9, .25, 1.0)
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
    for u, v, s in ((m + 1.6, zf - 2.0, .5), (m + 2.5, zf - 2.8, .36), (m + .6, zf - 3.2, .42), (m + 3.2, zf - 1.6, .3)): F.caixa(u - s, v - s * .7, u + s, v + s * .7, s * .8)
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
def rabelo(F, x, y):
    """barco rabelo: casco comprido de madeira com a proa levantada, pipas, vela quadrada branca e a espadela a re. 5 mosaicos."""
    cx, cz = x + .5, y + .6; n = 10; L_ = 2.5; larg = lambda t: .62 * (1 - abs(t) ** 2.6) + .04; alt = lambda t: .42 + .7 * abs(t) ** 3
    for i in range(n):
        t0, t1 = -1 + 2 * i / n, -1 + 2 * (i + 1) / n; X0, X1 = cx + L_ * t0, cx + L_ * t1
        q = [(X0, alt(t0), cz + larg(t0)), (X1, alt(t1), cz + larg(t1)), (X1, -.5, cz + larg(t1) * .6), (X0, -.5, cz + larg(t0) * .6)]; V.f(F, V.POR, q, [(60, 80), (180, 80), (180, 210), (60, 210)], V.LUZ, (0, .3, 1))
        q = [(X0, .18, cz - larg(t0)), (X1, .18, cz - larg(t1)), (X1, .18, cz + larg(t1)), (X0, .18, cz + larg(t0))]; V.f(F, V.TER, q, [(0, 0), (120, 0), (120, 120), (0, 120)], (0, 1, 0), (0, 1, 0))
        q = [(X0, alt(t0), cz - larg(t0)), (X1, alt(t1), cz - larg(t1)), (X1, .16, cz - larg(t1)), (X0, .16, cz - larg(t0))]; V.f(F, V.POR, q, [(60, 80), (180, 80), (180, 210), (60, 210)], V.LUZ, (0, .3, 1))
    for u in (-1.3, -.8, .55, 1.05): pipa(F, cx + u, cz + .05, .2, .2)
    F.caixa_de(V.POR, (60, 180, 80, 210), cx - .06, cz - .06, cx + .06, cz + .06, 2.9, base=.2); V.f(F, V.MET, [(cx - .95, 2.9, cz + .08), (cx + .95, 2.9, cz + .08), (cx + .8, 1.25, cz + .2), (cx - .8, 1.25, cz + .2)], BRANCO, V.LUZ, (0, .2, 1)); V.f(F, V.MET, [(cx + .95, 2.9, cz - .02), (cx - .95, 2.9, cz - .02), (cx - .8, 1.25, cz - .02), (cx + .8, 1.25, cz - .02)], BRANCO, V.LUZ, (0, .2, -1))
    F.caixa_de(V.POR, (60, 180, 80, 210), cx - 1.0, cz - .04, cx + 1.0, cz + .08, .1, base=2.86); F.caixa_de(V.POR, (60, 180, 80, 210), cx - L_ - .9, cz + .1, cx - L_ + 1.0, cz + .2, .09, base=1.05)
def pipa(F, cx, cz, base=0, r=.24):
    """pipa de vinho deitada, de lado."""
    n = 8; pf = ((-.34, .8), (-.12, 1.0), (.12, 1.0), (.34, .8))
    for (a, r0), (b, r1) in zip(pf, pf[1:]):
        for i in range(n):
            t, s = 2 * math.pi * i / n, 2 * math.pi * (i + 1) / n; m = (t + s) / 2
            if math.sin(m) < -.5: continue
            p = lambda X, q, k: (cx + X, base + r + r * q * math.sin(k), cz + r * q * math.cos(k)); V.f(F, V.POR, [p(a, r0, s), p(b, r1, s), p(b, r1, t), p(a, r0, t)], MAD, (0, math.sin(m) + .4, math.cos(m)), (0, math.sin(m), math.cos(m)))
def pipas(F, x, y):
    for u, b in ((0, 0), (.75, 0), (1.5, 0), (.38, .44), (1.12, .44), (.75, .88)): pipa(F, x - .25 + u, y + .6, b, .25)
    V.sombra(F, x - .6, y + .35, x + 1.6, y + .85, .1, .3)
