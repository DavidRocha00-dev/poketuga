"""Serra da Estrela e gruta de gelo: abrigo de montanha, Torre com os radares, cabana do pastor, lanificio do burel, Senhora da Boa Estrela, boca da gruta e cristais. Desenhos nossos inspirados nos sitios reais."""
import math
import rota3_jogo as R3, volume as V, braga_jogo as BR, vreal_jogo as VR, edificios as ED, porto_edificios as PE, serra_edificios as SE
from formas import G as GRANITO, D as TOPO
from braga_jogo import CREME, SILHAR, JCASA, PVERDE
from serra_edificios import cx, face, T, P, dentro, capa, bola, cristal, BRANCO, AZ, VERM, VERDE, AMAR, PRETO, SAL, SALS, MAD, MADE, VIDRO, CREM, MENTA, TELHAE, TINTAS
def _abrigo(F, q):
    """abrigo de montanha: soco de granito, andar de madeira com varanda e telhado grande cheio de neve. Uns esquis encostados a parede."""
    x, zf, w = dentro(q); a, b = x + .25, x + w - .25; m = x + w / 2; h = 3.3; z0 = zf - 4.1
    F.caixa(a, z0, b, zf, 1.75, topo=False); V.moldura(F, a, b, zf, 1.6, 1.78, .14); n = 10; e = (b - a) / n
    for k in range(n): F.sul(V.COR, a + e * k, a + e * (k + 1), zf - .02, 1.75, h, uv=T((MAD, MADE)[k % 2]))
    for u, l in ((a, False), (b, True)): F.lado(V.COR, u, z0, zf, 1.75, h, leste=l, uv=T(MADE))
    F.telhado_ew(a - .35, z0 - .2, b + .35, zf + .42, h, h + 1.75); F.chamine(a + 1.1, z0 + 1.2, h + .6, h + 2.1)
    for s in (-1, 1):
        u = m + s * 2.05; F.vao(JCASA, u - .5, u + .5, zf, .6, 1.4); F.vao(JCASA, u - .5, u + .5, zf, 2.15, 2.95); V.varanda(F, u - .8, u + .8, zf, 2.0, .4)
    F.vao(JCASA, m - .45, m + .45, zf, 2.2, 2.95); V.porta_casa(F, m, zf); cx(F, MADE, m - .95, zf, m + .95, zf + .55, .12, base=1.72); capa(F, m - .95, zf, m + .95, zf + .5, 1.84, .1)
    for k, c in enumerate((VERM, AZ)): cx(F, c, b - .75 + .22 * k, zf + .06, b - .65 + .22 * k, zf + .16, 1.7)
    V.sombra(F, a, z0, b, zf + .1, .24, .9)
abrigo = SE.nevado(_abrigo); abrigo.__name__ = 'abrigo'; abrigo.chave = lambda q: 'abrigo da serra'
def telhado_neve(F, a, z0, b, z1, h0, h1):
    """telhado de duas aguas todo coberto de neve: lombo alto, beira grossa as ondas e a telha so a espreitar em baixo."""
    m = (z0 + z1) / 2; n = max(3, int((b - a) / .5)); e = (b - a) / n; F.telhado_ew(a, z0, b, z1, h0, h1)
    for s, zb in ((1, z1), (-1, z0)):
        P_ = lambda u, t, d: (u, h1 + (h0 - h1) * t + d, m + (zb - m) * t + s * d * .4); o = (0, .8, .6 * s if s > 0 else .5)
        for k in range(n):
            u, v = a - .04 + (b - a + .08) * k / n, a - .04 + (b - a + .08) * (k + 1) / n; t, r = (.72 + .2 * (i % 2) for i in (k, k + 1)); q = [P_(u, 0, .16), P_(v, 0, .16), P_(v, r, .17), P_(u, t, .17)]; w = [P_(u, t, .17), P_(v, r, .17), P_(v, r + .06, .01), P_(u, t + .06, .01)]
            for c, L in ((BRANCO, q), (SAL, w)): face(F, c, L if s > 0 else L[::-1], (0, .8, .62), (0, 1, .6 * s))
def _torre(F, q):
    """Torre: as duas cupulas dos antigos radares, a casa baixa de granito entre elas e o marco do ponto mais alto."""
    x, zf, w = dentro(q); m = x + w / 2
    for a, b in ((m - 2.55, m - 1.0), (m + 1.0, m + 2.55)):                       # duas alas baixas de granito, com telhado de neve
        F.caixa(a, zf - 3.1, b, zf - .25, 2.0, topo=False); telhado_neve(F, a - .14, zf - 3.2, b + .14, zf - .08, 2.0, 2.95); V.moldura(F, a, b, zf - .25, 1.82, 2.0, .1); F.vao(JCASA, (a + b) / 2 - .42, (a + b) / 2 + .42, zf - .25, .65, 1.4)
    SE.torreao(F, m - 1.15, m + 1.15, zf - 2.5, zf, 4.7, neve=True); V.moldura(F, m - 1.15, m + 1.15, zf, 1.95, 2.15, .12); V.moldura(F, m - 1.15, m + 1.15, zf, 3.3, 3.45, .1)      # a torre que chega aos dois mil metros
    F.vao(JCASA, m - .4, m + .4, zf, 2.45, 3.15); V.porta_casa(F, m, zf); [F.vao(JCASA, m + u - .2, m + u + .2, zf, 3.7, 4.15) for u in (-.5, .5)]
    for s, r, cz, hh in ((-1, 1.55, zf - 2.6, 3.5), (1, 1.35, zf - 2.2, 2.7)):
        c = m + s * 3.75; V.torno(F, c, cz, [(r + .12, 0), (r + .12, .35), (r, .45), (r, hh - .2), (r + .16, hh - .1), (r + .16, hh + .12)], V.PED, 14)
        V.torno(F, c, cz, [(r * .98, hh + .1), (r * 1.12, hh + .6), (r * 1.1, hh + 1.15), (r * .9, hh + 1.7), (r * .52, hh + 2.1), (.04, hh + 2.25)], V.COR, 14, P(CREM), tras=True)
        for k in range(1, 13, 2):                                                # nervuras da cupula
            t = math.pi * k / 13; p = lambda rr, y, d: (c + r * rr * math.cos(t + d), hh + y, cz + r * rr * math.sin(t + d)); L = [(.99, .1), (1.135, .6), (1.115, 1.15), (.915, 1.7), (.54, 2.1)]
            for (r0, y0), (r1, y1) in zip(L, L[1:]): face(F, SALS, [p(r1, y1, .035), p(r1, y1, -.035), p(r0, y0, -.035), p(r0, y0, .035)], (math.cos(t), .5, math.sin(t)), (math.cos(t), .4, math.sin(t)))
        V.torno(F, c, cz, [(r * .96, hh + 1.66), (r * .86, hh + 1.86), (r * .5, hh + 2.2), (.03, hh + 2.34)], V.COR, 14, P(BRANCO), tras=True); bola(F, BRANCO, c - .5 * s, cz + r + .1, .6, .3, .3, 0)
        V.sombra(F, c - r * .8, cz - r * .2, c + r * .9, cz + r * 1.02, .14, .35)
    V.sombra(F, m - 1.15, zf - 1.6, m + 1.15, zf, .2, .5)
def torre(F, q): _torre(F, q); torre.chave = lambda q: 'torre da estrela'
def cabana(F, q):
    """cabana do pastor: pedra solta, lenha empilhada ao lado e uma capa de burel a secar."""
    x, zf, w = dentro(q); ED.casa_pedra(F, q, 0); b = x + w - .15
    for k in range(3):
        for j in range(3 - k): V.torno(F, b - .95 + .28 * j + .14 * k, zf + .3, [(.13, .02 + .24 * k), (.13, .24 + .24 * k), (.02, .26 + .24 * k)], V.COR, 6, P((MAD, MADE)[(j + k) % 2]))
    for u in (x + .2, x + 1.3): cx(F, MADE, u, zf + .42, u + .09, zf + .5, 1.2)
    cx(F, MADE, x + .2, zf + .43, x + 1.39, zf + .49, .06, base=1.15); face(F, TELHAE, [(x + .38, 1.17, zf + .5), (x + 1.2, 1.17, zf + .5), (x + 1.3, .38, zf + .58), (x + .3, .38, zf + .58)], V.LUZ, (0, 0, 1))
def lanificio(F, q):
    """lanificio do burel: fabrica comprida de granito, dois andares de janelas grandes, chamine de tijolo e peças de burel a cores na varanda."""
    x, zf, w = dentro(q); a, b = x + .15, x + w - .15; m = x + w / 2; h = 3.5; z0 = zf - 4.2; F.caixa(a, z0, b, zf, h, topo=False); F.telhado_ew(a - .12, z0 - .1, b + .12, zf + .14, h, h + 1.05); V.moldura(F, a, b, zf, h - .2, h + .02, .13); V.moldura(F, a, b, zf, 1.72, 1.9, .12); V.porta_casa(F, m, zf)
    for s in (-1, 1):
        for u in (m + s * 1.55, m + s * 2.65): F.vao(JCASA, u - .42, u + .42, zf, .55, 1.5); F.vao(JCASA, u - .42, u + .42, zf, 2.1, 3.05)
    F.vao(JCASA, m - .45, m + .45, zf, 2.1, 3.05); c, d = b - 1.0, z0 + 1.0; V.torno(F, c, d, [(.46, h + .2), (.4, h + 1.6), (.34, h + 3.0), (.44, h + 3.05), (.44, h + 3.3)], V.COR, 10, P(TELHAE)); V.disco(F, c, d, .3, h + 3.31, V.MET, 8)
    for k, t in enumerate((VERM, AMAR, VERDE, AZ)): u = m - 2.0 + k * 1.1; cx(F, t, u, zf + .1, u + .8, zf + .2, .5, base=1.28); cx(F, BRANCO, u, zf + .105, u + .8, zf + .205, .07, base=1.4)
    cx(F, MADE, m - 2.2, zf + .06, m + 2.3, zf + .22, .08, base=1.78); V.sombra(F, a, z0, b, zf + .1, .24, .9)
def boaestrela(F, x, y):
    """Senhora da Boa Estrela: o relevo esculpido na rocha do Covao do Boi, com nicho, figura de manto e a estrela por cima (3 x 2)."""
    m = x + 1.5; zf = y + 1.25
    R_, R3.ROCHA = R3.ROCHA, V.ROC
    for a, b, r, d, h, k in ((.65, .75, .75, .6, 2.3, 1), (1.5, .6, 1.0, .6, 3.3, 3), (2.4, .75, .72, .6, 2.0, 5)): R3.fraga(F, x + a, y + b, r, d, h, k, n=8)
    R3.ROCHA = R_; F.caixa(m - .72, zf - .7, m + .72, zf, 2.35); V.anel(F, m, 1.55, .5, .62, .14, zf, .1, 0, 180, 9); cx(F, VIDRO, m - .5, zf - .02, m + .5, zf + .01, 1.55, base=.1)
    V.torno(F, m, zf + .02, [(.34, .12), (.3, .7), (.24, 1.15), (.1, 1.35)], V.COR, 9, P(CREM)); V.torno(F, m, zf + .05, [(.1, 1.3), (.15, 1.42), (.14, 1.6), (.02, 1.7)], V.COR, 8, P(CREM)); V.torno(F, m, zf - .02, [(.4, .12), (.34, .8), (.28, 1.25), (.2, 1.6), (.03, 1.78)], V.COR, 9, P(SALS)); cx(F, CREM, m - .1, zf + .3, m + .1, zf + .4, .22, base=.85)
    S = [(m + (.3 if k % 2 == 0 else .13) * math.sin(math.pi * k / 5), 2.72 + (.3 if k % 2 == 0 else .13) * math.cos(math.pi * k / 5)) for k in range(10)]
    for k in range(10): (u, v), (r, t) = S[k], S[(k + 1) % 10]; face(F, AMAR, [(m, 2.72, zf + .14), (m, 2.72, zf + .14), (u, v, zf + .1), (r, t, zf + .1)], V.LUZ, (0, 0, 1)) if k % 2 == 0 else face(F, AMAR, [(m, 2.72, zf + .14), (m, 2.72, zf + .14), (u, v, zf + .1), (r, t, zf + .1)], (.3, .8, .5), (0, 0, 1))
    bola(F, BRANCO, x + .6, y + .6, .5, .34, .25, 2.15); bola(F, BRANCO, x + 2.45, y + .6, .5, .34, .25, 1.85); V.sombra(F, x + .1, y + .4, x + 2.9, y + 1.5, .2, .7)
def boca(F, x, y):
    """boca da gruta: arco de gelo encostado a rocha, com pingentes e a entrada escura."""
    z = y + .8; m = x + 1; F.sul(V.MET, x + .15, x + 1.85, z + .02, 0, 1.75, uv=(160, 240, 170, 240)); R = 1.08
    for k in range(10):
        t, u = math.pi * k / 10, math.pi * (k + 1) / 10; p = lambda a, r, d: (m + r * math.cos(a), .75 + r * 1.12 * math.sin(a), z + d); c = (VIDRO, SAL, BRANCO)[k % 3]
        face(F, c, [p(u, R + .5, .1), p(t, R + .5, .1), p(t, R * .82, .34), p(u, R * .82, .34)], (0, .7, .7), (0, 0, 1)); face(F, SALS, [p(u, R * .82, .34), p(t, R * .82, .34), p(t, R * .82, .0), p(u, R * .82, .0)], (0, .3, .9), (-math.cos(t), -math.sin(t), .3))
    for s in (-1, 1): cx(F, VIDRO, m + s * 1.22 - .32, z - .2, m + s * 1.22 + .32, z + .3, .8); cristal(F, m + s * 1.75, z + .35, 1.5, .26); cristal(F, m + s * 1.4, z + .55, .8, .18)
    for k, l in enumerate((.3, .5, .22, .42)): u = m - .6 + .4 * k; face(F, BRANCO, [(u - .09, 1.72 - .1 * abs(k - 1.5), z + .3), (u + .09, 1.72 - .1 * abs(k - 1.5), z + .3), (u, 1.6 - l, z + .3), (u, 1.6 - l, z + .3)], V.LUZ, (0, 0, 1))
def barroco_neve(k):
    b = SE.barroco(k)
    def f(F, x, y): b(F, x, y); bola(F, BRANCO, x + 1.0, y + .8, .62, .46, .26, 2.05); bola(F, BRANCO, x + .35, y + 1.35, .3, .2, .16, .5)
    f.__name__ = 'barroco neve'; return f
def cristais(F, x, y):
    """molho de cristais de gelo: e neles que se para ao escorregar."""
    cristal(F, x + .5, y + .5, 1.45, .3); cristal(F, x + .2, y + .66, .8, .18); cristal(F, x + .8, y + .68, .95, .2, c=(SAL, VIDRO))
def muralha_gelo(F, x, y):
    """parede de gelo que fecha a camara do norte (2 x 1): cristais grandes soldados uns aos outros, com um clarao azul la dentro."""
    face(F, AZ, [(x + .1, 1.9, y + .5), (x + 1.9, 1.9, y + .5), (x + 1.9, 0, y + .5), (x + .1, 0, y + .5)], V.LUZ, (0, 0, 1))
    for u, d, h, r, c in ((.2, .42, 2.1, .36, (SALS, SAL)), (1.0, .36, 2.75, .46, (SALS, SAL)), (1.8, .42, 2.25, .38, (SALS, SAL)), (.58, .62, 1.75, .3, (SAL, BRANCO)), (1.42, .62, 1.95, .32, (SAL, BRANCO)), (.98, .86, 1.05, .26, (AZT, SAL)), (.3, .88, .85, .2, (SAL, BRANCO)), (1.68, .9, .95, .22, (AZT, SAL)), (1.28, .98, .5, .14, (SAL, BRANCO)), (.66, .98, .55, .15, (SAL, BRANCO))): cristal(F, x + u, y + d, h, r, c=c, n=7)
AZT = 12
def marco(F, x, y):
    """marco geodesico: pilar branco com faixa preta, em base de granito, e neve em cima."""
    c, d = x + .5, y + .55; F.caixa(c - .45, d - .4, c + .45, d + .4, .3); cx(F, BRANCO, c - .27, d - .25, c + .27, d + .25, .95, base=.3); cx(F, PRETO, c - .26, d - .24, c + .26, d + .24, .3, base=1.25); cx(F, BRANCO, c - .25, d - .23, c + .25, d + .23, .4, base=1.55); capa(F, c - .25, d - .23, c + .25, d + .23, 1.95, .14); V.sombra(F, c - .4, d - .3, c + .4, d + .4, .1, .3)
def ramola(k):
    """ramola: armacao de madeira onde o burel seca esticado ao sol, como nos campos de Manteigas (3 x 1)."""
    def f(F, x, y):
        c = (VERM, AMAR, AZ, VERDE)[k]; z = y + .6
        for u in (.1, 1.45, 2.8): cx(F, MADE, x + u, z - .06, x + u + .12, z + .06, 1.55)
        for h in (.35, 1.42): cx(F, MAD, x + .05, z - .05, x + 2.97, z + .05, .1, base=h)
        for a in (.24, 1.59):                                                    # o pano em tres faixas seguidas: a lista branca nao fica por cima da cor
            P_ = lambda h: (h, z + .12 + .1 * (1.4 - h)); L = (1.4, 1.1, .92, .45)
            for h0, h1, q in zip(L, L[1:], (c, BRANCO, c)): face(F, q, [(x + a, *P_(h0)), (x + a + 1.18, *P_(h0)), (x + a + 1.18, *P_(h1)), (x + a, *P_(h1))], (0, .5, .85), (0, 0, 1))
        V.sombra(F, x + .1, z - .1, x + 2.9, z + .15, .12, .25)
    f.__name__ = 'ramola'; return f
def gelo_fino(k):
    """placa de gelo fino a boiar junto a margem da lagoa."""
    def f(F, x, y):
        n = 7; p = lambda i, r, h: (x + .5 + r * (.85 + .25 * SE.h_(i % n, k, 2)) * math.cos(2 * math.pi * i / n + k), h + .2, y + .5 + r * .8 * (.85 + .25 * SE.h_(i % n, k, 2)) * math.sin(2 * math.pi * i / n + k))
        for i in range(n): face(F, BRANCO, [p(i + 1, .5, -.06), p(i, .5, -.06), p(i, .6, -.09), p(i + 1, .6, -.09)], V.LUZ, (0, 1, 0)); face(F, SAL if i % 2 else BRANCO, [p(i, .5, -.06), p(i + 1, .5, -.06), (x + .5, .17, y + .5), (x + .5, .17, y + .5)], V.LUZ, (0, 1, 0))
    f.__name__ = 'gelo fino'; return f
def espuma(F, x, y):
    """rolo de espuma no pe da queda de agua (4 x 1)."""
    for k in range(8): u = x + .5 * k; face(F, SAL if k % 2 else BRANCO, [(u, .52 + .14 * (k % 3), y - .42), (u + .5, .52 + .14 * ((k + 1) % 3), y - .42), (u + .5, -.5, y - .3), (u, -.5, y - .3)], V.LUZ, (0, 0, 1))      # nevoa da queda: tapa o vazio atras da espuma
    for i in range(9): bola(F, (BRANCO, SAL)[i % 3 == 1], x + .25 + .44 * i, y - .12 + .12 * (i % 2), .36, .3, .8 + .14 * (i % 3 == 0), -.45, 7)
