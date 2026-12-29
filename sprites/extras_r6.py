"""Costas (combate) e miniaturas 32x32 (icone / seguidor) dos 9 iniciais - rascunho 5."""
import math
from engine import Sprite, ell, poly, leaf, curve, setup, CFG
from designs import *  # paletas e ajudas
from designs import (leao1, leao2, leao3, dragao1, dragao2, dragao3, aguia1, aguia2, aguia3, lion, dragon, eagle,
                     wing, flame, crest, flower, claws, scales, lines, ring, pol, anchor, bat_wing, F)

FRONT = {('leao', 1): leao1, ('leao', 2): leao2, ('leao', 3): leao3,
         ('dragao', 1): dragao1, ('dragao', 2): dragao2, ('dragao', 3): dragao3,
         ('aguia', 1): aguia1, ('aguia', 2): aguia2, ('aguia', 3): aguia3}


# =====================================================================
# COSTAS (80x80): visto de tras, a olhar para cima e para a direita
# =====================================================================
def back_leao(stage):
    s = lion()
    k, ax, ay = {1: (0.70, 40, 77), 2: (0.99, 38, 83), 3: (1.10, 36, 85)}[stage]
    s.cut_bottom = stage >= 2                    # maior e cortado em baixo, como nos sprites oficiais
    P, R = anchor(k, ax, ay)
    sh = 1.1 if stage == 3 else 0.75
    # cauda (perto de nos, para a esquerda); mexe no frame 2
    tp = F([P(-8, 20), P(-20, 24), P(-25, 38), P(-20, 50)], [P(-8, 20), P(-21, 23), P(-27, 37), P(-23, 49)])
    s.part(curve(tp, R(3.8) + 0.6, R(2.8) + 0.4), FUR[0], FUR[1], FUR[2])
    tx, ty = tp[-1]
    s.part([leaf(tx, ty, R(12), R(7), -160, sharp=sh), leaf(tx, ty, R(12), R(7), -40, sharp=sh)], LEAF[0], LEAF[1])
    s.part(leaf(tx, ty, R(14), R(8), -98, sharp=sh), LEAF[2], LEAF[0])
    if stage >= 2:
        flower(s, tx, ty + 0.5, 2.4)
    hx, hy = {1: P(4, 44), 2: P(14, 47), 3: P(14, 46)}[stage]
    hr = {1: (R(21), R(18)), 2: (R(13.5), R(12)), 3: (R(13), R(11.5))}[stage]
    # dorso e garupa, com sombra projetada pela cabeca/juba
    if stage == 1:
        body = s.part([ell(*P(3, 25), R(13), R(12)), ell(*P(-1, 14), R(17), R(13))], FUR[0], FUR[1], FUR[2])
        s.inside(body, [ell(hx, hy + R(5), hr[0], hr[1])], FUR[1])
    else:
        body = s.part([ell(*P(6, 31), R(15), R(15)), ell(*P(-1, 16), R(20), R(14.5))], FUR[0], FUR[1], FUR[2])
        s.inside(body, [ell(hx - R(2), hy + R(12), R(20), R(14))], FUR[1])
        s.inside(body, [leaf(*P(-12, 26), R(9), R(2.8), 15), leaf(*P(-9, 20), R(10), R(2.8), 10),
                        leaf(*P(-8, 32), R(7.5), R(2.6), 22)], LEAF[0])
        s.part(curve([P(2, 38), P(0, 28), P(-3, 14)], 1.0), FUR[1], ow=0)
    for sx in (-13.5, 11):
        s.part([ell(*P(sx, 9), R(7.5), R(9.5)), ell(*P(sx - 1, 2.8), R(7), R(3.2))], FUR[0], FUR[1], FUR[2])
    # juba de tras
    if stage >= 2:
        L, W = (15, 11) if stage == 2 else (18, 13)
        s.part(ring(hx, hy, R(7), R(L), R(W), range(-170, 190, 45), sharp=sh), LEAF[0], LEAF[1])
        if stage == 3:
            s.part(ring(hx, hy, R(13), R(13), 2.8, [-147, -57, 33], sharp=1.3), NOSE, ow=0.8)
    else:
        s.part(ring(hx, hy + hr[1] * 0.55, R(8), 8, 5.6, [25, 90, 155]), LEAF[0], LEAF[1])
    # focinho a espreitar a direita, nuca, olho
    s.part(ell(hx + hr[0] * 0.86, hy + hr[1] * 0.32, R(5), R(3.6)), CRM[0], CRM[1])
    s.part(ell(hx + hr[0] * 0.86 + R(4.2), hy + hr[1] * 0.2, max(1.0, R(1.5)), max(0.9, R(1.3))), NOSE, ow=0, keep=True)
    head = s.part(ell(hx, hy, *hr), FUR[0], FUR[1], FUR[2])
    s.part(ell(hx + hr[0] * 0.66, hy - hr[1] * 0.05, max(1.0, R(1.3)), max(1.6, R(2.1))), LO, ow=0, keep=True)
    if stage >= 2:
        # madeixas claras so na metade de baixo: a nuca fica a vista
        L2, W2 = (10, 8.5) if stage == 2 else (13, 10.5)
        s.part(ring(hx - R(1), hy + R(4), R(6), R(L2), R(W2), [20, 65, 110, 155, 200], sharp=sh), LEAF[2], LEAF[0])
        flower(s, hx - R(12), hy + R(4), 2.4)
        if stage == 3:
            flower(s, hx + R(3), hy + R(17), 2.6)
    else:
        s.inside(head, [leaf(hx, hy - hr[1], 7, 4, 90)], FUR[2])
    # as duas orelhas por cima de tudo
    er = R(8) if stage == 1 else R(5.8)
    s.part([leaf(hx - hr[0] * 0.62, hy - hr[1] * 0.55, er * 1.7, er * 1.5, -118),
            leaf(hx + hr[0] * 0.62, hy - hr[1] * 0.6, er * 1.7, er * 1.5, -62)], FUR[0], FUR[1], FUR[2])
    # rebento / coroa
    if stage == 1:
        s.part(curve([(hx, hy - hr[1] + 1), (hx - 0.2, hy - hr[1] - 4)], 1.4), LEAF[0])
        s.part(leaf(hx - 0.2, hy - hr[1] - 3.5, 9, 5.6, -155 + F(0, -6)), LEAF[2], LEAF[0])
        s.part(leaf(hx - 0.2, hy - hr[1] - 3.5, 9.5, 6, -28 + F(0, 6)), LEAF[2], LEAF[0])
    else:
        s.part([leaf(hx - R(1.5), hy - hr[1] * 0.9, 8, 4.6, -128 + F(0, -5), sharp=sh),
                leaf(hx + R(1.5), hy - hr[1] * 0.9, 8, 4.6, -55 + F(0, 5), sharp=sh)], LEAF[2], LEAF[0])
    return s.render()


def back_dragao(stage):
    s = dragon()
    k = {1: 0.70, 2: 0.86, 3: 1.0}[stage]
    P, R = anchor(k, ax=38 if stage == 3 else 40)
    sh = 1.1 if stage == 3 else 0.8
    d = F(0, 3)
    tp = [P(-8, 14), P(-25, 9), P(-33, 21), P(-27, 34)]
    tx, ty = tp[-1]
    s.part([leaf(tx, ty, R(13), R(9), -110, sharp=sh), leaf(tx, ty, R(10), R(7), -50, sharp=sh),
            leaf(tx, ty, R(9), R(6), -170, sharp=sh)], FIN[0], FIN[1])
    tail = s.part(curve(tp, R(8) + 0.5, R(2.4) + 0.5), BLU[0], BLU[1], BLU[2])
    scales(s, tail, [P(-18, 10.5), P(-25, 12), P(-30, 20)], BLU[1])
    if stage == 1:
        wa = F(0, -14)
        s.part([leaf(*P(-9, 27), R(15), R(10), -152 - wa), leaf(*P(13, 28), R(15), R(10), -28 + wa)], FIN[0], FIN[1])
    else:
        for sgn, (x0, y0), sz in ((-1, P(-5, 34), R(26) if stage == 2 else R(30)),
                                  (1, P(13, 36), R(20) if stage == 2 else R(22))):
            wrist = (x0 + sgn * sz * 0.45, y0 - sz * 1.0 + d * 0.3)
            tips = [(x0 + sgn * sz * 1.0, y0 - sz * 0.8 + d), (x0 + sgn * sz * 0.98, y0 - sz * 0.3 + d),
                    (x0 + sgn * sz * 0.62, y0 + sz * 0.05 + d * 0.5)]
            bat_wing(s, (x0, y0), wrist, tips, (x0 + sgn * sz * 0.2, y0 + sz * 0.12),
                     FIN[0], FIN[1], BLU[0], BLU[1], BLU[2])
            if stage == 3:
                s.part(leaf(wrist[0], wrist[1] - 0.5, 5, 2.4, -90 - 20 * sgn, sharp=1.2), HORN[0], ow=0.8)
    body = s.part([ell(*P(4, 31), R(13.5), R(14)), ell(*P(-2, 17), R(17.5), R(14.5))], BLU[0], BLU[1], BLU[2])
    scales(s, body, [P(-11, 22), P(-7, 28), P(-13, 15), P(6, 19), P(10, 27), P(-4, 12)], BLU[1])
    for sx in (-13, 10):
        s.part([ell(*P(sx, 8.5), R(7.5), R(9)), ell(*P(sx - 1.5, 2.8), R(7.5), R(3.2))], BLU[0], BLU[1], BLU[2])
        if stage >= 2:
            claws(s, [P(sx - 6, 1.4), P(sx - 3, 0.8), P(sx, 0.8)], color=HORN[0], ang=115, L=3.0)
    s.part([leaf(*P(-3, 22), R(8.5), R(5), -122, sharp=sh), leaf(*P(1, 31), R(8.5), R(5), -116, sharp=sh),
            leaf(*P(5, 40), R(8), R(4.6), -110, sharp=sh)], FIN[0], FIN[1])
    if stage == 1:
        hx, hy = P(5, 44)
        hr = (R(21), R(18))
        s.part([leaf(hx - hr[0] * 0.85, hy + R(3), R(12), R(9), 170), leaf(hx + hr[0] * 0.85, hy, R(11), R(7.5), -12)],
               FIN[0], FIN[1])
        s.part([ell(hx - R(8), hy - hr[1] * 0.95, R(3), R(4.6), -15), ell(hx + R(8), hy - hr[1] * 0.98, R(3), R(4.6), 15)],
               HORN[0], HORN[1])
        s.part(ell(hx + hr[0] * 0.82, hy + R(6), R(7.5), R(5.2)), BLU[0], BLU[1], BLU[2])
        s.part(ell(hx, hy, *hr), BLU[0], BLU[1], BLU[2])
        s.part(ell(hx + hr[0] * 0.66, hy + R(0.5), 1.3, 2.1), DO, ow=0, keep=True)
    else:
        s.part(curve([P(7, 40), P(11, 47), P(15, 53)], R(11), R(8.5)), BLU[0], BLU[1], BLU[2])
        hx, hy = P(17, 56)
        hs = 0.65 if stage == 2 else 1.0
        s.part([curve([(hx - R(3), hy - R(5)), (hx - R(3 + 7 * hs), hy - R(5 + 5 * hs)), (hx - R(3 + 14 * hs), hy - R(5 + 6 * hs))],
                      R(2.8) + 0.3, 0.9),
                curve([(hx + R(2), hy - R(6)), (hx + R(2 - 5 * hs), hy - R(6 + 7 * hs)), (hx + R(2 - 12 * hs), hy - R(6 + 10 * hs))],
                      R(2.8) + 0.3, 0.9)], HORN[0], HORN[1])
        s.part([leaf(hx - R(6), hy + R(2), R(12), R(7), 160, sharp=sh), leaf(hx - R(5), hy + R(6), R(9), R(5.5), 135, sharp=sh)],
               FIN[0], FIN[1])
        s.part(ell(hx + R(9), hy + R(1.5), R(6.5), R(4.2), -8), BLU[0], BLU[1], BLU[2])
        s.part(ell(hx, hy, R(9.5), R(8)), BLU[0], BLU[1], BLU[2])
        s.part(ell(hx + R(6.4), hy - R(0.6), max(1.1, R(1.3)), max(1.6, R(2.0))), DO, ow=0, keep=True)
    return s.render()


def back_aguia(stage):
    s = eagle()
    k = {1: 0.74, 2: 0.92, 3: 1.0}[stage]
    P, R = anchor(k)
    s.part([ell(*P(-5.5, 2.2), R(5), R(2.4)), ell(*P(4.5, 2.2), R(5), R(2.4))], YEL[0], YEL[1])
    # cauda em leque
    tb = P(-1, 19)
    angs = (66, 88, 110) if stage == 1 else (56, 73, 90, 107, 124)
    s.part([leaf(*tb, R(16.5), R(6.5), a) for a in angs], RED[1], RED_DEEP)
    if stage >= 2:
        for a in angs:
            flame(s, *pol(*tb, R(12), a), R(6.5), R(4.2), a)
    if stage == 3:
        lift = F(0, 2)
        wing(s, P(8, 38), (P(22, 60)[0], P(22, 60)[1] + lift), 80, -35, 6, R(16), R(18), R(9))
        wing(s, P(-8, 38), (P(-22, 60)[0], P(-22, 60)[1] + lift), 100, 215, 6, R(16), R(18), R(9))
    hx, hy = {1: P(1, 47), 2: P(2, 53), 3: P(2, 53)}[stage]
    hr = {1: (R(19), R(16.5)), 2: (R(10.5), R(9.5)), 3: (R(10.5), R(9.5))}[stage]
    # corpo com ombros marcados e sombra projetada pela cabeca
    body = s.part([ell(*P(0, 30), R(12.5), R(17)), ell(*P(0, 39), R(14.5), R(8))], RED[0], RED[1], RED[2])
    s.inside(body, [ell(hx, hy + R(5), hr[0], hr[1])], RED[1])
    if stage <= 2:
        # asas dobradas sobre as costas, com penas em camadas
        L = 24 if stage == 1 else 31
        w = s.part([leaf(*P(-9, 43), R(L), R(14.5), 80), leaf(*P(9, 44), R(L), R(14.5), 100)], RED[1], RED_DEEP)
        rows = [(27, 24), (20, 17)] if stage == 2 else [(30, 27)]
        arcs = []
        for a, b in rows:
            arcs += [curve([P(-13, a), P(-9, b), P(-5, a - 0.5)], 1.0), curve([P(5, a - 0.5), P(9, b), P(13, a)], 1.0)]
        s.inside(w, arcs, RED_DEEP)
        c = s.part([leaf(*P(-8, 43), R(L * 0.52), R(10.5), 82), leaf(*P(8, 44), R(L * 0.52), R(10.5), 98)],
                   RED[0], RED[1], RED[2])
        s.inside(c, [curve([P(-11, 36), P(-8, 33.5), P(-5, 35.5)], 1.0), curve([P(5, 35.5), P(8, 33.5), P(11, 36)], 1.0)],
                 RED[1])
    # crista
    fl = {1: 11, 2: 14, 3: 17}[stage]
    crest(s, hx, hy - hr[1] * 0.82, [(-hr[0] * 0.35, 0.5, fl * 0.6, 4.6, -122), (hr[0] * 0.4, 0.8, fl * 0.7, 5, -52),
                                     (0, 0, fl, 6.5, -88)])
    # bico a espreitar (cabeca ligeiramente virada)
    s.part(poly([(hx + hr[0] * 0.7, hy - R(2)), (hx + hr[0] * 1.6, hy + R(1.5)), (hx + hr[0] * 1.3, hy + R(7)),
                 (hx + hr[0] * 0.7, hy + R(5))]), YEL[0], YEL[1], sd=(1.0, 1.4))
    head = s.part(ell(hx, hy, *hr), RED[0], RED[1], RED[2])
    s.inside(head, [ell(hx + hr[0] * 0.8, hy + R(3), R(5), R(3.6))], ECR[0])
    if stage >= 2:
        s.inside(head, [leaf(hx - hr[0] * 0.1, hy - hr[1] * 0.9, hr[1] * 1.6, 2.8, 86)], RED_DEEP)
    s.part(ell(hx + hr[0] * 0.62, hy - R(0.8), max(1.1, R(1.3)), max(1.6, R(2.0))), EO, ow=0, keep=True)
    return s.render()


BACK = {'leao': back_leao, 'dragao': back_dragao, 'aguia': back_aguia}


# =====================================================================
# MINIATURAS 32x32 desenhadas de raiz: 'down' (frente), 'up' (costas), 'side' (perfil, virado a esquerda)
# No frame 2 os pes alternam (passo).
# =====================================================================
def _mini(mk, stage, ks):
    setup(px=32, frame=CFG['frame'])
    s = mk()
    k = ks[stage]
    P, R = anchor(k, ax=16, ay=30.4)

    def part(shapes, base, shadow=None, **kw):
        kw.setdefault('sd', (1.0, 1.2))
        kw.setdefault('hd', (0.8, 1.0))
        return s.part(shapes, base, shadow, **kw)
    return s, P, R, part


def _step():
    return (0.9, 0.0) if CFG['frame'] == 0 else (0.0, 0.9)


def chibi_leao(stage, view):
    s, P, R, part = _mini(lion, stage, {1: 0.76, 2: 0.9, 3: 1.0})
    a, b = _step()
    if view == 'side':
        hx, hy = P(-5.5, 12)
        part(curve([P(7, 6), P(11, 9), P(11.5, 14)], R(1.5) + 0.5), FUR[0], FUR[1])
        part(leaf(*P(11.5, 14), R(4.5) + 1, R(3) + 1, -95), LEAF[2], LEAF[0])
        part([ell(*P(-1.5, 2.2 + b), R(1.9), R(2.6)), ell(*P(6, 2.2 + a), R(1.9), R(2.6))], FUR[1], FUR_DEEP)
        part(ell(*P(2, 7), R(7.5), R(4.8)), FUR[0], FUR[1])
        part([ell(*P(-4, 2.2 + a), R(2), R(2.7)), ell(*P(4, 2.2 + b), R(2), R(2.7))], FUR[0], FUR[1])
        if stage >= 2:
            L, W = (5.5, 4.6) if stage == 2 else (7.5, 5.6)
            part(ring(hx + R(1.5), hy, R(4), R(L), R(W), [-135, -90, -45, 0, 45, 90, 135]), LEAF[0], LEAF[1])
        part(leaf(hx + R(1), hy - R(4.5), R(4.5), R(3.6), -100), FUR[0], FUR[1])
        part(ell(hx, hy, R(6.4), R(5.6)), FUR[0], FUR[1], hi=FUR[2])
        part(ell(hx - R(4.4), hy + R(1.7), R(2.7), R(1.9)), CRM[0], ow=0)
        part(ell(hx - R(6.4), hy + R(1.1), 0.8, 0.7), NOSE, ow=0)
        part(ell(hx - R(2.4), hy - R(0.6), 1.0, 1.4), LO, ow=0)
        if stage == 1:
            part([leaf(hx, hy - R(5.2), 4.4, 3, -140), leaf(hx, hy - R(5.2), 4.4, 3, -40)], LEAF[2], LEAF[0])
        else:
            part(ell(hx + R(4.5), hy - R(4), 1.15, 1.15), PINK, ow=0)
        return s.render()
    hx, hy = P(0, 15.5)
    if view == 'down':
        part(curve([P(4, 4), P(9, 6), P(10, 11)], R(1.6) + 0.6), FUR[0], FUR[1])
        part(leaf(*P(10, 11), R(4.5) + 1, R(3) + 1, -80), LEAF[2], LEAF[0])
    if stage >= 2:
        L, W = (6.5, 5) if stage == 2 else (9, 6.2)
        part(ring(hx, hy, R(4.5), R(L), R(W), range(-180, 180, 45)), LEAF[0], LEAF[1])
    part([ell(*P(0, 6.5), R(6), R(6)), ell(*P(-3.6, 1.7 + a), R(2.7), R(2)), ell(*P(3.6, 1.7 + b), R(2.7), R(2))],
         FUR[0], FUR[1])
    if view == 'down':
        part(ell(*P(0, 6), R(3), R(3.4)), CRM[0], ow=0)
    part([leaf(*P(-5, 19.5), R(4.6), R(4), -112), leaf(*P(5, 19.5), R(4.6), R(4), -68)], FUR[0], FUR[1])
    part(ell(hx, hy, R(8), R(6.8)), FUR[0], FUR[1], hi=FUR[2])
    if view == 'down':
        part(ell(hx, hy + R(2.7), R(3.2), R(2.1)), CRM[0], ow=0)
        part([ell(hx - R(3.4), hy - R(0.3), 1.0, 1.45), ell(hx + R(3.4), hy - R(0.3), 1.0, 1.45)], LO, ow=0)
        part(ell(hx, hy + R(1.9), 0.9, 0.7), NOSE, ow=0)
    else:
        if stage >= 2:
            part(ring(hx, hy + R(2.5), R(2), R(5.5), R(5), [20, 90, 160]), LEAF[2], LEAF[0])
        part(curve([P(0, 5), P(3, 9), P(1, 13)], R(1.6) + 0.6), FUR[0], FUR[1])
        part(leaf(*P(1, 13), R(4.5) + 1, R(3) + 1, -100), LEAF[2], LEAF[0])
    if stage == 1:
        part([leaf(hx, hy - R(6.3), 4.6, 3, -142), leaf(hx, hy - R(6.3), 4.6, 3, -38)], LEAF[2], LEAF[0])
    else:
        part(ell(hx + R(6.6), hy - R(4.2), 1.15, 1.15), PINK, ow=0)
        if stage == 3:
            part(ell(hx - R(6.8), hy + R(3), 1.15, 1.15), PINK, ow=0)
    return s.render()


def chibi_dragao(stage, view):
    s, P, R, part = _mini(dragon, stage, {1: 0.76, 2: 0.9, 3: 1.0})
    a, b = _step()
    if view == 'side':
        part(leaf(*P(13, 9.5), 4.6, 3.6, -80), FIN[0], FIN[1])
        part(curve([P(6, 5.5), P(11, 5), P(13, 9)], R(2.6) + 0.4, 1.3), BLU[0], BLU[1])
        if stage == 1:
            part(leaf(*P(3, 10), 6, 4, -60), FIN[0], FIN[1])
        else:
            L = R(10) if stage == 2 else R(14)
            x0, y0 = P(2.5, 10.5)
            part(poly([(x0, y0), (x0 + L * 0.25, y0 - L), (x0 + L * 0.95, y0 - L * 0.75), (x0 + L * 0.7, y0 - L * 0.4),
                       (x0 + L * 0.85, y0 - L * 0.1), (x0 + L * 0.35, y0 + L * 0.1)]), FIN[0], FIN[1])
        part([ell(*P(-0.5, 2.2 + b), R(2), R(2.6)), ell(*P(5.5, 2.2 + a), R(2), R(2.6))], BLU[1], BLU_DEEP)
        part(ell(*P(2, 7), R(6.6), R(5.2)), BLU[0], BLU[1])
        part(ell(*P(0.5, 5), R(4.2), R(2.6)), BEL[0], ow=0)
        part([ell(*P(-2.5, 2.2 + a), R(2.1), R(2.7)), ell(*P(3.8, 2.2 + b), R(2.1), R(2.7))], BLU[0], BLU[1])
        if stage == 1:
            hx, hy = P(-4.5, 12.5)
            hr = (R(6.6), R(5.6))
        else:
            part(curve([P(-2.5, 10), P(-5, 13.5), P(-6.5, 16)], R(4.6), R(3.8)), BLU[0], BLU[1])
            hx, hy = P(-7.5, 17.5)
            hr = (R(5), R(4.2))
        hl = {1: 2.6, 2: 4.6, 3: 6.2}[stage]
        part(leaf(hx + R(1.5), hy - hr[1] * 0.8, hl, 2.0, -50), HORN[0], HORN[1])
        part(leaf(hx + hr[0] * 0.7, hy + R(0.6), R(4.2) + 1, 3.2, 10), FIN[0], FIN[1])
        part([ell(hx, hy, *hr), ell(hx - hr[0] * 0.75, hy + R(1.2), R(3.2), R(2.2))], BLU[0], BLU[1], hi=BLU[2])
        part(ell(hx - R(1.6), hy - R(0.6), 1.0, 1.4), DO, ow=0)
        return s.render()
    hx, hy = P(0, 15.5)
    if stage == 1:
        part([leaf(*P(-5, 9), 5.5, 3.6, -150), leaf(*P(5, 9), 5.5, 3.6, -30)], FIN[0], FIN[1])
    else:
        L = R(9.5) if stage == 2 else R(13.5)
        for sgn in (-1, 1):
            x0, y0 = P(4.5 * sgn, 11)
            part(poly([(x0, y0), (x0 + sgn * L * 0.5, y0 - L * 0.95), (x0 + sgn * L, y0 - L * 0.7),
                       (x0 + sgn * L * 0.8, y0 - L * 0.35), (x0 + sgn * L * 0.95, y0 - L * 0.05),
                       (x0 + sgn * L * 0.45, y0 + L * 0.12)]), FIN[0], FIN[1])
    if view == 'down':
        part(leaf(*P(11, 9), 4.5, 3.4, -70), FIN[0], FIN[1])
        part(curve([P(3, 3), P(9, 4), P(11, 9)], R(2.4) + 0.4, 1.3), BLU[0], BLU[1])
    part([ell(*P(0, 6.5), R(6), R(6)), ell(*P(-3.6, 1.7 + a), R(2.8), R(2)), ell(*P(3.6, 1.7 + b), R(2.8), R(2))],
         BLU[0], BLU[1])
    if view == 'down':
        part(ell(*P(0, 6), R(3.2), R(3.8)), BEL[0], ow=0)
    hl = {1: 2.6, 2: 4.6, 3: 6.2}[stage]
    part([leaf(hx - R(3.6), hy - R(5.2), hl, 2.0, -112), leaf(hx + R(3.6), hy - R(5.2), hl, 2.0, -68)], HORN[0], HORN[1])
    part([leaf(hx - R(6.4), hy + R(0.4), R(4.5) + 1, 3.4, 175), leaf(hx + R(6.4), hy + R(0.4), R(4.5) + 1, 3.4, 5)],
         FIN[0], FIN[1])
    part(ell(hx, hy, R(7.6), R(6.4)), BLU[0], BLU[1], hi=BLU[2])
    if view == 'down':
        part(ell(hx, hy + R(3.0), R(3.6), R(2.2)), BLU[2], ow=0)
        part([ell(hx - R(3.4), hy - R(0.4), 1.0, 1.45), ell(hx + R(3.4), hy - R(0.4), 1.0, 1.45)], DO, ow=0)
        part(ell(hx, hy - R(3.6), 0.9, 1.1), BEL[0], ow=0)
    else:
        part([leaf(*P(0, 13), 3.6, 2.8, -90), leaf(*P(0, 9), 3.6, 2.8, -90)], FIN[0], FIN[1])
        part(leaf(*P(-8, 5), 4.5, 3.4, -150), FIN[0], FIN[1])
        part(curve([P(0, 5), P(-4, 2.5), P(-8, 4.5)], R(2.4) + 0.4, 1.3), BLU[0], BLU[1])
    return s.render()


def chibi_aguia(stage, view):
    s, P, R, part = _mini(eagle, stage, {1: 0.76, 2: 0.9, 3: 1.0})
    a, b = _step()
    fl = {1: 4.6, 2: 6, 3: 7.6}[stage] * F(1.0, 1.12)
    if view == 'side':
        hx, hy = P(-1.5, 16)
        part([leaf(*P(4, 5), R(7), R(3.4), 35), leaf(*P(4, 4.5), R(6), R(3.2), 60)], RED[1], RED_DEEP)
        if stage >= 2:
            part(ell(*pol(*P(4, 5), R(6.4), 35), 1.0, 1.0), FLM[0], ow=0)
        part([ell(*P(-1.6, 1.0 + a), 2.0, 1.2), ell(*P(2.4, 1.0 + b), 2.0, 1.2)], YEL[0], YEL[1])
        part(ell(*P(0.5, 7), R(5.2), R(6.2)), RED[0], RED[1])
        part(ell(*P(-2, 6.2), R(2.6), R(3.8)), ECR[0], ow=0)
        if stage == 3:
            for ang in (-70, -40, -10):
                part(leaf(*P(3, 11), R(11), R(4.4), ang), RED[1], RED_DEEP)
                part(leaf(*pol(*P(3, 11), R(7.2), ang), R(4), R(2.6), ang), FLM[0], ow=0)
        else:
            part(leaf(*P(2.5, 12), R(9.5 if stage == 2 else 7.5), R(5), 78), RED[1], RED_DEEP)
        part([leaf(hx + 1.5, hy - R(4.6), fl * 0.7, 2.8, -55), leaf(hx - 0.5, hy - R(4.8), fl, 3.4, -78)], FLM[0], FLM[1])
        part(leaf(hx - 0.5, hy - R(4.8) - 0.6, fl * 0.5, 1.6, -78), FLY, ow=0)
        part(poly([(hx - R(4.4), hy - R(0.6)), (hx - R(8.6), hy + R(1.4)), (hx - R(6.6), hy + R(3.6)),
                   (hx - R(4.2), hy + R(2.8))]), YEL[0], YEL[1])
        part(ell(hx, hy, R(5.6), R(5.2)), RED[0], RED[1], hi=RED[2])
        part(ell(hx - R(2.4), hy + R(1.8), R(2.6), R(1.9)), ECR[0], ow=0)
        part(ell(hx - R(1.8), hy - R(0.6), 1.0, 1.4), EO, ow=0)
        return s.render()
    hx, hy = P(0, 16)
    if stage == 1:
        part([ell(*P(-6.3, 7), R(2.3), R(3.8)), ell(*P(6.3, 7), R(2.3), R(3.8))], RED[1], RED_DEEP)
    elif stage == 2:
        part([leaf(*P(-4.5, 12.5), R(11.5), R(5.6), 108), leaf(*P(4.5, 12.5), R(11.5), R(5.6), 72)], RED[1], RED_DEEP)
    else:
        for sgn in (-1, 1):
            x0, y0 = P(5 * sgn, 12)
            angs = [(q if sgn > 0 else 180 - q) for q in (-40, -8, 24)]
            part([leaf(x0, y0, R(11.5), R(4.6), ang) for ang in angs], RED[1], RED_DEEP)
            for ang in angs:
                part(leaf(*pol(x0, y0, R(7.6), ang), R(4), R(2.6), ang), FLM[0], ow=0)
    if view == 'up':
        part([leaf(*P(0, 5), R(6.5), R(3.4), q) for q in (66, 90, 114)], RED[1], RED_DEEP)
        if stage >= 2:
            for q in (66, 90, 114):
                part(ell(*pol(*P(0, 5), R(5.6), q), 1.0, 1.0), FLM[0], ow=0)
    part([ell(*P(-2.6, 1.0 + a), 2.0, 1.2), ell(*P(2.6, 1.0 + b), 2.0, 1.2)], YEL[0], YEL[1])
    part(ell(*P(0, 6.6), R(5.6), R(6.2)), RED[0], RED[1])
    if view == 'down':
        part(ell(*P(0, 5.8), R(3.2), R(3.8)), ECR[0], ow=0)
    part([leaf(hx - 2.2, hy - R(5), fl * 0.7, 2.8, -118), leaf(hx + 2.2, hy - R(5), fl * 0.7, 2.8, -62)], FLM[0], FLM[1])
    part(leaf(hx, hy - R(5), fl, 3.4, -90), FLM[0], FLM[1])
    part(leaf(hx, hy - R(5) - 0.6, fl * 0.5, 1.6, -90), FLY, ow=0)
    part(ell(hx, hy, R(7), R(6.2)), RED[0], RED[1], hi=RED[2])
    if view == 'down':
        part(ell(hx, hy + R(1.7), R(4), R(2.6)), ECR[0], ow=0)
        part(poly([(hx - 1.7, hy + R(0.8)), (hx + 1.7, hy + R(0.8)), (hx, hy + R(0.8) + 3.0)]), YEL[0], ow=0)
        part([ell(hx - R(3.3), hy - R(0.5), 1.0, 1.45), ell(hx + R(3.3), hy - R(0.5), 1.0, 1.45)], EO, ow=0)
    elif stage >= 2:
        part(leaf(hx, hy - R(5.4), R(9), 1.6, 90), RED_DEEP, ow=0)
    return s.render()


CHIBI = {'leao': chibi_leao, 'dragao': chibi_dragao, 'aguia': chibi_aguia}
