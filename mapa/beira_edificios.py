"""Edificios e pecas da Beira (Rota 10 e Viseu): desenhos nossos inspirados nos sitios reais, com cantos boleados, molduras e sombra."""
import math
import rota3_jogo as R3, volume as V, braga_jogo as BR, vreal_jogo as VR, edificios as ED, porto_edificios as PE, ria_edificios as RE
from formas import G as GRANITO, D as TOPO
from braga_jogo import CAL, CREME, SALMAO, SILHAR, JN, JCASA, SINO, ROSA, ARCO, PVERM, PVERDE, PMAD, RELOGIO, AZUL
from ria_edificios import cx, face, T, P, frente, dentro, BRANCO, AZ, VERM, VERDE, AMAR, PRETO, ROSA_, MENTA, SALS, MAD, MADE, VIDRO, CREM
def nicho(F, m, z, h, l=.3, alt=.85):
    """nicho com santo: fundo escuro, arco saliente e figura clara."""
    F.sul(V.COR, m - l, m + l, z + .03, h, h + alt, uv=T(PRETO)); V.anel(F, m, h + alt, l, l * .9, .1, z, .12, 0, 180, 6); V.torno(F, m, z + .1, [(.15, h), (.17, h + .3), (.1, h + .55), (.11, h + .68), (.02, h + .82)], V.PED, 6); cx(F, CREM, m - l - .08, z, m + l + .08, z + .2, .08, base=h - .08)
def se_viseu(F, q):
    """Se de Viseu: duas torres macicas de granito, fachada clara em tres andares com os quatro evangelistas, Sao Teotonio e Nossa Senhora."""
    x, zf, w = frente(q); lt = 3.0; a, b = x + .15, x + w - .15; m = x + w / 2; h, ht = 4.9, 5.6
    F.caixa(a + lt - .1, zf - 7.2, b - lt + .1, zf - .5, 3.4, topo=False); F.telhado_ns(a + lt - .2, zf - 7.3, b - lt + .2, zf - .9, 3.4, 4.5, empena=False); z = zf - .25
    F.bloco(CREME, a + lt - .05, zf - 1.1, b - lt + .05, z, h, topo=False); F.tampo(TOPO, a + lt - .05, zf - 1.1, b - lt + .05, z, h)
    for hh in (1.9, 3.5, h - .1): V.moldura(F, a + lt, b - lt, z, hh, hh + .2, .16)
    F.vao(PMAD, m - .7, m + .7, z, 0, 1.5); V.anel(F, m, 1.32, .72, .42, .14, z, .14, 0, 180, 8)
    for u in (m - 1.55, m + 1.55): nicho(F, u, z, .55); nicho(F, u, z, 2.2)
    nicho(F, m, z, 2.2, .36, .95); nicho(F, m, z, 3.75, .32, .8)
    for s in (-1, 1): V.coluna(F, m + s * 1.0, z, .1, 0, 1.9); V.coluna(F, m + s * .75, z, .09, 2.1, 3.5); [F.piramide(m + s * u - .15, z - .32, m + s * u + .15, z - .02, h + .1, h + .7) for u in (1.0, 1.8)]
    F.empena_sul(m - 1.0, m + 1.0, z + .04, h + .05, h + .75); cx(F, CREM, m - .05, z - .1, m + .05, z, .6, base=h + .7); cx(F, CREM, m - .2, z - .1, m + .2, z, .1, base=h + 1.0)
    for u in (a, b - lt):
        c = u + lt / 2; F.caixa(u, zf - lt, u + lt, zf, ht)
        for hh in (1.5, 3.4, ht - .08): V.moldura(F, u - .03, u + lt + .03, zf, hh, hh + .18, .13)
        V.seteira(F, c, zf, .55); PE.jan(F, c - .4, c + .4, zf, 2.05, 2.95); [F.vao(SINO, c + d - .36, c + d + .36, zf, ht - 1.55, ht - .35) for d in (-.55, .55)]
        n = 5; e = (lt - .3) / n
        for k in range(n + 1): F.caixa(u + .15 + e * k - .07, zf - .2, u + .15 + e * k + .07, zf - .04, .42, base=ht + .1)
        F.caixa(u + .08, zf - .22, u + lt - .08, zf - .02, .1, base=ht + .5); V.torno(F, c, zf - lt / 2, [(.85, ht), (.8, ht + .45), (.5, ht + .85), (.14, ht + 1.0), (.1, ht + 1.35), (.02, ht + 1.7)], V.PED, 9)
    V.sombra(F, a, zf - lt, b, zf + .1, .3, 1.2)
def misericordia(F, q):
    """Igreja da Misericordia: fachada branca de desenho rococo, cantarias ondeadas e duas torres de cupula."""
    x, zf, w = frente(q); lt = 2.1; a, b = x + .15, x + w - .15; m = x + w / 2; h, ht = 3.3, 4.4
    F.bloco(CAL, a + lt - .05, zf - 6.2, b - lt + .05, zf - .1, h, topo=False, acaba=True); F.telhado_ns(a + lt - .15, zf - 6.3, b - lt + .15, zf - .2, h - .05, h + 1.0, empena=False); z = zf - .08
    L = [(-2.05, 0), (-1.7, .3), (-1.25, .28), (-.95, .75), (-.5, 1.15), (0, 1.3), (.5, 1.15), (.95, .75), (1.25, .28), (1.7, .3), (2.05, 0)]      # frontao recortado
    for (p, u), (r, v) in zip(L, L[1:]):
        face(F, BRANCO, [(m + p, h + u, z + .04), (m + r, h + v, z + .04), (m + r, h - .1, z + .04), (m + p, h - .1, z + .04)], V.LUZ, (0, 0, 1)); V.f(F, V.PED, [(m + p, h + u + .16, z + .16), (m + r, h + v + .16, z + .16), (m + r, h + v - .02, z + .16), (m + p, h + u - .02, z + .16)], [(20, 20), (60, 20), (60, 60), (20, 60)], V.LUZ, (0, 0, 1)); V.f(F, V.PED, [(m + p, h + u + .16, z - .1), (m + r, h + v + .16, z - .1), (m + r, h + v + .16, z + .16), (m + p, h + u + .16, z + .16)], [(20, 20), (60, 20), (60, 60), (20, 60)], (0, 1, .3), (0, 1, 0))
    V.moldura(F, a + lt, b - lt, z, h - .2, h, .13); F.vao(PVERDE, m - .6, m + .6, z, 0, 1.45); V.anel(F, m, 1.35, .68, .42, .15, z, .15, 0, 180, 8); PE.jan(F, m - .5, m + .5, z, 2.0, 2.95); V.varanda(F, m - .8, m + .8, z, 1.95, .34); V.anel(F, m, h + .55, .24, .24, .09, z + .04, .1, 0, 360, 8)
    for s in (-1, 1): PE.jan(F, m + s * 1.5 - .36, m + s * 1.5 + .36, z, 1.9, 2.75); PE.jan(F, m + s * 1.5 - .3, m + s * 1.5 + .3, z, .6, 1.25)
    for u in (a, b - lt):
        c = u + lt / 2; F.bloco(CAL, u, zf - lt, u + lt, zf, ht, topo=False, acaba=False)
        for d in (0, lt - .28): F.parede(SILHAR, u + d, u + d + .28, zf + .06, 0, ht)
        for hh in (1.55, h - .2, ht - .05): V.moldura(F, u - .04, u + lt + .04, zf, hh, hh + .18, .13)
        PE.jan(F, c - .36, c + .36, zf, .5, 1.3); PE.jan(F, c - .36, c + .36, zf, 1.9, 2.75); F.vao(SINO, c - .42, c + .42, zf, ht - 1.15, ht - .2); F.tampo(TOPO, u, zf - lt, u + lt, zf, ht)
        V.torno(F, c, zf - lt / 2, [(.95, ht + .1), (.88, ht + .5), (.45, ht + .95), (.22, ht + 1.1), (.24, ht + 1.4), (.03, ht + 2.0)], V.PED, 9)
    V.sombra(F, a, zf - lt, b, zf + .1, .25, 1.0)
def grao_vasco(F, q):
    """Museu Grao Vasco, no antigo Paco dos Tres Escaloes: casarao de granito, austero, com filas de janelas iguais e brasao."""
    x, zf, w = dentro(q); a, b = x + .15, x + w - .15; m = x + w / 2; h = 3.9; F.caixa(a, zf - 4.6, b, zf, h, topo=False); F.telhado_ew(a - .12, zf - 4.7, b + .12, zf + .14, h, h + 1.0)
    for hh in (1.75, h - .18): V.moldura(F, a, b, zf, hh, hh + .18, .13)
    for s in (-1, 1):
        for k in range(3): u = m + s * (1.5 + 1.25 * k); PE.jan(F, u - .4, u + .4, zf, .65, 1.45); PE.jan(F, u - .44, u + .44, zf, 2.2, 3.3); V.moldura(F, u - .6, u + .6, zf, 3.34, 3.46, .1)
        for d in (.02, .3): V.bloco3(F, SILHAR, (a if s < 0 else b) - .15 + (d if s < 0 else -d), (a if s < 0 else b) + .15 + (d if s < 0 else -d), zf, zf + .1, 0, h - .2)
    V.porta_casa(F, m, zf); V.anel(F, m, 1.55, .78, .3, .14, zf, .15, 0, 180, 8); PE.jan(F, m - .42, m + .42, zf, 2.2, 3.1); V.anel(F, m, 3.45, .2, .24, .09, zf, .16, 0, 360, 8)
    for s in (-1, 1): F.sul(V.COR, m + s * .95 - .16, m + s * .95 + .16, zf + .12, 1.9, 3.3, uv=T(VERM)); F.sul(V.COR, m + s * .95 - .16, m + s * .95 + .16, zf + .13, 2.5, 2.7, uv=T(AMAR))      # panos do museu
    V.sombra(F, a, zf - 4.6, b, zf + .1, .28, .9)
def camara(F, q): ED.solar(F, q, CAL, frontao=True, relogio=True)
def painel(F, x, y):
    """parede do Rossio com o grande painel de azulejos das gentes da Beira (17 mosaicos)."""
    n = 17; F.caixa(x + .1, y + .35, x + n - .1, y + .75, 1.9); z = y + .78
    for k in range(4):
        a = x + .52 + 4.05 * k; F.sul(AZUL, a, a + 3.76, z, .35, 1.65)
        for p, h in ((.5, .55), (1.1, .68), (1.9, .6), (2.6, .72), (3.3, .55)): F.sul(V.COR, a + p - .17, a + p + .17, z + .02, .48, .48 + h, uv=T(AZ)); F.sul(V.COR, a + p - .1, a + p + .1, z + .03, .48 + h, .68 + h, uv=T(AZ))
    for k in range(5): u = x + .1 + 4.05 * k; F.caixa(u, y + .25, u + .38, y + .86, 2.1); F.piramide(u + .02, y + .28, u + .36, y + .84, 2.1, 2.5)
    V.moldura(F, x + .1, x + n - .1, y + .75, 1.72, 1.9, .12); V.sombra(F, x + .1, y + .3, x + n - .1, y + .8, .15, .5)
def roda(F, x, y):
    """roda gigante da Feira de Sao Mateus: dois aros de ferro, raios e cabinas as cores."""
    m, c, r = x + 2.5, 3.75, 2.9; z = y + .95
    for s in (-1, 1):                                                       # cavaletes
        for zz in (z - .55, z + .45):
            q = [(m + s * 1.5, 0, zz), (m + s * 1.75, 0, zz), (m + .1 * s, c, zz), (m - .1 * s, c, zz)]; face(F, AZ, q if s < 0 else q[::-1], V.LUZ, (0, 0, 1))
        cx(F, AZ, m + s * 1.62 - .25, z - .8, m + s * 1.62 + .25, z + .75, .14)
    for zz, cor in ((z - .3, MENTA), (z + .25, BRANCO)):
        n = 16; A = [2 * math.pi * k / n for k in range(n + 1)]
        for t, u in zip(A, A[1:]): p = lambda k, R: (m + R * math.cos(k), c + R * math.sin(k), zz); face(F, cor, [p(t, r), p(u, r), p(u, r - .16), p(t, r - .16)], V.LUZ, (0, 0, 1))
        for k in range(0, n, 2): t = A[k]; d = .05; e = (-math.sin(t) * d, math.cos(t) * d); face(F, cor, [(m + e[0], c + e[1], zz), (m + r * math.cos(t) + e[0], c + r * math.sin(t) + e[1], zz), (m + r * math.cos(t) - e[0], c + r * math.sin(t) - e[1], zz), (m - e[0], c - e[1], zz)], V.LUZ, (0, 0, 1))
    V.torno(F, m, z, [(.01, c - .2), (.24, c - .14), (.24, c + .14), (.01, c + .2)], V.COR, 8, P(VERM), tras=True)
    for k in range(8):
        t = math.pi * k / 4; X, H = m + r * math.cos(t), c + r * math.sin(t) - .2; cor = (VERM, AMAR, AZ, VERDE)[k % 4]
        if H - .5 < .1: H = .62
        cx(F, cor, X - .36, z - .34, X + .36, z + .36, .32, base=H - .5); cx(F, cor, X - .42, z - .4, X + .42, z + .42, .1, base=H + .12); [cx(F, BRANCO, X + s * .31 - .04, z + .28, X + s * .31 + .04, z + .34, .32, base=H - .2) for s in (-1, 1)]
    V.sombra(F, x + .6, y + .4, x + 4.4, y + 1.5, .3, .6)
def tenda(c):
    """barraca da feira: balcao de madeira e toldo as riscas, com luzes."""
    def f(F, x, y):
        a, b, z0, z = x + .1, x + 2.9, y + .15, y + 1.1; cx(F, MADE, a, z - .25, b, z, .8); cx(F, CREM, a - .05, z - .32, b + .05, z + .08, .09, base=.8); F.sul(V.COR, a, b, z0 + .1, .8, 1.9, uv=T(MAD))
        for u in (a, b - .1): cx(F, BRANCO, u, z - .1, u + .1, z, 1.1, base=.85); cx(F, BRANCO, u, z0, u + .1, z0 + .1, 2.3)
        n = 7
        for k in range(n):
            p, r = a - .12 + (b - a + .24) * k / n, a - .12 + (b - a + .24) * (k + 1) / n; w = BRANCO if k % 2 else c; face(F, w, [(p, 2.45, z0), (r, 2.45, z0), (r, 1.95, z + .28), (p, 1.95, z + .28)], (0, .95, .4), (0, 1, .4)); F.sul(V.COR, p, r, z + .28, 1.75, 1.95, uv=T(w))
        for k in range(4): V.torno(F, a + .45 + .62 * k, z - .12, [(.13, .89), (.16, 1.0), (.03, 1.12)], V.COR, 6, P((AMAR, VERM, CREM, ROSA_)[(k + c) % 4]))
        V.sombra(F, a, z0, b, z + .1, .2, .5)
    f.__name__ = 'tenda'; return f
def viriato(F, x, y):
    """Viriato: o chefe lusitano em bronze, de saiote, elmo, escudo redondo e lanca ao alto, em cima de um pedestal de granito entre penedos (3 x 2 mosaicos)."""
    m, cz = x + 1.5, y + 1.0; rocha, R3.ROCHA = R3.ROCHA, V.ROC; E_, C_ = MADE, MAD                    # bronze escuro e bronze claro
    for a, b, r, s, h, k in ((-1.0, .35, .55, .5, .6, 2), (1.0, .4, .5, .45, .5, 4), (-.75, -.3, .6, .5, .8, 1), (.85, -.25, .55, .5, .75, 3)): R3.fraga(F, m + a, cz + b, r, s, h, k, n=7)
    R3.ROCHA = rocha; F.caixa(m - .85, cz - .55, m + .85, cz + .7, .25); F.caixa(m - .68, cz - .45, m + .68, cz + .55, .8, base=.25); F.caixa(m - .78, cz - .5, m + .78, cz + .62, .14, base=1.05); F.sul(V.COR, m - .4, m + .4, cz + .57, .5, .85, uv=T(PRETO)); F.sul(V.COR, m - .32, m + .32, cz + .58, .62, .72, uv=T(AMAR)); b0 = 1.19; z = cz + .05
    for s in (-1, 1):
        V.torno(F, m + s * .24, z + (.12 if s > 0 else -.05), [(.17, b0), (.15, b0 + .12), (.13, b0 + .2), (.16, b0 + .55), (.17, b0 + .85)], V.COR, 7, P(E_)); cx(F, E_, m + s * .24 - .16, z + (.12 if s > 0 else -.05), m + s * .24 + .16, z + .42, .14, base=b0)
    V.torno(F, m, z, [(.52, b0 + .72), (.44, b0 + .95), (.33, b0 + 1.2)], V.COR, 9, P(C_)); V.torno(F, m, z, [(.35, b0 + 1.18), (.35, b0 + 1.3)], V.COR, 9, P(E_))              # saiote e cinto
    V.torno(F, m, z, [(.33, b0 + 1.3), (.42, b0 + 1.6), (.46, b0 + 1.9), (.2, b0 + 2.06)], V.COR, 9, P(C_)); [V.torno(F, m + s * .46, z, [(.05, b0 + 1.62), (.2, b0 + 1.72), (.2, b0 + 1.9), (.06, b0 + 2.02)], V.COR, 7, P(E_)) for s in (-1, 1)]
    V.torno(F, m, z + .03, [(.15, b0 + 2.0), (.27, b0 + 2.14), (.3, b0 + 2.34), (.27, b0 + 2.5)], V.COR, 9, P(CREM)); cx(F, E_, m - .2, z + .24, m + .2, z + .36, .17, base=b0 + 2.06)                   # cara e barba
    for s in (-1, 1): cx(F, PRETO, m + s * .12 - .045, z + .3, m + s * .12 + .045, z + .36, .1, base=b0 + 2.3)
    V.torno(F, m, z + .01, [(.33, b0 + 2.44), (.33, b0 + 2.56), (.22, b0 + 2.78), (.03, b0 + 2.88)], V.COR, 9, P(E_)); cx(F, VERM, m - .05, z - .28, m + .05, z + .2, .26, base=b0 + 2.76)                  # elmo com crista
    cx(F, C_, m + .5, z - .1, m + .74, z + .14, .55, base=b0 + 1.35); cx(F, CREM, m + .62, z + .02, m + .86, z + .26, .2, base=b0 + 1.3); cx(F, E_, m + .7, z + .1, m + .78, z + .18, 3.3, base=b0 + .05)                       # braco e lanca
    V.torno(F, m + .74, z + .14, [(.03, b0 + 3.3), (.13, b0 + 3.42), (.02, b0 + 3.8)], V.COR, 5, P(SALS))
    c, h, n = m - .62, b0 + 1.35, 12                                          # escudo redondo, com aro e bossa
    for R0, R1, cor, zz in ((.0, .5, VERM, .36), (.4, .52, AMAR, .39), (.0, .17, AMAR, .44)):
        for k in range(n): t, u = 2 * math.pi * k / n, 2 * math.pi * (k + 1) / n; p = lambda a, R: (c + R * math.cos(a), h + R * math.sin(a), z + zz); face(F, cor, [p(t, R1), p(u, R1), p(u, R0), p(t, R0)], (math.cos(t) * .3, .5, .8), (0, 0, 1))
    V.sombra(F, x + .3, y + .3, x + 2.7, y + 1.8, .25, 1.0)
def termas_sul(F, q):
    """Termas de Sao Pedro do Sul: balneario rosado com arcaria branca e, ao lado da porta, os tanques romanos a fumegar."""
    x, zf, w = dentro(q); a, b = x + .2, x + w - .2; m = x + w / 2; h = 2.7; VR.corpo(F, SALMAO, a, b, zf - 3.4, zf, h)
    F.bloco(CAL, m - 1.3, zf - .9, m + 1.3, zf + .05, h + .3, topo=False); F.empena_sul(m - 1.5, m + 1.5, zf + .1, h + .3, h + 1.15); V.moldura(F, m - 1.4, m + 1.4, zf + .05, h + .1, h + .3, .13); V.anel(F, m, h + .62, .2, .2, .08, zf + .1, .08, 0, 360, 8)
    for s in (-1, 1):
        for k in range(2): u = m + s * (2.0 + 1.3 * k); F.sul(V.COR, u - .42, u + .42, zf + .04, .35, 1.55, uv=T(VIDRO)); V.anel(F, u, 1.55, .42, .4, .14, zf, .12, 0, 180, 7); [V.bloco3(F, 3, u + d * .5 - .07, u + d * .5 + .07, zf, zf + .14, .3, 1.55, lados=False) for d in (-1, 1)]; [face(F, VIDRO, [(u, 1.55, zf + .04), (u + .42 * math.cos(t), 1.55 + .4 * math.sin(t), zf + .04), (u + .42 * math.cos(t + .6), 1.55 + .4 * math.sin(t + .6), zf + .04), (u, 1.55, zf + .04)], V.LUZ, (0, 0, 1)) for t in (0, .6, 1.2, 1.8, 2.4)]
    V.porta_casa(F, m, zf + .05); F.sul(AZUL, m - 1.1, m + 1.1, zf + .08, 1.95, 2.35); V.sombra(F, a, zf - 3.4, b, zf + .1, .25, .8)
def tanque(F, x, y):
    """tanque romano de agua quente, com colunas partidas e vapor."""
    F.caixa(x + .05, y + .1, x + 2.95, y + .4, .5); F.caixa(x + .05, y + 1.6, x + 2.95, y + 1.9, .4); F.caixa(x + .05, y + .1, x + .35, y + 1.9, .5); F.caixa(x + 2.65, y + .1, x + 2.95, y + 1.9, .5); F.agua(x + .35, y + .4, x + 2.65, y + 1.6, .28)
    for u, h in ((.35, 1.9), (1.5, 1.1), (2.65, 1.6)): V.torno(F, x + u, y + .25, [(.24, .5), (.17, .62), (.16, .5 + h), (.2, .55 + h)], V.PED, 7, topo=V.LAJE)
    for u, v, r in ((.9, .85, .2), (1.55, 1.15, .24), (2.15, .8, .18)): V.anel(F, x + u, 0, r, r, .05, y, 0) if False else [cx(F, SALS, x + u - r * q, y + v + .09 * d, x + u + r * q, y + v + .09 * d + .035, .012, base=.285) for d, q in ((-1, .6), (0, 1), (1, .6))]      # a agua a borbulhar
    V.sombra(F, x, y + .1, x + 3, y + 1.9, .1, .4)
def ponte_comboio(F, x0, x1, z0, z1, h=.07):
    """antiga ponte do comboio do Vouga, hoje ecopista: soalho de madeira entre duas vigas de ferro, em pilares de granito. Corre de oeste para leste."""
    n = (x1 - x0) // 2
    for z, alt in ((z0 + .04, 1.5), (z1 - .04, .75)):
        for hh, e in ((h, .12), (alt, .1)): cx(F, VERDE, x0, z - .07, x1, z + .07, e, base=hh)
        for k in range(n + 1): cx(F, VERDE, x0 + 2 * k - .08, z - .1, x0 + 2 * k + .08, z + .1, alt + .05, base=h)
        for k in range(n):
            a, b = (h + .1, alt) if k % 2 else (alt, h + .1); X = x0 + 2 * k; face(F, VERDE, [(X, a + .1, z + .05), (X + 2, b + .1, z + .05), (X + 2, b - .05, z + .05), (X, a - .05, z + .05)], (0, .5, .8), (0, 0, 1))
    for x in (x0 + 2.6, x1 - 2.6): F.caixa(x - .5, z0 - .5, x + .5, z1 + .5, 1.0, base=-.95)
def talude(F, a, b, a1, b1, h=1.0):
    """muralha de terra da Cava de Viriato: lombo de relva de arestas redondas, com uma fiada de pedras no topo; desenha-se no chao."""
    M = 'grass01'; pr = ((0, .02), (.16, h * .5), (.36, h * .86), (.62, h))
    def q(pts, n): F.junta(M, n, [(F.X(x), F.Y(y), F.Z(z), int((x - a) * 512), int((z - b) * 512 - y * 300)) for x, y, z in pts], (0, 1, .1))
    for (d0, h0), (d1, h1) in zip(pr, pr[1:]):
        k = (h1 - h0) / (d1 - d0); c = 1 / (1 + k * k) ** .5; v, w = int(500 * c), int(500 * k * c)
        q([(a + d1, h1, b1 - d1), (a1 - d1, h1, b1 - d1), (a1 - d0, h0, b1 - d0), (a + d0, h0, b1 - d0)], (0, v, w)); q([(a1 - d1, h1, b + d1), (a1 - d0, h0, b + d0), (a1 - d0, h0, b1 - d0), (a1 - d1, h1, b1 - d1)], (w, v, 0)); q([(a + d0, h0, b + d0), (a + d1, h1, b + d1), (a + d1, h1, b1 - d1), (a + d0, h0, b1 - d0)], (-w, v, 0))
    d = pr[-1][0]; q([(a + d, h, b + d), (a1 - d, h, b + d), (a1 - d, h, b1 - d), (a + d, h, b1 - d)], (0, 511, 0)); L = max(a1 - a, b1 - b)
    for k in range(1, int(L), 1):
        x, z = (a + k, (b + b1) / 2) if a1 - a >= b1 - b else ((a + a1) / 2, b + k)
        if a + d < x < a1 - d + .01 and b + d < z < b1 - d + .01: R3.fraga(F, x, z, .24, .18, .2 + .1 * (k % 2), k % 5, base=h - .05, n=5)
def penedo(k):
    """penedo solto com uma pedra pequena ao lado (modelo a parte, para nao pesar no chao)."""
    def f(F, x, y):
        r, R3.ROCHA = R3.ROCHA, V.ROC; R3.fraga(F, x + .5, y + .55, .52, .44, .6 + .25 * k, k, n=6); R3.fraga(F, x + .88, y + .78, .28, .22, .3, k + 1, n=5); R3.ROCHA = r; V.sombra(F, x + .1, y + .2, x + .9, y + .9, .12, .3)
    return f
