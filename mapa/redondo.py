"""Cantos, arestas e telhados arredondados (pedido do dono, aprovado a 30/12/2026). BORDAS=0 no ambiente volta as formas a direito.
Um vertice pode levar uma normal propria (6.o elemento): a luz passa a variar dentro da face e as arestas deixam de ser vincadas."""
import math
import genmapa as GM
from formas import Forma, G, D, TELHA, TIJOLO, PORTA, JANELA
def uni(n): m = (n[0] ** 2 + n[1] ** 2 + n[2] ** 2) ** .5 or 1; return tuple(k / m for k in n)
def i511(n): return tuple(int(round(511 * k)) for k in uni(n))
def face(F, mat, pts, uvs, ns, fora=None):
    """quad com uma normal por vertice. pts: (x, h, z)."""
    s = tuple(sum(n[k] for n in ns) for k in (0, 1, 2)); F.junta(mat, i511(s), [(F.X(x), F.Y(h), F.Z(z), int(u), int(v), i511(n)) for (x, h, z), (u, v), n in zip(pts, uvs, ns)], fora or s)
_sul, _caixa, _bacia, _empena_sul, _piramide = Forma.sul, Forma.caixa, Forma.bacia, Forma.empena_sul, Forma.piramide
def arco(cx, cz, r, a0, a1, n): return [(cx + r * math.cos(t), cz + r * math.sin(t), math.cos(t), math.sin(t)) for t in (math.radians(a0 + (a1 - a0) * i / n) for i in range(n + 1))]
def contorno(x0, z0, x1, z1, r, n):
    """quatro arcos (NO, SO, SE, NE), a andar de oeste para sul e para leste."""
    return arco(x0 + r, z0 + r, r, 270, 180, n), arco(x0 + r, z1 - r, r, 180, 90, n), arco(x1 - r, z1 - r, r, 90, 0, n), arco(x1 - r, z0 + r, r, 0, -90, n)
def topo_redondo(F, mat, x0, z0, x1, z1, r, n, h):
    """tampo de cantos redondos, em faixas de norte para sul."""
    no, so, se, ne = contorno(x0, z0, x1, z1, r, n); esq = [p[:2] for p in no + so]; dire = [p[:2] for p in ne[::-1] + se[::-1]]
    for (a, b), (c, d) in zip(zip(esq, dire), zip(esq[1:], dire[1:])):
        if abs(a[1] - c[1]) < 1e-6: continue
        q = [a, b, d, c]; u0 = int(x0 * 256) // 512 * 512; v0 = int(z0 * 256) // 512 * 512; F.junta(mat, (0, 511, 0), [(F.X(x), F.Y(h), F.Z(z), int(x * 256) - u0, int(z * 256) - v0) for x, z in q], (0, 1, 0))
def caixa(F, x0, z0, x1, z1, h, base=0, sul=True, leste=True, oeste=True, topo=True):
    e = F.esc; w, d, hh = (x1 - x0) * e, (z1 - z0) * e, h * e
    if getattr(F, 'plano', False) or not (sul and leste and oeste) or hh < .1 or min(w, d) < .16: return _caixa(F, x0, z0, x1, z1, h, base, sul, leste, oeste, topo)
    t = base + h
    if min(w, d) < .85 or hh < .5 or (hh < .7 and max(w, d) > 6):                                 # peca pequena: arestas de cima chanfradas, sem mais faces
        b = min(.09, .22 * w, .22 * d, .5 * hh) / e if topo else 0; k = .75
        for a, c, n in (((x0, z1), (x1, z1), (0, 0, 1)), ((x1, z1), (x1, z0), (1, 0, 0)), ((x0, z0), (x0, z1), (-1, 0, 0))):
            ins = lambda p: (p[0] + (b if p[0] == x0 else -b), p[1] - (b if p[1] == z1 else 0))
            nn = lambda p: uni((n[0] + .45 * (1 if p[0] == x1 else -1), 0, n[2] + .45 * (1 if p[1] == z1 else -1)))
            na, nc = nn(a), nn(c); L = int((abs(c[0] - a[0]) + abs(c[1] - a[1])) * 256); u = int((a[0] if n[2] else a[1]) * 256) % 512; V = int(h * 256); up = lambda m: uni((m[0], k, m[2])); A, C = ins(a), ins(c)
            uv = [(u, 0), (u + L, 0), (u + L, V), (u, V)] if n[2] else [(40, 40), (44, 40), (44, 44), (40, 44)]
            face(F, G, [(A[0], t, A[1]), (C[0], t, C[1]), (c[0], base, c[1]), (a[0], base, a[1])], uv, [up(na), up(nc), nc, na], n)
        if topo: F.tampo(D, x0 + b, z0, x1 - b, z1 - b, t)
        return
    r = min(.62 if hh > 2.6 else .42, .3 * w, .3 * d) / e; n = 2; b = min(.24, .3 * hh) / e if topo else 0; cima = t - b
    F.sul(G, x0 + r, x1 - r, z1, base, cima); F.lado(G, x1, z0 + r, z1 - r, base, cima, True); F.lado(G, x0, z0 + r, z1 - r, base, cima, False)
    C = contorno(x0, z0, x1, z1, r, n); V = int((cima - base) * 256); passo = int(r * math.pi / 2 / n * 256)
    for q, u0 in ((C[1], int((x0 + r) * 256) % 512 - n * passo + 512), (C[2], int((x1 - r) * 256) % 512)):
        for i in range(n): p, s = q[i], q[i + 1]; face(F, G, [(p[0], cima, p[1]), (s[0], cima, s[1]), (s[0], base, s[1]), (p[0], base, p[1])], [(u0 + i * passo, 0), (u0 + (i + 1) * passo, 0), (u0 + (i + 1) * passo, V), (u0 + i * passo, V)], [(p[2], 0, p[3]), (s[2], 0, s[3]), (s[2], 0, s[3]), (p[2], 0, p[3])])
    if hh > 2.6 and base == 0:                                                                     # torres: laje escura no canto, onde se via o chao claro por tras da curva
        for a, c in ((x0, x0 + r), (x1 - r, x1)): F.tampo(G, a, z1 - r, c, z1, .08 / e, uv=(20, 60, 20, 60))
    if not topo: return
    anel = [p for q in C for p in q]
    for p, s in zip(anel, anel[1:]):
        if p[3] + s[3] < -1.2 or abs(p[0] - s[0]) + abs(p[1] - s[1]) < 1e-6: continue
        I = lambda q: (q[0] - b * q[2], t, q[1] - b * max(0, q[3])); L = int(((p[0] - s[0]) ** 2 + (p[1] - s[1]) ** 2) ** .5 * 256)
        N0 = lambda q: uni((q[2], .35, q[3])); N1 = lambda q: uni((q[2] * .45, 1, q[3] * .45)); face(F, D, [I(p), I(s), (s[0], cima, s[1]), (p[0], cima, p[1])], [(0, 0), (L, 0), (L, 40), (0, 40)], [N1(p), N1(s), N0(s), N0(p)])
    rr = max(r - b, .02); topo_redondo(F, D, x0 + b, z0, x1 - b, z1 - b, rr, n, t)
# ---------- telhados ----------
def telhado(F, x0, z0, x1, z1, h0, h1, eixo):
    """telhado de duas aguas grosso: beirais, empenas e cantos em curva, cumeeira boleada."""
    e = F.esc; R, RV, FORA = min(.5, .6 * (min(z1 - z0, x1 - x0) / 2) * e) / e, min(.36, .32 * (h1 - h0) * e) / e, .12 / e; A0, A1, B0, B1 = (x0, x1, z0, z1) if eixo == 'x' else (z0, z1, x0, x1)
    A0 -= FORA; A1 += FORA; B0 -= FORA; B1 += FORA; L = A1 - A0; S = (B1 - B0) / 2; inc = (h1 - h0) / S; h0 = h0 + .02 + .16 / e      # sobe o que a curva desce por cima das paredes, senao elas furavam a beira
    f = lambda d: 0 if d >= R else 1 - (1 - ((R - d) / R) ** 2) ** .5
    def pt(a, s, lado):
        da, ds = min(a, L - a), s; h = h0 + inc * s; u, v = max(0, R - da), max(0, R - ds)
        if u and v: k = max(u, v) / math.hypot(u, v); u2, v2 = u * k, v * k; a = a + (u - u2) * (1 if a < L / 2 else -1); s = s + (v - v2); h = h0 + inc * s; q = max(u, v) / R; h -= RV * (1 - (1 - q * q) ** .5)
        else: h -= RV * max(f(da), f(ds))
        c = max(0, (s - (S - .3 / e)) / (.3 / e)); h -= .07 / e * c * c
        A, B = A0 + a, (B1 - s if lado > 0 else B0 + s); return (A, h, B) if eixo == 'x' else (B, h, A)
    def nor(a, s, lado):
        da, ds = min(a, L - a), s; na = max(0, (R - da) / R) * (-1 if a < L / 2 else 1); nb = max(0, (R - ds) / R); y = (1 - min(.97, max(abs(na), nb)) ** 2) ** .5
        c = min(1, max(0, (s - (S - .5 / e)) / (.5 / e))); b = (inc * (1 - .85 * c)) * .9 + nb * 1.2; n = uni((na * 1.2, max(y, .12), b * lado)); return n if eixo == 'x' else (n[2], n[1], n[0])
    pecas = max(1, int(round(L * e))); la = sorted(set([0, .3 * R, R, L - R, L - .3 * R, L] + [L * i / pecas for i in range(1, pecas)]))
    la = [a for k, a in enumerate(la) if k in (0, len(la) - 1) or a in (.3 * R, R, L - R, L - .3 * R) or (a - R > .2 / e and L - R - a > .2 / e)]; TA = L / pecas
    if getattr(F, 'leve', False): la = [a for a in la if a not in (.3 * R, L - .3 * R)]
    so_ = getattr(F, 'solto', False)                                       # modelo solto: a telha repete, por isso o meio do telhado e uma face so
    if so_: la = [0, .3 * R, R, L - R, L - .3 * R, L]
    corr = max(1, int(round(e * (S * S + (h1 - h0) ** 2) ** .5))); TS = S / corr
    for lado in (1, -1):
        ls = sorted(set([0, .3 * R, R, S] + [TS * j for j in range(1, corr)])) if (lado > 0 or eixo == 'z') and not getattr(F, 'leve', False) else sorted(set([0, R, S] + [TS * j for j in range(1, corr)])); ls = [s for s in ls if s in (0, .3 * R, R, S) or s - R > .2 / e]
        if so_: ls = [0, .3 * R, R, S] if lado > 0 or eixo == 'z' else [0, R, S]
        for s0, s1 in zip(ls, ls[1:]):
            j = 0 if so_ else int(s0 / TS + 1e-6); vb, vc = 256 - (s0 / TS - j) * 256, 256 - (s1 / TS - j) * 256; vc = vc if so_ else max(0, vc)
            for a0, a1 in zip(la, la[1:]):
                i = 0 if so_ else int(a0 / TA + 1e-6); ua, ub = (a0 / TA - i) * 256, (a1 / TA - i) * 256; ub = ub if so_ else min(256, ub)
                face(F, TELHA, [pt(a0, s0, lado), pt(a1, s0, lado), pt(a1, s1, lado), pt(a0, s1, lado)], [(ua, vb), (ub, vb), (ub, vc), (ua, vc)], [nor(a0, s0, lado), nor(a1, s0, lado), nor(a1, s1, lado), nor(a0, s1, lado)], (0, 1, 0))
def beirado(F, a, b, z, ha, hb, hc=None):
    """beirado claro e boleado por baixo da telha: a direito (ha = hb) ou a acompanhar as duas aguas de uma empena (hc = altura ao meio)."""
    e = F.esc; o, g = .13 / e, .3 / e; tr = [(a, ha, b, hb)] if hc is None else [(a, ha, (a + b) / 2, hc), ((a + b) / 2, hc, b, hb)]
    for x0, h0, x1, h1 in tr:
        L = int((x1 - x0) * 256); c, m = (0, .75, .65), (0, -.35, .95)
        face(F, D, [(x0, h0, z + o), (x1, h1, z + o), (x1, h1 - g, z + .02), (x0, h0 - g, z + .02)], [(0, 70), (L, 70), (L, 120), (0, 120)], [c, c, m, m], (0, 0, 1))
def telhado_ew(F, x0, z0, x1, z1, h0, h1, empenas=True):
    telhado(F, x0, z0, x1, z1, h0, h1, 'x'); k = .1 / F.esc
    if not getattr(F, 'leve', False) and (h1 - h0) * F.esc > .8: beirado(F, x0 + .2 / F.esc, x1 - .2 / F.esc, z1 - .03 / F.esc, h0 - .16 / F.esc, h0 - .16 / F.esc)
    if empenas: F.empena_lado(x0 + k, z0, z1, h0 - .02, h1 - .12 / F.esc, False); F.empena_lado(x1 - k, z0, z1, h0 - .02, h1 - .12 / F.esc, True)
def telhado_ns(F, x0, z0, x1, z1, h0, h1, empena=True):
    telhado(F, x0, z0, x1, z1 + (.04 if empena else -.4) / F.esc, h0, h1, 'z')               # sem empena ha um frontao a frente: o telhado recua
    if empena: d = .3 / F.esc; _empena_sul(F, x0 + .03, x1 - .03, z1 + .02 / F.esc, h0 - d + .1 / F.esc, h1 - d * 1.2 + .1 / F.esc); beirado(F, x0 + .05, x1 - .05, z1 + .02 / F.esc, h0 - d + .18 / F.esc, h0 - d + .18 / F.esc, h1 - d * 1.25 + .18 / F.esc)      # a moldura entra por baixo da telha: nao fica fresta
def empena_sul(F, x0, x1, z, h0, h1):
    """frontao com capeamento boleado nas duas aguas."""
    _empena_sul(F, x0, x1, z, h0, h1); e = F.esc; xm = (x0 + x1) / 2; o, g = .13 / e, .13 / e
    for a, s in ((x0, -1), (x1, 1)):
        nf, nc = (s * .25, .35, .9), (s * .45, .9, .3); L = int(abs(xm - a) * 256)
        face(F, D, [(a, h0 + g, z + o * .55), (xm, h1 + g, z + o * .55), (xm, h1 - g * .4, z + o), (a, h0 - g * .4, z + o)], [(0, 0), (L, 0), (L, 44), (0, 44)], [nc, nc, nf, nf], (0, .2, 1))
        face(F, D, [(a, h0 + g, z - .1 / e), (xm, h1 + g, z - .1 / e), (xm, h1 + g, z + o * .55), (a, h0 + g, z + o * .55)], [(0, 0), (L, 0), (L, 44), (0, 44)], [(s * .5, 1, 0)] * 2 + [nc, nc], (0, 1, 0))
def piramide(F, x0, z0, x1, z1, h0, h1, mat=G):
    """coruchel redondo, um pouco abaulado."""
    w = (x1 - x0) * F.esc; cx, cz, R = (x0 + x1) / 2, (z0 + z1) / 2, (x1 - x0) / 2 * 1.08; n = 10 if w > 1 else 6; inc = (x1 - x0) / 2 / (h1 - h0)
    an = [(1, 0), (.8, .3), (.45, .65), (0, 1)] if w > 1 else [(1, 0), (0, 1)]
    for (r0, a0), (r1, a1) in zip(an, an[1:]):
        for i in range(n):
            t0, t1 = 2 * math.pi * i / n, 2 * math.pi * (i + 1) / n; m = (t0 + t1) / 2
            if math.sin(m) < -.6: continue
            P = lambda t, r, a: (cx + R * r * math.cos(t), h0 + (h1 - h0) * a, cz + R * r * math.sin(t)); N = lambda t: uni((math.cos(t), inc + .25, math.sin(t))); la = int(2 * math.pi * R / n * 256); H = int((h1 - h0) * 256)
            face(F, mat, [P(t0, r1, a1), P(t1, r1, a1), P(t1, r0, a0), P(t0, r0, a0)] if r1 else [P(t0, r0, a0), P(t1, r0, a0), P(m, 0, 1), P(m, 0, 1)], [(i * la % 512, H - H * a1), (i * la % 512 + la, H - H * a1), (i * la % 512 + la, H - H * a0), (i * la % 512, H - H * a0)] if r1 else [(i * la % 512, H - H * a0), (i * la % 512 + la, H - H * a0), (i * la % 512 + la // 2, 0), (i * la % 512 + la // 2, 0)], [N(t0), N(t1), N(t1), N(t0)] if r1 else [N(t0), N(t1), N(m), N(m)])
def bacia(F, x0, z0, x1, z1, h, b=.2, base=0, fundo=.14):
    """tanque de cantos redondos e rebordo boleado."""
    n = 2; r = min(.5, .34 * min(x1 - x0, z1 - z0)); ri = max(.06, r - b * .6); t = base + h; k = min(.07, b * .35); fora, dentro = contorno(x0, z0, x1, z1, r, n), contorno(x0 + b, z0 + b, x1 - b, z1 - b, ri, n)
    P, Q = [p for q in fora for p in q], [p for q in dentro for p in q]; P.append(P[0]); Q.append(Q[0]); u = 0
    for i in range(len(P) - 1):
        p, s, a, c = P[i], P[i + 1], Q[i], Q[i + 1]; L = int(((p[0] - s[0]) ** 2 + (p[1] - s[1]) ** 2) ** .5 * 256)
        if L < 2: continue
        up = lambda m: uni((m[2], 1.1, m[3])); I = lambda m: (m[0] - k * m[2], t, m[1] - k * m[3])
        if p[3] + s[3] > -.9: face(F, G, [I(p), I(s), (s[0], base, s[1]), (p[0], base, p[1])], [(u, 0), (u + L, 0), (u + L, h * 256), (u, h * 256)], [up(p), up(s), (s[2], 0, s[3]), (p[2], 0, p[3])])
        face(F, D, [(a[0], t, a[1]), (c[0], t, c[1]), I(s), I(p)], [(0, 0), (L, 0), (L, b * 256), (0, b * 256)], [(0, 1, 0), (0, 1, 0), up(s), up(p)], (0, 1, 0))
        if p[3] + s[3] < -.5: face(F, G, [(a[0], t, a[1]), (c[0], t, c[1]), (c[0], t - fundo - .1, c[1]), (a[0], t - fundo - .1, a[1])], [(0, 0), (L, 0), (L, 40), (0, 40)], [(-a[2], .3, -a[3]), (-c[2], .3, -c[3])] * 2)
        u = (u + L) % 512
    j = t - fundo
    if getattr(F, 'solto', False): z_ = z0 + b + .035; face(F, G, [(x0 + b + ri * .4, t - .01, z_), (x1 - b - ri * .4, t - .01, z_), (x1 - b - ri * .4, j - .05, z_), (x0 + b + ri * .4, j - .05, z_)], [(0, 60), ((x1 - x0) * 200, 60), ((x1 - x0) * 200, 110), (0, 110)], [(0, .4, .8)] * 4, (0, 0, 1))      # face de tras por cima da agua
    for m_, hh in (('sea_un', j - .09), ('sea_on', j)): topo_redondo(F, m_, x0 + b, z0 + b, x1 - b, z1 - b, ri, n, hh)
def aplica():
    Forma.caixa, Forma.telhado_ew, Forma.telhado_ns, Forma.empena_sul, Forma.piramide, Forma.bacia = caixa, telhado_ew, telhado_ns, empena_sul, piramide, bacia
# ---------- Braga: fachadas com cunhais, molduras e cimalhas boleadas ----------
def aplica_braga(FB, SILHAR, PAREDES, CLARAS, JN):
    _par, _junta, _acaba, _vao = FB.parede, FB.junta, FB.acaba_lado, FB.vao
    def junta(F, mat, n, vs, fora):
        if mat in CLARAS and any(len(v) > 5 for v in vs): vs = [tuple(v[:5]) + ((i511((v[5][0] * .55, 511 * .75 + v[5][1] * .4, v[5][2] * .55)),) if len(v) > 5 else ()) for v in vs]
        _junta(F, mat, n, vs, fora)
    def faixas(F, h0, h1):
        h = h1
        if getattr(F, 'leve', False): yield h0, h1, 0, int((h1 - h0) * 200); return            # uma so face de alto a baixo, com a laje de granito a repetir
        while h > h0 + .01:
            b = max(h0, h - 2.2 / F.esc); b = h0 if b - h0 < .5 / F.esc else b; yield b, h, SILHAR * 256 + 6, SILHAR * 256 + min(250, int((h - b) * F.esc * 200) + 6); h = b      # pecas altas: a pedra estica um pouco, para poupar faces
    def nl(F, ns): return [uni((n[0] * .7, .8, n[2] * .7)) for n in ns] if getattr(F, 'leve', False) else ns      # a laje leva luz de cima, como as fachadas
    def parede(F, faixa, x0, x1, z, h0, h1):
        e = F.esc; w, hh = (x1 - x0) * e, (h1 - h0) * e
        if getattr(F, 'plano', False): return _par(F, faixa, x0, x1, z, h0, h1)
        if faixa == SILHAR and w > 1.8 and hh < .5:                                                    # friso: moldura boleada
            o = .12 / e; L = int((x1 - x0) * e * 256); d = h1 - h0; v = SILHAR * 256; pr = ((h1, 0, (0, 1, .15)), (h1 - .3 * d, o, (0, .55, .85)), (h0 + .3 * d, o, (0, -.25, 1)), (h0, 0, (0, -.7, .7)))
            for (ha, oa, na), (hb, ob, nb) in zip(pr, pr[1:]): face(F, PAREDES, [(x0, ha, z + oa), (x1, ha, z + oa), (x1, hb, z + ob), (x0, hb, z + ob)], [(0, v + 20), (L, v + 20), (L, v + 60), (0, v + 60)], [na, na, nb, nb], (0, .1, 1))
            return
        if faixa == SILHAR and w < .7 and hh > 1:                                                      # pilastra: meia coluna
            xm = (x0 + x1) / 2; o = .1 / e; u = int(w * 128)
            for b, h, va, vb in faixas(F, h0, h1):
                face(F, D if getattr(F, 'leve', False) else PAREDES, [(x0, h, z), (xm, h, z + o), (xm, b, z + o), (x0, b, z)], [(24, va), (24 + u, va), (24 + u, vb), (24, vb)], nl(F, [(-.9, 0, .45), (0, 0, 1)] + [(0, 0, 1), (-.9, 0, .45)]), (0, 0, 1))
                face(F, D if getattr(F, 'leve', False) else PAREDES, [(xm, h, z + o), (x1, h, z), (x1, b, z), (xm, b, z + o)], [(24 + u, va), (24 + 2 * u, va), (24 + 2 * u, vb), (24 + u, vb)], nl(F, [(0, 0, 1), (.9, 0, .45)] + [(.9, 0, .45), (0, 0, 1)]), (0, 0, 1))
            return
        _par(F, faixa, x0, x1, z, h0, h1)
    def acaba_lado(F, x, z0, z1, h0, h1, leste, cornija=True):
        _acaba(F, x, z0, z1, h0, h1, leste, cornija); e = F.esc; s = 1 if leste else -1; r, o = .44 / e, .13 / e; cx, cz = x + s * (o - r), z1 + o - r
        q = arco(cx, cz, r, 90, 0 if leste else 180, 2); u = int(r * e * .55 * 256)
        for b, h, va, vb in faixas(F, h0, h1 + .02):
            for i in range(len(q) - 1): p, w = q[i], q[i + 1]; face(F, D if getattr(F, 'leve', False) else PAREDES, [(p[0], h, p[1]), (w[0], h, w[1]), (w[0], b, w[1]), (p[0], b, p[1])], [(24 + i * u, va), (24 + i * u + u, va), (24 + i * u + u, vb), (24 + i * u, vb)], nl(F, [(p[2], 0, p[3]), (w[2], 0, w[3]), (w[2], 0, w[3]), (p[2], 0, p[3])]))
    def vao(F, d, x0, x1, z, h0, h1, f=.06):
        _vao(F, d, x0, x1, z, h0, h1, f)
        if d == JN and F.esc > 1:                                                                      # peitoril boleado (por cima cortava o frontao curvo da janela)
            e = F.esc; o = .2 / e; v = SILHAR * 256; w = int((x1 - x0) * e * 256); a, b = x0 + .02, x1 - .02; h = h0 + .06 / e
            face(F, PAREDES, [(a, h + .06 / e, z + .05), (b, h + .06 / e, z + .05), (b, h, z + o), (a, h, z + o)], [(0, v + 20), (w, v + 20), (w, v + 50), (0, v + 50)], [(0, 1, 0), (0, 1, 0), (0, .8, .6), (0, .8, .6)], (0, 1, .2))
            face(F, PAREDES, [(a, h, z + o), (b, h, z + o), (b, h - .1 / e, z + .08 / e), (a, h - .1 / e, z + .08 / e)], [(0, v + 60), (w, v + 60), (w, v + 90), (0, v + 90)], [(0, .8, .6), (0, .8, .6), (0, -.4, .9), (0, -.4, .9)], (0, 0, 1))
    FB.junta, FB.parede, FB.acaba_lado, FB.vao = junta, parede, acaba_lado, vao
