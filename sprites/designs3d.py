"""Iniciais construidos em volume (motor v3)."""
import math
import numpy as np
from engine import CFG
from r3d import far_side,  Model, Frame, WORLD, V3, unit, rot
from designs import (WHITE, MOUTH, LO, FUR, FUR_DEEP, CRM, LEAF, NOSE, PINK, AMBER, DO, BLU, BLU_DEEP, BEL, FIN,
                     FIN_DEEP, HORN, DYEL, EO, RED, RED_DEEP, ECR, YEL, FLM, FLY, CUTE_R, CUTE_L, LOOK, DET_R,
                     DET_L, EYE3, EYE3L, LOOK4, FAR_DET, FAR3, CAT, SNOUT2, ROAR, BEAK3)


def F(a, b):
    return b if CFG['frame'] else a


# olho jovem e decidido: corpo escuro, brilho em cima, iris em baixo, palpebra a descer para o nariz
YOUNG_R = ['....KK', '..KKKK', 'KKWWKK', 'KWWKKK', 'KKKIIK', 'KIIIIK', '.KIIK.']
YOUNG_L = ['KK....', 'KKKK..', 'KWWKKK', 'KWWKKK', 'KKIIKK', 'KIIIIK', '.KIIK.']
# marca em folha (coxa): a marca da linha do leao
LEAFMARK = ['...LL', '..LLL', '.LLL.', 'LLL..', 'L....']
LEAFMARK3 = ['....LL', '..LLLL', '.LLLL.', 'LLLL..', 'LLL...', 'L.....']
# escamas (coxa): a marca da linha do dragao
SCALES = ['s.s.s.s', '.s...s.', '..s.s..', '...s...']
SCALES3 = ['s.s.s.s.s', '.s...s...', '..s.s.s.s', '...s...s.', '....s.s..', '.....s...']
# olho feroz: fenda escura com iris a brilhar, sobrolho pesado
FIERCE_R = ['.....KKK', '...KKKKK', 'KKKKWIIK', '.KWWKIIK', '..KKKKK.']
FIERCE_L = ['KKK.....', 'KKKKK...', 'KIIWKKKK', 'KIIKWWK.', '.KKKKK..']


def lerp(a, b, t):
    return np.array(a, float) + (np.array(b, float) - np.array(a, float)) * t


def ring_pt(Fr, x, r, ang):
    """Ponto no referencial Fr, a volta do eixo da frente: ang 0 = cima, 90 = direita do bicho."""
    a = math.radians(ang)
    return Fr.p(x, r * math.cos(a), r * math.sin(a))


def flower(m, c, nrm, fam_p, fam_c, r=1.5, up=(0, 1, 0)):
    """Flor: cinco petalas a volta de um centro, sempre virada para a camara (le-se melhor)."""
    n = unit(m.to_cam())
    u = unit(np.cross(n, up))
    v = np.cross(n, u)
    g = m.group(0.5)
    lid = m.newlid()
    for i in range(5):
        a = math.radians(90 + i * 72)
        m.ell(np.array(c) + (u * math.cos(a) + v * math.sin(a)) * r * 1.05, r * 0.95, fam_p, g, lid=lid)
    m.ell(np.array(c) + n * r * 0.5, r * 0.75, fam_c, g, lid=lid)


# =====================================================================
# LEAO
# =====================================================================
def lion_fams(m):
    f = {}
    f['fur'] = m.fam(FUR[0], FUR[1], FUR[2], line=FUR_DEEP, rim=FUR_DEEP, deep=FUR_DEEP)
    f['crm'] = m.fam(CRM[0], CRM[1], None, line=NOSE, rim=FUR_DEEP)
    f['leaf'] = m.fam(LEAF[0], LEAF[1], LEAF[2], line=LEAF[1], rim=LEAF[1])
    f['leaf2'] = m.fam(LEAF[2], LEAF[0], None, line=LEAF[1], rim=LEAF[1])
    f['pink'] = m.fam(PINK, None, None, line=NOSE, rim=NOSE)
    f['amber'] = m.fam(AMBER, None, None, line=NOSE, rim=NOSE)
    f['nose'] = m.fam(NOSE, None, None, line=LO, rim=LO)
    f['claw'] = m.fam(CRM[0], None, None, line=FUR_DEEP, rim=LO)
    f['bib'] = m.fam(CRM[0], CRM[1], None, line=FUR_DEEP, rim=FUR_DEEP)
    return f


def quad_legs(m, fam, g, sh, el, wr, paw, hip, kn, hk, an, hpaw, zf, zh, rf, rh, far_tone=-1, far_fore=None):
    """Quatro patas articuladas. Pontos (x, y) no plano lateral; zf/zh = meia largura a frente/atras."""
    lids = {}
    fs = far_side()
    for side, tone in ((fs, far_tone), (-fs, 0)):        # nas frentes +z e o lado de la; nas costas troca
        z = side * zf
        lid = m.newlid()
        tf = tone if (far_fore is None or side != fs) else far_fore
        m.cone((sh[0], sh[1], z * 0.9), (el[0], el[1], z), rf[0], rf[1], fam, g, lid, tf)
        m.cone((el[0], el[1], z), (wr[0], wr[1], z), rf[1], rf[2], fam, g, lid, tf)
        m.ell((paw[0], paw[1], z), (paw[2], paw[3], paw[4]), fam, g, lid=lid, tone=tf)
        lids[('f', side)] = lid
        z = side * zh
        lid = m.newlid()
        m.cone((hip[0], hip[1], z * 0.85), (kn[0], kn[1], z), rh[0], rh[1], fam, g, lid, tone)
        m.cone((kn[0], kn[1], z), (hk[0], hk[1], z), rh[1], rh[2], fam, g, lid, tone)
        m.cone((hk[0], hk[1], z), (an[0], an[1], z), rh[2], rh[3], fam, g, lid, tone)
        m.ell((hpaw[0], hpaw[1], z), (hpaw[2], hpaw[3], hpaw[4]), fam, g, lid=lid, tone=tone)
        lids[('h', side)] = lid
    return lids


def toe_lines(m, paw, z, color, fwd=3.0, n=2, gap=3.0, h=2.4):
    """Riscos dos dedos na frente de uma pata (centro paw=(x, y), lado z)."""
    for k in range(n):
        dz = (k - (n - 1) / 2) * gap
        m.stroke([(paw[0] + fwd, paw[1] + h * 0.35, z + dz), (paw[0] + fwd + 0.8, paw[1] - h * 0.65, z + dz)], color)


def leao2():
    m = Model(LO)
    f = lion_fams(m)
    m.camera(yaw=40, pitch=12, at=(43, 73))
    fur, leaf = f['fur'], f['leaf']
    B = m.group(3.0)
    blid = m.newlid()
    # tronco: peito fundo, cintura subida, garupa
    m.ell((9, 27, 0), (9, 9.5, 7.2), fur, B, lid=blid)
    m.ell((-10, 27, 0), (8, 8, 6.3), fur, B, lid=blid)
    m.cone((9, 27.5, 0), (-10, 27.8, 0), 8, 6.8, fur, B, lid=blid)
    m.cone((14, 32, 0), (20, 40, -0.5), 6.2, 5.8, fur, B, lid=blid)          # pescoco
    m.ell((15.2, 24.5, -1.6), (3.0, 6.6, 5.0), f['bib'], B, lid=blid)         # peito claro, como a barriga da fase 1
    m.stamp((-6.3, 21.5, -8.2), LEAFMARK, {'L': LEAF[0]})                    # marca em folha na coxa
    # patas
    fp, hp = (11.5, 2.5), (-11, 2.4)
    quad_legs(m, fur, B,
              sh=(10, 23), el=(8, 15.5), wr=(9.5, 6), paw=(fp[0], fp[1], 4.4, 2.5, 3.4),
              hip=(-11, 24), kn=(-6, 15.5), hk=(-14.5, 9.5), an=(-13, 3.6), hpaw=(hp[0], hp[1], 4.3, 2.4, 3.3),
              zf=5.0, zh=4.8, rf=(4.2, 3.0, 2.5), rh=(5.6, 3.5, 2.4, 2.3))
    for paw, z in ((fp, -5.0), (fp, 5.0), (hp, -4.8)):
        toe_lines(m, paw, z, FUR_DEEP)
    # cauda com tufo de folhas e flor
    tp = [(-17.5, 28, 0), (-24, 26, 0), (-29, 30, 0), F((-30.5, 38, -1), (-32, 37.5, -1)), F((-28, 45, -2), (-33, 44, -2))]
    m.limb(tp, [1.9, 1.8, 1.7, 1.6, 1.5], fur)
    tip = np.array(tp[-1], float)
    m.shade_class()
    for d, lf in (((-6, 7, 0.5), leaf), ((6, 7, -0.5), leaf), ((0, 11, -0.6), f['leaf2'])):
        b, t = tip - (0, 1, 0), tip + d
        ll = m.blade(b, t, 7.5, 2.2, (0.3, 0, -1), lf)
        m.stroke([lerp(b, t, 0.3), lerp(b, t, 0.8)], LEAF[1] if lf == leaf else LEAF[0], lid=ll)
    m.shade_class(False)
    flower(m, tip + (1.2, 1.2, -3.2), (0.3, 0.1, -1), f['pink'], f['amber'], 1.4)
    # cabeca virada para a camara
    H = Frame((23.5, 45 + F(0, 1.0), -0.8)).sub(yaw=38, pitch=-3 + F(0, 3))
    # juba: folhas a volta da cabeca, mais curtas em cima
    m.shade_class()
    for i, a in enumerate((48, 82, 116, 150, 180, 210, 244, 278, 312)):
        L = 24.5 if i % 2 == 0 else 22
        lf = leaf if i % 2 == 0 else f['leaf2']
        b, t = ring_pt(H, -2.7 + (i % 2) * 1.2, 4.5, a), ring_pt(H, -6.4 + (i % 2) * 1.2, L, a)
        ll = m.blade(b, t, 10.2, 2.4, H.v(1, 0, 0), lf, belly=0.55, r1=0.15)
        m.stroke([lerp(b, t, 0.45), lerp(b, t, 0.85)], LEAF[1] if i % 2 == 0 else LEAF[0], lid=ll)
    m.shade_class(False)
    G = m.group(2.0)
    hl = m.newlid()
    m.ell((0, 0, 0), (11.2, 10.6, 12.4), fur, G, F=H, lid=hl)
    m.ell((8.5, -4.3, 0), (4.9, 4.4, 7.2), f['crm'], G, F=H, lid=hl)
    for sgn in (1, -1):
        E = H.sub((-0.5, 9.8, sgn * 9.0), roll=sgn * 28)
        m.ell((0, 0, 0), (2.6, 5.4, 4.9), fur, G, F=E, lid=hl)
        m.ell((1.4, -0.2, 0), (1.6, 3.8, 3.4), f['pink'], G, F=E, lid=hl)
        for y0, y1, L in ((-2.5, -3, 5), (-6, -8.5, 4.5)):
            m.cone(H.p(1.5, y0, sgn * 10.8), H.p(0.5, y1, sgn * (10.8 + L)), 3, 0.9, fur, G, lid=hl)
    # rebento no cimo da cabeca
    for sgn in (1, -1):
        b, t = H.p(0.5, 9.4, 0), H.p(-0.5, 18, sgn * (6.0 + F(0, 1.6)))
        sl = m.blade(b, t, 5.6, 1.6, H.v(1, 0, 0), f['leaf2'], belly=0.5, r1=0.12)
        m.stroke([lerp(b, t, 0.3), lerp(b, t, 0.78)], LEAF[0], lid=sl)
    # cara
    eye = {'K': LO, 'W': WHITE, 'I': AMBER}
    m.stamp(H.p(9.6, 1.4, 6.0), YOUNG_L, eye)
    m.stamp(H.p(9.6, 1.4, -6.0), YOUNG_R, eye)
    m.stamp(H.p(13.4, -4.0, 0), SNOUT2, {'N': NOSE, 'B': NOSE})
    flower(m, H.p(3.4, 5, -13), H.v(1, 0.3, -0.5), f['pink'], f['amber'], 1.7)
    if far_side() < 0:                               # costas: a juba fecha por tras da cabeca
        m.stamp((-6.3, 21.5, 8.2), LEAFMARK, {'L': LEAF[0]})
        m.shade_class()
        for k, a_ in enumerate(range(0, 360, 45)):
            b, t = ring_pt(H, -9.5, 2.5, a_), ring_pt(H, -11.5 + (k % 2), 13.5, a_)
            m.blade(b, t, 9.5, 2.2, H.v(1, 0, 0), leaf if k % 2 == 0 else f['leaf2'], belly=0.55, r1=0.15)
        m.shade_class(False)
    return m.render(smax=5.0, sh=0.0)


def claws(m, fam, paw, z, n=3, gap=3.6, fwd=3.9, L=3.2, r=1.3):
    """Garras na frente de uma pata: tres pecas separadas, com um risco escuro entre elas."""
    for k in range(n):
        dz = (k - (n - 1) / 2) * gap
        m.cone((paw[0] + fwd, paw[1] - 0.6, z + dz), (paw[0] + fwd + L, 0.4, z + dz), r, 0.2, fam)


def leao3():
    m = Model(LO)
    f = lion_fams(m)
    m.camera(yaw=50, pitch=12, at=(42, 75))
    fur, leaf = f['fur'], f['leaf']
    B = m.group(3.5)
    blid = m.newlid()
    # tronco: peito largo e fundo, cintura, garupa
    m.ell((11, 31, 0), (11, 11.5, 10), fur, B, lid=blid)
    m.ell((-12, 31, 0), (9.5, 9.5, 8), fur, B, lid=blid)
    m.cone((11, 31.5, 0), (-12, 32, 0), 10, 8, fur, B, lid=blid)
    m.cone((16, 37, 0), (22, 46, -0.5), 8, 7.5, fur, B, lid=blid)
    # patas grossas, as da frente bem abertas
    fp, hp = (14, 2.8), (-12.5, 2.7)
    quad_legs(m, fur, B,
              sh=(12, 26), el=(9.5, 17), wr=(11.5, 7), paw=(fp[0], fp[1], 5.4, 2.8, 4.2),
              hip=(-13, 27), kn=(-7, 17), hk=(-17, 10.5), an=(-15, 4), hpaw=(hp[0], hp[1], 5.2, 2.7, 4.0),
              zf=7.8, zh=6.6, rf=(5.6, 4.2, 3.4), rh=(7, 4.4, 3.0, 2.9), far_fore=0)
    for paw, z in ((fp, -7.8), (fp, 7.8), (hp, -6.6)):
        claws(m, f['claw'], paw, z)
    # pulseira de trepadeira na pata de ca
    m.ell((11.1, 10.2, -7.8), (4.3, 1.1, 4.3), leaf)
    m.stamp((-6.0, 23.5, -9.9), LEAFMARK3, {'L': LEAF[0]})                   # marca em folha na coxa
    # cauda em chicote com tufo afiado e flor
    tp = [(-21, 33, 0), (-28, 31, 0), (-33, 36, 0), F((-34, 45, -1), (-36, 44, -1)), F((-31, 53, -2), (-36.5, 51, -2))]
    m.limb(tp, [2.3, 2.2, 2.0, 1.9, 1.7], fur)
    tip = np.array(tp[-1], float)
    m.shade_class()
    for d, lf in (((-7, 8, 0.5), leaf), ((7, 8, -0.5), leaf), ((0, 13, -0.6), f['leaf2'])):
        b, t = tip - (0, 1, 0), tip + d
        ll = m.blade(b, t, 7.5, 2.2, (0.3, 0, -1), lf, r1=0.12)
        m.stroke([lerp(b, t, 0.3), lerp(b, t, 0.8)], LEAF[1] if lf == leaf else LEAF[0], lid=ll)
    m.shade_class(False)
    flower(m, tip + (0.5, 2, -2.6), (0.3, 0.1, -1), f['pink'], f['amber'], 1.7)
    # cabeca de frente
    H = Frame((25, 50 + F(0, 1.0), -1)).sub(yaw=30, pitch=-2 + F(0, 4))
    # juba afiada: madeixas compridas a toda a volta, espinhos, barba
    m.shade_class()
    N = 11
    for i in range(N):
        a = 360.0 * i / N + 16
        L = 26 if i % 2 == 0 else 22.5
        lf = leaf if i % 2 == 0 else f['leaf2']
        b, t = ring_pt(H, -3.3 + (i % 2) * 1.3, 5.0, a), ring_pt(H, -8.3 + (i % 2) * 1.3, L, a)
        ll = m.blade(b, t, 11.5, 2.6, H.v(1, 0, 0), lf, belly=0.5, r1=0.12)
        m.stroke([lerp(b, t, 0.5), lerp(b, t, 0.86)], LEAF[1] if i % 2 == 0 else LEAF[0], lid=ll)
    for a in (-52, -18, 18, 52, 86):
        m.cone(ring_pt(H, -3.5, 9, a), ring_pt(H, -6, 24.5, a), 1.5, 0.2, f['nose'])
    for a, L in ((150, 17), (180, 20), (210, 17)):
        b, t = ring_pt(H, 2.0, 6.0, a), ring_pt(H, 1.0, L, a)
        m.blade(b, t, 9, 2.4, H.v(1, 0, 0), leaf, belly=0.5, r1=0.12)
    m.shade_class(False)
    G = m.group(2.2)
    hl = m.newlid()
    m.ell((0, 0, 0), (11.5, 11, 12.5), fur, G, F=H, lid=hl)
    m.ell((8.5, -4.5, 0), (5.2, 5.6, 8), f['crm'], G, F=H, lid=hl)
    for sgn in (1, -1):
        E = H.sub((-0.5, 10.2, sgn * 9.2), roll=sgn * 30)
        m.ell((0, 0, 0), (2.6, 5.2, 4.6), fur, G, F=E, lid=hl)
        m.ell((1.4, -0.2, 0), (1.6, 3.6, 3.1), f['pink'], G, F=E, lid=hl)
    # coroa afiada
    for sgn, L in ((1, 7.5), (-1, 7.5), (0, 10)):
        m.blade(H.p(0, 10.3, 0), H.p(-1, 10.3 + L, sgn * (4.4 + F(0, 0.8))), 5, 1.6, H.v(1, 0, 0),
                leaf if sgn == 0 else f['leaf2'], r1=0.1)
    # cara: olhos ferozes, rugas e boca aberta a rugir
    eye = {'K': LO, 'W': WHITE, 'I': AMBER}
    m.stamp(H.p(10.2, 2.6, 6.4), FIERCE_L, eye)
    m.stamp(H.p(10.2, 2.6, -6.4), FIERCE_R, eye)
    m.stamp(H.p(13.5, -5.2, 0), ROAR, {'N': NOSE, 'B': NOSE, 'C': CRM[0], 'c': CRM[1], 'M': MOUTH, 'P': PINK, 'W': WHITE})
    flower(m, H.p(1.5, 1.0, -16.5), H.v(1, 0.3, -0.5), f['pink'], f['amber'], 1.8)
    flower(m, H.p(3, -5.5, 14.5), H.v(1, -0.2, 0.4), f['pink'], f['amber'], 1.8)
    return m.render(smax=5.0, sh=0.0)


# =====================================================================
# DRAGAO
# =====================================================================
def dragon_fams(m):
    f = {}
    f['blu'] = m.fam(BLU[0], BLU[1], BLU[2], line=BLU_DEEP, rim=BLU_DEEP, deep=BLU_DEEP)
    f['bel'] = m.fam(BEL[0], BEL[1], None, line=BLU[1], rim=BLU[1])
    f['fin'] = m.fam(FIN[0], FIN[1], None, line=FIN_DEEP, rim=FIN_DEEP, deep=FIN_DEEP)
    f['horn'] = m.fam(HORN[0], HORN[1], None, line=BLU_DEEP, rim=BLU_DEEP)
    f['pink'] = m.fam(PINK, None, None, line=BLU_DEEP, rim=BLU_DEEP)
    f['mouth'] = m.fam(MOUTH, None, None, line=DO, rim=DO)
    return f


def drop_mark(m, Fr, c, fam, g, lid, r=1.7, L=3.2):
    """Marca em gota (a marca da familia) na testa."""
    m.ell(c, (0.9, r, r), fam, g, F=Fr, lid=lid)
    m.cone(Fr.p(c[0] - 0.2, c[1] + r * 0.4, c[2]), Fr.p(c[0] - 1.6, c[1] + L, c[2]), r * 0.8, 0.3, fam, g, lid)


def dragao1():
    m = Model(DO)
    f = dragon_fams(m)
    m.camera(yaw=40, pitch=12, at=(44, 73))
    blu, bel, fin = f['blu'], f['bel'], f['fin']
    B = m.group(3.0)
    blid = m.newlid()
    # corpo de bebe: gordinho, com barriga em placas
    m.ell((6, 19, 0), (9, 9.5, 8), blu, B, lid=blid)
    m.ell((-8, 17.5, 0), (8.5, 8.5, 7.5), blu, B, lid=blid)
    m.ell((11.2, 17, 0), (4.6, 8, 6), bel, B, lid=blid)
    for y in (13, 17, 21):
        m.stroke([(14.6, y, 5.2), (15.7, y, 0), (14.6, y, -5.2)], BEL[1], lid=blid)
    # patas curtas e grossas, com pe
    fp, hp = (9.6, 2.4), (-6.2, 2.4)
    quad_legs(m, blu, B,
              sh=(7, 15), el=(7.3, 10.5), wr=(8, 5.6), paw=(fp[0], fp[1], 4.2, 2.4, 3.5),
              hip=(-8, 15), kn=(-4.5, 10), hk=(-9, 6.4), an=(-8.2, 3.5), hpaw=(hp[0], hp[1], 4.6, 2.4, 3.6),
              zf=5.4, zh=5.6, rf=(4.2, 3.6, 3.2), rh=(6.2, 4.0, 3.0, 2.8))
    for paw, z in ((fp, -5.4), (fp, 5.4), (hp, -5.6)):
        toe_lines(m, paw, z, BLU_DEEP, fwd=2.8)
    # espinhos do dorso
    for x, L in ((-3, 6), (-9, 5.5), (-14.5, 4.5)):
        y = 26 - abs(x + 3) * 0.33
        m.blade((x, y - 1, 0), (x - 2.5, y + L, 0), 5, 1.7, (0, 0, 1), fin)
    # cauda com barbatana
    tp = [(-14.5, 16, 0), (-22, 11, 0), F((-29, 11.5, -1), (-29.5, 12.5, -1)), F((-32.5, 18, -2), (-35, 20.5, -2))]
    m.limb(tp, [4.6, 3.4, 2.4, 1.6], blu, g=B)
    tip = np.array(tp[-1], float)
    m.shade_class()
    for d in ((-5, 4.5, 0), (3.5, 6.5, 0), (-1, 9, 0)):
        m.blade(tip - (0, 0.8, 0), tip + d, 5.8, 1.8, (0.3, 0, -1), fin)
    m.shade_class(False)
    # cabeca grande virada para a camara, focinho curto
    H = Frame((13, 34 + F(0, 1.0), -0.5)).sub(yaw=30, pitch=-2 + F(0, 3))
    fa = F(0, 9)
    m.shade_class()
    for sgn in (1, -1):
        for y0, y1, L in ((5, 9 + fa * 0.2, 9), (0.5, 1.5, 10.5), (-4, -7 - fa * 0.2, 8)):
            m.blade(H.p(-3.5, y0, sgn * 9), H.p(-7.5, y1, sgn * (9 + L)), 5.6, 1.8, H.v(1, 0, 0), fin)
    m.shade_class(False)
    G = m.group(2.4)
    hl = m.newlid()
    m.ell((0, 0, 0), (11, 10.5, 12), blu, G, F=H, lid=hl)
    m.ell((8.2, -4.2, 0), (6.2, 4.7, 7.4), blu, G, F=H, lid=hl)
    m.ell((8.5, -3.2, -8.7), (1.2, 1.5, 2.4), f['pink'], G, F=H, lid=hl)
    m.ell((8.5, -3.2, 8.7), (1.2, 1.5, 2.4), f['pink'], G, F=H, lid=hl)
    drop_mark(m, H, (9.0, 6.0, 0), bel, G, hl)
    for sgn in (1, -1):
        m.cone(H.p(-2, 9, sgn * 5.4), H.p(-3.2, 13.2, sgn * 6.2), 2.3, 1.2, f['horn'])
    eye = {'K': DO, 'W': WHITE, 'I': DYEL}
    m.stamp(H.p(10.0, 1.2, 6.0), CUTE_L, eye)
    m.stamp(H.p(10.0, 1.2, -6.0), CUTE_R, eye)
    m.stamp(H.p(14.2, -2.6, 0), ['K...K'], {'K': DO})
    m.stroke([H.p(12.8, -6.2, 5.2), H.p(14.2, -6.8, 0), H.p(12.8, -6.2, -5.2)], DO, lid=hl)
    m.stamp(H.p(13.2, -7.3, 3.2), ['WW', '.W'], {'W': WHITE})
    return m.render(smax=4.0)


def scale_marks(m, pts, color, lid=None, r=1.2):
    """Escamas: pequenos arcos em U riscados na pele."""
    for p in pts:
        x, y = m.proj(p)
        m.stroke2([(x - r, y - r * 0.6), (x, y + r * 0.6), (x + r, y - r * 0.6)], color, lid)


def plates(m, pts, hw, fam, g, lid, line, th=2.2):
    """Barriga em placas: uma placa clara por ponto (de baixo para cima), com riscos entre placas."""
    pts = [np.array(p, float) for p in pts]
    for i, p in enumerate(pts):
        a = pts[min(i + 1, len(pts) - 1)] - pts[max(i - 1, 0)]
        ang = math.degrees(math.atan2(-a[0], a[1]))
        Fr = Frame(p).sub(pitch=ang)
        h = np.linalg.norm(a) * (0.34 if 0 < i < len(pts) - 1 else 0.62)
        m.ell((0, 0, 0), (th, max(h, 1.6), hw[i]), fam, g, F=Fr, lid=lid)
        if i + 1 < len(pts):
            q = Frame((p + pts[i + 1]) / 2).sub(pitch=ang)
            w = (hw[i] + hw[i + 1]) / 2
            m.stroke([q.p(th * 0.35, 0, w * 0.85), q.p(th * 0.95, 0, 0), q.p(th * 0.35, 0, -w * 0.85)], line, lid=lid)


def bat_wing(m, f, S, E, W, tips, root, tone=0, depth=0.3, arm=None, claw=True, mem_tone=None, fingers=True,
             panel_tones=None, inner_tone=None):
    """Asa de membrana: braco (ombro, cotovelo, pulso), dedos ate as pontas e membrana com bordo recortado."""
    S, E, W, root = (np.array(p, float) for p in (S, E, W, root))
    tips = [np.array(t, float) for t in tips]
    g = m.group(0.0)
    lid = m.newlid()
    seq = tips + [root]
    mt = tone if mem_tone is None else mem_tone
    for i, (a, b) in enumerate(zip(seq[:-1], seq[1:])):
        mid = lerp((a + b) / 2, W, depth)
        pt = mt if panel_tones is None else panel_tones[i]
        m.tri(W, a, mid, 0.45, f['fin'], g, lid, pt)
        m.tri(W, mid, b, 0.45, f['fin'], g, lid, pt)
    it = mt if inner_tone is None else inner_tone
    m.tri(S, W, root, 0.45, f['fin'], g, lid, it)
    m.tri(S, E, W, 0.45, f['fin'], g, lid, it)
    arm = f['blu'] if arm is None else arm
    if fingers:
        for t in tips[1:]:
            m.stroke([W, lerp(W, t, 0.92)], BLU[1], lid=lid)          # ossos dos dedos: um risco fino na membrana
    m.limb([S, E, W, tips[0]], [2.3, 1.9, 1.5, 0.5], arm, tone=tone)
    if claw:
        m.cone(W, W + unit(W - E) * 3.2 + (0, 1.2, 0), 1.1, 0.25, f['horn'])


def dragao2():
    m = Model(DO)
    f = dragon_fams(m)
    m.camera(yaw=40, pitch=12, at=(42, 74))
    blu, bel, fin = f['blu'], f['bel'], f['fin']
    B = m.group(3.0)
    blid = m.newlid()
    d = F(0, 4.5)
    # asa de la
    fs = far_side()
    mz = lambda *p: (p[0], p[1], p[2] * fs)          # nas costas as asas trocam: a aberta fica sempre do lado da camara
    bat_wing(m, f, mz(2, 33, 5), mz(-7, 39, 8), mz(-16, 45 + d * 0.5, 11),
             [mz(-27, 52 + d, 17), mz(-36, 45 + d, 20), mz(-33, 35 + d * 0.5, 17)],
             mz(-14, 30, 6), tone=-1, fingers=False, claw=False)
    # tronco
    m.ell((9, 27, 0), (9.5, 10, 8), blu, B, lid=blid)
    m.ell((-10, 25, 0), (9, 8.5, 7.5), blu, B, lid=blid)
    m.cone((9, 27, 0), (-10, 25.5, 0), 8.6, 7.4, blu, B, lid=blid)
    # pescoco a afunilar
    m.limb([(12, 32, 0), (17, 41, 0), (19.5, 49, -0.3)], [7.2, 5.8, 5.0], blu, g=B, lid=blid)
    # placas da barriga ate ao queixo
    plates(m, [(16.5, 19.5, 0), (18.3, 24, 0), (18.6, 29, 0), (19.2, 34, 0), (21, 39, 0), (22.6, 44, -0.2), (23.4, 48.5, -0.3)],
           [5.2, 6.0, 6.0, 5.2, 4.2, 3.6, 3.2], bel, B, blid, BEL[1])
    # patas com garras
    fp, hp = (11.8, 2.6), (-10.5, 2.5)
    quad_legs(m, blu, B,
              sh=(10, 22), el=(8, 14.5), wr=(9.5, 6), paw=(fp[0], fp[1], 4.6, 2.6, 3.8),
              hip=(-11, 22), kn=(-5.5, 14.5), hk=(-14, 9), an=(-12.5, 3.8), hpaw=(hp[0], hp[1], 4.6, 2.5, 3.6),
              zf=5.8, zh=5.6, rf=(4.8, 3.6, 3.0), rh=(6.4, 4.0, 2.9, 2.7))
    for paw, z in ((fp, -5.8), (fp, 5.8), (hp, -5.6)):
        claws(m, f['horn'], paw, z, gap=3.0, fwd=3.4, L=2.5, r=1.05)
    m.stamp((-4.0, 25.5, -9.8), SCALES, {'s': BLU[1]})                        # escamas na coxa: marca da linha
    # cauda grossa na base, com barbatana
    tp = [(-17, 24, 0), (-26, 18, 0), (-34, 16.5, -2), F((-39, 22, -4), (-40, 23, -4)), F((-38, 30, -5), (-41.5, 31, -5))]
    m.limb(tp, [6.2, 4.6, 3.2, 2.2, 1.4], blu, g=B)
    tip = np.array(tp[-1], float)
    m.shade_class()
    for dd in ((-6, 5, 0), (5, 6.5, 0), (-1, 10.5, 0)):
        m.blade(tip - (0, 0.8, 0), tip + dd, 6.2, 1.8, (0.3, 0, -1), fin, r1=0.15)
    # espinhos do dorso
    for x, y, L in ((-2, 35.2, 6.5), (-9, 33.8, 6), (-16, 30.5, 5), (-23, 24, 4)):
        m.blade((x, y - 1.5, 0), (x - 3, y + L, 0), 5, 1.7, (0, 0, 1), fin, r1=0.15)
    m.shade_class(False)
    # asa de ca, com tres dedos
    bat_wing(m, f, mz(8, 34, -5), mz(4, 44, -9), mz(0, 55 + d * 0.5, -13),
             [mz(-10, 64 + d, -22), mz(-20, 52 + d, -25), mz(-18, 38 + d * 0.5, -20)], mz(-5, 31, -6))
    # cabeca virada para a camara
    H = Frame((22, 52.5, -0.5)).sub(yaw=34, pitch=-4)
    m.shade_class()
    for sgn in (1, -1):
        for y0, y1, L in ((5, 9, 10), (0.5, 1, 12), (-4, -7.5, 9.5)):
            m.blade(H.p(-3, y0, sgn * 8), H.p(-8, y1, sgn * (8 + L)), 6, 1.8, H.v(1, 0, 0), fin, r1=0.15)
    m.shade_class(False)
    G = m.group(2.6)
    hl = m.newlid()
    m.ell((0, 0, 0), (10, 9.4, 10.6), blu, G, F=H, lid=hl)
    m.cone(H.p(4.5, -2.4, 0), H.p(16, -4.2, 0), 6.8, 5.0, blu, G, hl)
    drop_mark(m, H, (8.4, 5.8, 0), bel, G, hl, r=1.6, L=3.0)
    for sgn in (1, -1):
        m.limb([H.p(-3, 7, sgn * 5), H.p(-8.5, 11.5, sgn * 6.6), H.p(-15, 13, sgn * 7)], [2.0, 1.4, 0.35], f['horn'])
    eye = {'K': DO, 'W': WHITE, 'I': DYEL}
    m.stamp(H.p(9.2, 2.2, 5.4), YOUNG_L, eye)
    m.stamp(H.p(9.2, 2.2, -5.6), YOUNG_R, eye)
    nose = H.p(20.6, -2.6, 0)
    m.stamp(nose, ['K..K'], {'K': DO})
    # retoque a mao: linha da boca com um sorriso de lado e uma presa
    m.stamp(nose, ['........D', 'DDDDDDDD.', '..W......', '..W......'], {'D': BLU_DEEP, 'W': WHITE}, dx=-3, dy=0.5, center=False)
    return m.render(smax=6.0, sh=0.0)


def dragao3():
    m = Model(DO)
    f = dragon_fams(m)
    m.camera(yaw=46, pitch=12, at=(43, 75), scale=0.9)
    blu, bel, fin = f['blu'], f['bel'], f['fin']
    B = m.group(3.5)
    blid = m.newlid()
    d = F(0, -4.5)
    # asa de la: levantada para a frente, aparece por cima da cabeca
    bat_wing(m, f, (7, 44, 6), (10, 58, 13), (12, 70 + d * 0.4, 20),
             [(25, 76 + d, 31), (19, 63 + d, 40), (6, 51 + d * 0.5, 34)], (0, 38, 8), tone=-1, mem_tone=0, fingers=False,
             claw=False)
    # tronco erguido: peito alto e largo, garupa mais baixa
    m.ell((11, 36, 0), (11, 12, 9.6), blu, B, lid=blid)
    m.ell((-11, 28, 0), (10, 9.6, 8.6), blu, B, lid=blid)
    m.cone((11, 36, 0), (-11, 28.5, 0), 10, 8.2, blu, B, lid=blid)
    # pescoco grosso, esticado para a frente
    m.limb([(15, 42, 0), (23, 49, 0), (29.5, 53, -0.3)], [8.6, 7.0, 6.2], blu, g=B, lid=blid)
    plates(m, [(19.5, 26.5, 0), (21.8, 32, 0), (23, 37.5, 0), (25.8, 42, 0), (29.6, 45.3, -0.2), (33.2, 47.6, -0.3)],
           [6.2, 7.2, 7.0, 6.0, 5.0, 4.2], bel, B, blid, BEL[1], th=2.4)
    # patas grossas com garras e espinho no cotovelo
    fp, hp = (14.5, 3.0), (-12, 2.9)
    quad_legs(m, blu, B,
              sh=(12, 30), el=(9.5, 19), wr=(12, 8), paw=(fp[0], fp[1], 5.6, 3.0, 4.4),
              hip=(-12, 24), kn=(-6, 15), hk=(-16, 9.5), an=(-14.5, 4), hpaw=(hp[0], hp[1], 5.4, 2.9, 4.2),
              zf=8.2, zh=7.2, rf=(5.6, 4.2, 3.4), rh=(7.6, 4.8, 3.2, 3.0), far_fore=0)
    for paw, z in ((fp, -8.2), (fp, 8.2), (hp, -7.2)):
        claws(m, f['horn'], paw, z, gap=3.6, fwd=4.0, L=3.2, r=1.3)
    m.stamp((-5.0, 26.5, -12.4), SCALES3, {'s': BLU[1]})                      # escamas na coxa: marca da linha
    m.shade_class()
    for sgn in (1, -1):
        m.blade((8.5, 19.5, sgn * 9), (2.5, 22.5, sgn * 13.5), 4.4, 1.6, (0, 1, 0), fin, r1=0.12)
    m.shade_class(False)
    # cauda grossa com lamina e espinhos
    tp = [(-19, 26, 0), (-29, 18, 0), (-38, 15, -3), F((-43.5, 20, -6), (-44, 21, -6)), F((-42.5, 29, -8), (-45.5, 29.5, -8))]
    m.limb(tp, [7.2, 5.4, 3.8, 2.6, 1.6], blu, g=B)
    tip = np.array(tp[-1], float)
    m.shade_class()
    for dd in ((-7, 5.5, 0), (6, 7, 0), (-1, 12.5, 0)):
        m.blade(tip - (0, 0.8, 0), tip + dd, 7, 2, (0.3, 0, -1), fin, r1=0.12)
    for x, y, L in ((-3, 41.5, 8), (-11, 38, 7.5), (-19, 34, 6.5), (-28, 24.5, 5.5), (-36, 20, 4.5)):
        m.blade((x, y - 1.5, 0), (x - 3.5, y + L, 0), 5.6, 1.8, (0, 0, 1), fin, r1=0.12)
    m.shade_class(False)
    # asa de ca: aberta para tras
    bat_wing(m, f, (7, 44, -6), (-1, 54, -14), (-6, 62 + d * 0.4, -23),
             [(-8, 70 + d, -35), (-17, 57 + d, -37), (-23, 43 + d * 0.5, -32)], (-6, 35, -7))
    # cabeca a rugir, de boca bem aberta
    H = Frame((32, 55.5, -0.5)).sub(yaw=-10, pitch=8)
    m.shade_class()
    for sgn in (1, -1):
        for y0, y1, L in ((5, 10, 11), (0.5, 1.5, 13.5), (-4, -8, 10.5)):
            m.blade(H.p(-3, y0, sgn * 8), H.p(-9, y1, sgn * (8 + L)), 6.2, 1.8, H.v(1, 0, 0), fin, r1=0.12)
    m.shade_class(False)
    J = H.sub((3, -5.5, 0), pitch=-38)
    m.cone(H.p(3.5, -6, 0), H.p(13.5, -7.6, 0), 4.6, 4.8, f['mouth'], flat=0.72, nrm=H.v(0, 0, 1))
    G = m.group(2.6)
    hl = m.newlid()
    jl = m.newlid()
    m.cone(J.p(0, 0, 0), J.p(16, 0, 0), 4.0, 2.5, blu, G, jl)
    m.ell((0, 0, 0), (10, 9.4, 10.6), blu, G, F=H, lid=hl)
    m.cone(H.p(5, 0.5, 0), H.p(21, 1.5, 0), 6.0, 3.6, blu, G, hl)
    for sgn in (1, -1):
        m.ell((21.5, 3.6, sgn * 1.7), 1.3, blu, G, F=H, lid=hl)
        m.cone(H.p(10, 6.2, sgn * 3.2), H.p(4.5, 8, sgn * 8.2), 1.9, 1.3, blu, G, hl)
        m.limb([H.p(-3, 7, sgn * 5), H.p(-10, 12, sgn * 7), H.p(-19, 14.5, sgn * 7.6)], [2.2, 1.5, 0.3], f['horn'])
    drop_mark(m, H, (7.6, 7.4, 0), bel, G, hl, r=1.5, L=2.8)
    eye = {'K': DO, 'W': WHITE, 'I': DYEL}
    m.stamp(H.p(8.4, 3.4, -6.8), FIERCE_L, eye)
    nose = H.p(23.4, 3.4, -2.4)
    m.stamp(nose, ['K'], {'K': DO})
    # retoque a mao da boca: presas de cima penduradas do labio, presas de baixo a subir do maxilar
    m.stamp(nose, ['WW.........',
                   '.WKKK......',
                   '.WMWWKKKK..',
                   'KMMWMMMWWKK',
                   'KMMMMMMWMMK',
                   'KMMMMMMMMMK',
                   'KMMMMMWMMKK',
                   'KMMWMMWKK..',
                   '.KMWWKK....',
                   '..KKK......'], {'W': WHITE, 'M': MOUTH, 'K': DO}, dx=-0.5, dy=4.5, center=False)
    return m.render(smax=6.0, sh=0.0)


# =====================================================================
# AGUIA
# =====================================================================
def eagle_fams(m):
    f = {}
    f['red'] = m.fam(RED[0], RED[1], RED[2], line=RED_DEEP, rim=RED_DEEP, deep=RED_DEEP)
    f['dark'] = m.fam(RED[1], RED_DEEP, None, line=RED_DEEP, rim=RED_DEEP)
    f['ecr'] = m.fam(ECR[0], ECR[1], None, line=RED[1], rim=RED[1])
    f['yel'] = m.fam(YEL[0], YEL[1], None, line=FLM[1], rim=FLM[1])
    f['flm'] = m.fam(FLM[0], FLM[1], None, line=RED[1], rim=RED[1])
    f['fly'] = m.fam(FLY, None, None, line=FLM[1], rim=FLM[1])
    f['claw'] = m.fam(ECR[0], None, None, line=RED_DEEP, rim=EO)
    f['mouth'] = m.fam(RED_DEEP, None, None, line=EO, rim=EO)
    f['tongue'] = m.fam(RED[2], None, None, line=EO, rim=EO)
    return f


def feather(m, f, base, ang, L, w, sgn, fam='dark', tip=True, sharp=False, back=0.08, tone=0, th=1.3):
    """Pena no plano da asa: ang em graus a partir da horizontal para fora (positivo = para cima)."""
    a = math.radians(ang)
    d = unit((-back, math.sin(a), sgn * math.cos(a)))
    base = np.array(base, float)
    dec = None
    if tip:
        tf = f['flm']
        dec = lambda u, v, w_, t_, f_: (np.where(u > 0.38, tf, f_), None)
    return m.blade(base, base + d * L, w, th, (1, 0, 0), f[fam], decal=dec, belly=0.5, r0=0.38,
                   r1=0.12 if sharp else 0.8, tone=tone)


def feather2(m, f, base, ang, L, w, sgn, k, tipf=0.36, sharp=False, back=0.08, th=1.3, two=True, band=0.0):
    """Pena de voo de desenho limpo: cor lisa, meia pena em sombra do lado da pena seguinte, ponta em chama."""
    a = math.radians(ang)
    d = unit((-back, math.sin(a), sgn * math.cos(a)))
    base = np.array(base, float)
    tf = f['flm']
    belly = 0.5
    u0 = 1.0 - tipf / (1.0 - belly)          # inicio da ponta, na coordenada do segundo cone

    def dec_tip(u, v, w_, t_, f_):
        tip = u > u0
        side = (v * sgn > w * 0.12) if two else np.zeros(u.shape, bool)
        k = (u - u0) / (1 - u0)
        return np.where(tip, tf, f_), np.where(tip, np.where(k < band, 1, 2), np.where(side, 1, 2))

    def dec_base(u, v, w_, t_, f_):
        side = (v * sgn > w * 0.12) if two else np.zeros(u.shape, bool)
        return f_, np.where(side, 1, 2)

    g = m.group(0.4)
    lid = m.newlid()
    mid = base + d * (L * belly)
    fl = max(th / w, 0.08)
    m.cone(base, mid, w * 0.38, w / 2, f['dark'], g, lid, 0, dec_base, flat=fl, nrm=(1, 0, 0))
    m.cone(mid, base + d * L, w / 2, 0.12 if sharp else 0.8, f['dark'], g, lid, 0, dec_tip, flat=fl, nrm=(1, 0, 0))
    return lid


def bird_wing(m, f, sgn, S, E, W, prim, sec, sharp=False, pw=7.0, cov=5.0, clen=0.2, tipf=0.36, two=True, cw=None):
    """Asa de penas: primarias em leque no pulso, secundarias ao longo do braco e coberturas por cima das bases."""
    S, E, W = (np.array(p, float) * (1, 1, sgn) for p in (S, E, W))
    cw = cw or pw
    m.shade_class()
    k = 0
    bases = []
    for ang, L, *ww in prim:
        b = W + (-1.2 + 0.22 * k, 0, 0)
        feather2(m, f, b, ang, L, ww[0] if ww else pw, sgn, k, tipf=tipf, sharp=sharp, two=two)
        bases.append((W, ang, L))
        k += 1
    for t, ang, L, *ww in sec:
        base = lerp(W, E, t) if t <= 1 else lerp(E, S, t - 1)
        feather2(m, f, base + (-1.2 + 0.22 * k, 0, 0), ang, L, ww[0] if ww else pw, sgn, k, tipf=tipf, sharp=sharp, two=two)
        bases.append((base, ang, L))
        k += 1
    # coberturas: penas curtas e claras fundidas numa so peca, com o bordo de baixo recortado
    g = m.group(0.9)
    lid = m.newlid()
    for base, ang, L in bases:
        a = math.radians(ang)
        d = unit((0.0, math.sin(a), sgn * math.cos(a)))
        c0 = np.array(base, float) + (1.9, 0, 0)
        m.cone(c0, c0 + d * (L * clen), cw * 0.3, cw * 0.24, f['red'], g, lid, flat=0.4, nrm=(1, 0, 0))
    m.cone(S + (1.9, 0, 0), E + (1.9, 0, 0), cov * 0.8, cov * 0.7, f['red'], g, lid, flat=0.4, nrm=(1, 0, 0))
    m.cone(E + (1.9, 0, 0), W + (1.9, 0, 0), cov * 0.7, cov * 0.5, f['red'], g, lid, flat=0.4, nrm=(1, 0, 0))
    m.shade_class(False)


def folded_wing(m, f, sgn, sh, Ls=(13, 17, 21, 25, 21), a0=-58, a1=-80, w=6.0, span=9.5, flare=0.0, sharp=False):
    """Asa fechada ao lado do corpo: penas compridas a cair do ombro, com o ombro liso por cima."""
    sh = np.array(sh, float) * (1, 1, sgn)
    m.shade_class()
    n = len(Ls)
    for i, L in enumerate(Ls):
        t = i / (n - 1)
        base = sh + (-1.4 + 0.25 * i, -2.0 - 1.5 * math.sin(math.pi * t), sgn * (-1.0 + span * t))
        feather(m, f, base, a0 + (a1 - a0) * t + flare, L, w, sgn, sharp=sharp)
    g = m.group(1.5)
    lid = m.newlid()
    c = sh + (1.0, -4.2, sgn * span * 0.46)
    m.ell(c, (1.8, 5.2, span * 0.7), f['red'], g, lid=lid)
    m.ell(sh + (1.2, -0.6, sgn * span * 0.5), (2.2, 3.6, span * 0.62), f['red'], g, lid=lid)
    m.shade_class(False)
    return lid


def tail_fan(m, f, zs, b, t, w, tipf=0.4):
    """Cauda em leque: penas escuras lisas com a ponta em chama, atras das pernas."""
    m.shade_class()
    tf = f['flm']
    u0 = 1.0 - tipf / 0.5

    def dec(u, v, w_, t_, f_):
        tip = u > u0
        return np.where(tip, tf, f_), np.full(u.shape, 2)

    flat = lambda u, v, w_, t_, f_: (f_, np.full(u.shape, 2))
    for i, z in enumerate(zs):
        base = np.array((b[0], b[1], z * 0.4))
        tip = np.array((t[0], t[1], z))
        g = m.group(0.4)
        lid = m.newlid()
        mid = lerp(base, tip, 0.5)
        m.cone(base, mid, w * 0.38, w / 2, f['dark'], g, lid, 0, flat, flat=0.2, nrm=(1, 0, 0))
        m.cone(mid, tip, w / 2, 0.5, f['dark'], g, lid, 0, dec, flat=0.2, nrm=(1, 0, 0))
    m.shade_class(False)


def flame(m, f, base, tip, w, th=2.0):
    """Chama: labareda laranja com o centro claro."""
    base, tip = np.array(base, float), np.array(tip, float)
    g = m.group(0.3)
    lid = m.newlid()
    m.blade(base, tip, w, th, (1, 0, 0), f['flm'], g, lid, r0=0.45, r1=0.12, belly=0.38)
    m.blade(base + (0.8, 0.3, 0), lerp(base, tip, 0.62) + (0.8, 0, 0), w * 0.5, th, (1, 0, 0), f['fly'], g, lid,
            r0=0.45, r1=0.12, belly=0.4)


def bird_leg(m, f, sgn, hipz, thigh, ankle, foot, toes=(22, 0, -22), L=6.5, tr=1.5, claw=2.4):
    """Perna de ave: coxa de penas, tarso amarelo, tres dedos para a frente com garras."""
    z = sgn * hipz
    m.ell((thigh[0], thigh[1], z), (thigh[2], thigh[3], thigh[4]), f['dark'])
    a = np.array((ankle[0], ankle[1], z * 1.05))
    b = np.array((foot[0], foot[1], z * 1.1))
    g = m.group(0.5)
    lid = m.newlid()
    m.cone(a, b, 1.9, 1.7, f['yel'], g, lid)
    for ang in toes:
        r = math.radians(ang)
        t = b + np.array((math.cos(r) * L, -foot[1] + 1.1, math.sin(r) * L))
        m.cone(b, t, tr, tr * 0.8, f['yel'], g, lid)
        m.cone(t, t + np.array((math.cos(r) * claw, -0.9, math.sin(r) * claw)), tr * 0.75, 0.2, f['claw'])


def aguia3():
    m = Model(EO)
    f = eagle_fams(m)
    m.camera(yaw=76, pitch=10, at=(40, 75))
    red = f['red']
    lift = F(0, -3.5)
    # cauda em leque, atras das pernas
    tail_fan(m, f, (-10, -5, 0, 5, 10), (-6, 17), (-9, 0.5), 7.4, tipf=0.24)
    # asas abertas e levantadas
    prim = [(76, 20, 7), (54, 21.5, 7.4), (32, 21.5, 7.8), (10, 20.5, 8.2)]
    sec = [(0.55, -16, 18.5, 9.5), (1.15, -42, 17.5, 10.5), (1.8, -66, 15.5, 10.5)]
    for sgn in (1, -1):
        bird_wing(m, f, sgn, (0, 41.5, 12), (-2, 47.5, 17), (-1, 54 + lift, 19.5), prim, sec, sharp=True, cov=2.6, pw=8,
                  clen=0.12, tipf=0.34, two=False, cw=7)
    # pernas e garras abertas
    for sgn in (1, -1):
        bird_leg(m, f, sgn, 7.8, (1, 13.5, 5.4, 7, 5.8), (2.2, 8, 0), (3.8, 2.6, 0), L=7, tr=1.7, claw=2.8)
    # corpo largo: peito e ombros de rapina, a afunilar para baixo
    B = m.group(3.5)
    blid = m.newlid()
    m.ell((2, 32, 0), (10.5, 12, 15.2), red, B, lid=blid)
    m.ell((0, 21.5, 0), (9, 8.8, 11.6), red, B, lid=blid)
    m.cone((1, 41, 0), (3.5, 48.5, 0), 10, 9.5, red, B, lid=blid)
    m.ell((9.3, 27.9, 0), (3.4, 10.2, 9.4), f['ecr'], B, lid=blid)
    for y, zs in ((34, (-3.6, 3.6)), (29.5, (0,)), (25, (-3.6, 3.6)), (20.5, (0,))):
        for z in zs:
            m.stroke([(12, y + 0.8, z + 1.6), (12.3, y - 0.8, z), (12, y + 0.8, z - 1.6)], ECR[1], lid=blid, on=(ECR[0],))
    # cabeca grande
    H = Frame((4.5, 52.5, 0)).sub(yaw=-8, pitch=2)
    # crista em labareda
    m.shade_class()
    for z, L, tz in ((-8.5, 6, -11.5), (8.5, 6, 11.5), (-4.4, 8.5, -5.6), (4.4, 8.5, 5.6), (0, 11, 0)):
        flame(m, f, H.p(-1.5, 8.2 - abs(z) * 0.22, z), H.p(-2.5, 8.2 - abs(z) * 0.22 + L * F(1.0, 1.12), tz + F(0, 0.8)), 5.4)
    m.shade_class(False)
    G = m.group(2.6)
    hl = m.newlid()
    m.ell((0, 0, 0), (11.5, 11, 13.4), red, G, F=H, lid=hl)
    m.ell((8.6, -3.3, 0), (3.2, 5.2, 9.2), f['ecr'], G, F=H, lid=hl)
    for sgn in (1, -1):
        m.cone(H.p(10.2, 5.2, sgn * 2.4), H.p(7.2, 7.0, sgn * 9.2), 2.0, 1.5, red, G, hl)
        m.cone(H.p(1, -3, sgn * 10.5), H.p(0, -5, sgn * 14.5), 2.8, 0.8, red, G, hl)
        m.stroke([H.p(8.6, -0.5, sgn * 8.6), H.p(7.4, -4.5, sgn * 9.6), H.p(6.4, -7.5, sgn * 8.8)], RED_DEEP, lid=hl)
    # bico adunco aberto a gritar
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


def aguia2():
    m = Model(EO)
    f = eagle_fams(m)
    m.camera(yaw=74, pitch=10, at=(40, 75))
    red = f['red']
    lift = F(0, 4)
    # cauda em leque
    tail_fan(m, f, (-6.5, 0, 6.5), (-5, 14), (-8, 0.5), 7.0, tipf=0.24)
    # asas meio abertas: braco para fora, penas a cair
    prim = [(44, 17, 6.4), (22, 18.5, 6.8), (0, 18.5, 7.2), (-22, 17.5, 7.6)]
    sec = [(0.6, -44, 15.5, 9), (1.3, -66, 13.5, 9.5)]
    for sgn in (1, -1):
        bird_wing(m, f, sgn, (0, 36.5, 9.5), (-2, 38 + lift * 0.5, 14.5), (-1, 42.5 + lift, 18.5), prim, sec, sharp=True,
                  cov=2.4, pw=7, clen=0.12, tipf=0.34, two=False, cw=6)
    # pernas com coxas de penas, tarsos e dedos
    for sgn in (1, -1):
        bird_leg(m, f, sgn, 5.6, (1, 11.5, 4.4, 6, 4.6), (2, 7, 0), (3.4, 2.4, 0), L=5.6, tr=1.4, claw=2.0)
    # corpo: peito de rapina a afunilar para baixo
    B = m.group(3.2)
    blid = m.newlid()
    m.ell((2, 28, 0), (8.5, 10, 11), red, B, lid=blid)
    m.ell((0, 18.5, 0), (7.5, 7.5, 8.6), red, B, lid=blid)
    m.cone((1, 35, 0), (3, 41.5, 0), 7.6, 7.4, red, B, lid=blid)
    m.ell((7.5, 24.5, 0), (3.0, 9.5, 6.8), f['ecr'], B, lid=blid)
    for y, zs in ((29, (-2.8, 2.8)), (25, (0,)), (21, (-2.8, 2.8))):
        for z in zs:
            m.stroke([(10.4, y + 0.8, z + 1.5), (10.7, y - 0.8, z), (10.4, y + 0.8, z - 1.5)], ECR[1], lid=blid, on=(ECR[0],))
    # cabeca
    H = Frame((4, 46.5 + F(0, 0.8), 0)).sub(yaw=-8, pitch=-2 + F(0, 3))
    m.shade_class()
    for z, L, tz in ((-6.2, 7, -8.4), (6.2, 7, 8.4), (0, 11, 0)):
        flame(m, f, H.p(-1.5, 8.2 - abs(z) * 0.22, z), H.p(-2.5, 8.2 - abs(z) * 0.22 + L * F(1.0, 1.12), tz + F(0, 0.8)), 5.6)
    m.shade_class(False)
    G = m.group(2.4)
    hl = m.newlid()
    m.ell((0, 0, 0), (10.8, 10.2, 12), red, G, F=H, lid=hl)
    m.ell((7.9, -3.6, 0), (3.2, 5.2, 8.4), f['ecr'], G, F=H, lid=hl)
    for sgn in (1, -1):
        m.cone(H.p(1, -3, sgn * 10), H.p(0, -5.2, sgn * 14.2), 2.8, 0.8, red, G, hl)
        m.stroke([H.p(8.4, -0.6, sgn * 8.4), H.p(7.3, -4.2, sgn * 9.3), H.p(6.4, -7.2, sgn * 8.4)], RED_DEEP, lid=hl)
    # bico adunco fechado
    bk = m.group(1.0)
    bl = m.newlid()
    m.cone(H.p(9.2, -6.2, 0), H.p(12.2, -7.1, 0), 2.0, 1.0, f['yel'], tone=-1)
    m.ell((10.9, -2.3, 0), (4.4, 3.3, 4.3), f['yel'], bk, F=H, lid=bl)
    m.cone(H.p(13.8, -2.7, 0), H.p(14.9, -7.3, 0), 2.3, 0.6, f['yel'], bk, bl)
    m.stamp(H.p(14.2, -0.8, 0), ['D..D'], {'D': YEL[1]})
    eye = {'K': EO, 'W': WHITE, 'I': YEL[0]}
    m.stamp(H.p(9.7, 2.7, 5.3), YOUNG_L, eye)
    m.stamp(H.p(9.5, 2.7, -6.1), YOUNG_R, eye)
    if far_side() < 0:                               # costas: manto de penas escuras em V
        m.shade_class()
        for z in (-5.5, 5.5, 0):
            m.blade((-5.0, 38.5 - abs(z) * 0.2, z), (-8.6, 21 + abs(z) * 0.5, z * 0.3), 9.5, 2.0, (-1, 0, 0), f['dark'], belly=0.45, r1=0.15)
        m.shade_class(False)
    return m.render(smax=3.0, sh=0.0)


# =====================================================================
# FASES 1 refeitas com o mesmo acabamento (mesmo desenho aprovado)
# =====================================================================
def leao1():
    m = Model(LO)
    f = lion_fams(m)
    m.camera(yaw=50, pitch=12, at=(40, 74))
    fur, leaf = f['fur'], f['leaf']
    B = m.group(3.0)
    blid = m.newlid()
    # corpo sentado: peito direito, ancas no chao
    m.ell((3, 16.5, 0), (7.6, 9.8, 7.4), fur, B, lid=blid)
    m.ell((-5.5, 9, 0), (8.6, 8, 8.6), fur, B, lid=blid)
    m.ell((9.6, 15.5, 0), (2.4, 7.4, 5.0), f['crm'], B, lid=blid)              # peito claro
    for side, tone in ((1, -1), (-1, 0)):
        z = side * 4.4
        lid = m.newlid()
        m.cone((6.5, 13, z * 0.9), (8, 4.5, z), 3.3, 2.9, fur, B, lid, tone)   # pata da frente
        m.ell((9.2, 2.1, z), (3.6, 2.1, 3.0), fur, B, lid=lid, tone=tone)
        lid = m.newlid()
        m.ell((-2.5, 7.5, side * 7.2), (6.4, 6.0, 4.2), fur, B, lid=lid, tone=tone)   # coxa dobrada
        m.ell((3.6, 2.0, side * 8.4), (4.2, 2.0, 2.9), fur, B, lid=lid, tone=tone)    # pe de tras
    for paw, z in (((9.2, 2.1), -4.4), ((9.2, 2.1), 4.4), ((3.6, 2.0), -8.4)):
        toe_lines(m, paw, z, FUR_DEEP, fwd=2.4, gap=2.6, h=2.0)
    m.stamp((-0.5, 8.5, -11.2), LEAFMARK, {'L': LEAF[0]})                      # marca em folha na coxa
    # cauda com tufo de folhas
    tp = [(-11, 5.5, -3), (-17, 4, -9), (-21, 7.5, -15), F((-21, 15, -18.5), (-22.5, 15.5, -19.5))]
    m.limb(tp, [1.8, 1.7, 1.6, 1.5], fur)
    tip = np.array(tp[-1], float)
    m.shade_class()
    for d, lf in (((-5.5, 5.5, 0.5), leaf), ((5.5, 5.5, -0.5), leaf), ((0, 9.5, -0.6), f['leaf2'])):
        b, t = tip - (0, 1, 0), tip + d
        ll = m.blade(b, t, 7.2, 2.2, (0.3, 0, -1), lf)
        m.stroke([lerp(b, t, 0.3), lerp(b, t, 0.8)], LEAF[1] if lf == leaf else LEAF[0], lid=ll)
    m.shade_class(False)
    # cabeca grande virada para a camara
    H = Frame((6.5, 35, -0.5)).sub(yaw=26, pitch=-2)
    # gola: duas folhas de cada lado do pescoco
    m.shade_class()
    for sgn in (1, -1):
        for y1, L, lf, x0 in ((-13, 12.5, leaf, -1.5), (-16.5, 9.5, f['leaf2'], 0.5)):
            b, t = H.p(x0, -8, sgn * 6.5), H.p(x0 - 1, y1, sgn * (6.5 + L))
            ll = m.blade(b, t, 7.6, 2.2, H.v(1, 0, 0), lf, belly=0.55)
            m.stroke([lerp(b, t, 0.4), lerp(b, t, 0.82)], LEAF[1] if lf == leaf else LEAF[0], lid=ll)
    m.shade_class(False)
    G = m.group(2.4)
    hl = m.newlid()
    m.ell((0, 0, 0), (13, 12.5, 15), fur, G, F=H, lid=hl)
    m.ell((10.4, -5.4, 0), (4.8, 4.2, 8.2), f['crm'], G, F=H, lid=hl)
    for sgn in (1, -1):
        E = H.sub((-0.5, 11, sgn * 11.2), roll=sgn * 32)
        m.ell((0, 0, 0), (2.8, 6.2, 5.8), fur, G, F=E, lid=hl)
        m.ell((1.6, -0.3, 0), (1.8, 4.3, 4.0), f['pink'], G, F=E, lid=hl)
        for y0, y1, L in ((0.5, 1.5, 5.5), (-3.5, -4.5, 6.5), (-7, -10, 5.5)):
            m.cone(H.p(1.5, y0, sgn * 13), H.p(0.5, y1, sgn * (13 + L)), 3.2, 0.8, fur, G, hl)
        m.ell((9.6, -5.6, sgn * 11.2), (1.2, 1.5, 2.6), f['pink'], G, F=H, lid=hl)   # bochecha rosada
    # rebento no cimo da cabeca
    m.cone(H.p(0, 12, 0), H.p(-0.5, 16.5, 0), 0.9, 0.8, leaf)
    for sgn in (1, -1):
        b, t = H.p(-0.5, 16, 0), H.p(-1.5, 20.5 + (sgn < 0) * 0.5, sgn * (9 + F(0, 1.2)))
        ll = m.blade(b, t, 6.4, 1.8, H.v(1, 0, 0), f['leaf2'], belly=0.55)
        m.stroke([lerp(b, t, 0.3), lerp(b, t, 0.8)], LEAF[0], lid=ll)
    eye = {'K': LO, 'W': WHITE, 'I': AMBER}
    m.stamp(H.p(11.4, 1.0, 6.8), CUTE_L, eye)
    m.stamp(H.p(11.4, 1.0, -6.8), CUTE_R, eye)
    m.stamp(H.p(15.2, -5.0, 0), CAT, {'N': NOSE, 'B': NOSE})
    if far_side() < 0:                               # costas: marca de folha no dorso
        m.stamp((-6.0, 17.5, 1.5), LEAFMARK, {'L': LEAF[0]})
    return m.render(smax=6.0)


def aguia1():
    m = Model(EO)
    f = eagle_fams(m)
    m.camera(yaw=72, pitch=10, at=(40, 74))
    red = f['red']
    # cauda curta
    m.shade_class()
    for z in (-3.5, 3.5):
        m.blade((-7, 11, z * 0.5), (-13, 4, z), 5.4, 1.4, (1, 0, 0), f['dark'], belly=0.5, r1=0.7)
    m.shade_class(False)
    # pes
    for sgn in (1, -1):
        g = m.group(0.6)
        lid = m.newlid()
        m.ell((5.2, 1.8, sgn * 5.0), (4.2, 1.8, 3.1), f['yel'], g, lid=lid)
        toe_lines(m, (5.2, 1.8), sgn * 5.0, YEL[1], fwd=2.6, gap=2.4, h=1.6)
    # asas pequenas coladas ao corpo, em gota
    for sgn in (1, -1):
        W = Frame((0.5, 18 + F(0, 0.6), sgn * (12.4 + F(0, 0.8)))).sub(roll=sgn * (16 + F(0, 8)))
        lid = m.ell((0, 0, 0), (3.4, 8.6, 3.6), f['dark'], F=W)
        for dz in (-1.3, 1.3):
            m.stroke([W.p(3.2, -1.5, dz), W.p(2.6, -6.6, dz * 0.7)], RED_DEEP, lid=lid)
    # corpo em ovo e barriga fofa
    B = m.group(3.0)
    blid = m.newlid()
    m.ell((0, 15, 0), (10.5, 11.5, 11.8), red, B, lid=blid)
    m.ell((7.6, 13.5, 0), (3.4, 8.6, 7.4), f['ecr'], B, lid=blid)
    for y, zs in ((16.5, (-2.8, 2.8)), (12.5, (0,))):
        for z in zs:
            m.stroke([(10.6, y + 0.8, z + 1.5), (10.9, y - 0.8, z), (10.6, y + 0.8, z - 1.5)], ECR[1], lid=blid, on=(ECR[0],))
    # cabeca grande
    H = Frame((2.5, 35, 0)).sub(yaw=0, pitch=-2)
    m.shade_class()
    for z, L, tz in ((-5.2, 6.2, -7.4), (5.2, 6.2, 7.4), (0, 11.5, 0)):
        flame(m, f, H.p(-1.5, 10 - abs(z) * 0.22, z), H.p(-2.5, 10 - abs(z) * 0.22 + L * F(1.0, 1.12), tz + F(0, 0.8)), 5.6)
    m.shade_class(False)
    G = m.group(2.6)
    hl = m.newlid()
    m.ell((0, 0, 0), (12.5, 12, 14.2), red, G, F=H, lid=hl)
    m.ell((9.2, -3.4, 0), (4.2, 6.6, 10.2), f['ecr'], G, F=H, lid=hl)
    for sgn in (1, -1):
        m.cone(H.p(1, -5, sgn * 12.6), H.p(0, -7, sgn * 17.6), 3.2, 0.9, red, G, hl)
    bk = m.group(0.8)
    bl = m.newlid()
    m.ell((12.8, -1.4, 0), (2.2, 1.9, 3.0), f['yel'], bk, F=H, lid=bl)
    m.cone(H.p(13.4, -1.8, 0), H.p(13.8, -4.6, 0), 1.5, 0.4, f['yel'], bk, bl)
    eye = {'K': EO, 'W': WHITE, 'I': YEL[0]}
    m.stamp(H.p(11.0, 2.4, 6.6), CUTE_L, eye)
    m.stamp(H.p(11.0, 2.4, -6.6), CUTE_R, eye)
    if far_side() < 0:                               # costas: manto de penas escuras em V
        m.shade_class()
        for z in (-4.5, 4.5, 0):
            m.blade((-8.0, 23.5 - abs(z) * 0.2, z), (-10.8, 9.5 + abs(z) * 0.5, z * 0.3), 7.5, 1.8, (-1, 0, 0), f['dark'], belly=0.45, r1=0.15)
        m.shade_class(False)
    return m.render(smax=5.0)
