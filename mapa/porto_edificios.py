"""Edificios do Porto e de Gaia, desenhos nossos inspirados nos sitios reais. Poucos poligonos cada um: a cidade e a maior do jogo e o conjunto tem de caber na memoria."""
import math
import rota3_jogo as R3, volume as V, braga_jogo as BR, vreal_jogo as VR, edificios as ED
from formas import G as GRANITO, D as TOPO
from braga_jogo import CAL, SALMAO, CREME, SILHAR, JN, JCASA, SINO, ROSA, ARCO, PVERM, PVERDE, PMAD, RELOGIO, AZUL
COBRE, FERRO, AMAR, ARDO = (264, 376, 264, 344), (392, 504, 264, 344), (264, 376, 392, 472), (392, 504, 392, 472); VERM, BRAN, NEGRO, CIN = (20, 100, 150, 220), (8, 60, 8, 60), (160, 240, 170, 240), (150, 210, 30, 90); MAD = (60, 180, 80, 210)
pts = lambda r: [(r[0], r[2]), (r[1], r[2]), (r[1], r[3]), (r[0], r[3])]
frente = lambda q: (q['x'], q['y'] + q['h'] + .15, q['w'])
def jan(F, u0, u1, z, h0, h1, vidro=None):
    """janela leve: aro claro, vidro, pinazio e peitoril saido (5 faces). Para as filas; as janelas principais usam F.vao."""
    k = .09; F.sul(V.MET, u0, u1, z + .03, h0, h1, uv=CIN); F.sul(V.MET, u0 + k, u1 - k, z + .05, h0 + k, h1 - k, uv=vidro or FERRO); m = (u0 + u1) / 2; F.sul(V.MET, m - .035, m + .035, z + .07, h0 + k, h1 - k, uv=BRAN)
    F.sul(V.MET, u0 - .06, u1 + .06, z + .14, h0 - .1, h0 + .01, uv=BRAN); F.tampo(V.MET, u0 - .06, z, u1 + .06, z + .14, h0 + .01, uv=BRAN)
def janelas(F, us, zf, filas, d=JN, w=.92):
    for u in us:
        for h0, h1 in filas: jan(F, u, u + w, zf, h0, h1)
def corpo(F, faixa, a, b, z0, zf, h, cume=.8, plano=None):
    """caixa de paredes com telhado de duas aguas, ou terraco (plano = cor)."""
    if faixa is None: F.caixa(a, z0, b, zf, h, topo=False)
    else:
        F.bloco(faixa, a, z0, b, zf, h, topo=False, acaba=True)
        for u in (a, b - .28): F.parede(SILHAR, u, u + .28, zf + .05, 0, h)
    if plano:                                                                # telhado de ardosia (ou zinco) de quatro aguas, baixo, com cumeeira clara
        F.caixa_de(V.MET, plano, a - .06, z0 - .06, b + .06, zf + .06, .14, base=h - .02); g, t = h + .12, h + 1.0; m = (z0 + zf) / 2 - .2; c = (zf - z0) / 2; p = pts(plano)
        V.f(F, V.MET, [(a + c, t, m), (b - c, t, m), (b, g, zf), (a, g, zf)], p, (0, .75, .65), (0, .7, .7)); V.f(F, V.MET, [(a, g, z0), (b, g, z0), (b - c, t, m), (a + c, t, m)], p, (0, .95, -.3), (0, 1, -.3))
        V.f(F, V.MET, [(a, g, z0), (a + c, t, m), (a + c, t, m), (a, g, zf)], p, (-.75, .65, .1), (-.7, .7, 0)); V.f(F, V.MET, [(b - c, t, m), (b, g, z0), (b, g, zf), (b, g, zf)], p, (.75, .65, .1), (.7, .7, 0))
        F.caixa_de(V.MET, CIN, a + c, m - .06, b - c, m + .06, .08, base=t - .03)
        for k in range(1, 6):                                                # fiadas da ardosia
            q = k / 6; z, y, d = zf + (m - zf) * q, g + (t - g) * q, c * q; V.f(F, V.MET, [(a + d, y + .05, z), (b - d, y + .05, z), (b - d, y + .01, z + .07), (a + d, y + .01, z + .07)], pts(NEGRO if plano == ARDO else ARDO), (0, .7, .7), (0, .7, .7))
    else: F.telhado_ew(a - .08, z0 - .08, b + .08, zf + .1, h, h + cume)
    V.moldura(F, a, b, zf + .02, h - .22, h, .12)
def cupula(F, cx, cz, r, h, alt=1.0, cor=COBRE, n=9, lant=True):
    V.torno(F, cx, cz, [(r * 1.08, h), (r, h + .12), (r * .9, h + alt * .5), (r * .5, h + alt * .9), (.08, h + alt * 1.05)], V.MET, n, pts(cor))
    if lant: V.torno(F, cx, cz, [(.14, h + alt), (.12, h + alt + .35), (.02, h + alt + .7)], V.MET, 6, pts(BRAN))
def porta_jogo(F, m, zf): V.porta_casa(F, m, zf)
def camara_porto(F, q):
    """Camara do Porto: palacio de granito ao cimo da avenida, com a torre do relogio de setenta metros ao meio."""
    x, zf, w = frente(q); m = x + w / 2; a, b = x + .3, x + w - .3; corpo(F, None, a, b, zf - 4.4, zf, 3.4, plano=ARDO)
    janelas(F, [a + .45 + 1.14 * k for k in range(4)] + [b - 1.37 - 1.14 * k for k in range(4)], zf, ((.35, 1.4), (1.75, 2.9))); V.moldura(F, a, b, zf + .02, 1.5, 1.64, .08)
    for u in (a + .1, b - 1.3): F.caixa(u, zf - 1.3, u + 1.2, zf + .1, .55, base=3.4); F.piramide(u + .1, zf - 1.2, u + 1.1, zf, 3.95, 4.6)
    F.caixa(m - 2.0, zf - 3, m + 2.0, zf + .3, 4.2); zc = zf + .3
    for u in (m - 1.6, m + .7): jan(F, u, u + .92, zc, 1.75, 2.9)
    F.vao(PMAD, m - .75, m + .75, zc, 0, 1.6); V.anel(F, m, 1.05, .82, .62, .13, zc, .14); jan(F, m - .5, m + .5, zc, 1.78, 2.95)
    F.caixa(m - 1.25, zf - 2.2, m + 1.25, zf + .15, 4.3, base=4.2); zt = zf + .15; jan(F, m - .5, m + .5, zt, 4.5, 5.6); F.vao(RELOGIO, m - .62, m + .62, zt + .02, 5.75, 6.95); V.moldura(F, m - 1.25, m + 1.25, zt, 7.05, 7.2, .1); F.vao(SINO, m - .55, m + .55, zt, 7.25, 8.4)
    F.caixa(m - 1.4, zf - 2.35, m + 1.4, zf + .3, .2, base=8.5); F.caixa(m - .8, zf - 1.8, m + .8, zf - .25, .8, base=8.7); F.piramide(m - .75, zf - 1.75, m + .75, zf - .3, 9.5, 11.0)
    V.sombra(F, a, zf - 4.4, b, zf + .3, .3, 1.0)
def clerigos(F, q):
    """Clerigos: a igreja barroca, estreita, e a torre altissima em andares que vao encolhendo."""
    x, zf, w = frente(q); a, b = x + .2, x + 3.9; m = (a + b) / 2; F.caixa(a, zf - 5, b, zf, 3.3, topo=False); F.telhado_ns(a - .08, zf - 5.1, b + .08, zf - .1, 3.3, 4.3, empena=False); F.empena_sul(a - .02, b + .02, zf + .03, 3.3, 4.5)
    F.vao(PVERM, m - .6, m + .6, zf, 0, 1.55); V.moldura(F, m - .9, m + .9, zf, 1.6, 1.76, .18); F.empena_sul(m - .8, m + .8, zf + .12, 1.76, 2.2); jan(F, m - .48, m + .48, zf, 2.05, 3.15)
    for u in (a + .1, b - .1): V.bloco3(F, SILHAR, u - .16, u + .16, zf, zf + .16, 0, 3.2); F.urna(u, zf - .1, 3.35)
    V.moldura(F, a, b, zf, 3.1, 3.32, .15); c, z = x + 5.45, zf - 1.35; y = 0
    for r, h, d in ((1.25, 2.6, 'p'), (1.14, 2.3, 'j'), (1.06, 2.2, 's'), (.86, 1.5, 'r'), (.66, 1.2, 's')):
        F.caixa(c - r, z - r, c + r, z + r, h, base=y); zt = z + r; k = min(.55, r * .62)
        if d == 'p': F.vao(PMAD, c - .55, c + .55, zt, 0, 1.45); jan(F, c - .4, c + .4, zt, 1.65, 2.35)
        elif d == 'j': jan(F, c - k, c + k, zt, y + .5, y + 1.75)
        elif d == 's': jan(F, c - k, c + k, zt, y + .2, y + min(h - .2, 1.6), NEGRO)
        else: F.vao(RELOGIO, c - .45, c + .45, zt, y + .3, y + 1.2)
        V.moldura(F, c - r - .02, c + r + .02, zt, y + h - .12, y + h + .08, .13); y += h
        if d == 'j': [F.piramide(c + s * r - .13, zt - .2, c + s * r + .13, zt + .06, y + .05, y + .6) for s in (-1, 1)]
    V.torno(F, c, z, [(.62, y), (.42, y + .5), (.12, y + 1.0), (.02, y + 1.7)], V.PED, 7); V.sombra(F, a, zf - 5, b, zf + .1, .2, .5); V.sombra(F, c - 1.25, z - 1.25, c + 1.25, z + 1.3, .3, 1.5)
def lello(F, q):
    """Livraria Lello: fachada branca neogotica com um arco enorme e janelas altas com pinaculos. Entra-se."""
    x, z0, w = frente(q); zf = z0 - .97; m = x + w / 2; a, b = x + .3, x + w - .3; F.bloco(CAL, a, zf - 3.4, b, zf, 3.9, topo=False, acaba=True); F.telhado_ew(a - .05, zf - 3.4, b + .05, zf - .25, 3.8, 4.5)
    V.porta_casa(F, m, zf)
    for u in (m - 1.65, m + .8): jan(F, u, u + .85, zf, .3, 1.55)
    V.anel(F, m, 1.2, 1.75, .85, .14, zf, .14, 0, 180, 10); V.moldura(F, a, b, zf, 2.12, 2.26, .1)
    for u in (m - 1.55, m - .5, m + .55): F.vao(ARCO, u, u + 1.0, zf, 2.34, 3.7)
    V.moldura(F, a, b, zf, 3.82, 4.02, .14)
    for u in (a + .12, m - 1.0, m + 1.0, b - .12): F.piramide(u - .15, zf - .22, u + .15, zf + .08, 4.02, 4.8 if abs(u - m) > 1.2 else 4.5)
    F.empena_sul(m - .9, m + .9, zf + .06, 4.02, 4.7); V.sombra(F, a, zf - 3.4, b, zf + .1, .22, .8)
def igreja_azul(F, q):
    """Igreja do Carmo: a frente de granito e, colada a ela, a igreja das Carmelitas; entre as duas, uma casa com um metro de largura. Ao lado, o painel de azulejo."""
    x, zf, w = frente(q); k = 0
    for a, b, h, tor in ((x + .15, x + 3.75, 3.5, 1), (x + 4.65, x + 7.0, 3.3, 0)):
        m = (a + b) / 2; F.caixa(a, zf - 5, b, zf, h, topo=False); F.telhado_ns(a - .06, zf - 5.1, b + .06, zf - .1, h, h + .95, empena=False); F.empena_sul(a - .02, b + .02, zf + .03, h, h + 1.1); V.moldura(F, a, b, zf, h - .22, h, .13); F.vao(PMAD, m - .55, m + .55, zf, 0, 1.5); V.moldura(F, m - .8, m + .8, zf, 1.54, 1.7, .16); jan(F, m - .48, m + .48, zf, 1.95, 3.1)
        for u in (a + .1, b - .1): V.bloco3(F, SILHAR, u - .14, u + .14, zf, zf + .14, 0, h - .2); F.urna(u, zf - .1, h)
    F.bloco(CREME, x + 3.78, zf - 3, x + 4.62, zf - .1, 2.9, acaba=True); F.vao(PVERDE, x + 3.88, x + 4.52, zf - .1, 0, 1.2); jan(F, x + 3.9, x + 4.5, zf - .1, 1.7, 2.4)
    a, b = x + 7.0, x + 8.85; F.caixa(a, zf - 4.2, b, zf - .15, 2.9); F.sul(AZUL, a + .15, b - .12, zf - .1, .35, 2.6); V.moldura(F, a, b, zf - .12, 2.68, 2.86, .1); V.sombra(F, x + .15, zf - 5, b, zf + .1, .25, .8)
def almas(F, q):
    """Capela das Almas: azulejo azul de alto a baixo e duas sineiras pequenas."""
    x, zf, w = frente(q); a, b = x + .3, x + w - .3; m = x + w / 2; F.bloco(CAL, a, zf - 5, b, zf, 2.9, topo=False); F.telhado_ns(a - .06, zf - 5.1, b + .06, zf - .1, 2.9, 4.0, empena=False); F.sul(AZUL, a + .3, b - .3, zf + .04, .3, 2.75); F.empena_sul(a + 1.2, b - 1.2, zf + .05, 2.95, 3.9)
    for u in (a, b - .3): F.parede(SILHAR, u, u + .3, zf + .06, 0, 2.9)
    F.parede(SILHAR, a + .3, b - .3, zf + .06, 0, .3); F.vao(PMAD, m - .65, m + .65, zf + .06, 0, 1.55); V.moldura(F, m - .9, m + .9, zf + .06, 1.58, 1.74, .14); F.vao(ROSA, m - .45, m + .45, zf + .06, 1.9, 2.75); V.moldura(F, a, b, zf + .04, 2.76, 2.95, .14)
    for u in (a + 1.0, b - 1.95): jan(F, u, u + .95, zf + .06, 1.1, 2.4)
    for u in (a + .05, b - 1.25): F.bloco(CAL, u, zf - 1.2, u + 1.2, zf + .02, 1.3, base=2.95, acaba=True); jan(F, u + .2, u + 1.0, zf + .04, 3.15, 4.05, NEGRO); F.piramide(u + .05, zf - 1.15, u + 1.15, zf - .05, 4.25, 5.1)
    V.sombra(F, a, zf - 5, b, zf + .1, .22, .75)
def cristal(F, q):
    """Palacio de Cristal: pavilhao redondo com uma cupula enorme de cobre, aos gomos, e claraboias."""
    x, zf, w = frente(q); cx, cz, r = x + w / 2, zf - 3.9, 3.95; V.torno(F, cx, cz, [(r + .5, 0), (r + .5, 1.5)], V.MET, 18, pts(BRAN)); V.torno(F, cx, cz, [(r + .72, 1.45), (r + .72, 1.68), (r + .1, 1.9)], V.PED, 18)
    V.torno(F, cx, cz, [(r + .1, 1.85), (r * .93, 2.9), (r * .72, 3.8), (r * .4, 4.45), (.5, 4.7)], V.MET, 18, pts(COBRE)); V.torno(F, cx, cz, [(.62, 4.65), (.6, 5.1), (.7, 5.15), (.1, 5.6)], V.MET, 8, pts(BRAN))
    for i in range(7):
        t = math.pi * (i + .5) / 7; c, s = math.cos(t), math.sin(t)
        if s < .3: continue
        u, z = cx + (r + .52) * c, cz + (r + .52) * s; F.sul(V.MET, u - .3, u + .3, z + .06, .5, 1.25, uv=FERRO)
    for i in range(18):                                                      # nervuras da cupula
        t = 2 * math.pi * i / 18
        if math.sin(t) < -.45: continue
        P = [(cx + R_ * math.cos(t), h, cz + R_ * math.sin(t)) for R_, h in ((r + .12, 1.92), (r * .95, 2.95), (r * .74, 3.86), (r * .41, 4.5))]
        for p, o in zip(P, P[1:]): dx, dz = -math.sin(t) * .05, math.cos(t) * .05; V.f(F, V.MET, [(o[0] - dx, o[1], o[2] - dz), (o[0] + dx, o[1], o[2] + dz), (p[0] + dx, p[1], p[2] + dz), (p[0] - dx, p[1], p[2] - dz)], pts(BRAN), (0, .8, .5), (math.cos(t), .8, math.sin(t)))
    F.caixa(cx - 1.4, cz + r - .6, cx + 1.4, zf + .1, 1.9); F.vao(PMAD, cx - .8, cx + .8, zf + .1, 0, 1.5); F.empena_sul(cx - 1.5, cx + 1.5, zf + .12, 1.9, 2.6); V.sombra(F, cx - r, cz - r + 1, cx + r, zf, .2, 1.2)
def musica(F, q):
    """Casa da Musica: um bloco branco facetado, de esquinas cortadas, com um janelao em cima e outro ao lado."""
    x, zf, w = frente(q); m = x + w / 2; Z = zf - 1.0; P = {'a': (m - 2.6, 0, Z), 'b': (m + 2.9, 0, Z), 'c': (m - 4.7, 2.3, Z - .4), 'd': (m + 4.6, 1.9, Z - .3), 'e': (m - 3.6, 4.7, Z - 1.1), 'f': (m + 3.4, 4.4, Z - 1.2), 'g': (m - 3.2, 4.8, Z - 4.4), 'h': (m + 3.0, 4.5, Z - 4.4), 'i': (m - 4.6, 2.2, Z - 4.2), 'j': (m + 4.6, 2.0, Z - 4.2), 'k': (m + .4, 1.2, Z + .45)}
    def face(ks, n, cor=BRAN): V.f(F, V.MET, [P[k] for k in ks], pts(cor), n, n)
    CL = (150, 210, 8, 40)
    face('cekk', (-.35, .3, .9)); face('efkk', (0, .45, .9)); face('fdkk', (.4, .3, .85), CL); face('ckaa', (-.3, -.1, .95), CL); face('kbaa', (0, -.15, 1), CIN); face('kdbb', (.35, -.1, .95), CIN)
    face('geci', (-.9, .4, .1), CL); face('fhjd', (.9, .45, .1), CIN); face('ghfe', (0, 1, 0)); V.f(F, V.MET, [P['c'], P['a'], (m - 2.6, 0, Z - 4), P['i']], pts(CIN), (-1, -.2, 0), (-1, 0, 0)); V.f(F, V.MET, [P['d'], P['j'], (m + 2.9, 0, Z - 4), P['b']], pts(CIN), (1, -.2, 0), (1, 0, 0))
    J = lambda u, v: tuple(P['e'][i] * (1 - u) * (1 - v) + P['f'][i] * u * (1 - v) + P['k'][i] * v for i in range(3)); o = lambda p: (p[0], p[1] + .02, p[2] + .05); V.f(F, V.MET, [o(J(.12, .1)), o(J(.88, .1)), o(J(.72, .52)), o(J(.28, .52))], pts(FERRO), (0, .6, .8), (0, .3, 1))
    for u in (.31, .5, .69): a, b = o(o(J(u, .1))), o(o(J(.5 + (u - .5) * .58, .52))); V.f(F, V.MET, [(a[0] - .04, a[1], a[2]), (a[0] + .04, a[1], a[2]), (b[0] + .04, b[1], b[2]), (b[0] - .04, b[1], b[2])], pts(BRAN), V.LUZ, (0, .3, 1))
    for k in range(5): F.caixa(m - 1.1 - .12 * (4 - k), Z + .25, m + 1.1 + .12 * (4 - k), Z + 1.15 - .2 * k, .12, base=.12 * k)
    F.sul(V.MET, m - .75, m + .75, Z + .47, .55, 1.75, uv=NEGRO); V.sombra(F, m - 3.6, Z - 4, m + 3.8, Z + .2, .4, 1.6)
def bolhao(F, q):
    """Mercado do Bolhao: dois pisos de granito com arcos em baixo, janelas em cima e torreoes nos cantos. Entra-se."""
    x, z0, w = frente(q); zf = z0 - .97; m = x + w / 2; a, b = x + .2, x + w - .2; corpo(F, None, a, b, zf - 4.6, zf, 2.9, plano=CIN); V.moldura(F, a, b, zf, 1.46, 1.62, .1)
    for s in (-1, 1):
        for k in range(3): u = m + s * (2.35 + 1.22 * k); F.vao(ARCO, u - .5, u + .5, zf, 0, 1.35); jan(F, u - .46, u + .46, zf, 1.78, 2.55)
        c = m + s * (w / 2 - 1.0); F.caixa(c - .85, zf - 1.5, c + .85, zf + .16, 3.3); jan(F, c - .46, c + .46, zf + .16, .4, 1.4); jan(F, c - .46, c + .46, zf + .16, 1.85, 2.95); cupula(F, c, zf - .7, .82, 3.3, 1.0, ARDO, 7, lant=False)
    F.caixa(m - 1.6, zf - 1.2, m + 1.6, zf + .12, 3.4); zc = zf + .12; V.porta_casa(F, m, zc); jan(F, m - 1.35, m - .45, zc, 1.85, 2.9); jan(F, m + .45, m + 1.35, zc, 1.85, 2.9); F.vao(RELOGIO, m - .32, m + .32, zc, 2.1, 2.75); F.empena_sul(m - 1.7, m + 1.7, zc + .03, 3.4, 4.3); V.sombra(F, a, zf - 4.6, b, zf + .1, .25, .9)
def majestic(F, q):
    """Cafe Majestic: fachada estreita arte nova, de marmore creme, com um arco e grinaldas. Entra-se."""
    x, z0, w = frente(q); zf = z0 - .97; m = x + w / 2; a, b = x + .08, x + w - .08; F.bloco(CREME, a, zf - 3.2, b, zf, 3.0, acaba=True); V.porta_casa(F, m, zf)
    V.anel(F, m, 1.75, 1.02, .72, .13, zf, .16, 0, 180, 9)
    for u in (a + .14, b - .14): V.bloco3(F, SILHAR, u - .14, u + .14, zf, zf + .14, 0, 2.9); V.torno(F, u, zf + .05, [(.16, 2.9), (.2, 3.1), (.05, 3.4)], V.PED, 6)
    jan(F, m - .45, m + .45, zf, 1.95, 2.85); V.anel(F, m, 3.05, .75, .5, .16, zf - .06, .12, 0, 180, 7); F.caixa_de(V.MET, VERM, a + .1, zf + .1, b - .1, zf + .5, .06, base=1.66); V.sombra(F, a, zf - 3.2, b, zf + .1, .18, .6)
def dragao(F, q):
    """Estadio do Dragao: bancada oval, cobertura branca a flutuar em mastros e o relvado a ver-se por dentro."""
    x, zf, w = frente(q); cx, cz, A, B_ = x + w / 2, zf - 4.6, 7.1, 4.45; n = 20; P = lambda k, r, h: (cx + A * r * math.cos(2 * math.pi * k / n), h, cz + B_ * r * math.sin(2 * math.pi * k / n))
    def anel(r0, h0, r1, h1, cor, dentro=False, salta=lambda s: False, mat=None):
        for k in range(n):
            m = 2 * math.pi * (k + .5) / n
            if salta(math.sin(m)): continue
            d = -1 if dentro else 1; nm = (math.cos(m) * d * .8, .55, math.sin(m) * d * .8); V.f(F, mat or V.MET, [P(k, r1, h1), P(k + 1, r1, h1), P(k + 1, r0, h0), P(k, r0, h0)], pts(cor), nm, nm)
    anel(1, 0, 1, 1.15, CIN, salta=lambda s: s < -.3); anel(1, 1.15, 1.02, 2.5, FERRO, salta=lambda s: s < -.3); anel(.62, .3, .97, 2.45, FERRO, True, lambda s: s > .55); V.f(F, V.FOL if False else V.MOI, [P(12, .75, .12), P(18, .75, .12), P(2, .75, .12), P(8, .75, .12)], [(0, 0), (500, 0), (500, 300), (0, 300)], (0, 1, 0), (0, 1, 0))
    for k in range(-1, 2): F.tampo(V.MET, cx + k * 2.2 - .05, cz - 1.7, cx + k * 2.2 + .05, cz + 1.7, .16, uv=BRAN)
    anel(1.08, 2.75, .74, 3.1, BRAN); anel(1.08, 2.62, 1.08, 2.78, CIN, salta=lambda s: s < -.3)
    for k in range(0, n, 2):
        p = P(k + .5, 1.06, 0)
        if math.sin(2 * math.pi * (k + .5) / n) > -.35: V.torno(F, p[0], p[2], [(.1, 0), (.07, 3.5)], V.MET, 5, pts(BRAN))
    F.caixa_de(V.MET, FERRO, cx - 1.5, cz + B_ - .5, cx + 1.5, cz + B_ + .35, 1.7); F.vao(PMAD, cx - .75, cx + .75, cz + B_ + .36, 0, 1.4); V.sombra(F, cx - A * .7, cz - 1, cx + A * .8, cz + B_ + .2, .25, 1.4)
def se_porto(F, q):
    """Se do Porto: igreja-fortaleza, com ameias, duas torres macicas de cupula e a rosacea."""
    x, zf, w = frente(q); lt = 2.7; a, b = x + .2, x + w - .2; m = x + w / 2; h, ht = 3.4, 5.0; F.caixa(a + lt - .1, zf - 5.4, b - lt + .1, zf - .3, h); z = zf - .3
    F.vao(PMAD, m - .8, m + .8, z, 0, 1.6); V.moldura(F, m - 1.15, m + 1.15, z, 1.62, 1.8, .2); F.empena_sul(m - 1.05, m + 1.05, z + .16, 1.8, 2.3)
    for u in (m - 1.0, m + 1.0): V.bloco3(F, SILHAR, u - .12, u + .12, z, z + .2, 0, 1.62)
    V.anel(F, m, 2.85, .62, .62, .13, z, .12, 0, 360, 8); F.vao(ROSA, m - .5, m + .5, z, 2.35, 3.35); u = a + lt
    while u < b - lt - .3: V.ameia(F, u, u + .55, z - .3, z, h, .42); u += 1.1
    for u in (a, b - lt):
        c = u + lt / 2; F.caixa(u, zf - lt, u + lt, zf, ht)
        for d in (.12, lt - .12): V.bloco3(F, SILHAR, u + d - .2, u + d + .2, zf, zf + .22, 0, ht - .5)
        jan(F, c - .42, c + .42, zf, 1.4, 2.3); F.vao(SINO, c - .55, c + .55, zf, ht - 1.6, ht - .3); V.moldura(F, u, u + lt, zf, 2.7, 2.86, .1); V.moldura(F, u, u + lt, zf, ht - .1, ht + .1, .15); cupula(F, c, zf - lt / 2, .95, ht + .1, .9, COBRE, 7, lant=False)
        for d in (.2, lt - .2): F.piramide(u + d - .16, zf - .34, u + d + .16, zf - .02, ht + .1, ht + .75)
    V.sombra(F, a, zf - lt, b, zf + .1, .3, 1.1); V.sombra(F, a + lt, zf - 5.4, b - lt, zf - lt - .1, .1, .8)
def bolsa(F, q):
    """Palacio da Bolsa: neoclassico, de granito, com escadaria, colunas, frontao e torre do relogio."""
    x, zf, w = frente(q); m = x + w / 2; a, b = x + .25, x + w - .25; corpo(F, None, a, b, zf - 4.2, zf, 3.1, plano=ARDO); janelas(F, [a + .4 + 1.15 * k for k in range(3)] + [b - 1.32 - 1.15 * k for k in range(3)], zf, ((.35, 1.35), (1.65, 2.7))); V.moldura(F, a, b, zf, 1.44, 1.58, .08)
    F.caixa(m - 2.1, zf - 1.2, m + 2.1, zf + .1, 3.3, topo=False); zc = zf + .1; F.empena_sul(m - 2.3, m + 2.3, zc + .3, 3.3, 4.3); F.telhado_ns(m - 2.2, zf - 2.4, m + 2.2, zc + .2, 3.3, 4.2, empena=False); V.moldura(F, m - 2.2, m + 2.2, zc, 3.05, 3.3, .3)
    for u in (m - 1.75, m - .65, m + .65, m + 1.75): V.torno(F, u, zc + .24, [(.2, .3), (.15, .45), (.14, 2.9), (.2, 3.05)], V.PED, 6)
    F.vao(PMAD, m - .5, m + .5, zc, .3, 1.7); jan(F, m - .48, m + .48, zc, 1.95, 2.95)
    for k in range(3): F.caixa(m - 2.2 + .12 * k, zc, m + 2.2 - .12 * k, zc + .75 - .2 * k, .1, base=.1 * k)
    F.caixa(m - .9, zf - 3.4, m + .9, zf - 1.9, 1.6, base=4.0); F.vao(RELOGIO, m - .5, m + .5, zf - 1.9, 4.4, 5.4); cupula(F, m, zf - 2.65, .85, 5.6, .8, COBRE, 8); V.sombra(F, a, zf - 4.2, b, zf + .1, .25, .9)
def sao_francisco(F, q):
    """Sao Francisco: gotica, com uma rosacea grande e contrafortes; por dentro, dizem, e toda de ouro."""
    x, zf, w = frente(q); a, b = x + .8, x + w - .8; m = x + w / 2; F.caixa(a, zf - 5.6, b, zf, 3.0, topo=False); F.telhado_ns(a - .06, zf - 5.7, b + .06, zf + .02, 3.0, 4.5)
    for u, h in ((a - .1, 2.6), (b + .1, 2.6), (m - 1.5, 3.3), (m + 1.5, 3.3)): V.bloco3(F, SILHAR, u - .2, u + .2, zf - .05, zf + .32, 0, h); F.piramide(u - .2, zf - .05, u + .2, zf + .32, h, h + .55)
    for u, d in ((a - .7, 1), (b - .1, 1)): F.caixa(u, zf - 4.6, u + .8, zf - .5, 1.9)
    F.vao(PMAD, m - .65, m + .65, zf, 0, 1.5); V.anel(F, m, 1.0, .72, .74, .13, zf, .16); V.anel(F, m, 2.72, .95, .95, .16, zf, .14, 0, 360, 12); F.vao(ROSA, m - .8, m + .8, zf, 1.92, 3.52); V.sombra(F, a - .7, zf - 4.6, b + .7, zf + .2, .25, .9)
def ferro(F, q):
    """Ginasio do Porto: um arco de ponte de ferro que ainda nao fecha, com andaimes e grua, por cima da oficina da Engenheira. Entra-se."""
    x, z0, w = frente(q); zf = z0 - .97; m = x + w / 2; a, b = x + .4, x + w - .4; F.caixa(m - 3.1, zf - 3.4, m + 3.1, zf, 2.1); V.moldura(F, m - 3.1, m + 3.1, zf, 1.9, 2.1, .12); V.porta_casa(F, m, zf); F.caixa_de(V.MET, VERM, m - 1.4, zf + .05, m + 1.4, zf + .32, .3, base=1.95)
    for u in (m - 2.6, m + 1.4): jan(F, u, u + 1.2, zf, .5, 1.6)
    for u in (a, b - 1.5): F.caixa(u, zf - 2.6, u + 1.5, zf + .1, 2.9); V.moldura(F, u, u + 1.5, zf + .1, 2.72, 2.92, .1)
    n = 12; Z = zf - .75; arco = lambda t, e: (m + (w / 2 - 1.3) * math.cos(math.pi * (1 - t)), 2.3 + (3.6 + e) * math.sin(math.pi * t) + e, Z)
    for k in range(n):
        if k in (6, 7): continue                                              # falta a peca do fecho
        t, s = k / n, (k + 1) / n
        for e in (0, .62):
            p, r = arco(t, e), arco(s, e); V.f(F, V.MET, [(p[0], p[1] + .13, Z), (r[0], r[1] + .13, Z), (r[0], r[1] - .06, Z), (p[0], p[1] - .06, Z)], pts(FERRO), V.LUZ, (0, 0, 1)); V.f(F, V.MET, [(p[0], p[1] + .13, Z - .5), (r[0], r[1] + .13, Z - .5), (r[0], r[1] + .13, Z), (p[0], p[1] + .13, Z)], pts(FERRO), (0, 1, 0), (0, 1, .1))
        p, r = arco(t, .05), arco(s, .66); V.f(F, V.MET, [(p[0] - .05, p[1], Z + .02), (p[0] + .05, p[1], Z + .02), (r[0] + .05, r[1], Z + .02), (r[0] - .05, r[1], Z + .02)], pts(FERRO), V.LUZ, (0, 0, 1))
        if k % 2 == 0: p = arco(t, 0); (p[1] > 2.6 and F.caixa_de(V.MET, FERRO, p[0] - .06, Z - .3, p[0] + .06, Z - .2, p[1] - 2.1, base=2.1))
    p, r = arco(6 / n, .5), arco(8 / n, .5); F.caixa_de(V.MET, AMAR, m + .1, Z - .3, m + 1.5, Z - .15, .5, base=4.9)      # a peca suspensa
    F.caixa_de(V.MET, AMAR, b - 1.0, zf - 2.0, b - .7, zf - 1.7, 5.2, base=2.9); F.caixa_de(V.MET, AMAR, m - .4, zf - 2.0, b + .5, zf - 1.75, .24, base=7.9); F.caixa_de(V.MET, NEGRO, m + .75, zf - 1.9, m + .8, zf - 1.86, 2.5, base=5.4); F.caixa_de(V.MET, CIN, b - .3, zf - 2.05, b + .5, zf - 1.7, .5, base=7.45)
    V.sombra(F, m - 3.1, zf - 3.4, m + 3.1, zf + .1, .25, .8)
def narrow(F, q):
    """casa estreita do Porto: tres pisos, azulejo, varandas de ferro e mansarda. Entra-se."""
    x, z0, w = frente(q); zf = z0 - .97; m = x + w / 2; a, b = x + .1, x + w - .1; F.bloco(CAL, a, zf - 3.0, b, zf, 3.9, topo=False, acaba=True); F.sul(AZUL, a + .25, b - .25, zf + .03, 1.7, 3.75); F.telhado_ew(a - .08, zf - 3.1, b + .08, zf + .1, 3.9, 4.7)
    for u in (a, b - .25): F.parede(SILHAR, u, u + .25, zf + .05, 0, 3.9)
    F.parede(SILHAR, a + .25, b - .25, zf + .04, 0, 1.68); V.porta_casa(F, m, zf + .04); V.varanda(F, m - .95, m + .95, zf + .04, 1.95, .3)
    for u in (m - .98, m + .06): jan(F, u, u + .92, zf + .05, 1.98, 2.85); jan(F, u, u + .92, zf + .05, 3.0, 3.65)
    V.moldura(F, a, b, zf + .02, 3.7, 3.92, .12); V.sombra(F, a, zf - 3.0, b, zf + .1, .18, .6)
def ribeira(F, q):
    """quarteirao da Ribeira: casas altas e estreitas, cada uma da sua cor e altura, com arcos em baixo e varandas. Uma delas abre."""
    x, zf, w = frente(q); k0 = 0; abre = True; Z = zf - .97; L = [(SALMAO, 4.3), (AZUL, 3.7), (CREME, 4.7), (CAL, 4.0)]; L = L[k0 % 2:] + L[:k0 % 2]; e = 3.62
    if abre: L = [(CREME, 4.2), (SALMAO, 4.8), (AZUL, 4.0)]
    for i, (c, h) in enumerate(L):
        a = x + .06 + e * i; b = a + e - .02; m = (a + b) / 2; F.bloco(CAL if c == AZUL else c, a, Z - 2.6, b, Z, h, topo=False, acaba=(i in (0, 2))); F.telhado_ew(a - .03, Z - 2.7, b + .03, Z + .12, h, h + .7)
        if c == AZUL: F.sul(AZUL, a + .1, b - .1, Z + .02, 1.5, h - .1)
        F.parede(SILHAR, a, b, Z + .02, 0, 1.45)
        if i != 1: F.vao(ARCO, m - .5, m + .5, Z + .03, 0, 1.3)
        for hh in ([1.75, 2.85] if h < 4.3 else [1.7, 2.7, 3.55]):
            for u in (m - 1.25, m + .33): jan(F, u, u + .92, Z + .03, hh, hh + .72)
        (i == 1 and V.varanda(F, a + .25, b - .25, Z + .02, 1.62, .26))
    V.porta_casa(F, x + 5.5, Z + .04)
    V.sombra(F, x + .1, Z - 2.6, x + w - .1, Z + .1, .22, .9)
def caves(F, q):
    """caves do vinho do Porto: armazem comprido e branco, tres empenas seguidas e portoes vermelhos."""
    x, zf, w = frente(q); abre = True; Z = zf - .97; W = 11.0; a = x + (w - W) / 2 + .1; e = (W - .2) / 3
    for i in range(3):
        u = a + e * i; m = u + e / 2; F.bloco(CAL, u, Z - 4.0, u + e, Z, 2.0, topo=False, acaba=(i != 1)); F.telhado_ns(u - .02, Z - 4.1, u + e + .02, Z - .05, 2.0, 3.2, empena=False); V.f(F, V.MET, [(u, 2.0, Z + .01), (u + e, 2.0, Z + .01), (m, 3.2, Z + .01), (m, 3.2, Z + .01)], pts(BRAN), V.LUZ, (0, 0, 1)); F.sul(V.MET, m - .28, m + .28, Z + .03, 2.2, 2.75, uv=FERRO)
        if i == 1: V.porta_casa(F, m, Z)
        else: F.vao(PVERM, m - .75, m + .75, Z, 0, 1.55); V.moldura(F, m - .9, m + .9, Z, 1.56, 1.7, .12)
        F.parede(SILHAR, u, u + .24, Z + .04, 0, 2.0)
    F.parede(SILHAR, a + e * 3 - .24, a + e * 3, Z + .04, 0, 2.0); V.sombra(F, a, Z - 4, a + W - .2, Z + .1, .22, .8)
def pilar(F, q):
    """Mosteiro da Serra do Pilar: a igreja redonda, unica, com cupula e lanternim, e o mosteiro ao lado."""
    x, zf, w = frente(q); cx, cz, r = x + 5.6, zf - 2.9, 2.75; corpo(F, CAL, x + 8.2, x + w - .3, zf - 3.6, zf - .3, 2.4); janelas(F, [x + 8.8 + 1.15 * k for k in range(3)], zf - .3, ((.5, 1.5),)); corpo(F, CAL, x + .3, x + 3.2, zf - 3.6, zf - .3, 2.4); janelas(F, [x + .7, x + 1.85], zf - .3, ((.5, 1.5),))
    V.torno(F, cx, cz, [(r, 0), (r, 3.3)], V.MET, 14, pts(BRAN)); V.torno(F, cx, cz, [(r + .2, 3.2), (r + .2, 3.45), (r - .1, 3.6)], V.PED, 14); V.torno(F, cx, cz, [(r - .1, 3.55), (r * .8, 4.5), (r * .4, 5.2), (.5, 5.35)], V.TEL, 14, [(0, 0), (150, 0), (150, 150), (0, 150)])
    V.torno(F, cx, cz, [(.55, 5.3), (.5, 6.0), (.62, 6.05), (.08, 6.7)], V.PED, 8); z = cz + r
    for i in range(5): t = math.pi * (i + .5) / 5; F.caixa(cx + r * math.cos(t) - .13, cz + r * math.sin(t) - .1, cx + r * math.cos(t) + .13, cz + r * math.sin(t) + .1, 3.2); (i != 2 and F.sul(V.MET, cx + r * math.cos(t) * 1.0 - .1, cx + r * math.cos(t) + .1, cz + r * math.sin(t) + .12, 1.4, 2.4, uv=FERRO))
    F.caixa(cx - 1.0, z - .6, cx + 1.0, z + .2, 2.2); F.vao(PMAD, cx - .55, cx + .55, z + .2, 0, 1.5); F.empena_sul(cx - 1.1, cx + 1.1, z + .22, 2.2, 2.85); jan(F, cx - .4, cx + .4, z + .1, 2.4, 3.1); V.sombra(F, x + .3, zf - 3.6, x + w - .3, zf, .25, .9)
# ---------- pecas ----------
def eletrico(F, x, y):
    """eletrico antigo, parado no fim da linha. 5 mosaicos."""
    a, b, z0, z1 = x + .1, x + 4.9, y + .1, y + 1.35; F.caixa_de(V.MET, NEGRO, a + .5, z0 + .1, b - .5, z1 - .05, .3); F.caixa_de(V.MET, VERM, a, z0, b, z1, .75, base=.28); F.caixa_de(V.MET, BRAN, a + .06, z0 + .05, b - .06, z1 - .04, .95, base=1.0); F.caixa_de(V.MET, CIN, a - .1, z0 - .05, b + .1, z1 + .06, .14, base=1.95); F.caixa_de(V.MET, VERM, a + .8, z0 + .25, b - .8, z1 - .25, .2, base=2.09)
    for k in range(5): F.sul(V.MET, a + .35 + .86 * k, a + 1.0 + .86 * k, z1 + .0, 1.12, 1.8, uv=FERRO)
    F.caixa_de(V.MET, AMAR, a, z1 - .02, b, z1 + .03, .09, base=.95); V.torno(F, a + 1.2, y + .7, [(.04, 2.2), (.03, 3.1)], V.MET, 4, pts(NEGRO)); V.sombra(F, a, z0, b, z1, .15, .4)
def farol(F, x, y):
    """farolim da Foz, na ponta do molhe: hexagonal, de granito, com lanterna vermelha."""
    cx, cz = x + .5, y + 1.0; V.torno(F, cx, cz, [(.8, 0), (.72, .3), (.55, 2.9)], V.PED, 6); V.torno(F, cx, cz, [(.75, 2.85), (.75, 3.05), (.42, 3.1), (.42, 3.55)], V.MET, 8, pts(BRAN)); V.torno(F, cx, cz, [(.5, 3.55), (.4, 3.85), (.06, 4.2)], V.MET, 8, pts(VERM)); F.sul(V.MET, cx - .25, cx + .25, cz + .72, 0, 1.0, uv=NEGRO); V.sombra(F, cx - .7, cz - .5, cx + .7, cz + .7, .2, .6)
def cavaleiro(F, x, y):
    """estatua equestre da Praca da Liberdade: pedestal alto, cavalo e cavaleiro de bronze esverdeado."""
    cx, cz = x + .5, y + .6; F.caixa(cx - 1.0, cz - .7, cx + 1.0, cz + .7, .2); F.caixa(cx - .7, cz - .45, cx + .7, cz + .45, 1.5, base=.2); V.moldura(F, cx - .7, cx + .7, cz + .45, 1.55, 1.72, .08); M = pts(COBRE)
    for a, b in ((-.42, -.12), (-.42, .14), (.34, .14)): F.caixa_de(V.MET, COBRE, cx + a - .06, cz + b - .06, cx + a + .06, cz + b + .06, .5, base=1.7)
    V.torno(F, cx - .05, cz, [(.3, 2.15), (.36, 2.35), (.3, 2.62), (.1, 2.7)], V.MET, 8, M); F.caixa_de(V.MET, COBRE, cx - .5, cz - .17, cx + .45, cz + .17, .36, base=2.2); F.caixa_de(V.MET, COBRE, cx + .38, cz - .1, cx + .62, cz + .1, .65, base=2.4); F.caixa_de(V.MET, COBRE, cx + .5, cz - .09, cx + .9, cz + .09, .2, base=2.85)
    F.caixa_de(V.MET, COBRE, cx - .2, cz - .16, cx + .12, cz + .16, .62, base=2.6); V.torno(F, cx - .04, cz, [(.13, 3.2), (.14, 3.38), (.2, 3.42), (.03, 3.55)], V.MET, 6, M); F.caixa_de(V.MET, COBRE, cx + .1, cz - .05, cx + .42, cz + .05, .1, base=3.0); V.sombra(F, cx - 1, cz - .7, cx + 1, cz + .7, .15, .5)
def guindaste(F, x, y):
    """grua de obra na escarpa, com o cabo pendurado."""
    cx, cz = x + .5, y + .5; F.caixa(cx - .7, cz - .6, cx + .7, cz + .6, .3)
    for a in (-.3, .3): F.caixa_de(V.MET, AMAR, cx + a - .06, cz - .06, cx + a + .06, cz + .06, 4.4, base=.3)
    for k in range(5): s = 1 if k % 2 else -1; h = .5 + .85 * k; V.f(F, V.MET, [(cx - .3 * s, h, cz + .07), (cx - .2 * s, h, cz + .07), (cx + .3 * s, h + .85, cz + .07), (cx + .2 * s, h + .85, cz + .07)], pts(AMAR), V.LUZ, (0, 0, 1))
    F.caixa_de(V.MET, AMAR, cx - 3.2, cz - .08, cx + 1.4, cz + .08, .2, base=4.7); F.caixa_de(V.MET, CIN, cx + .9, cz - .2, cx + 1.45, cz + .2, .5, base=4.3); F.caixa_de(V.MET, NEGRO, cx - 2.7, cz - .02, cx - 2.66, cz + .02, 2.0, base=2.7); F.caixa_de(V.MET, FERRO, cx - 3.1, cz - .15, cx - 2.25, cz + .15, .3, base=2.4); V.sombra(F, cx - .7, cz - .6, cx + .7, cz + .6, .12, .5)
def cubo(F, x, y):
    """fonte do cubo, na Praca da Ribeira: um cubo de bronze em equilibrio num canto, sobre uma base de granito com agua a escorrer."""
    cx, cz = x + 1, y + 1.1; F.caixa(cx - .98, cz - .8, cx + .98, cz + .8, .3); F.tampo(V.MET, cx - .8, cz - .62, cx + .8, cz + .62, .33, uv=FERRO); F.caixa(cx - .3, cz - .25, cx + .3, cz + .25, .45, base=.3)
    c, s, h = .82, .5, .8; E = [(cx + c, h + .75, cz), (cx + c * .1, h + .55, cz + s), (cx - c, h + .75, cz), (cx - c * .1, h + .95, cz - s)]; T, D_ = (cx - .05, h + 1.6, cz - .05), (cx, h - .2, cz + .1)
    V.f(F, V.MET, [T, E[0], E[1], E[2]], pts(COBRE), (0, .8, .6), (0, .6, 1)); V.f(F, V.MET, [T, E[2], E[3], E[0]], pts(COBRE), (0, 1, -.1), (0, 1, 0))
    V.f(F, V.MET, [E[2], E[1], D_, D_], pts(ARDO), (-.6, -.1, .8), (-.5, -.3, 1)); V.f(F, V.MET, [E[1], E[0], D_, D_], pts(NEGRO), (.6, -.1, .8), (.5, -.3, 1)); V.sombra(F, cx - .98, cz - .8, cx + .98, cz + .8, .15, .4)
def ponte_luis(F, x0, x1, z0, z1, h):
    """tabuleiro de cima da ponte Luis I: vigas de ferro em trelica, os dois torreoes de granito e os pilares ate a agua."""
    n = int((z1 - z0) // 2)
    for x, d in ((x0 + .03, -1), (x1 - .03, 1)):
        for b0, e in ((.62, .1), (.07, .1), (-1.0, .14)): F.caixa_de(V.MET, FERRO, x - .07, z0, x + .07, z1, e, base=b0)
        for k in range(0, n + 1, 2): F.caixa_de(V.MET, FERRO, x - .07, z0 + 2 * k - .05, x + .07, z0 + 2 * k + .05, 1.7, base=-1.0)
        X = x + d * .08
        for k in range(n): a, b = (-.9, -.05) if k % 2 else (-.05, -.9); z = z0 + 2 * k; V.f(F, V.MET, [(X, a + .08, z), (X, b + .08, z + 2), (X, b - .06, z + 2), (X, a - .06, z)], pts(FERRO), (d * .8, .6, 0), (d, .1, 0))
    for z in (z0 + 9.5, z1 - 11.5): [F.caixa(x - .55, z - .8, x + .55, z + .8, h + .1, base=-h - .1) for x in (x0 - .4, x1 + .4)]
