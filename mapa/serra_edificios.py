"""Edificios e pecas da raia e da serra (Rota 11 e Guarda): granito escuro, gelo e neve. Desenhos nossos inspirados nos sitios reais, com cantos boleados, molduras e sombra."""
import math
import rota3_jogo as R3, volume as V, braga_jogo as BR, vreal_jogo as VR, edificios as ED, porto_edificios as PE, ria_edificios as RE
from formas import G as GRANITO, D as TOPO
from braga_jogo import CAL, CREME, SILHAR, JN, JCASA, SINO, ROSA, ARCO, PVERM, PVERDE, PMAD, RELOGIO, AZUL
from ria_edificios import cx, face, T, P, frente, dentro, BRANCO, AZ, VERM, VERDE, AMAR, PRETO, SAL, SALS, MAD, MADE, VIDRO, CREM, MENTA, TELHAE
h_ = lambda a, b, s=0: R3._h(int(a * 16), int(b * 16), s)
# ---------- neve ----------
def capa(F, x0, z0, x1, z1, h, e=.12):
    """manta de neve num topo plano, com a beira a dar a volta."""
    face(F, BRANCO, [(x0 - .05, h + e, z0 - .05), (x1 + .05, h + e, z0 - .05), (x1 + .05, h + e, z1 + .06), (x0 - .05, h + e, z1 + .06)], V.LUZ, (0, 1, 0)); F.sul(V.COR, x0 - .05, x1 + .05, z1 + .06, h - .04, h + e, uv=T(SAL))
    for x, l in ((x0 - .05, False), (x1 + .05, True)): F.lado(V.COR, x, z0 - .05, z1 + .06, h - .04, h + e, leste=l, uv=T(SAL))
def manta(F, quads, lim=(.1, .42), cume=True):
    """neve por cima das faces grandes de um telhado (quads da telha, em unidades do modelo): da cumeeira ate perto do beiral, com a beira as ondas."""
    from genmapa import orientar
    for n, vs in quads:
        v = [tuple(map(float, q[:3])) for q in vs]; k = min(range(4), key=lambda i: v[i][1] + v[(i + 1) % 4][1]); L0, L1, H1, H0 = v[k], v[(k + 1) % 4], v[(k + 2) % 4], v[(k + 3) % 4]; C = ((L1[0] - L0[0]) ** 2 + (L1[2] - L0[2]) ** 2) ** .5; m = max(3, int(round(C / 560)))
        d = (H0[0] - L0[0], H0[1] - L0[1], H0[2] - L0[2]); pl = (d[0] ** 2 + d[2] ** 2) ** .5 or 1; fora = (-d[0] / pl, 1, -d[2] / pl); e = (fora[0] * 45, 95, fora[2] * 45)
        R = [lim[0] + (lim[1] - lim[0]) * ((.15, .75, .4, .95, .3, .6)[i % 6] + .25 * h_(i, C / 99, 3)) / 1.2 for i in range(m + 1)]
        def p(t, r, o=1): a = [L0[q] + (L1[q] - L0[q]) * t for q in range(3)]; b = [H0[q] + (H1[q] - H0[q]) * t for q in range(3)]; return tuple(int(a[q] + (b[q] - a[q]) * r + e[q] * o) for q in range(3))
        Q = F.q.setdefault(V.COR, []); nu = V.i511(V.uni((0, 1, .45))); nf = V.i511(V.uni((fora[0], .5, fora[2])))
        for i in range(m):
            t, u = i / m, (i + 1) / m
            nu = V.i511(V.uni((0, .8, .62 if i % 2 else .74))); a_, b_ = R[i] + .13, R[i + 1] + .13
            for pts, cor, nn in (([p(t, 1.04), p(u, 1.04), p(u, b_, 1.25), p(t, a_, 1.25)], BRANCO, nu), ([p(t, a_, 1.25), p(u, b_, 1.25), p(u, R[i + 1]), p(t, R[i])], SAL, nf), ([p(t, R[i]), p(u, R[i + 1]), p(u, R[i + 1] - .035, -.1), p(t, R[i] - .035, -.1)], SALS if i % 3 == 1 else SAL, nf)): Q.append((nn, orientar([(*a, *map(int, b), nn) for a, b in zip(pts, P(cor))], fora)))
def nevado(f):
    """o mesmo edificio com neve nos telhados e nas chamines."""
    from formas import TELHA
    def grandes(qs, sul):
        a = lambda q: max(abs(q[1][0][i] - q[1][2][i]) for i in (0, 2)) * max(1, abs(q[1][0][1] - q[1][2][1])); L = sorted(qs, key=a)[::-1][:2]; return L
    def g(F, q):
        ew, ns, ch = F.telhado_ew, F.telhado_ns, F.chamine
        def com(t, sul):
            def r(*a, **k): n = len(F.q.get(TELHA, [])); t(*a, **k); manta(F, grandes(F.q[TELHA][n:], sul))
            return r
        def ch_(x, z, h0, h1, l=.5): ch(x, z, h0, h1, l); capa(F, x - l / 2 - .06, z - l / 2 - .06, x + l / 2 + .06, z + l / 2 + .06, h1, .1)
        F.telhado_ew, F.telhado_ns, F.chamine = com(ew, True), com(ns, False), ch_
        try: f(F, q)
        finally: del F.telhado_ew, F.telhado_ns, F.chamine
    c = getattr(f, 'chave', None); g.__name__ = 'n_' + f.__name__; g.chave = (lambda q: 'neve ' + c(q)) if c else (lambda q: 'neve %s %s' % (f.__name__, q['nome'])); return g
def monte_neve(k):
    """monte de neve varrida para a beira da rua."""
    def f(F, x, y):
        for a, b, r, s, h, t in (((.5, .6, .46, .34, .42, 0), (.84, .72, .28, .22, .24, 2)), ((.45, .62, .38, .3, .3, 1), (.75, .5, .3, .24, .36, 3)))[k]: V.moita(F, x + a, y + b, r, s, h, mat=V.COR, n=7)
        for m in (V.COR,): F.q[m] = [(n, [tuple(v[:3]) + (P(BRANCO if i % 5 else SAL)[j]) + tuple(v[5:]) for j, v in enumerate(vs)]) for i, (n, vs) in enumerate(F.q.get(m, []))]
    f.__name__ = 'monte neve'; return f
# ---------- muralhas ----------
def muro_ameias(F, a, b, z0, z1, h, n=None, neve=False):
    F.caixa(a, z0, b, z1, h); V.moldura(F, a, b, z1, h - .24, h - .06, .11); (F.tampo(V.COR, a, z0, b, z1 - .3, h + .06, uv=T(BRANCO)) if neve else V.adarve(F, a, b, z0 + .1, z1 - .3, h)); n = n or max(2, int((b - a) / .95)); e = (b - a) / n
    for k in range(n): V.ameia(F, a + e * k + e * .18, a + e * k + e * .82, z1 - .32, z1, h); neve and capa(F, a + e * k + e * .18, z1 - .32, a + e * k + e * .82, z1, h + .36, .1)
def torreao(F, a, b, z0, z1, h, n=3, neve=False):
    """torre quadrada de granito com cordao saido, ameias nos quatro lados e seteiras."""
    F.caixa(a, z0, b, z1, h); V.moldura(F, a - .04, b + .04, z1, h - .5, h - .24, .16); F.caixa(a - .12, z0 - .12, b + .12, z1 + .12, .26, base=h - .1); l = (b - a + .24) * .6 / n; t = h + .16
    xs = [a - .12 + (b - a + .24 - l) * i / (n - 1) for i in range(n)]; zs = [z0 - .12 + (z1 - z0 + .24 - l) * i / (n - 1) for i in range(n)]
    for i, x in enumerate(xs):
        for j, z in enumerate(zs):
            if 0 < i < n - 1 and 0 < j < n - 1: continue
            F.caixa(x, z, x + l, z + l, .4, base=t); neve and capa(F, x, z, x + l, z + l, t + .4, .1)
    neve and F.tampo(V.COR, a + .1, z0 + .1, b - .1, z1 - .1, t + .05, uv=T(BRANCO))
def bandeira(F, x, z, h, c=VERM):
    V.torno(F, x, z, [(.05, h), (.04, h + 1.7), (.01, h + 1.8)], V.MET, 5, ED.CINZA)
    for a, b, d in ((0, .4, 0), (.4, .8, .09)): face(F, c, [(x + a, h + 1.65 - d, z + d), (x + b, h + 1.65 - .09 + d, z + .09 - d), (x + b, h + 1.05 - .09 + d, z + .09 - d), (x + a, h + 1.05 - d, z + d)], V.LUZ, (0, 0, 1))
def celorico(F, q):
    """Castelo de Celorico da Beira: cerca baixa com porta em arco, duas torres de canto e a torre de menagem no meio, em cima dos penedos."""
    x, zf, w = frente(q); a, b = x + .2, x + w - .2; m = x + w / 2; zm = zf - .5
    for u, v, r, s, h, k in ((a + .4, -.1, .9, .5, .5, 1), (b - .5, -.05, .85, .5, .6, 3), (a - .1, -2.6, .6, .8, .8, 2), (b + .1, -2.9, .6, .9, .7, 4)):
        r0, R3.ROCHA = R3.ROCHA, V.ROC; R3.fraga(F, u, zf + v, r, s, h, k, n=7); R3.ROCHA = r0
    muro_ameias(F, a + 1.9, m - 1.05, zm - 1.0, zm, 2.2); muro_ameias(F, m + 1.05, b - 1.9, zm - 1.0, zm, 2.2)
    for u in (a + .3, b - .8): F.caixa(u, zm - 5.2, u + .5, zm - 1.4, 2.2)
    F.caixa(a + .8, zm - 5.4, b - .8, zm - .8, 1.5)
    F.caixa(m - 1.1, zm - 1.2, m + 1.1, zm + .12, 2.9); V.moldura(F, m - 1.1, m + 1.1, zm + .12, 2.62, 2.82, .12); F.vao(PMAD, m - .72, m + .72, zm + .12, 0, 1.75); V.anel(F, m, 1.15, .76, .72, .16, zm + .12, .15, 0, 180, 8)
    for k in range(3): V.ameia(F, m - 1.05 + .78 * k, m - .5 + .78 * k, zm - .2, zm + .12, 2.9)
    face(F, BRANCO, [(m - .24, 2.5, zm + .2), (m + .24, 2.5, zm + .2), (m + .24, 2.05, zm + .2), (m - .24, 2.05, zm + .2)], V.LUZ, (0, 0, 1)); face(F, AZ, [(m - .12, 2.4, zm + .22), (m + .12, 2.4, zm + .22), (m + .12, 2.14, zm + .22), (m - .12, 2.14, zm + .22)], V.LUZ, (0, 0, 1))
    for u in (a, b - 2.0): torreao(F, u, u + 2.0, zm - 1.9, zm + .15, 3.3); V.seteira(F, u + 1.0, zm + .15, 1.9); V.seteira(F, u + 1.0, zm + .15, .8)
    k0, k1 = m - 1.55, m + 1.55; torreao(F, k0, k1, zm - 5.0, zm - 2.1, 5.7, 4); zt = zm - 2.1; V.moldura(F, k0, k1, zt, 3.35, 3.5, .1); F.vao(JCASA, m - .45, m + .45, zt, 4.0, 4.9); V.seteira(F, m - 1.0, zt, 3.9); V.seteira(F, m + 1.0, zt, 3.9); bandeira(F, m, zm - 3.5, 5.9)
    V.sombra(F, a, zm - 5, b, zf, .3, 1.2)
def menagem(F, q):
    """Torre de Menagem da Guarda: torre isolada no ponto mais alto, em cima da fraga, com a porta ao cimo de uns degraus e neve nas ameias."""
    x, zf, w = frente(q); m = x + w / 2; z = zf - .45; a, b = m - 1.75, m + 1.75; r0, R3.ROCHA = R3.ROCHA, V.ROC
    for u, v, r, s, h, k in ((a + .1, .1, .8, .5, .75, 1), (b - .1, .12, .75, .5, .65, 4), (a - .15, -1.6, .5, .9, .9, 2), (b + .2, -1.7, .5, .9, .8, 5)): R3.fraga(F, u, z + v, r, s, h, k, n=7); capa(F, u - r * .4, z + v - s * .4, u + r * .4, z + v + s * .35, h - .06, .1)
    R3.ROCHA = r0; torreao(F, a, b, z - 3.4, z, 5.4, 4, True); V.moldura(F, a, b, z, 2.9, 3.05, .1); F.vao(PMAD, m - .55, m + .55, z, .5, 1.95); V.anel(F, m, 1.45, .6, .58, .15, z, .14, 0, 180, 8); F.vao(JCASA, m - .42, m + .42, z, 3.45, 4.3)
    for k in range(3): V.bloco3(F, SILHAR, m - .75, m + .75, z, z + .26 * (3 - k), .16 * k, .16 * k + .17)
    for u in (-1.15, 1.15): V.seteira(F, m + u, z, 2.0); V.seteira(F, m + u, z, 3.6)
    bandeira(F, m, z - 1.8, 5.6, AZ); V.sombra(F, a, z - 3.4, b, z + .2, .3, 1.2)
def ferreiros(F, q):
    """Torre dos Ferreiros: porta da muralha em arco, varandim com matacaes e a sineira em cima."""
    x, zf, w = frente(q); m = x + w / 2; z = zf - .3; a, b = m - 1.55, m + 1.55; torreao(F, a, b, z - 2.9, z, 4.6, 3, True)
    F.vao(ARCO, m - .85, m + .85, z, .02, 2.0); V.anel(F, m, 1.25, .9, .82, .18, z, .16, 0, 180, 9); F.vao(PMAD, m - .5, m + .5, z + .04, 0, 1.3)
    V.bloco3(F, SILHAR, m - 1.0, m + 1.0, z, z + .42, 2.75, 2.92); [V.bloco3(F, SILHAR, m + u - .1, m + u + .1, z, z + .36, 2.5, 2.76) for u in (-.75, 0, .75)]; V.bloco3(F, SILHAR, m - 1.0, m + 1.0, z + .3, z + .42, 2.92, 3.3); capa(F, m - 1.0, z + .28, m + 1.0, z + .44, 3.3, .08); F.vao(JCASA, m - .36, m + .36, z, 3.3, 4.05)
    F.caixa(m - .6, z - 1.5, m + .6, z - .55, 1.15, base=4.7); F.vao(SINO, m - .42, m + .42, z - .55, 4.8, 5.75); n0 = len(F.q.setdefault(V.COR, [])); F.piramide(m - .7, z - 1.6, m + .7, z - .45, 5.85, 6.5, mat=V.COR); pinta(F, BRANCO, n0)
    for s in (-1, 1): muro_ameias(F, *sorted((m + s * 1.55, m + s * 2.35)), z - 1.9, z - .5, 2.4, 1, True)
    V.sombra(F, a, z - 2.9, b, z + .1, .28, 1.0)
def se_guarda(F, q):
    """Se da Guarda: catedral de granito escuro quase fortaleza, com duas torres de oito lados, contrafortes, pinaculos e portal em ogiva, tudo com neve."""
    x, zf, w = frente(q); a, b = x + .1, x + w - .1; m = x + w / 2; R = 1.5; ca, cb = a + R, b - R; z = zf - .5; hn, hl, ht = 5.0, 3.2, 5.9; n0, n1 = m - 2.1, m + 2.1
    F.caixa(n0, zf - 8.6, n1, z - .5, hn, topo=False); F.telhado_ns(n0 - .1, zf - 8.7, n1 + .1, z - .55, hn, hn + .9, empena=False)
    for u, v in ((a + .4, n0), (n1, b - .4)):                                     # naves laterais em terraco, com neve, e arcobotantes por cima
        F.caixa(u, zf - 7.8, v, z - 1.4, hl); F.tampo(V.COR, u + .2, zf - 7.6, v - .1, z - 1.6, hl + .1, uv=T(BRANCO)); s = -1 if v <= m else 1; fo = u if s < 0 else v
        for k in range(3):
            zz = zf - 6.9 + 1.9 * k; i = n0 if s < 0 else n1; e_ = fo - s * .25; V.f(F, V.PED, [(i, hn - .2, zz + .16), (e_, hl + .55, zz + .16), (e_, hl + .15, zz + .16), (i, hn - .75, zz + .16)], [(0, 0), (480, 0), (480, 100), (0, 100)], V.LUZ, (0, 0, 1)); face(F, BRANCO, [(i, hn - .16, zz - .12), (e_, hl + .6, zz - .12), (e_, hl + .6, zz + .18), (i, hn - .16, zz + .18)], (s * .3, 1, 0), (0, 1, 0))
            F.caixa(fo - .22, zz - .2, fo + .22, zz + .24, hl + .5); F.piramide(fo - .2, zz - .18, fo + .2, zz + .22, hl + .5, hl + 1.25)
    F.caixa(n0, z - .8, n1, z, hn + .25); V.moldura(F, n0, n1, z, 2.95, 3.12, .14); V.moldura(F, n0, n1, z, hn - .1, hn + .12, .15)
    for k in range(5): u = n0 + .28 + (n1 - n0 - .56) * k / 4; F.piramide(u - .2, z - .36, u + .2, z + .04, hn + .25, hn + .95 + (.35 if k == 2 else 0)); face(F, BRANCO, [(u - .1, hn + .62, z - .04), (u + .1, hn + .62, z - .04), (u, hn + 1.0 + (.35 if k == 2 else 0), z - .16), (u, hn + 1.0 + (.35 if k == 2 else 0), z - .16)], V.LUZ, (0, .2, 1))
    F.vao(ROSA, m - .62, m + .62, z + .02, 3.3, 4.55)
    for s in (-1, 1): V.bloco3(F, SILHAR, m + s * 1.75 - .16, m + s * 1.75 + .16, z, z + .3, 0, 2.95); F.piramide(m + s * 1.75 - .2, z + .0, m + s * 1.75 + .2, z + .36, 2.95, 3.9); PE.jan(F, m + s * 1.42 - .2, m + s * 1.42 + .2, z + .02, 3.5, 4.5)
    for r, o in ((1.28, .1), (1.06, .17), (.84, .24)):                            # portal em ogiva, em tres arquivoltas
        pt = lambda t, R_: (m + (-1 if t < 0 else 1) * R_ * (1 - abs(t) ** 1.7) if t else m, 1.15 + R_ * 1.35 * math.sin(math.acos(max(-1, min(1, 1 - abs(t) ** 1.7)))))
        L = [(m + R_s * r * math.cos(k * math.pi / 2), 1.15 + 1.3 * r * math.sin(k * math.pi / 2) ** .85) for R_s, ks in ((-1, [0, .25, .5, .75, 1]), (1, [.75, .5, .25, 0])) for k in ks]
        for (p0, h0), (p1, h1) in zip(L, L[1:]): V.f(F, V.LAJE, [(p0, h0 + .17, z + o), (p1, h1 + .17, z + o), (p1, h1, z + o), (p0, h0, z + o)], [(20, 20), (110, 20), (110, 64), (20, 64)], V.LUZ, (0, 0, 1))
        for s in (-1, 1): V.coluna(F, m + s * (r - .02), z + o - .05, .09, 0, 1.2)
    face(F, PRETO, [(m - .8, 1.2, z + .05), (m + .8, 1.2, z + .05), (m + .8, 0, z + .05), (m - .8, 0, z + .05)], V.LUZ, (0, 0, 1)); face(F, PRETO, [(m - .8, 1.2, z + .05), (m - .4, 1.95, z + .05), (m, 2.3, z + .05), (m, 1.2, z + .05)], V.LUZ, (0, 0, 1)); face(F, PRETO, [(m + .8, 1.2, z + .05), (m + .4, 1.95, z + .05), (m, 2.3, z + .05), (m, 1.2, z + .05)], V.LUZ, (0, 0, 1)); F.vao(PMAD, m - .68, m + .68, z + .03, 0, 1.6)
    for c in (ca, cb):
        cz = zf - R; V.torno(F, c, cz, [(R * 1.08, 0), (R * 1.0, .4), (R * .97, 2.6)], V.PED, 8); V.torno(F, c, cz, [(R * 1.04, 2.6), (R * 1.04, 2.82)], V.LAJE, 8); V.torno(F, c, cz, [(R * .96, 2.82), (R * .93, ht)], V.PED, 8); V.torno(F, c, cz, [(R * .93, ht), (R * 1.1, ht + .14), (R * 1.1, ht + .34)], V.LAJE, 8, topo=V.COR); F.q[V.COR] = [(n, [tuple(v[:3]) + P(BRANCO)[j] + tuple(v[5:]) if v[3] in (20, 60) else v for j, v in enumerate(vs)]) for n, vs in F.q.get(V.COR, [])]
        for k in range(8): t = 2 * math.pi * (k + .5) / 8; X, Z_ = c + R * .98 * math.cos(t), cz + R * .98 * math.sin(t); F.caixa(X - .2, Z_ - .18, X + .2, Z_ + .18, .46, base=ht + .3); capa(F, X - .2, Z_ - .18, X + .2, Z_ + .18, ht + .76, .1)
        zt = cz + R * .9; F.vao(SINO, c - .42, c + .42, zt, ht - 1.55, ht - .3); V.seteira(F, c, zt + .06, 1.0); V.seteira(F, c, zt + .02, 3.2)
    V.sombra(F, a + .2, zf - 3.2, b - .25, zf + .05, .3, .9)
def sancho(F, x, y):
    """D. Sancho I, que fundou a cidade: rei de bronze com coroa, manto e espada, em pedestal de granito (2 x 2)."""
    m, cz = x + 1.0, y + 1.05; F.caixa(m - .85, cz - .8, m + .85, cz + .75, .2); F.caixa(m - .6, cz - .55, m + .6, cz + .5, 1.0, base=.2); F.caixa(m - .7, cz - .62, m + .7, cz + .58, .14, base=1.2); F.sul(V.COR, m - .38, m + .38, cz + .51, .55, .95, uv=T(AMAR)); F.sul(V.COR, m - .32, m + .32, cz + .52, .6, .9, uv=T(PRETO)); b = 1.34
    V.torno(F, m, cz, [(.44, b), (.38, b + .5), (.3, b + 1.0), (.36, b + 1.35), (.17, b + 1.55)], V.COR, 9, P(VIDRO)); V.torno(F, m, cz - .06, [(.5, b), (.42, b + .7), (.4, b + 1.3), (.2, b + 1.5)], V.COR, 7, P(TELHAE)); V.torno(F, m, cz + .02, [(.13, b + 1.5), (.21, b + 1.62), (.22, b + 1.82), (.16, b + 1.94)], V.COR, 8, P(MENTA)); cx(F, VIDRO, m - .15, cz + .15, m + .15, cz + .24, .16, base=b + 1.52)
    V.torno(F, m, cz + .02, [(.23, b + 1.86), (.26, b + 2.04)], V.COR, 8, P(AMAR), topo=None); [cx(F, AMAR, m + .22 * math.cos(t) - .05, cz + .02 + .22 * math.sin(t) - .05, m + .22 * math.cos(t) + .05, cz + .02 + .22 * math.sin(t) + .05, .12, base=b + 2.02) for t in (.3, 1.2, 1.95, 2.85)]
    cx(F, SALS, m + .42, cz + .18, m + .5, cz + .25, 1.15, base=b + .1); cx(F, AMAR, m + .28, cz + .16, m + .64, cz + .27, .09, base=b + 1.22); cx(F, VIDRO, m - .58, cz + .1, m - .34, cz + .3, .5, base=b + .75)
    for u, v in ((-.52, -.4), (.45, .3)): V.moita(F, m + u, cz + v, .22, .16, .14, 1.34, mat=V.COR, n=6)
    F.q[V.COR] = [(n, [tuple(t[:3]) + (P(BRANCO)[j] if not all((w[3], w[4]) in TINTAS for w in vs) else (t[3], t[4])) + tuple(t[5:]) for j, t in enumerate(vs)]) for n, vs in F.q[V.COR]]; V.sombra(F, x + .1, y + .15, x + 1.9, y + 1.8, .2, .8)
TINTAS = set(p for i in range(16) for p in P(i))
def camara_velha(F, q):
    """Antiga Camara: casa nobre de granito com arcaria no res-do-chao, janelas de sacada e as armas da cidade."""
    x, zf, w = dentro(q); a, b = x + .15, x + w - .15; m = x + w / 2; h = 3.0; F.caixa(a, zf - 3.9, b, zf, h, topo=False); F.telhado_ew(a - .12, zf - 4.0, b + .12, zf + .12, h, h + .95); V.moldura(F, a, b, zf, h - .2, h, .13); V.moldura(F, a, b, zf, 1.62, 1.78, .1); V.porta_casa(F, m, zf)
    for s in (-1, 1):
        for k in range(2): u = m + s * (1.75 + 1.5 * k); F.vao(ARCO, u - .58, u + .58, zf, .02, 1.5); V.anel(F, u, .95, .6, .5, .13, zf, .13, 0, 180, 7)
        for u in (m + s * 1.35, m + s * 2.85): F.vao(JCASA, u - .42, u + .42, zf, 1.95, 2.72); V.varanda(F, u - .55, u + .55, zf, 1.9, .28)
    V.anel(F, m, 2.35, .26, .32, .1, zf, .14, 0, 360, 10); face(F, AZ, [(m - .2, 2.6, zf + .08), (m + .2, 2.6, zf + .08), (m + .2, 2.1, zf + .08), (m - .2, 2.1, zf + .08)], V.LUZ, (0, 0, 1)); cx(F, AMAR, m - .07, zf + .08, m + .07, zf + .12, .26, base=2.22); V.sombra(F, a, zf - 3.9, b, zf + .1, .24, .8)
def sanatorio(F, q):
    """Sanatorio: predio branco e comprido de tres andares, com galerias envidracadas viradas ao sol para os doentes apanharem ar puro."""
    x, zf, w = frente(q); a, b = x + .1, x + w - .1; m = x + w / 2; h = 4.3; z = zf - .55; VR.corpo(F, CAL, a, b, zf - 4.0, z, h, .9)
    for s in (-1, 1):
        u0, u1 = sorted((m + s * 1.35, m + s * (w / 2 - .45)))
        for hh in (.45, 1.75, 3.0):
            V.bloco3(F, SILHAR, u0 - .08, u1 + .08, z, z + .48, hh - .16, hh - .02); F.sul(V.COR, u0, u1, z + .05, hh, hh + .95, uv=T(VIDRO)); n = 3; e = (u1 - u0) / n
            for k in range(n + 1): cx(F, BRANCO, u0 + e * k - .05, z + .34, u0 + e * k + .05, z + .44, 1.0, base=hh - .02)
            cx(F, BRANCO, u0 - .05, z + .36, u1 + .05, z + .43, .08, base=hh + .34); cx(F, VERDE, u0 - .08, z, u1 + .08, z + .5, .08, base=hh + .97)
    F.bloco(CREME, m - 1.25, z - .8, m + 1.25, z + .5, h + .25, topo=False); F.tampo(TOPO, m - 1.25, z - .8, m + 1.25, z + .5, h + .25); zc = z + .5; V.moldura(F, m - 1.3, m + 1.3, zc, h + .05, h + .28, .14); F.vao(PVERDE, m - .6, m + .6, zc, 0, 1.45); V.bloco3(F, SILHAR, m - .9, m + .9, zc, zc + .45, 1.58, 1.72)
    for hh in (1.95, 3.1): PE.jan(F, m - .8, m - .12, zc, hh, hh + .85); PE.jan(F, m + .12, m + .8, zc, hh, hh + .85)
    F.empena_sul(m - 1.1, m + 1.1, zc - .02, h + .25, h + .95); cx(F, VERM, m - .07, zc, m + .07, zc + .05, .4, base=h + .35); cx(F, VERM, m - .2, zc, m + .2, zc + .05, .13, base=h + .48); V.sombra(F, a, zf - 4, b, zf, .25, 1.0)
def cristal(F, x, z, h, r, base=0, c=(VIDRO, SAL), n=6):
    """cristal de gelo de pe: prisma de bico, faces claras e escuras alternadas."""
    for i in range(n):
        t, u = 2 * math.pi * i / n + .3, 2 * math.pi * (i + 1) / n + .3; k = c[i % 2]; p = lambda a, R, y: (x + R * math.cos(a), base + y, z + R * math.sin(a)); o = (math.cos((t + u) / 2), .2, math.sin((t + u) / 2))
        if o[2] < -.6: continue
        face(F, k, [p(t, r, h * .62), p(u, r, h * .62), p(u, r * .8, 0), p(t, r * .8, 0)], o, o); face(F, BRANCO if i % 2 else k, [(x, base + h, z), (x, base + h, z), p(u, r, h * .62), p(t, r, h * .62)], (o[0], .6, o[2]), (o[0], .6, o[2]))
def curral(F, q):
    """Ginasio da Guarda: curral de granito da serra coberto de gelo, com pingentes no beiral, cristais na cumeeira e portal de madeira com uma estrela."""
    x, zf, w = dentro(q); a, b = x + .15, x + w - .15; m = x + w / 2; h = 2.5; z0 = zf - 6.2; F.caixa(a, z0, b, zf, h, topo=False); V.moldura(F, a, b, zf, h - .2, h, .12); zm = (z0 + zf) / 2; hc = h + 2.1
    u0, u1, ze = a - .32, b + .32, zf + .36; RA, n = .95, 14; e = (u1 - u0) / n      # telhado de gelo boleado: beirais e cantos em curva, neve grossa na cumeeira
    def al(u, t, d=0):
        q = max(0, 1 - min(u - u0, u1 - u) / RA); w = max(0, (t - .72) / .28); k = min(1, (q * q + w * w) ** .5); return (u, hc + (h + .22 - hc) * (t ** 1.12) - .5 * (1 - (1 - k * k) ** .5) + d * (1 - .5 * k), zm + (ze - zm) * t + d * .45)
    us = [u0, u0 + .12, u0 + .38, u0 + RA] + [u0 + RA + (u1 - u0 - 2 * RA) * k / 10 for k in range(1, 10)] + [u1 - RA, u1 - .38, u1 - .12, u1]; ts = [0, .3, .58, .76, .9, .97, 1]
    def no(u, t): s = 1 if u - u0 > u1 - u else -1; q = max(0, 1 - min(u - u0, u1 - u) / RA); return (s * 1.1 * q, .8 - .35 * q, .62 + 1.1 * max(0, t - .7))
    def pele(us, ts, d, cor, o=(0, 1, .6)):
        for p, r in zip(us, us[1:]):
            for t, v in zip(ts(p), ts(r)) if False else zip(ts, ts[1:]): V.f(F, V.COR, [al(p, t, d), al(r, t, d), al(r, v, d), al(p, v, d)], P(cor), [no(p, t), no(r, t), no(r, v), no(p, v)], o)
    pele(us, ts, 0, SAL)
    an = lambda u, t, d=0: (lambda p: (p[0], p[1], 2 * zm - p[2] + .16 * t))(al(u, t, d)); qn = lambda u, t, k=0: (lambda s_: (s_ * .8 * max(0, 1 - min(u - u0, u1 - u) / RA), .8, .6 - .28 * max(0, t - .5) + .05 * k))(1 if u - u0 > u1 - u else -1)
    for p, r in zip(us, us[1:]):                                                 # agua de tras: a mesma curva, gelo a vista no beiral
        for t, v in zip(ts, ts[1:]): V.f(F, V.COR, [an(r, t), an(p, t), an(p, v), an(r, v)], P(SAL if t < .9 else SALS), [qn(r, t), qn(p, t), qn(p, v), qn(r, v)], (0, 1, -.6))
    L = [(u, .42 + .3 * ((.7, .2, .95, .4, .8, .1)[k % 6])) for k, u in enumerate(us[1:-1])]
    for k, ((p, t), (r, v)) in enumerate(zip(L, L[1:])):                          # manta de neve de tras, com a beira as ondas
        for a0, a1, d0, d1, c in ((0, .5, .3, .34, BRANCO), (.5, .86, .34, .28, BRANCO), (.86, 1, .28, .14, SAL), (1, 1.03, .14, .0, SALS)):
            V.f(F, V.COR, [an(r, v * a0, d0), an(p, t * a0, d0), an(p, t * a1, d1), an(r, v * a1, d1)], P(c), (0, .8, .6 - .1 * a1 + .05 * (k % 2)), (0, 1, -.6))
    for u, t, l in ((2.2, .74, .16), (5.1, .8, .14), (7.6, .74, .16), (9.9, .8, .14)): V.f(F, V.COR, [an(a + u + .15, t, .03), an(a + u - .15, t, .03), an(a + u - .05, t + l, .1), an(a + u + .05, t + l, .1)], P(BRANCO), (0, .8, .6), (0, 1, -.6))
    L = [(u, .3 + .2 * ((.1, .8, .35, 1, .25, .65)[k % 6])) for k, u in enumerate(us[1:-1])]
    for k, ((p, t), (r, v)) in enumerate(zip(L, L[1:])):                          # manta de neve: lombo alto e beira redonda
        for (a0, b0, d0), (a1, b1, d1), c in (((0, 0, .3), (.55, .55, .34), BRANCO), ((.55, .55, .34), (.88, .88, .28), BRANCO), ((.88, .88, .28), (1, 1, .14), SAL), ((1, 1, .14), (1.01, 1.01, .0), SALS)):
            V.f(F, V.COR, [al(p, t * a0, d0), al(r, v * b0, d0), al(r, v * b1, d1), al(p, t * a1, d1)], P(c), (0, .8, .62 + .12 * a1 + .06 * (k % 2)), (0, 1, .6))
    for u, t, l in ((1.6, .6, .2), (4.0, .66, .16), (8.2, .6, .2), (10.6, .68, .14)):              # pingos que escorreram e gelaram: nervuras em relevo
        V.f(F, V.COR, [al(a + u - .14, t, .02), al(a + u, t - .04, .2), al(a + u - .1, t + l, .16), al(a + u - .2, t + l, .02)], P(BRANCO), (-.5, .8, .3), (-.3, 1, .4)); V.f(F, V.COR, [al(a + u, t - .04, .2), al(a + u + .14, t, .02), al(a + u + .02, t + l, .02), al(a + u - .1, t + l, .16)], P(SALS), (.7, .5, .3), (.3, 1, .4))
    n = 14; e = (u1 - .5 - u0 - .5) / n; u0, u1, ze = u0 + .5, u1 - .5, ze - .04
    for k in range(n):
        u, v = u0 + e * k, u0 + e * (k + 1); face(F, VIDRO, [(u, h + .0, ze), (v, h + .0, ze), (v, h - .2, ze - .1), (u, h - .2, ze - .1)], V.LUZ, (0, 0, 1))
        for d, l in ((.25, .42 + .4 * h_(k, 1)), (.74, .28 + .34 * h_(k, 2))):
            for c, o, w in ((VIDRO, .02, .15), (BRANCO, .04, .09)): face(F, c, [(u + e * d - w, h - .1, ze + o), (u + e * d + w, h - .1, ze + o), (u + e * d, h - .1 - l * (1 if w > .1 else .8), ze + o), (u + e * d, h - .1 - l * (1 if w > .1 else .8), ze + o)], V.LUZ, (0, 0, 1))
    for u, l in ((a, False), (b, True)): F.empena_lado(u, z0, zf, h, hc - .3, l)
    for u, hh, r in ((-4.6, .9, .28), (-4.0, .55, .2), (-2.2, .6, .2), (0, 1.5, .42), (-.55, .9, .26), (.6, .8, .24), (2.3, .65, .2), (4.1, .95, .28), (4.7, .5, .2)): cristal(F, m + u, zm + .2, hh, r, hc + .12)
    F.caixa(m - 1.7, zf - .2, m - 1.15, zf + .34, 2.35); F.caixa(m + 1.15, zf - .2, m + 1.7, zf + .34, 2.35); cx(F, MADE, m - 1.95, zf - .1, m + 1.95, zf + .42, .34, base=2.3); cx(F, MAD, m - 2.05, zf - .12, m + 2.05, zf + .46, .1, base=2.64); capa(F, m - 2.0, zf - .1, m + 2.0, zf + .44, 2.74, .12); V.porta_casa(F, m, zf)
    c, y = (m, 3.45); S = [(c + (.62 if k % 2 == 0 else .27) * math.sin(math.pi * k / 5), y + (.62 if k % 2 == 0 else .27) * math.cos(math.pi * k / 5)) for k in range(10)]; zs = zf + .44      # estrela
    for k in range(0, 10, 2): face(F, AMAR, [(c, y, zs + .08), (*S[(k - 1) % 10], zs), (*S[k], zs), (*S[(k + 1) % 10], zs)], V.LUZ, (0, 0, 1))
    F.caixa(m - .1, zf + .1, m + .1, zf + .36, .4, base=2.74)
    for s in (-1, 1):
        for u in (2.55, 3.95, 5.35): PE.jan(F, m + s * u - .42, m + s * u + .42, zf, .85, 1.75); capa(F, m + s * u - .5, zf, m + s * u + .5, zf + .14, .8, .07)
        cristal(F, m + s * 2.2, zf + .2, .85, .2); cristal(F, m + s * 5.9, zf + .15, 1.1, .25); cristal(F, m + s * 6.05, zf + .3, .6, .16)
    V.sombra(F, a, z0, b, zf + .15, .28, .9)
# ---------- bichos e pedras ----------
def pinta(F, c, n0):
    F.q[V.COR] = F.q[V.COR][:n0] + [(n, [tuple(v[:3]) + P(c)[j] + tuple(v[5:]) for j, v in enumerate(vs)]) for n, vs in F.q[V.COR][n0:]]
def bola(F, c, x, z, rx, rz, h, b, n=7): k = len(F.q.get(V.COR, [])); V.moita(F, x, z, rx, rz, h, b, mat=V.COR, n=n, aneis=((.6, 0), (1, .3), (.85, .75))); pinta(F, c, k)
def ovelha(F, x, y):
    """ovelha bordaleira da serra: la branca as almofadas, focinho e patas escuras."""
    m, z = x + .5, y + .6
    for a, b in ((-.24, -.1), (.2, -.1), (-.24, .12), (.2, .12)): cx(F, PRETO, m + a - .05, z + b - .04, m + a + .05, z + b + .05, .22)
    bola(F, BRANCO, m - .04, z, .42, .28, .46, .18, 8); bola(F, CREM, m - .3, z + .02, .2, .22, .3, .32, 6); bola(F, CREM, m + .16, z + .04, .2, .2, .3, .36, 6); bola(F, PRETO, m + .44, z + .08, .15, .14, .26, .36, 6); bola(F, BRANCO, m + .38, z + .04, .13, .12, .16, .56, 6)
    for s in (-1, 1): cx(F, PRETO, m + .42 + s * .15 - .05, z + .06, m + .42 + s * .15 + .05, z + .12, .06, base=.52)
    V.sombra(F, x + .1, y + .35, x + .9, y + .85, .1, .2)
def cao_serra(F, x, y):
    """cao da Serra da Estrela sentado: amarelado, mascara escura e peito claro."""
    m, z = x + .5, y + .62; bola(F, MAD, m - .05, z - .08, .3, .28, .5, 0, 8); bola(F, MAD, m + .02, z + .04, .22, .2, .5, .22, 7); bola(F, CREM, m + .04, z + .16, .14, .1, .36, .2, 6)
    for s in (-1, 1): cx(F, CREM, m + .04 + s * .12 - .06, z + .14, m + .04 + s * .12 + .06, z + .32, .12); cx(F, MAD, m + .04 + s * .12 - .05, z + .12, m + .04 + s * .12 + .05, z + .22, .3)
    bola(F, MAD, m + .06, z + .06, .22, .2, .36, .64, 8); bola(F, PRETO, m + .06, z + .2, .13, .1, .17, .68, 6)
    for s in (-1, 1): cx(F, MADE, m + .06 + s * .2 - .05, z, m + .06 + s * .2 + .05, z + .1, .2, base=.72); cx(F, PRETO, m + .06 + s * .09 - .025, z + .22, m + .06 + s * .09 + .025, z + .27, .05, base=.88)
    bola(F, MADE, m - .34, z + .06, .16, .12, .16, 0, 6); V.sombra(F, x + .1, y + .3, x + .9, y + .9, .1, .25)
def barroco(k):
    """barroco: penedo enorme e redondo de granito, equilibrado em cima de outro (2 x 2)."""
    def f(F, x, y):
        r, R3.ROCHA = R3.ROCHA, V.ROC; s = -1 if k % 2 else 1; R3.fraga(F, x + 1, y + 1.15, .98, .72, .8, 1 + k, n=8); R3.fraga(F, x + 1 + .12 * s, y + .95, .85, .66, 1.15, 3 + k, base=.62, n=8)
        if k != 1: R3.fraga(F, x + 1 - .1 * s, y + .85, .5, .42, .6, 2 + k, base=1.62, n=7)
        R3.fraga(F, x + 1 + .8 * s, y + 1.62, .3, .24, .32, 4, n=6); R3.ROCHA = r; V.sombra(F, x + .05, y + .4, x + 1.95, y + 1.8, .2, .7)
    f.__name__ = 'barroco'; return f
def giesta(F, x, y):
    """giesta em flor: moita verde coberta de amarelo."""
    for a, b, r, h in ((.34, .62, .32, .62), (.7, .7, .27, .48), (.55, .42, .28, .74)):
        V.moita(F, x + a, y + b, r, r * .8, h, 0, n=7)
        for k in range(3): t = 2.1 * k + a * 9; bola(F, AMAR, x + a + r * .62 * math.cos(t), y + b + r * .5 * abs(math.sin(t)), .12, .1, .17, h * (.55 + .16 * k), 5)
    V.sombra(F, x + .1, y + .3, x + .95, y + .95, .08, .2)
def queijaria(F, q):
    """queijaria da serra: casa de granito com alpendre de madeira e os queijos a curar na prateleira."""
    x, zf, w = dentro(q); ED.casa_pedra(F, q, 1); a, b = x + .15, x + w - .15
    for u in (a + .05, a + 1.45): cx(F, MADE, u, zf + .5, u + .1, zf + .6, 1.35)
    for k in range(5): u = a - .08 + .345 * k; face(F, (MAD, MADE)[k % 2], [(u, 1.72, zf + .02), (u + .345, 1.72, zf + .02), (u + .345, 1.36, zf + .72), (u, 1.36, zf + .72)], (0, .9, .4), (0, 1, .4))
    for hh in (.35, .75): cx(F, MAD, a + .06, zf + .12, a + 1.5, zf + .5, .07, base=hh); [V.torno(F, a + .3 + .32 * k, zf + .32, [(.14, hh + .07), (.15, hh + .14), (.14, hh + .21), (.02, hh + .23)], V.COR, 7, P((AMAR, CREM)[(k + int(hh * 10)) % 2])) for k in range(4)]
def sebe_neve(F, x, y):
    """sebe de buxo com uma crista de neve (2 x 1)."""
    V.moita(F, x + .5, y + .6, .56, .36, .6, 0, n=7, p=.8); V.moita(F, x + 1.5, y + .6, .56, .36, .6, 0, n=7, p=.8); [bola(F, BRANCO, x + u, y + .52, .46, .28, .18, .48, 7) for u in (.5, 1.5)]
def boneco(F, x, y):
    """boneco de neve com cenoura, cachecol vermelho e um tacho na cabeca."""
    m, z = x + .5, y + .6; bola(F, BRANCO, m, z, .4, .34, .62, 0, 9); bola(F, BRANCO, m, z, .28, .25, .44, .5, 8); cx(F, VERM, m - .2, z - .14, m + .2, z + .22, .1, base=.84); cx(F, VERM, m + .08, z + .2, m + .2, z + .27, .34, base=.56); bola(F, BRANCO, m, z, .22, .2, .36, .9, 8)
    for s in (-1, 1): cx(F, PRETO, m + s * .09 - .025, z + .17, m + s * .09 + .025, z + .22, .06, base=1.1); V.f(F, V.POR, [(m + s * .24, .78, z), (m + s * .66, 1.08, z), (m + s * .66, 1.02, z), (m + s * .24, .7, z)], [(60, 80), (180, 80), (180, 110), (60, 110)], V.LUZ, (0, 0, 1))
    cx(F, MAD, m - .03, z + .18, m + .03, z + .38, .06, base=1.02); V.torno(F, m, z, [(.25, 1.2), (.25, 1.25), (.17, 1.27), (.17, 1.48)], V.COR, 8, P(PRETO), topo=None); V.sombra(F, x + .15, y + .3, x + .85, y + .9, .1, .25)
def cancela_n(F, x, y):
    """cancela da estrada cortada: barra vermelha e branca atravessada na rua (1 x 2), com um monte de neve atras."""
    for z in (y + .12, y + 1.72): cx(F, MADE, x + .36, z, x + .58, z + .2, 1.05); bola(F, BRANCO, x + .47, z + .1, .15, .14, .12, 1.03, 6)
    for k in range(6): cx(F, VERM if k % 2 else BRANCO, x + .4, y + .22 + .27 * k, x + .54, y + .22 + .27 * (k + 1), .2, base=.72)
