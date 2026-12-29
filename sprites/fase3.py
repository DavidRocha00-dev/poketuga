"""Fases 3 novas (rascunho 11): mais agressivas e imponentes, com pose e silhueta proprias."""
import math
import numpy as np
from engine import CFG
from r3d import Model, Frame, WORLD, unit, far_side
from designs import (WHITE, MOUTH, LO, FUR, FUR_DEEP, CRM, LEAF, NOSE, PINK, AMBER, DO, BLU, BLU_DEEP, BEL, FIN,
                     FIN_DEEP, HORN, DYEL, EO, RED, RED_DEEP, ECR, YEL, FLM, FLY, ROAR)
import designs3d as D
from designs3d import F, lerp, ring_pt, FIERCE_L, FIERCE_R

P = {}          # parametros de afinacao (para experimentar sem mexer no codigo)


def par(k, v):
    return P.get(k, v)


# =====================================================================
# AGUIA 3: voo de ataque
# =====================================================================
def fire_feather(m, f, base, d, L, w, tipf=0.42, hot=0.38, th=1.3, r1=0.12, nrm=(1, 0, 0)):
    """Pena de voo com a ponta a arder: vermelho escuro, laranja e a ponta amarela."""
    base = np.array(base, float)
    d = unit(d)
    tf, hf = f['flm'], f['fly']
    belly = 0.5
    u0 = 1.0 - tipf / (1.0 - belly)

    def dec_tip(u, v, w_, t_, f_):
        k = (u - u0) / (1 - u0)
        return np.where(u > u0, np.where(k > 1 - hot, hf, tf), f_), np.full(u.shape, 2)

    flat = lambda u, v, w_, t_, f_: (f_, np.full(u.shape, 2))
    g = m.group(0.4)
    lid = m.newlid()
    mid = base + d * (L * belly)
    fl = max(th / w, 0.08)
    m.cone(base, mid, w * 0.38, w / 2, f['dark'], g, lid, 0, flat, flat=fl, nrm=nrm)
    m.cone(mid, base + d * L, w / 2, r1, f['dark'], g, lid, 0, dec_tip, flat=fl, nrm=nrm)
    return lid


def fire_wing(m, f, sgn, S, E, W, prim, sec, cov=2.6, cw=7.0, clen=0.12, back=0.08, tipf=0.46, hot=0.42):
    """Asa aberta: primarias em leque no pulso, secundarias ao longo do braco, coberturas lisas por cima."""
    S, E, W = (np.array(p, float) * (1, 1, sgn) for p in (S, E, W))
    m.shade_class()
    k = 0
    bases = []
    for ang, L, w in prim:
        a = math.radians(ang)
        d = unit((-back, math.sin(a), sgn * math.cos(a)))
        fire_feather(m, f, W + (-1.2 + 0.22 * k, 0, 0), d, L, w, tipf=tipf, hot=hot)
        bases.append((W, d, L))
        k += 1
    for t, ang, L, w in sec:
        a = math.radians(ang)
        d = unit((-back, math.sin(a), sgn * math.cos(a)))
        base = lerp(W, E, t) if t <= 1 else lerp(E, S, t - 1)
        fire_feather(m, f, base + (-1.2 + 0.22 * k, 0, 0), d, L, w, tipf=tipf * 0.85, hot=hot * 0.6)
        bases.append((base, d, L))
        k += 1
    g = m.group(0.9)
    lid = m.newlid()
    for base, d, L in bases:
        c0 = np.array(base, float) + (1.9, 0, 0)
        m.cone(c0, c0 + d * (L * clen), cw * 0.3, cw * 0.24, f['red'], g, lid, flat=0.4, nrm=(1, 0, 0))
    m.cone(S + (1.9, 0, 0), E + (1.9, 0, 0), cov * 0.8, cov * 0.7, f['red'], g, lid, flat=0.4, nrm=(1, 0, 0))
    m.cone(E + (1.9, 0, 0), W + (1.9, 0, 0), cov * 0.7, cov * 0.5, f['red'], g, lid, flat=0.4, nrm=(1, 0, 0))
    m.shade_class(False)


def talon_leg(m, f, hip, knee, palm, toes, thigh_r=(5.6, 4.2), L=6.4, tr=1.7, claw=4.2, cdrop=(0.3, -0.75, 0)):
    """Perna de ataque: coxa de penas, tarso amarelo e dedos abertos com garras compridas e escuras."""
    hip, knee, palm = (np.array(p, float) for p in (hip, knee, palm))
    m.cone(hip, knee, thigh_r[0], thigh_r[1], f['dark'])
    g = m.group(0.6)
    lid = m.newlid()
    m.cone(knee, palm, 2.0, 2.1, f['yel'], g, lid)
    m.ell(palm, 2.6, f['yel'], g, lid=lid)
    for d in toes:
        d = unit(d)
        t = palm + d * L
        m.cone(palm, t, tr, tr * 0.85, f['yel'], g, lid)
        c = unit(d + np.array(cdrop, float))
        m.cone(t, t + c * claw, tr * 0.8, 0.15, f['talon'])


def streamer(m, f, pts, w, th=1.2, nrm=(1, 0, 0), n_dark=None):
    """Pena comprida de cauda: fita escura que acaba em chama (laranja e ponta amarela)."""
    pts = [np.array(p, float) for p in pts]
    n = len(pts) - 1
    n_dark = n - 2 if n_dark is None else n_dark
    g = m.group(0.5)
    lid = m.newlid()
    flat = lambda u, v, w_, t_, f_: (f_, np.full(u.shape, 2))
    for i in range(n):
        fam = f['dark'] if i < n_dark else (f['flm'] if i < n - 1 else f['fly'])
        k0, k1 = i / n, (i + 1) / n
        r0 = w / 2 * (0.55 + 0.45 * math.sin(math.pi * min(k0 * 1.15, 1.0)))
        r1 = w / 2 * (0.55 + 0.45 * math.sin(math.pi * min(k1 * 1.15, 1.0))) if i < n - 1 else 0.15
        m.cone(pts[i], pts[i + 1], r0, r1, fam, g, lid, 0, flat, flat=max(th / w, 0.1), nrm=nrm)
    return lid


def aguia3_frontal():
    m = Model(EO)
    f = D.eagle_fams(m)
    f['talon'] = m.fam(EO, None, None, line=EO, rim=RED_DEEP)
    roll = par('roll', -8)
    m.camera(yaw=par('yaw', 70), pitch=par('pitch', 8), at=(40, 75), roll=roll, scale=par('scale', 0.94))
    red = f['red']
    lift = F(0, -4)
    sway = F(0, 2.5)
    # cauda: tres penas compridas a arder, a ondular para o lado
    m.shade_class()
    for dz, dy, w in ((7, 4.5, 6.6), (-7, 4.5, 6.6), (0, 0, 7.6)):
        streamer(m, f, [(-6, 26, dz * 0.3), (-8, 19, dz * 0.6), (-9, 12 + dy, dz * 0.9 - sway * 0.4),
                        (-9, 5.5 + dy, dz * 1.05 - sway), (-8, -1 + dy, dz * 1.1 - sway * 1.7)], w)
    m.shade_class(False)
    # asas abertas em V, com as pontas a arder
    prim = [(82, 22, 6.6), (64, 24.5, 7.0), (46, 25, 7.4), (28, 23.5, 7.8)]
    sec = [(0.5, 6, 20.5, 9.5), (1.05, -18, 19, 10.5), (1.6, -42, 17, 10.5), (1.95, -62, 15, 10)]
    for sgn in (1, -1):
        fire_wing(m, f, sgn, (0, 46.5, 12), (-2, 53, 18), (-1, 59.5 + lift, 20.5), prim, sec)
    # pernas lancadas para a frente, garras abertas
    c = F(0, 1.0)
    TL = [(0.3, -0.25, 0.95), (0.5, -0.86, 0.3), (0.35, -0.7, -0.62)]
    TR = [(0.3, -0.25, -0.95), (0.5, -0.86, -0.3), (0.35, -0.7, 0.62)]
    talon_leg(m, f, (2, 27, 8), (10, 24, 12), (17, 20.5 + c, 14.5), TL, L=7.4, claw=5.0)
    talon_leg(m, f, (2, 26, -8), (9, 21, -11.5), (15, 16 - c, -13), TR, L=7.4, claw=5.0)
    # corpo largo
    B = m.group(3.5)
    blid = m.newlid()
    m.ell((2, 37, 0), (10.5, 12, 15.2), red, B, lid=blid)
    m.ell((0, 26.5, 0), (9, 8.8, 11.6), red, B, lid=blid)
    m.cone((1, 46, 0), (3.5, 53.5, 0), 10, 9.5, red, B, lid=blid)
    m.ell((9.3, 32.9, 0), (3.4, 10.2, 9.4), f['ecr'], B, lid=blid)
    for y, zs in ((39, (-3.6, 3.6)), (34.5, (0,)), (30, (-3.6, 3.6)), (25.5, (0,))):
        for z in zs:
            m.stroke([(12, y + 0.8, z + 1.6), (12.3, y - 0.8, z), (12, y + 0.8, z - 1.6)], ECR[1], lid=blid, on=(ECR[0],))
    # gola de penas eriçadas por baixo da cabeca
    if par('ruff', 1):
        m.shade_class()
        for z in (-12, -6.5, 0, 6.5, 12):
            b = np.array((7.5 - abs(z) * 0.22, 50, z))
            m.blade(b, b + (2.0, -8.5 + abs(z) * 0.2, z * 0.25), 7.2, 2.0, (1, 0, 0), f['dark'], belly=0.45, r1=0.12)
        m.shade_class(False)
    # cabeca grande, direita apesar da inclinacao do corpo
    H = Frame((4.5, 57.5, 0)).sub(yaw=-8, pitch=2, roll=roll * par('hroll', 0.8))
    m.shade_class()
    for z, L, tz in ((-8.5, 6.5, -12.5), (8.5, 6.5, 12.5), (-4.4, 10, -6.2), (4.4, 10, 6.2), (0, 13.5, 0)):
        D.flame(m, f, H.p(-1.5, 8.2 - abs(z) * 0.22, z), H.p(-3.5, 8.2 - abs(z) * 0.22 + L * F(1.0, 1.1), tz + F(0, 0.8)), 5.6)
    m.shade_class(False)
    G = m.group(2.6)
    hl = m.newlid()
    m.ell((0, 0, 0), (11.5, 11, 13.4), red, G, F=H, lid=hl)
    m.ell((8.6, -3.3, 0), (3.2, 5.2, 9.2), f['ecr'], G, F=H, lid=hl)
    for sgn in (1, -1):
        m.cone(H.p(10.2, 5.2, sgn * 2.4), H.p(7.2, 7.0, sgn * 9.2), 2.0, 1.5, red, G, hl)
        m.cone(H.p(1, -3, sgn * 10.5), H.p(0, -5, sgn * 14.5), 2.8, 0.8, red, G, hl)
        if par('mask', 1):
            m.ell((9.0, 2.2, sgn * 7.2), (2.6, 2.9, 5.6), f['dark'], G, F=H, lid=hl)
        m.stroke([H.p(8.6, -0.5, sgn * 8.6), H.p(7.4, -4.5, sgn * 9.6), H.p(6.4, -7.5, sgn * 8.8)], RED_DEEP, lid=hl)
    mg = m.group(0.8)
    ml = m.newlid()
    m.ell((9.4, -7.2, 0), (3.2, 3.9, 3.7), f['mouth'], mg, F=H, lid=ml)
    m.ell((10.6, -8.9, 0), (2.2, 1.2, 1.9), f['tongue'], mg, F=H, lid=ml)
    bk = m.group(1.2)
    bl = m.newlid()
    m.ell((11.2, -2.2, 0), (4.6, 3.4, 4.6), f['yel'], bk, F=H, lid=bl)
    m.cone(H.p(14.2, -2.6, 0), H.p(15.4, -7.8, 0), 2.4, 0.7, f['yel'], bk, bl)
    m.cone(H.p(9.0, -11.4, 0), H.p(12.8, -12.2, 0), 2.7, 1.4, f['yel'], tone=-1)
    eye = {'K': EO, 'W': WHITE, 'I': YEL[0]}
    m.stamp(H.p(10.0, 2.8, 6.6), FIERCE_L, eye)
    m.stamp(H.p(10.0, 2.8, -6.6), FIERCE_R, eye)
    return m.render(smax=3.0, sh=0.0)


def fire_wing2(m, f, WF, sgn, S, E, W, prim, sec, cov=2.6, cw=7.0, clen=0.12, back=0.06, tipf=0.46, hot=0.42,
               order=1):
    """Asa num referencial proprio (x = normal da asa, y = cima, z = para fora): pode ficar virada para a camara."""
    S, E, W = (np.array(p, float) * (1, 1, sgn) for p in (S, E, W))
    nrm = WF.v(1, 0, 0)
    m.shade_class()
    k = 0
    bases = []
    for ang, L, w in prim:
        a = math.radians(ang)
        d = WF.v(unit((-back, math.sin(a), sgn * math.cos(a))))
        fire_feather(m, f, WF.p(W + (order * (-1.2 + 0.22 * k), 0, 0)), d, L, w, tipf=tipf, hot=hot, nrm=nrm)
        bases.append((W, d, L))
        k += 1
    for t, ang, L, w in sec:
        a = math.radians(ang)
        d = WF.v(unit((-back, math.sin(a), sgn * math.cos(a))))
        base = lerp(W, E, t) if t <= 1 else lerp(E, S, t - 1)
        fire_feather(m, f, WF.p(base + (order * (-1.2 + 0.22 * k), 0, 0)), d, L, w, tipf=tipf * 0.85, hot=hot * 0.6,
                     nrm=nrm)
        bases.append((base, d, L))
        k += 1
    g = m.group(0.9)
    lid = m.newlid()
    up = order * 1.9
    for base, d, L in bases:
        c0 = WF.p(np.array(base, float) + (up, 0, 0))
        m.cone(c0, c0 + d * (L * clen), cw * 0.3, cw * 0.24, f['red'], g, lid, flat=0.4, nrm=nrm)
    m.cone(WF.p(S + (up, 0, 0)), WF.p(E + (up, 0, 0)), cov * 0.8, cov * 0.7, f['red'], g, lid, flat=0.4, nrm=nrm)
    m.cone(WF.p(E + (up, 0, 0)), WF.p(W + (up, 0, 0)), cov * 0.7, cov * 0.5, f['red'], g, lid, flat=0.4, nrm=nrm)
    m.shade_class(False)


def aguia3():
    """Aguia a cair sobre a presa: corpo a tres quartos, garras para a frente, asas levantadas, cauda em chama."""
    m = Model(EO)
    f = D.eagle_fams(m)
    f['talon'] = m.fam(EO, None, None, line=EO, rim=RED_DEEP)
    m.camera(yaw=par('yaw', 46), pitch=par('pitch', 10), at=(40, 75), roll=par('roll', 0), scale=par('scale', 0.9))
    red = f['red']
    lift = F(0, -4)
    sway = F(0, 2.5)
    BF = Frame((0, 40, 0)).sub(pitch=par('lean', 24))
    # cauda: tres penas compridas a arder, a esvoacar para tras
    m.shade_class()
    r0 = BF.p(-6, -13, 0)
    for dy, w, k in ((7, 6.4, 0.9), (-6, 6.4, 0.85), (0, 7.8, 1.0)):
        streamer(m, f, [r0 + (0, dy * 0.2, 0), r0 + (-9 * k, -3 + dy * 0.5, 0), r0 + (-18 * k, -9 + dy * 0.8 + sway * 0.4, 0),
                        r0 + (-26 * k, -13 + dy + sway, 0), r0 + (-34 * k, -15 + dy * 1.1 + sway * 1.8, 0),
                        r0 + (-41 * k, -14 + dy * 1.2 + sway * 2.4, 0)], w, nrm=(0, 0, 1))
    m.shade_class(False)
    # asas levantadas, viradas para a camara
    WFf = Frame(BF.p(-1, 9, 0)).sub(yaw=par('wyawf', 46))
    primf = [(64, 17.5, 6.4), (46, 19.5, 6.8), (28, 19.5, 7.2), (10, 18, 7.6)]
    secf = [(0.5, -10, 18, 9), (1.1, -32, 17, 10), (1.7, -54, 15, 10)]
    fire_wing2(m, f, WFf, 1, (0, 0, 11), (-1, 4, 16), (0, 8.5 + lift * 0.8, 20.5), primf, secf, cov=2.2)   # asa de la
    WFn = Frame(BF.p(-1, 9, 0)).sub(yaw=par('wyawn', 38))
    primn = [(74, 23, 7), (56, 26, 7.4), (38, 26.5, 7.8), (20, 25.5, 8.2)]
    secn = [(0.4, 0, 24.5, 9.5), (0.85, -20, 24, 10.5), (1.3, -40, 23, 11), (1.7, -58, 21, 11), (1.97, -72, 17, 10)]
    fire_wing2(m, f, WFn, -1, (0, 0, 11), (-1, 5, 19), (0, 10 + lift, 26), primn, secn, cov=2.0)   # asa de ca
    # pernas lancadas para a frente, garras abertas
    c = F(0, 1.0)
    TT = [(0.62, 0.78, 0.1), (1.0, 0.05, 0.0), (0.62, -0.78, -0.1), (-0.6, -0.75, 0.0)]
    talon_leg(m, f, BF.p(3, -11, 7), (15, 28, 9), (22, 25.5 + c, 10), TT, L=9.0, tr=1.6, claw=5.6, cdrop=(0.2, -0.7, 0))
    talon_leg(m, f, BF.p(3, -12, -7), (13, 21, -9.5), (19.5, 14.5 - c, -11.5), TT, L=9.0, tr=1.6, claw=5.6, cdrop=(0.2, -0.7, 0))
    # corpo largo, inclinado para tras
    B = m.group(3.5)
    blid = m.newlid()
    m.ell((2, 0, 0), (10.5, 12, 14.5), red, B, F=BF, lid=blid)
    m.ell((0, -10.5, 0), (9, 8.8, 11.2), red, B, F=BF, lid=blid)
    m.cone(BF.p(1, 9, 0), BF.p(3.5, 16, 0), 10, 9.5, red, B, lid=blid)
    m.ell((9.3, -4.1, 0), (3.4, 10.2, 9.0), f['ecr'], B, F=BF, lid=blid)
    for y, zs in ((2, (-3.6, 3.6)), (-2.5, (0,)), (-7, (-3.6, 3.6)), (-11.5, (0,))):
        for z in zs:
            m.stroke([BF.p(12, y + 0.8, z + 1.6), BF.p(12.3, y - 0.8, z), BF.p(12, y + 0.8, z - 1.6)], ECR[1], lid=blid,
                     on=(ECR[0],))
    # cabeca grande, virada para o jogador
    H = Frame(BF.p(par('hx', 9), par('hy', 19), 0)).sub(yaw=par('hyaw', 24), pitch=par('hpitch', -4))
    m.shade_class()
    for z, L, tz in ((-8.5, 6.5, -12.5), (8.5, 6.5, 12.5), (-4.4, 10, -6.2), (4.4, 10, 6.2), (0, 13.5, 0)):
        D.flame(m, f, H.p(-1.5, 8.2 - abs(z) * 0.22, z), H.p(-5.5, 8.2 - abs(z) * 0.22 + L * F(1.0, 1.1), tz + F(0, 0.8)), 5.6)
    m.shade_class(False)
    G = m.group(2.6)
    hl = m.newlid()
    m.ell((0, 0, 0), (11.5, 11, 13.4), red, G, F=H, lid=hl)
    m.ell((8.6, -3.3, 0), (3.2, 5.2, 9.2), f['ecr'], G, F=H, lid=hl)
    for sgn in (1, -1):
        m.cone(H.p(10.2, 5.2, sgn * 2.4), H.p(7.2, 7.0, sgn * 9.2), 2.0, 1.5, red, G, hl)
        m.cone(H.p(1, -3, sgn * 10.5), H.p(0, -5, sgn * 14.5), 2.8, 0.8, red, G, hl)
        m.ell((9.0, 2.2, sgn * 7.2), (2.6, 2.9, 5.6), f['dark'], G, F=H, lid=hl)
        m.stroke([H.p(8.6, -0.5, sgn * 8.6), H.p(7.4, -4.5, sgn * 9.6), H.p(6.4, -7.5, sgn * 8.8)], RED_DEEP, lid=hl)
    mg = m.group(0.8)
    ml = m.newlid()
    m.ell((9.4, -7.2, 0), (3.2, 3.9, 3.7), f['mouth'], mg, F=H, lid=ml)
    m.ell((10.6, -8.9, 0), (2.2, 1.2, 1.9), f['tongue'], mg, F=H, lid=ml)
    bk = m.group(1.2)
    bl = m.newlid()
    m.ell((11.2, -2.2, 0), (4.6, 3.4, 4.6), f['yel'], bk, F=H, lid=bl)
    m.cone(H.p(14.2, -2.6, 0), H.p(15.4, -7.8, 0), 2.4, 0.7, f['yel'], bk, bl)
    m.cone(H.p(9.0, -11.4, 0), H.p(12.8, -12.2, 0), 2.7, 1.4, f['yel'], tone=-1)
    eye = {'K': EO, 'W': WHITE, 'I': YEL[0]}
    m.stamp(H.p(10.0, 2.8, 6.6), FIERCE_L, eye)
    m.stamp(H.p(10.0, 2.8, -6.6), FIERCE_R, eye)
    if far_side() < 0:                               # costas: manto de penas escuras em V
        m.shade_class()
        for z in (-7, 7, 0):
            m.blade(BF.p(-6.5, 11 - abs(z) * 0.2, z), BF.p(-10.2, -9 + abs(z) * 0.5, z * 0.3), 11.5, 2.0, BF.v(-1, 0, 0), f['dark'],
                    belly=0.45, r1=0.15)
        m.shade_class(False)
    return m.render(smax=3.0, sh=0.0, holes=par('holes', 14))


# =====================================================================
# DRAGAO 3: de frente, peito erguido, duas asas em muralha
# =====================================================================
def bat_wing_f(m, f, WF, sgn, S, E, W, tips, root, **kw):
    """Asa de membrana num referencial proprio (x = normal, y = cima, z = para fora), espelhada por sgn."""
    cv = lambda p: WF.p(np.array(p, float) * (1, 1, sgn))
    D.bat_wing(m, f, cv(S), cv(E), cv(W), [cv(t) for t in tips], cv(root), **kw)


def leg(m, fam, g, pts, rs, paw, tone=0, low=None, low_from=None):
    """Pata articulada: cadeia de cones pelos pontos e a mao/pe (x, y, z, rx, ry, rz) no fim.
    low/low_from: a partir do troco low_from (e a mao/pe) usa a familia de cor low (luvas e meias escuras)."""
    lid = m.newlid()
    n = len(pts) - 1
    for i in range(n):
        fm = low if (low is not None and i >= low_from) else fam
        m.cone(pts[i], pts[i + 1], rs[i], rs[i + 1], fm, g, lid, tone)
    m.ell(paw[:3], paw[3:], low if low is not None else fam, g, lid=lid, tone=tone)
    return lid


DRAGON_TEETH = ['..WW.........',
                '..WW..W.W....',
                '..W.....W.W..',
                '.............',
                '.............',
                '.W.......W...',
                '.W..W..W.....',
                '....W........',
                '....W........']

DRAGON_MOUTH = ['WW.........',
                '.WKKK......',
                '.WMWWKKKK..',
                'KMMWMMMWWKK',
                'KMMMMMMWMMK',
                'KMMMMMMMMMK',
                'KMMMMMWMMKK',
                'KMMWMMWKK..',
                '.KMWWKK....',
                '..KKK......']


def dragao3():
    m = Model(DO)
    f = D.dragon_fams(m)
    cy = par('yaw', 62)
    m.camera(yaw=cy, pitch=par('pitch', 10), at=(40, 75), scale=par('scale', 0.9))
    blu, bel, fin = f['blu'], f['bel'], f['fin']
    B = m.group(3.5)
    blid = m.newlid()
    d = F(0, -4.0)
    # asas: as duas abertas e viradas para a camara, atras do corpo
    WF = Frame((2, 40, 0)).sub(yaw=90 - cy)
    S, E, W = (0, 0, 4.5), (-1, 16, 12), (0, 33 + d * 0.5, 19)
    tips = [(0, 42.5 + d, 29), (0, 30 + d, 41.5), (0, 10 + d * 0.6, 40), (0, -6 + d * 0.3, 30)]
    fs = far_side()
    bat_wing_f(m, f, WF, fs, S, E, W, tips, (0, -13, 9), depth=0.3, panel_tones=(-1, -1, -1, -1), inner_tone=-1)
    bat_wing_f(m, f, WF, -fs, S, E, W, tips, (0, -13, 7), depth=0.3, panel_tones=(0, 0, -1, -1), inner_tone=-1)
    # tronco: peito largo, garupa mais baixa atras
    m.ell((10, 30, 0), (11, 12.5, 11.5), blu, B, lid=blid)
    m.ell((-10, 24, 0), (10, 10, 9.5), blu, B, lid=blid)
    m.cone((10, 30, 0), (-10, 24.5, 0), 10.5, 8.6, blu, B, lid=blid)
    # pescoco comprido em S, a subir entre as asas
    npts = [(12, 38, 0), (17, 47, -4), (16.5, 56, -2.5), (15, 64, 1)]
    m.limb(npts, [8.6, 6.4, 5.6, 5.6], blu, g=B, lid=blid)
    D.plates(m, [(19.5, 20, 0), (21.5, 26, 0), (22.3, 32, 0), (22.2, 38, -1), (22.6, 44, -3.2), (23.0, 50, -4.0),
                 (22.0, 56, -2.4)],
             [6.4, 7.6, 7.6, 6.6, 5.2, 4.4, 4.0], bel, B, blid, BEL[1], th=2.4)
    # patas: a da frente de la bem assente, a de ca levantada com as garras abertas
    zf, zh = 10.5, 9.5
    leg(m, blu, B, [(12, 28, -zf * 0.9), (9.5, 18, -zf), (12, 8, -zf)], [5.8, 4.4, 3.5], (14.5, 3.0, -zf, 5.6, 3.0, 4.4))
    D.claws(m, f['horn'], (14.5, 3.0), -zf, gap=3.6, fwd=4.0, L=3.2, r=1.3)
    k = F(0, 1.5)
    leg(m, blu, B, [(12, 29, zf * 0.9), (17, 23 + k * 0.4, zf + 3), (24, 21 + k, zf + 5.5)], [5.8, 4.4, 3.6],
        (28, 20.5 + k, zf + 6.5, 4.8, 3.6, 4.8))
    for dy, dz in ((3.6, 1.0), (0.2, 3.8), (-3.4, 2.0)):
        b = np.array((30.5, 20.5 + k + dy, zf + 7.5 + dz * 0.4))
        m.cone(b, b + (5.6, -2.2 + dy * 0.5, 3.0 + dz * 0.5), 1.7, 0.2, f['horn'])
    for sgn in (1, -1):
        leg(m, blu, B, [(-12, 23, sgn * zh * 0.85), (-6, 15, sgn * zh), (-16, 9.5, sgn * zh), (-14.5, 4, sgn * zh)],
            [7.6, 4.8, 3.2, 3.0], (-12, 2.9, sgn * zh, 5.4, 2.9, 4.2), tone=-1 if sgn == far_side() else 0)
    D.claws(m, f['horn'], (-12, 2.9), -zh, gap=3.6, fwd=4.0, L=3.2, r=1.3)
    # cauda: da a volta pelo lado de ca e acaba com a lamina levantada
    tp = [(-19, 24, 0), (-28, 14, -6), (-30, 6.5, -15), (-27, 4.5, -24), F((-21, 6.5, -29.5), (-21, 7.5, -29.5)),
          F((-17, 14, -31), (-18.5, 15.5, -31))]
    m.limb(tp, [7.2, 5.8, 4.6, 3.6, 2.6, 1.7], blu, g=B)
    tip = np.array(tp[-1], float)
    m.shade_class()
    for dd in ((0, 6, -7.5), (0, 7.5, 6.5), (0, 14.5, -0.5)):
        m.blade(tip - (0, 0.8, 0), tip + dd, 7.5, 2, WF.v(1, 0, 0), fin, r1=0.12)
    for (x, y, z), L in (((-29.5, 12.5, -9), 5), ((-31.5, 9, -19), 4.6), ((-28, 8, -28), 4.2)):
        m.blade((x, y - 1.5, z), (x - 1.5, y + L, z - 1), 4.6, 1.6, WF.v(1, 0, 0), fin, r1=0.12)
    m.shade_class(False)
    # cabeca a rugir, quase de perfil: maior e mais feroz do que a da fase 2
    q = par('hs', 1.18)
    H = Frame((17.5, 65.3, 1.5)).sub(yaw=36 - cy, pitch=par("hp", 8))
    Hp = lambda x, y, z: H.p(x * q, y * q, z * q)
    m.shade_class()
    for sgn in (1, -1):
        for y0, y1, L in ((5, 10, 11.5), (0.5, 1.5, 16), (-4, -8, 11)):
            m.blade(Hp(-3, y0, sgn * 8), Hp(-9, y1, sgn * (8 + L)), 6.2 * q, 1.8, H.v(1, 0, 0), fin, r1=0.12)
    m.shade_class(False)
    J = Frame(Hp(3, -5.5, 0), H.M).sub(pitch=par('jaw', -42))
    m.cone(Hp(3.5, -6, 0), Hp(13.5, -7.6, 0), 4.6 * q, 4.8 * q, f['mouth'], flat=0.72, nrm=H.v(0, 0, 1))
    G = m.group(2.6)
    hl = m.newlid()
    jl = m.newlid()
    m.cone(J.p(0, 0, 0), J.p(16 * q, 0, 0), 4.0 * q, 2.5 * q, blu, G, jl)
    m.ell(Hp(0, 0, 0), (10 * q, 9.4 * q, 10.6 * q), blu, G, F=Frame((0, 0, 0), H.M), lid=hl)
    m.cone(Hp(5, 0.5, 0), Hp(21, 1.5, 0), 6.0 * q, 3.6 * q, blu, G, hl)
    for sgn in (1, -1):
        m.ell(Hp(21.5, 3.6, sgn * 1.7), 1.3 * q, blu, G, lid=hl)
        m.cone(Hp(10, 6.2, sgn * 3.2), Hp(4.5, 8, sgn * 8.2), 1.9 * q, 1.3 * q, blu, G, hl)
        m.limb([Hp(-3, 7, sgn * 5), Hp(-11, 12.5, sgn * 7), Hp(-21, 16, sgn * 8)], [2.5 * q, 1.7 * q, 0.3], f['horn'])
        m.limb([Hp(-5, -1, sgn * 9), Hp(-10, -1.5, sgn * 12.5)], [1.6 * q, 0.3], f['horn'])
    D.drop_mark(m, Frame(Hp(7.6, 7.4, 0), H.M), (0, 0, 0), bel, G, hl, r=1.5 * q, L=2.8 * q)
    eye = {'K': DO, 'W': WHITE, 'I': DYEL}
    m.stamp(Hp(8.4, 3.4, -6.8), FIERCE_L, eye)
    nose = Hp(23.4, 3.4, -2.4)
    m.stamp(nose, ['K'], {'K': DO})
    if par('mouth', 1):
        # retoque a mao: presas de cima penduradas do labio, presas de baixo a subir do maxilar, lingua
        m.stamp(nose, DRAGON_TEETH, {'W': WHITE, 'P': PINK}, dx=0.5, dy=7.5, center=False)
    if far_side() < 0:                               # costas: barbatanas pela espinha abaixo
        m.shade_class()
        for (x_, y_, z_), L_ in (((10.5, 59, -2.5), 6.5), ((9.5, 51, -4), 7), ((4.5, 43.5, -1.5), 7.5), ((-3, 39.5, 0), 7.5),
                                 ((-11, 34, 0), 7), ((-18.5, 29, 0), 6)):
            m.blade((x_ + 1.5, y_ - 1.5, z_), (x_ - L_ * 0.75, y_ + L_ * 0.7, z_), 6.5, 1.8, (0, 0, 1), fin, r1=0.12)
        m.shade_class(False)
    return m.render(smax=6.0, sh=0.0, holes=par('holes', 14))


# =====================================================================
# LEAO 3: erguido nas patas de tras (rampante), garras abertas, a rugir
# =====================================================================
# boca a rugir com presas compridas (dentes de sabre)
ROAR3 = ['.....NNNNNNN.....',
         '......NNNNN......',
         '..CCCC.NNN.CCCC..',
         '.CCCCCCCNCCCCCCC.',
         '.CCCCCCCBCCCCCCC.',
         'BBccccBBBBBccccBB',
         'BWWMMMMMMMMMMMWWB',
         'BWWMMMMMMMMMMMWWB',
         'BWWMMMPPPPPMMMWWB',
         'BMWMMPPPPPPPMMWMB',
         'BMMWMPPPPPPPMWMMB',
         '.BWWWCCCCCCCWWWB.',
         '.BCCCCCCCCCCCCCB.',
         '..BcccccccccccB..',
         '...BBBBBBBBBBB...']


class SFrame:
    """Vista de um referencial com as posicoes multiplicadas por q: encolhe ou aumenta uma cabeca inteira de uma vez."""

    def __init__(self, Fr, q):
        self.F, self.q, self.M, self.o = Fr, q, Fr.M, Fr.o

    def p(self, x, y=None, z=None):
        v = np.array(x if y is None else (x, y, z), float) * self.q
        return self.F.p(v)

    def v(self, *a):
        return self.F.v(*a)

    def sub(self, o=(0, 0, 0), **kw):
        return self.F.sub(np.array(o, float) * self.q, **kw)


def flower3(m, f, c, nrm, r=1.8):
    """Flor com o centro retocado a mao (2x2 certinho)."""
    D.flower(m, c, nrm, f['pink'], f['amber'], r)
    m.stamp(np.array(c, float) + unit(m.to_cam()) * r, ['II', 'II'], {'I': AMBER})


def frame_along(d):
    """Matriz de um referencial cujo eixo y (cima) aponta ao longo de d: para aneis e pulseiras a volta de um membro."""
    y = unit(d)
    x = unit(np.cross(y, (0.0, 0.0, 1.0)) if abs(y[2]) < 0.9 else np.cross(y, (1.0, 0.0, 0.0)))
    z = np.cross(x, y)
    return np.array([x, y, z]).T


def paw_claws(m, fam, c, d, up, side, n=3, gap=3.4, L=4.6, r=1.5, fan=0.35):
    """Garras abertas na ponta de uma pata: c = centro da pata, d = direcao do braco, side = eixo ao longo dos dedos."""
    c, d, up, side = (np.array(v, float) for v in (c, d, up, side))
    d, side = unit(d), unit(side)
    for k in range(n):
        t = k - (n - 1) / 2
        b = c + side * (t * gap) + d * 2.6
        m.cone(b, b + unit(d + side * (t * fan) + np.array(up, float)) * L, r, 0.2, fam)


def leao3():
    m = Model(LO)
    f = D.lion_fams(m)
    m.camera(yaw=par('yaw', 64), pitch=par('pitch', 10), at=(42, 75), scale=par('scale', 0.9))
    fur, leaf = f['fur'], f['leaf']
    B = m.group(3.5)
    blid = m.newlid()
    BF = Frame((-6, 22, 0)).sub(pitch=par('rear', 66))
    TL = par('TL', 29)
    # cauda em chicote, levantada para o lado de ca, com maca de folhas afiadas e flor
    t0 = BF.p(-8, 3, 0)
    sw = F(0, 2.0)
    tp = [t0, t0 + (-6, -7, -5), t0 + (-10, -13, -12), t0 + (-11, -14.5, -19 - sw * 0.5), t0 + (-9, -10.5, -24 - sw),
          t0 + (-7, -2.5, -24.5 - sw * 1.6)]
    m.limb(tp, [2.6, 2.5, 2.3, 2.1, 1.9, 1.7], fur)
    tip = np.array(tp[-1], float)
    cam = m.to_cam()
    m.shade_class()
    for dd, lf in (((0, 5.5, 9), leaf), ((0, 5.5, -9), leaf), ((0, -6.5, 5.5), f['leaf2']), ((0, -6.5, -6), f['leaf2']), ((0, 13, 0.6), leaf)):
        b, t = tip - (0, 0.5, 0), tip + dd
        ll = m.blade(b, t, 7.5, 2.2, cam, lf, r1=0.1)
    for dd in ((0, 10, 5.5), (0, 10, -5.5), (0, -1, 10.5), (0, -1, -10.5)):
        m.cone(tip + np.array(dd) * 0.3, tip + dd, 1.4, 0.2, f['nose'])
    m.shade_class(False)
    flower3(m, f, tip + cam * 2.6 + (0, 1.5, 0), cam, 1.8)
    # tronco erguido: garupa em baixo, peito largo em cima, barriga clara a mostra
    m.ell((0, 0, 0), (10.5, 10.5, 10), fur, B, F=BF, lid=blid)
    m.ell((TL, 1.5, 0), (12, 12.5, 14.2), fur, B, F=BF, lid=blid)
    m.cone(BF.p(0, 0, 0), BF.p(TL, 1, 0), 9.6, 11.6, fur, B, lid=blid)
    m.ell((TL * 0.5, -9.0, 0), (TL * 0.56, 3.6, 6.6), f['bib'], B, F=BF, lid=blid)
    ch = BF.p(TL, 1.5, 0)
    hc = ch + (par('hdx', 13), par('hdy', 8), -0.5)
    m.cone(ch + (2, 4, 0), hc + (-3, -3, 0), 9.6, 8.6, fur, B, lid=blid)          # pescoco
    for sgn in (1, -1):                                                         # ombros largos
        m.ell(ch + (-1.5, 3, sgn * 13.5), (6.5, 7.4, 6.8), fur, B, lid=blid)
    # patas de tras bem dobradas e afastadas
    for sgn, dx in ((1, -2), (-1, 2)):
        z = sgn * par('fz', 11.5)
        hip = BF.p(-1, -2, sgn * 8.2)
        leg(m, fur, B, [hip, (6 + dx, 13.5, z * 1.06), (-6 + dx, 8.5, z * 1.04), (-4 + dx, 3.6, z)], [9.2, 5.8, 3.8, 3.5],
            (-1 + dx, 2.9, z, 6.4, 3.0, 4.9), tone=-1 if sgn == far_side() else 0, low=leaf if par('dark', 1) else None, low_from=2)
        D.claws(m, f['claw'], (-1 + dx, 2.8), z, gap=3.9, L=3.6, r=1.45)
    # patas da frente abertas no ar, garras de fora: a de la mais alta
    k = F(0, 2.5)
    sf = ch + (-1.5, 3, 14)
    ef, wf = sf + (0, -2, 11), sf + (1.5, 10 + k, 19.5)
    pf = wf + (1.5, 6.5, 2.5)
    leg(m, fur, B, [sf, ef, wf], [7.4, 6.2, 5.4], tuple(pf) + (6.0, 6.2, 6.6))
    m.ell((0, 0, 0), (5.7, 1.5, 5.7), leaf, F=Frame(lerp(wf, pf, 0.1), frame_along(pf - wf)))
    paw_claws(m, f['claw'], pf, (0.35, 0.9, 0.15), (0.45, -0.3, 0), (0.1, -0.2, 1.0), L=7.6, r=1.9, gap=4.4, fan=0.32)
    sn = ch + (-1.5, 3, -14)
    en, wn = sn + (0, -5.5, -8.5), sn + (2.5, -6.5 - k * 0.6, -17)
    pn = wn + (2.5, -1.5, -5)
    leg(m, fur, B, [sn, en, wn], [7.4, 6.2, 5.2], tuple(pn) + (5.8, 5.6, 6.2))
    m.ell((0, 0, 0), (5.7, 1.5, 5.7), leaf, F=Frame(lerp(wn, pn, 0.1), frame_along(pn - wn)))
    paw_claws(m, f['claw'], pn, (0.45, -0.3, -0.85), (0.3, -0.6, 0), (0.75, 0.5, 0.4), L=7.0, r=1.8, gap=4.0, fan=0.3)
    m.stamp(np.array((1, 15.5, -13.2)), D.LEAFMARK3, {'L': LEAF[0]})
    # espinhos nos cotovelos
    m.cone(ef + (-1, -3, 2), ef + (-3.5, -9.5, 5.5), 1.7, 0.2, f['nose'])
    m.cone(en + (-1, -3.5, -2), en + (-3.5, -10, -5), 1.7, 0.2, f['nose'])
    # cabeca de frente, a rugir
    hq = par('hq', 0.945)                        # a cabeca um pouco mais pequena em relacao ao corpo: mais adulto
    H = SFrame(Frame(hc + (0, F(0, 1.0), 0)).sub(yaw=par('hyaw', 14), pitch=-9 + F(0, 4)), hq)
    hn = H.v(1, 0, 0)
    m.shade_class()
    # juba, camada de tras: laminas compridas e escuras a toda a volta, as de cima maiores
    NB = 13
    for i in range(NB):
        a = 360.0 * i / NB + 6
        up = math.cos(math.radians(a))
        L = par('mL', 28) + 3.0 * up + (1.5 if i % 2 else 0)
        if par('a0', 38) < a < par('a1', 100):
            L *= par('cutL', 0.84)                      # mais curtas do lado da pata levantada, para o braco se ver
        b, t = ring_pt(H, -2.5, 5.0, a), ring_pt(H, -5.5, L, a)
        ll = m.blade(b, t, 11 * hq, 2.6, hn, leaf, belly=0.48, r1=0.1)
        m.stroke([lerp(b, t, 0.55), lerp(b, t, 0.88)], LEAF[1], lid=ll)
    # espinhos castanhos entre as laminas
    for a in (-66, 66, 100, -100):
        m.cone(ring_pt(H, -1.5, 10, a), ring_pt(H, -3.5, par('mL', 28) + 1.5, a), 1.6, 0.2, f['nose'])
    # coroa de ramos: dois galhos grossos de espinhos, curvos, com um esporao cada
    if par('horns', 1):
        for sg in (1, -1):
            hp = [ring_pt(H, -1.0, 9, sg * 24), ring_pt(H, -2.0, 20, sg * 37), ring_pt(H, -2.0, 28, sg * 35),
                  ring_pt(H, -1.5, par('hornL', 34), sg * 25)]
            m.limb(hp, [2.5, 2.1, 1.6, 0.3], f['nose'], g=m.group(0.8))
            m.cone(hp[1], ring_pt(H, -2.0, 27, sg * 54), 1.5, 0.2, f['nose'])
            m.cone(hp[2], ring_pt(H, -2.0, 33.5, sg * 46), 1.3, 0.2, f['nose'])
    # camada da frente: folhas claras mais curtas, desencontradas
    NF = 11
    for i in range(NF):
        a = 360.0 * i / NF + 22
        if 150 < a < 210:
            continue
        L = 21.5 + 1.5 * math.cos(math.radians(a))
        if par('a0', 38) < a < par('a1', 100):
            L *= 0.8
        b, t = ring_pt(H, 0.5, 5.0, a), ring_pt(H, -1.5, L, a)
        ll = m.blade(b, t, 10 * hq, 2.4, hn, f['leaf2'], belly=0.5, r1=0.12)
        m.stroke([lerp(b, t, 0.5), lerp(b, t, 0.84)], LEAF[0], lid=ll)
    # barba: folhas escuras a cair sobre o peito
    for a, L in ((158, 19), (180, 23), (202, 19)):
        b, t = ring_pt(H, 2.0, 6.0, a), ring_pt(H, 0.0, L, a)
        m.blade(b, t, 9.5 * hq, 2.4, hn, leaf, belly=0.5, r1=0.1)
    m.shade_class(False)
    G = m.group(2.2)
    hl = m.newlid()
    m.ell((0, 0, 0), (11.5 * hq, 11 * hq, 12.5 * hq), fur, G, F=H, lid=hl)
    m.ell((8.5, -4.5, 0), (5.2 * hq, 5.6 * hq, 8 * hq), f['crm'], G, F=H, lid=hl)
    for sgn in (1, -1):
        E = H.sub((-0.5, 10.2, sgn * 9.2), roll=sgn * 30)
        m.ell((0, 0, 0), (2.6 * hq, 5.2 * hq, 4.6 * hq), fur, G, F=E, lid=hl)
        m.ell((1.4 * hq, -0.2 * hq, 0), (1.6 * hq, 3.6 * hq, 3.1 * hq), f['pink'], G, F=E, lid=hl)
    for sgn, L in ((1, 7.5), (-1, 7.5), (0, 10)):
        m.blade(H.p(0, 10.3, 0), H.p(-1, 10.3 + L, sgn * (4.4 + F(0, 0.8))), 5 * hq, 1.6, H.v(1, 0, 0),
                leaf if sgn == 0 else f['leaf2'], r1=0.1)
    eye = {'K': LO, 'W': WHITE, 'I': AMBER}
    m.stamp(H.p(10.2, par('ey', 4.4), 6.8), FIERCE_L, eye)
    m.stamp(H.p(10.2, par('ey', 4.4), -6.8), FIERCE_R, eye)
    m.stamp(H.p(13.5, -5.2, 0), ROAR3, {'N': NOSE, 'B': NOSE, 'C': CRM[0], 'c': CRM[1], 'M': MOUTH, 'P': PINK, 'W': WHITE})
    flower3(m, f, H.p(1.5, 1.0, -16.5), H.v(1, 0.3, -0.5), 1.8)
    flower3(m, f, H.p(3, -5.5, 14.5), H.v(1, -0.2, 0.4), 1.8)
    if far_side() < 0:                               # costas: a juba fecha por tras da cabeca e desce em capa
        m.stamp(np.array((1, 15.5, 13.2)), D.LEAFMARK3, {'L': LEAF[0]})
        m.shade_class()
        for z_, L_ in ((-8, 20), (8, 20), (0, 25)):
            m.blade(BF.p(TL + 7, 11.5, z_ * 0.7), BF.p(TL + 7 - L_, 12.5, z_ * 1.25), 12, 2.4, BF.v(0, 1, 0),
                    leaf if z_ == 0 else f['leaf2'], belly=0.4, r1=0.12)
        for k_, a_ in enumerate(range(0, 360, 45)):
            b, t = ring_pt(H, -9.5, 2.5, a_), ring_pt(H, -11.5 + (k_ % 2), 14.5, a_)
            m.blade(b, t, 10 * hq, 2.2, hn, leaf if k_ % 2 == 0 else f['leaf2'], belly=0.55, r1=0.15)
        m.shade_class(False)
    return m.render(smax=5.0, sh=0.0, holes=par('holes', 14))
