"""Iniciais originais (rascunho 5, ordem de trabalho do Pokemoner): sprites de combate de frente.
Leao: Planta -> Planta/Fada | Dragao: Agua -> Agua/Dragao | Aguia: Fogo -> Fogo/Voador
"""
import math
from engine import Sprite, ell, poly, leaf, curve, setup, CFG

WHITE = '#ffffff'
MOUTH = '#c8404a'

# ---------------- leao ----------------
LO = '#16321f'
FUR = ('#8ed16b', '#52a25a', '#d2f09a')
FUR_DEEP = '#2f7a4a'
CRM = ('#f6f0c8', '#d4c890')
LEAF = ('#2f8a40', '#1d5c2e', '#62c257')      # media, escura, clara
NOSE = '#6b3f35'
PINK = '#f7a8c4'
AMBER = '#f0b030'

# ---------------- dragao ----------------
DO = '#12224a'
BLU = ('#4a96e6', '#3460c0', '#8ad0f8')
BLU_DEEP = '#263f96'
BEL = ('#d6f0ff', '#a6cfea')
FIN = ('#5fe0d4', '#2fa9a6')
FIN_DEEP = '#1f7f86'
HORN = ('#f4eec4', '#d2c690')
DYEL = '#f8d030'

# ---------------- aguia ----------------
EO = '#42101a'
RED = ('#e23c32', '#aa2238', '#f8845a')
RED_DEEP = '#74162c'
ECR = ('#f8e6bc', '#dcbc8c')
YEL = ('#f8c830', '#d09018')
FLM = ('#f89030', '#e0601c')
FLY = '#fff0a0'

# linhas interiores (cor por familia) e contorno do lado da luz
LINES_LEAO = {FUR[0]: FUR_DEEP, FUR[1]: LEAF[1], CRM[0]: NOSE, LEAF[0]: LEAF[1], LEAF[2]: LEAF[1],
              PINK: NOSE, MOUTH: NOSE}
LINES_DRAGAO = {BLU[0]: BLU_DEEP, BLU[1]: DO, BEL[0]: BLU[1], FIN[0]: FIN_DEEP, FIN[1]: DO, HORN[0]: BLU_DEEP,
                MOUTH: DO, FIN_DEEP: DO}
LINES_AGUIA = {RED[0]: RED_DEEP, RED[1]: EO, ECR[0]: RED[1], YEL[0]: FLM[1], FLM[0]: RED[1], RED[2]: RED[1]}
RIM_LEAO = {FUR[0]: FUR_DEEP, FUR[1]: FUR_DEEP, FUR[2]: FUR_DEEP, LEAF[0]: LEAF[1], LEAF[2]: LEAF[1],
            CRM[0]: NOSE, CRM[1]: NOSE, PINK: NOSE}
RIM_DRAGAO = {BLU[0]: BLU_DEEP, BLU[1]: BLU_DEEP, BLU[2]: BLU_DEEP, BEL[0]: BLU[1], BEL[1]: BLU[1],
              FIN[0]: FIN_DEEP, FIN[1]: FIN_DEEP, HORN[0]: BLU_DEEP, HORN[1]: BLU_DEEP}
RIM_AGUIA = {RED[0]: RED_DEEP, RED[1]: RED_DEEP, RED[2]: RED_DEEP, ECR[0]: RED[1], ECR[1]: RED[1],
             YEL[0]: FLM[1], YEL[1]: FLM[1], FLM[0]: RED[1], FLM[1]: RED[1], FLY: FLM[1]}

EYE2 = ['.KKKK', 'KWWKK', 'KWIKK', 'KWIKK', '.KIK.']
EYE3 = ['....KKK', '..KKWWK', 'KKIKWWK', '.KIKWK.', '..KKK..']
EYE3L = [r[::-1] for r in EYE3]


def lion():
    return Sprite(LO, LINES_LEAO, RIM_LEAO)


def dragon():
    return Sprite(DO, LINES_DRAGAO, RIM_DRAGAO)


def eagle():
    return Sprite(EO, LINES_AGUIA, RIM_AGUIA)


# ---------------- ajudas ----------------
def F(a, b):
    """Valor do frame 1 ou do frame 2 da animacao."""
    return b if CFG['frame'] else a


def pol(cx, cy, r, a):
    return cx + r * math.cos(math.radians(a)), cy + r * math.sin(math.radians(a))


def ring(cx, cy, r, L, W, angles, **kw):
    return [leaf(*pol(cx, cy, r, a), L, W, a, **kw) for a in angles]


def anchor(k, ax=40, ay=77):
    return (lambda dx, dy: (ax + dx * k, ay - dy * k)), (lambda v: v * k)


def cute_eye(s, cx, cy, rx, ry, iris):
    s.part(ell(cx, cy, rx, ry), s.outline, ow=0)
    s.part(ell(cx, cy + ry * 0.42, rx * 0.72, ry * 0.46), iris, ow=0)
    s.part(ell(cx - rx * 0.28, cy - ry * 0.4, rx * 0.52, ry * 0.36), WHITE, ow=0)


def eye_stamp(s, x, y, rows, iris):
    if s.small:
        s.part(ell(x + len(rows[0]) / 2, y + len(rows) / 2, 1.7, 2.3), s.outline, ow=0, keep=True)
        return
    s.stamp(x, y, rows, {'K': s.outline, 'W': WHITE, 'I': iris})


def flower(s, x, y, r):
    if s.small:
        s.part(ell(x, y, r * 0.9, r * 0.9), PINK, ow=0, keep=True)
        return
    s.part([ell(*pol(x, y, r * 0.62, a), r * 0.55, r * 0.55) for a in (-90, -18, 54, 126, 198)], PINK, ow=0.8)
    s.part(ell(x, y, r * 0.42, r * 0.42), AMBER, ow=0)


def claws(s, pts, ang=155, L=3.2, W=1.9, color=None):
    if s.small:
        return
    s.part([leaf(x, y, L, W, ang, sharp=1.2) for x, y in pts], color or CRM[0], ow=0.8)


def scales(s, mask, pts, color, r=1.3):
    if s.small:
        return
    s.inside(mask, [curve([(x - r, y - r * 0.5), (x, y + r * 0.55), (x + r, y - r * 0.5)], 0.95) for x, y in pts], color)


def lines(s, segs, color, w=0.95):
    if s.small:
        return
    s.part([curve(list(seg), w) for seg in segs], color, ow=0)


def flame(s, bx, by, L, W, ang):
    s.part(leaf(bx, by, L, W, ang, sharp=0.9, skew=0.7), FLM[0], FLM[1])
    x, y = pol(bx, by, 1.2, ang)
    s.part(leaf(x, y, L * 0.55, W * 0.5, ang, sharp=0.9, skew=0.7), FLY, ow=0)


def crest(s, x, y, specs):
    """Crista de chamas; no frame 2 as chamas esticam e inclinam (tremeluzir)."""
    for dx, dy, L, W, ang in specs:
        flame(s, x + dx, y + dy, L * F(1.0, 1.14), W * F(1.0, 0.92), ang + F(0, 6))


def toes(s, x, y, color, n=2, gap=2.4, h=2.2):
    lines(s, [((x + (i - (n - 1) / 2) * gap, y), (x + (i - (n - 1) / 2) * gap, y + h)) for i in range(n)], color)


def bat_wing(s, shoulder, wrist, tips, end, base, shadow, arm, arm_sh, arm_hi=None, depth=0.34, bone=None):
    """Asa de membrana com dedos: bordo de fuga em arcos entre as pontas."""
    pts = [shoulder, wrist, tips[0]]
    seq = list(tips) + [end]
    for a, b in zip(seq[:-1], seq[1:]):
        mx, my = (a[0] + b[0]) / 2, (a[1] + b[1]) / 2
        cx, cy = mx + (wrist[0] - mx) * depth, my + (wrist[1] - my) * depth
        for t in (0.25, 0.5, 0.75, 1.0):
            pts.append(((1 - t) ** 2 * a[0] + 2 * (1 - t) * t * cx + t * t * b[0],
                        (1 - t) ** 2 * a[1] + 2 * (1 - t) * t * cy + t * t * b[1]))
    m = s.part(poly(pts), base, shadow)
    lines(s, [(wrist, t) for t in tips[1:]], bone or shadow, 1.1)
    s.part(curve([shoulder, wrist, tips[0]], 3.0, 1.4), arm, arm_sh, arm_hi)
    return m


def drop(s, x, y, r=1.5):
    s.part([ell(x, y, r, r * 1.2), poly([(x - r * 0.8, y - r * 0.5), (x + r * 0.8, y - r * 0.5), (x, y - r * 2.5)])],
           BEL[0], BEL[1], sd=(0.8, 0.9))


def wing(s, shoulder, wrist, a0, a1, n, L0, L1, W):
    """Asa de penas em tres camadas (primarias com ponta em chama, secundarias, coberturas)."""
    sx, sy = shoulder
    wx, wy = wrist

    def at(t):
        return sx + (wx - sx) * t, sy + (wy - sy) * t, a0 + (a1 - a0) * t, L0 + (L1 - L0) * t

    prim, tips = [], []
    for i in range(n):
        bx, by, ang, L = at(i / (n - 1))
        prim.append(leaf(bx, by, L, W, ang, sharp=0.95))
        x, y = pol(bx, by, L * 0.62, ang)
        tips.append((x, y, L * 0.42, W * 0.72, ang))
    s.part(prim, RED[1], RED_DEEP)
    for x, y, L, Wd, ang in tips:
        s.part(leaf(x, y, L, Wd, ang, sharp=0.95), FLM[0], FLM[1], ow=0)
    sec, cov = [], []
    for i in range(n - 1):
        bx, by, ang, L = at((i + 0.5) / (n - 1))
        sec.append(leaf(bx, by, L * 0.6, W * 0.95, ang))
    s.part(sec, RED[0], RED[1])
    for i in range(n):
        bx, by, ang, L = at(i / (n - 1))
        cov.append(leaf(bx, by, L * 0.33, W * 0.85, ang))
    s.part(cov, RED[2], RED[0])
    s.part(curve([shoulder, ((sx + wx) / 2, (sy + wy) / 2 - 2.5), wrist], 5.0, 3.2), RED[0], RED[1], RED[2])


# =====================================================================
# LEAO
# =====================================================================
def leao1():
    s = lion()
    # cauda com tufo maior (mexe no frame 2)
    tp = F([(52, 65), (60, 65.5), (64.5, 59), (61.5, 52)], [(52, 65), (61, 65), (66, 58.5), (64, 51.5)])
    s.part(curve(tp, 3.0, 2.4), FUR[0], FUR[1], FUR[2])
    tx, ty = tp[-1]
    s.part([leaf(tx, ty + 1, 9.5, 6.5, -150), leaf(tx, ty + 1, 9.5, 6.5, -42)], LEAF[0], LEAF[1])
    s.part(leaf(tx, ty + 1.4, 11, 7, -96), LEAF[2], LEAF[0])
    # corpo pequeno
    body = s.part([ell(44.5, 60, 10.5, 9), ell(51.5, 67.6, 5.6, 3.2)], FUR[0], FUR[1], FUR[2])
    s.inside(body, [ell(38.5, 43, 15, 13)], FUR[1])
    toes(s, 51.3, 67.2, FUR[1])
    # peito fofo
    chest = s.part([ell(39.5, 57.5, 5.6, 5), leaf(36.5, 59, 5.5, 3.4, 95), leaf(39.8, 60, 6, 3.4, 90),
                    leaf(43, 59, 5.5, 3.4, 85)], CRM[0], CRM[1], ow=0)
    for x in (36, 43):
        s.part([ell(x + 0.5, 64.5, 3.4, 5.6), ell(x, 69.8, 4.1, 2.6)], FUR[0], FUR[1], FUR[2])
        toes(s, x, 69.5, FUR[1])
    # gola de folhas bem visivel (inicio da juba)
    s.part(ring(37.5, 46, 7, 9.5, 6.6, [10, 70, 130]), LEAF[0], LEAF[1])
    s.part(ring(37.5, 46, 7, 9.5, 6.6, [40, 100, 160]), LEAF[2], LEAF[0])
    # orelhas ligeiramente pontiagudas
    s.part([leaf(20.5, 34, 12.5, 10.5, -112), leaf(52.5, 33.5, 12.5, 10.5, -66)], FUR[0], FUR[1], FUR[2])
    s.part([leaf(21.5, 32.5, 8, 5.6, -110), leaf(51.5, 32, 8, 5.6, -68)], PINK, ow=0)
    # cabeca grande com tufos
    head = s.part([ell(37, 38.5, 16, 13.5), leaf(23, 44, 5.5, 4.5, 160), leaf(22, 40, 4.5, 3.6, 188),
                   leaf(51, 44.5, 5.5, 4.5, 20), leaf(52, 40.5, 4.5, 3.6, -8)], FUR[0], FUR[1], FUR[2])
    s.inside(head, [leaf(37.5, 26.5, 6.5, 4, 90)], FUR[2])
    # focinho curto e largo
    s.part(ell(32, 44.6, 8.4, 4.5), CRM[0], CRM[1], ow=0, sd=(1.1, 1.3))
    s.part(poly([(29.4, 42.2), (34.6, 42.2), (32, 45.2)]), NOSE, ow=0)
    lines(s, [((29, 46.6), (30.5, 47.8), (32, 46.6), (33.5, 47.8), (35, 46.6))], LO)
    s.part([ell(26.6, 44.2, 0.7, 0.7), ell(37.6, 44.2, 0.7, 0.7)], CRM[1], ow=0)
    s.part([ell(23.2, 45.2, 2.3, 1.3), ell(46, 45.6, 2.6, 1.4)], PINK, ow=0)
    cute_eye(s, 26.3, 38.2, 2.6, 3.6, AMBER)
    cute_eye(s, 41, 38.2, 2.9, 3.9, AMBER)
    # rebento
    s.part(curve([(37.5, 26.5), (37.3, 21.5)], 1.4), LEAF[0])
    s.part(leaf(37.3, 22, 9, 5.6, -155 + F(0, -6)), LEAF[2], LEAF[0])
    s.part(leaf(37.3, 22, 9.5, 6, -28 + F(0, 6)), LEAF[2], LEAF[0])
    return s.render()


def leao2():
    s = lion()
    # cauda
    tp = F([(61, 46), (69, 44), (72, 36), (68, 28)], [(61, 46), (70, 45), (74, 37.5), (71, 29)])
    s.part(curve(tp, 3.0, 2.4), FUR[0], FUR[1], FUR[2])
    tx, ty = tp[-1]
    s.part([leaf(tx, ty + 1, 11, 6.5, -158), leaf(tx, ty + 1, 11, 6.5, -48)], LEAF[0], LEAF[1])
    s.part(leaf(tx, ty + 1.5, 13, 7.5, -100), LEAF[2], LEAF[0])
    flower(s, tx, ty + 1.5, 2.3)
    # pata traseira afastada
    s.part([ell(48.5, 60, 3.6, 8.5), ell(47.5, 68.6, 4.4, 2.7)], FUR[1], FUR_DEEP)
    # tronco a recuar (tres quartos)
    torso = s.part(ell(49, 48, 14.5, 10.5), FUR[0], FUR[1], FUR[2])
    s.inside(torso, [leaf(47, 39, 6.5, 2.5, 80), leaf(53, 39.5, 7, 2.5, 82), leaf(58.5, 41.5, 6, 2.4, 86)], LEAF[0])
    s.part(ell(47, 55.8, 9, 2.6), CRM[0], CRM[1], ow=0, sd=(1.0, 1.2))
    # perna traseira proxima, mais pequena e mais acima
    hind = s.part([ell(57, 55, 7.5, 9), ell(59, 63.5, 3.7, 6.5), ell(57.5, 70, 4.8, 2.9)], FUR[0], FUR[1], FUR[2])
    s.inside(hind, [leaf(60, 49, 6, 2.3, 100)], LEAF[0])
    toes(s, 57, 69.6, FUR[1])
    # pata dianteira direita
    s.part([ell(39, 62.5, 4.1, 10), ell(38.5, 72, 4.9, 2.9)], FUR[0], FUR[1], FUR[2])
    toes(s, 38, 71.6, FUR[1])
    # peito com sombra projetada pela cabeca
    chest = s.part(ell(32.5, 52, 10, 11.5), FUR[0], FUR[1], FUR[2])
    s.inside(chest, [ell(31, 40, 14, 12)], FUR[1])
    # pata dianteira esquerda, avancada
    s.part([ell(26, 63.5, 4.5, 10), ell(24.5, 73, 5.4, 3)], FUR[0], FUR[1], FUR[2])
    toes(s, 24, 72.6, FUR[1])
    # juba atras
    s.part(ring(30, 34, 7, 13.5, 10.5, [-155, -110, -65, -20, 25, 70, 115, 160]), LEAF[0], LEAF[1])
    # orelhas a sair por cima da juba
    s.part([leaf(22.5, 28, 10.5, 8.5, -118), leaf(37.5, 27.5, 10.5, 8.5, -62)], FUR[0], FUR[1], FUR[2])
    s.part([leaf(23, 26.8, 6.5, 4.4, -116), leaf(37, 26.4, 6.5, 4.4, -64)], PINK, ow=0)
    # madeixas claras por baixo do queixo
    s.part(ring(30, 36, 8, 9, 8, [35, 90, 145]), LEAF[2], LEAF[0])
    # cabeca de frente
    head = s.part([ell(30, 34, 12.5, 11), leaf(18.5, 38.5, 5, 4, 165), leaf(41.5, 38.5, 5, 4, 15)],
                  FUR[0], FUR[1], FUR[2])
    s.inside(head, [leaf(30, 23.5, 6, 3.8, 90)], FUR[2])
    s.part(ell(28.5, 39.6, 7.2, 4.4), CRM[0], CRM[1], ow=0, sd=(1.0, 1.2))
    s.part(poly([(26.1, 37.2), (30.9, 37.2), (28.5, 40.1)]), NOSE, ow=0)
    lines(s, [((25.5, 41.7), (27, 42.7), (28.5, 41.7), (30, 42.7), (31.5, 41.7))], LO)
    eye_stamp(s, 21, 31, EYE2, AMBER)
    eye_stamp(s, 33, 31, EYE2, AMBER)
    lines(s, [((20.6, 28.9), (25.6, 29.7)), ((33, 29.7), (38, 28.9))], LO, 1.05)
    # pequena coroa de rebentos e flores
    s.part([leaf(30, 24, 7.5, 4.6, -135 + F(0, -5)), leaf(30, 24, 7.5, 4.6, -45 + F(0, 5))], LEAF[2], LEAF[0])
    flower(s, 42, 27, 2.4)
    flower(s, 19, 44.5, 2.3)
    return s.render()


def leao3():
    s = lion()
    # cauda em chicote
    tp = F([(64, 44), (70, 40), (72, 30), (67, 21)], [(64, 44), (71, 41), (73.5, 31), (69.5, 21.5)])
    s.part(curve(tp, 3.8, 2.6), FUR[0], FUR[1], FUR[2])
    tx, ty = tp[-1]
    s.part([leaf(tx, ty + 1, 12, 6.5, -165, sharp=1.1), leaf(tx, ty + 1, 12, 6.5, -55, sharp=1.1)], LEAF[0], LEAF[1])
    s.part(leaf(tx, ty + 1.5, 15, 7.5, -100, sharp=1.1), LEAF[2], LEAF[0])
    flower(s, tx, ty + 1.5, 2.4)
    # pata traseira afastada
    s.part([ell(52, 61, 4.2, 9.5), ell(50.5, 70.4, 5.4, 3)], FUR[1], FUR_DEEP)
    # tronco
    torso = s.part(ell(52, 47, 16, 12), FUR[0], FUR[1], FUR[2])
    s.inside(torso, [leaf(49, 36.5, 7.5, 2.7, 78), leaf(55.5, 37, 8, 2.7, 82), leaf(61.5, 39.5, 7, 2.6, 86)], LEAF[0])
    s.part(ell(50, 56, 10, 2.8), CRM[0], CRM[1], ow=0, sd=(1.0, 1.2))
    # perna traseira proxima
    hind = s.part([ell(61, 54, 9, 10.5), ell(63.5, 64, 4.4, 7.5), ell(61.5, 71.2, 6.2, 3.3)], FUR[0], FUR[1], FUR[2])
    s.inside(hind, [leaf(64.5, 46.5, 7, 2.6, 100), leaf(60, 46, 6, 2.4, 100)], LEAF[0])
    claws(s, [(57, 72), (59.6, 72.8), (62.2, 73.1)])
    # pata dianteira direita, grossa
    s.part([ell(42.5, 62, 5.2, 11.5, -4), ell(42, 73, 6.4, 3.3)], FUR[0], FUR[1], FUR[2])
    claws(s, [(37.4, 74), (40, 74.8), (42.6, 75.1)])
    # peito largo com sombra projetada
    chest = s.part(ell(33, 52, 13, 13.5), FUR[0], FUR[1], FUR[2])
    s.inside(chest, [ell(29, 37, 17, 14.5)], FUR[1])
    lines(s, [((41.5, 46), (43.5, 52), (41.5, 58))], FUR[1])
    # pata dianteira esquerda avancada, com garras e pulseira de trepadeira
    s.part([ell(24, 62.5, 5.8, 12, 10), ell(20, 73.6, 7.2, 3.5)], FUR[0], FUR[1], FUR[2])
    claws(s, [(14.8, 74.6), (17.6, 75.5), (20.4, 75.8)])
    s.part(curve([(19.3, 65), (24, 66.6), (29, 65.4)], 1.7), LEAF[0], LEAF[1], ow=0.8)
    # juba: seis madeixas grandes, com recortes
    s.part(ring(28, 30, 8, 19, 13, [-165, -120, -75, -30, 15, 60], sharp=1.0), LEAF[0], LEAF[1])
    s.part(ring(28, 30, 15, 13, 2.8, [-142, -97, -52, -7], sharp=1.3), NOSE, ow=0.8)
    # madeixas do peito
    s.part([leaf(20, 42, 15, 9, 105, sharp=1.0), leaf(29, 44, 16, 9.5, 88, sharp=1.0),
            leaf(37, 42, 14, 9, 65, sharp=1.0)], LEAF[0], LEAF[1])
    # orelhas
    s.part([leaf(18.5, 22.5, 10, 8, -120), leaf(37.5, 21.5, 10, 8, -60)], FUR[0], FUR[1], FUR[2])
    s.part([leaf(19, 21.4, 6, 4.2, -118), leaf(37, 20.6, 6, 4.2, -62)], PINK, ow=0)
    # madeixas claras da frente
    s.part(ring(28, 30, 9.5, 11, 9.5, [-150, -30, 35, 145], sharp=1.0), LEAF[2], LEAF[0])
    # duas flores grandes
    flower(s, 43, 21.5, 2.9)
    flower(s, 12.5, 30.5, 2.9)
    # boca aberta
    s.part(poly([(16, 35.5), (33, 35.5), (33, 43.5), (24.5, 47), (17, 43.5)]), MOUTH)
    s.part(ell(24.8, 46.2, 7, 3.2), CRM[0], CRM[1])
    # cabeca
    head = s.part(ell(28, 29, 13.5, 12), FUR[0], FUR[1], FUR[2])
    s.inside(head, [leaf(28, 17.5, 6.5, 4, 90)], FUR[2])
    s.part(ell(24.5, 34.5, 9, 4.6), CRM[0], CRM[1], sd=(1.0, 1.2))
    s.part(poly([(21.2, 31.4), (27.8, 31.4), (24.5, 35)]), NOSE, ow=0)
    # quatro presas
    s.part([poly([(18.2, 38.6), (20.8, 38.6), (19.5, 42.8)]), poly([(28.4, 38.6), (31, 38.6), (29.7, 42.6)])],
           WHITE, ow=0)
    s.part([poly([(20.4, 45.2), (22.6, 45.2), (21.5, 42.4)]), poly([(27.2, 45.4), (29.4, 45.4), (28.3, 42.8)])],
           WHITE, ow=0)
    lines(s, [((29.8, 31), (32.8, 32.2)), ((16.6, 32.2), (19.4, 31.2))], FUR[1])
    # olhos ferozes
    eye_stamp(s, 29, 24, EYE3, AMBER)
    eye_stamp(s, 18, 24, EYE3L, AMBER)
    # coroa afiada
    s.part([leaf(26, 18, 8, 4.4, -125 + F(0, -5), sharp=1.1), leaf(30, 18, 8, 4.4, -58 + F(0, 5), sharp=1.1)],
           LEAF[2], LEAF[0])
    s.part(leaf(28, 18.4, 11, 5, -92, sharp=1.1), LEAF[0], LEAF[1])
    return s.render()


# =====================================================================
# DRAGAO
# =====================================================================
def dragao1():
    s = dragon()
    # cauda enrolada com barbatana
    s.part([leaf(66, 52.5, 9, 7.5, -70), leaf(66, 52.5, 8, 6, -140)], FIN[0], FIN[1])
    s.part(curve([(51, 65), (60, 68), (67.5, 62), (66, 52)], 5.0, 2.2), BLU[0], BLU[1], BLU[2])
    # asinhas mais abaixo (batem no frame 2)
    wa = F(0, -16)
    s.part([leaf(52, 55, 11.5, 8, -26 + wa), leaf(52, 57, 8.5, 5.5, 10 + wa)], FIN[0], FIN[1])
    # corpo
    body = s.part([ell(44, 59.5, 10.5, 9.5), ell(50.5, 67.8, 5.8, 3.2)], BLU[0], BLU[1], BLU[2])
    s.inside(body, [ell(37, 42.5, 15, 12.5)], BLU[1])
    toes(s, 50.3, 67.3, BLU[1])
    belly = s.part(ell(40.5, 60.5, 6.4, 7.6), BEL[0], BEL[1], ow=0)
    s.inside(belly, [ell(37, 43, 15, 12.5)], BEL[1])
    lines(s, [((35.3, 58.5), (45.3, 58.5)), ((34.8, 62.5), (46, 62.5))], BEL[1])
    s.part(ell(36.5, 68.6, 5.2, 3), BLU[0], BLU[1], BLU[2])
    toes(s, 36.3, 68.3, BLU[1])
    s.part(ell(33.6, 58.8, 2.6, 4.4, 25), BLU[0], BLU[1])
    # chifres de bebe
    s.part([ell(30, 25, 2.2, 3.4, -15), ell(42.5, 24.5, 2.2, 3.4, 15)], HORN[0], HORN[1])
    # um folho de cada lado
    s.part([leaf(48, 37.5, 13, 8.5, -16), leaf(24, 38.5, 9.5, 7, -166)], FIN[0], FIN[1])
    # cabeca grande e focinho curto
    head = s.part([ell(36, 38, 15.5, 13), ell(28.5, 43.5, 8.5, 6)], BLU[0], BLU[1], BLU[2])
    s.inside(head, [ell(36.5, 30.8, 2.2, 2.4), poly([(34.5, 30.2), (38.5, 30.2), (36.5, 26)])], BEL[0])
    s.inside(head, [ell(46.5, 43, 0.95, 0.95), ell(48.5, 40.5, 0.95, 0.95), ell(45, 45.6, 0.95, 0.95)], BLU[2])
    s.part([ell(23.5, 41.5, 0.8, 0.8), ell(27, 41.1, 0.8, 0.8)], DO, ow=0)
    lines(s, [((22.5, 46.3), (27, 48.3), (33, 47.1))], DO)
    # dente branco com contorno
    s.part(poly([(24.8, 47.2), (27.8, 48.2), (26.2, 51.4)]), WHITE, ow=0.8, outline=DO)
    s.part(ell(40.8, 46.2, 2.6, 1.4), PINK, ow=0)
    cute_eye(s, 28.6, 37.4, 2.6, 3.6, BLU[1])
    cute_eye(s, 42, 37.4, 2.9, 3.9, BLU[1])
    return s.render()


def dragao2():
    s = dragon()
    # asa com tres dedos e membrana em arco (bate no frame 2)
    d = F(0, -2.5)
    bat_wing(s, (47, 46), (57, 23 + d * 0.4), [(76, 23 + d), (75.5, 36 + d), (67, 46.5 + d * 0.6)], (55, 50),
             FIN[0], FIN[1], BLU[1], BLU_DEEP)
    s.part(leaf(57, 22.5 + d * 0.4, 4.2, 2.2, -115, sharp=1.2), HORN[0], ow=0.8)
    # cauda com barbatana
    s.part([leaf(69.5, 46.5, 11, 8.5, -150), leaf(69.5, 46.5, 8, 6, -80)], FIN[0], FIN[1])
    tail = s.part(curve([(56, 60), (66, 67), (75, 61), (74, 50), (69, 46)], 6.0, 2.0), BLU[0], BLU[1], BLU[2])
    scales(s, tail, [(63, 63.8), (67.5, 64.6), (71.5, 61.5)], BLU[1])
    # pe afastado
    s.part([ell(39, 66, 4.4, 6.5), ell(37, 72, 6, 3)], BLU[1], BLU_DEEP)
    # crista dorsal
    s.part([leaf(37, 38, 7.5, 4.6, -40, sharp=1.0), leaf(41, 44, 7.5, 4.6, -45, sharp=1.0),
            leaf(33.5, 31.5, 7, 4.2, -30, sharp=1.0)], FIN[0], FIN[1])
    # corpo e pescoco
    body = s.part([ell(46, 55, 13, 12), curve([(42, 49), (35, 41), (30, 32)], 9.5, 7.5)], BLU[0], BLU[1], BLU[2])
    s.inside(body, [ell(27, 31, 11, 8)], BLU[1])
    scales(s, body, [(49, 47.5), (53, 49.5), (51, 52.5), (55.5, 53), (36.5, 39), (39.5, 43.5)], BLU[1])
    belly = s.part([ell(42, 57.5, 8, 9), curve([(37, 49), (31.5, 41), (27.5, 34.5)], 3.6, 3.0)], BEL[0], BEL[1], ow=0)
    s.inside(belly, [ell(25, 32.5, 10, 6.5)], BEL[1])
    lines(s, [((35.5, 54.5), (47.5, 54.5)), ((35, 58.5), (48.5, 58.5)), ((36.5, 62.5), (47.5, 62.5))], BEL[1])
    # perna proxima com garras, braco
    leg = s.part([ell(51, 62.5, 6.8, 8.3), ell(48, 72, 7.2, 3.2)], BLU[0], BLU[1], BLU[2])
    scales(s, leg, [(52, 60), (54.5, 63)], BLU[1])
    claws(s, [(42.4, 72.8), (45.2, 73.6), (48, 73.9)], color=HORN[0], L=2.8)
    s.part(ell(35.5, 54, 2.6, 5.2, 30), BLU[0], BLU[1])
    claws(s, [(32.6, 57.6), (34.2, 58.6)], color=HORN[0], L=2.4, ang=140)
    # chifres e barbatanas da cabeca
    s.part([curve([(30, 22), (35, 16.5), (40.5, 14.5)], 2.4, 0.9), curve([(26, 21), (29, 15), (33.5, 12)], 2.4, 0.9)],
           HORN[0], HORN[1])
    s.part([leaf(33, 28, 12, 7, -12), leaf(32.5, 31, 8.5, 5, 22)], FIN[0], FIN[1])
    # cabeca
    head = s.part([ell(26, 27.5, 10, 8.2), ell(18, 30.5, 7.2, 4.8)], BLU[0], BLU[1], BLU[2])
    s.inside(head, [ell(27.5, 21.8, 1.6, 1.7), poly([(26, 21.4), (29, 21.4), (27.5, 18.4)])], BEL[0])
    s.part(ell(13.6, 28.8, 0.9, 0.9), DO, ow=0)
    lines(s, [((12.5, 32.9), (17.5, 34.5), (23.5, 32.9))], DO)
    s.part(poly([(15.2, 33.6), (17.6, 34.3), (16.3, 36.8)]), WHITE, ow=0.8, outline=DO)
    eye_stamp(s, 22, 24, EYE2, DYEL)
    lines(s, [((21.8, 22.9), (27.6, 22.4))], DO)
    return s.render()


def dragao3():
    s = dragon()
    d = F(0, 3)
    # asa de tras: dois tons mais escura e afastada do pescoco
    bat_wing(s, (45, 44), (42, 16 + d * 0.3), [(51, 5 + d), (57, 17 + d), (55, 31 + d * 0.6)], (51, 42),
             FIN[1], FIN_DEEP, BLU[1], BLU_DEEP, bone=FIN_DEEP)
    # cauda com lamina e espuma
    s.part([leaf(72, 50, 13, 8.5, -122, sharp=1.1), leaf(72, 50, 9.5, 7, -72, sharp=1.1),
            leaf(72, 50, 9, 6, -172, sharp=1.1)], FIN[0], FIN[1])
    s.part([leaf(*pol(72, 50, 8.5, -122), 4.5, 3.6, -122), leaf(*pol(72, 50, 6, -72), 3.5, 3, -72)], BEL[0], ow=0)
    tail = s.part(curve([(57, 61), (67, 70), (75, 63), (72, 50)], 7.5, 2.2), BLU[0], BLU[1], BLU[2])
    scales(s, tail, [(64, 66), (68.5, 66.8), (72.3, 63.5), (73.2, 58.5)], BLU[1])
    # perna afastada
    s.part([ell(37.5, 66, 5, 8), ell(34.5, 72.8, 7, 3.2)], BLU[1], BLU_DEEP)
    # crista dorsal em onda, com espuma nas pontas
    fins = [(36, 31, 8.5, 5, -22), (38.5, 38, 9, 5, -32), (43.5, 44.5, 8.5, 5, -48), (33.5, 24.5, 7.5, 4.6, -12)]
    s.part([leaf(x, y, L, W, a, sharp=1.2, skew=0.6) for x, y, L, W, a in fins], FIN[0], FIN[1])
    s.part([leaf(*pol(x, y, L * 0.58, a), L * 0.4, W * 0.5, a) for x, y, L, W, a in fins], BEL[0], ow=0)
    # asa proxima com tres dedos
    w = bat_wing(s, (50, 45), (59, 17 + d * 0.3), [(73, 6 + d), (77, 20 + d), (74, 34 + d * 0.6)], (62, 47),
                 FIN[0], FIN[1], BLU[0], BLU[1], BLU[2])
    s.part(leaf(59, 16.5 + d * 0.3, 5, 2.4, -120, sharp=1.2), HORN[0], ow=0.8)
    # corpo e pescoco em S
    body = s.part([ell(46, 55, 15, 13), curve([(41, 48), (34, 41), (31, 32), (29, 24)], 11.5, 8.5)],
                  BLU[0], BLU[1], BLU[2])
    s.inside(body, [ell(24, 22, 13, 9.5)], BLU[1])
    scales(s, body, [(50, 46.5), (54.5, 48.5), (52, 51.5), (57, 52.5), (36.5, 38.5), (40, 43.5), (34, 32)], BLU[1])
    belly = s.part([ell(41.5, 57, 8.8, 10.2), curve([(36.5, 48), (30.5, 41), (27.5, 33), (26, 27)], 4.4, 3.2)],
                   BEL[0], BEL[1], ow=0)
    s.inside(belly, [ell(22, 23.5, 12, 8)], BEL[1])
    lines(s, [((34.5, 52.5), (48.5, 52.5)), ((34, 56.5), (49.5, 56.5)), ((35, 60.5), (49, 60.5)),
              ((37, 64.5), (47, 64.5)), ((28, 38.5), (32.5, 37.5)), ((26, 33.5), (30.5, 33))], BEL[1])
    # perna proxima e braco com garras
    leg = s.part([ell(53, 62.5, 8.2, 9.6), ell(49, 72.6, 8.6, 3.5)], BLU[0], BLU[1], BLU[2])
    scales(s, leg, [(54, 59.5), (57, 62.5), (53.5, 64.5)], BLU[1])
    claws(s, [(42, 73.4), (45.2, 74.3), (48.4, 74.6)], color=HORN[0], L=3.6, W=2.1)
    s.part(ell(34.5, 53, 3, 6, 30), BLU[0], BLU[1])
    claws(s, [(31, 57.2), (32.8, 58.4), (34.6, 58.8)], color=HORN[0], L=3.0, ang=135)
    # chifres longos e barbatanas da cara
    s.part([curve([(30, 11.5), (38, 7), (47, 7.5)], 3.0, 0.9), curve([(27, 9.5), (33, 3.8), (42, 2.2)], 3.0, 0.9)],
           HORN[0], HORN[1])
    s.part([leaf(32, 19, 15, 8.5, 12, sharp=1.1, skew=0.6), leaf(31, 23.5, 11, 6, 44, sharp=1.1, skew=0.6)],
           FIN[0], FIN[1])
    s.part(leaf(*pol(32, 19, 9, 12), 5.5, 4, 12), BEL[0], ow=0)
    # boca aberta, cabeca 20% maior
    s.part(poly([(5, 20.5), (24.5, 20.5), (25.5, 27), (10.5, 31.5), (6, 27.5)]), MOUTH)
    s.part(ell(14.5, 30, 8.8, 2.9, 13), BLU[0], BLU[1])
    head = s.part([ell(24, 16, 11, 8.6), ell(13, 17.6, 10.2, 4.3, -5)], BLU[0], BLU[1], BLU[2])
    s.inside(head, [ell(27, 10.8, 1.9, 1.9), poly([(25.2, 10.4), (28.8, 10.4), (27, 7)])], BEL[0])
    s.part([poly([(6.6, 21.6), (9, 21.6), (7.8, 25.2)]), poly([(11.4, 21.8), (13.8, 21.8), (12.6, 25.4)]),
            poly([(16.4, 21.8), (18.8, 21.8), (17.6, 25.2)]), poly([(21, 21.6), (23, 21.6), (22, 24.4)])],
           WHITE, ow=0)
    s.part([poly([(9, 28.8), (11.2, 28.8), (10.1, 26)]), poly([(14, 29.6), (16.2, 29.6), (15.1, 26.8)]),
            poly([(19, 29.6), (20.8, 29.6), (19.9, 27.4)])], WHITE, ow=0)
    s.part(ell(5.6, 15.8, 0.9, 0.8), DO, ow=0)
    lines(s, [((14.5, 13.4), (18, 14.4))], BLU[1])
    eye_stamp(s, 19, 12, EYE3, DYEL)
    return s.render()


# =====================================================================
# AGUIA
# =====================================================================
def aguia1():
    s = eagle()
    # cauda
    s.part([leaf(50, 65, 8, 4.6, 25), leaf(50, 66.5, 7, 4.2, 50)], RED[1], RED_DEEP)
    # pes
    for x in (35, 45):
        s.part(ell(x, 71, 4.2, 2.2), YEL[0], YEL[1])
        toes(s, x, 70.6, YEL[1], h=1.8)
    # corpo-ovo e barriga fofa
    body = s.part(ell(40, 58.5, 12, 11.5), RED[0], RED[1], RED[2])
    s.inside(body, [ell(39, 43.5, 14, 12)], RED[1])
    belly = s.part([ell(38, 61, 7.5, 7), leaf(33, 57, 5, 3.4, -110), leaf(37.5, 55.5, 5.5, 3.4, -90),
                    leaf(42, 56.5, 5, 3.4, -70)], ECR[0], ECR[1], ow=0)
    lines(s, [((34.5, 60.5), (35.7, 61.7), (36.9, 60.5)), ((39.5, 61.5), (40.7, 62.7), (41.9, 61.5)),
              ((36.5, 64.5), (37.7, 65.7), (38.9, 64.5))], ECR[1])
    # asas coladas ao corpo, em gota, com duas penas marcadas
    for bx, by, ang, sg in ((29.5, 51, 100, -1), (50.5, 51, 80, 1)):
        w = s.part(leaf(bx, by, 14, 7.6, ang, skew=1.2), RED[1], RED_DEEP)
        s.inside(w, [curve([(bx - sg * 0.3, by + 5), (bx - sg * 1.2, by + 9.5)], 1.0),
                     curve([(bx + sg * 1.5, by + 4), (bx + sg * 1.0, by + 9)], 1.0)], RED_DEEP)
    # crista (tremeluz no frame 2)
    crest(s, 38, 28, [(-4, -0.5, 6.5, 4.4, -125), (4, -0.5, 6.5, 4.4, -55), (0, 0, 12, 6.5, -90)])
    # cabeca grande com tufos
    s.part([ell(38, 39, 14.5, 12.5), leaf(25, 44, 5, 4, 165), leaf(51, 44.5, 5, 4, 15)], RED[0], RED[1], RED[2])
    s.part(ell(34, 42.5, 8.4, 6), ECR[0], ECR[1], ow=0, sd=(1.1, 1.3))
    s.part(poly([(31, 40.6), (37, 40.6), (34, 45.4)]), YEL[0], YEL[1], sd=(1.0, 1.4))
    cute_eye(s, 28.3, 38.2, 2.6, 3.6, RED_DEEP)
    cute_eye(s, 41.5, 38.2, 2.9, 3.9, RED_DEEP)
    return s.render()


def aguia2():
    s = eagle()
    lift = F(0, -2.5)
    # cauda com pontas em chama
    s.part([leaf(42, 60, 15, 6, a) for a in (62, 82, 102)], RED[1], RED_DEEP)
    for a in (62, 82, 102):
        flame(s, *pol(42, 60, 11.5, a), 6, 3.8, a)
    # asas semiabertas dos dois lados
    wing(s, (47, 40), (60, 31 + lift), 82, 18, 5, 14, 17, 7.8)
    wing(s, (34, 40), (21, 31 + lift), 98, 162, 5, 14, 17, 7.8)
    # patas e garras
    s.part([ell(36.5, 66.5, 2.1, 5), ell(44, 66.5, 2.1, 5), ell(34.8, 71.4, 4.6, 2.1), ell(42.4, 71.4, 4.6, 2.1)],
           YEL[0], YEL[1])
    claws(s, [(31.2, 71.6), (33.8, 72.4), (38.8, 71.6), (41.4, 72.4)], color=EO, L=2.6, W=1.7, ang=150)
    # corpo com sombra projetada pela cabeca
    body = s.part([ell(40.5, 49, 11.5, 15.5), ell(37.5, 62, 4.6, 5), ell(45, 62, 4.6, 5)], RED[0], RED[1], RED[2])
    s.inside(body, [ell(36, 31, 12, 9.5)], RED[1])
    belly = s.part(ell(38.5, 50, 6.8, 11), ECR[0], ECR[1], ow=0)
    s.inside(belly, [ell(35, 32.5, 12, 9)], ECR[1])
    lines(s, [((34.2, 46.5), (35.6, 47.9), (37, 46.5)), ((38.2, 48.5), (39.6, 49.9), (41, 48.5)),
              ((34.4, 51.5), (35.8, 52.9), (37.2, 51.5)), ((38.6, 54.5), (40, 55.9), (41.4, 54.5)),
              ((35.6, 57.5), (37, 58.9), (38.4, 57.5))], ECR[1])
    # crista de chama
    crest(s, 36.5, 19.5, [(-3.5, -0.5, 9, 5, -78), (2.5, 3, 12, 5.5, -12), (0, 0, 14, 6.5, -42)])
    # cabeca com risca de falcao
    head = s.part(ell(34, 26.5, 10, 9), RED[0], RED[1], RED[2])
    s.part(ell(30, 29.5, 5.6, 4.6), ECR[0], ECR[1], ow=0, sd=(1.0, 1.2))
    s.inside(head, [leaf(32.2, 26, 8.5, 2.6, 68)], RED_DEEP)
    s.part(poly([(28, 23.8), (20.5, 26), (17.6, 29.6), (19.2, 34.4), (22.6, 31.4), (28, 31.8)]), YEL[0], YEL[1],
           sd=(1.2, 1.8))
    s.part(ell(24, 26.8, 0.8, 0.7), YEL[1], ow=0)
    lines(s, [((20.4, 30.4), (24, 29.6), (27.6, 29.8))], YEL[1])
    eye_stamp(s, 28, 23, EYE2, YEL[0])
    lines(s, [((27.6, 21.6), (33.6, 22.4))], EO, 1.1)
    return s.render()


def talon(s, x, y, angs, L=5.5):
    s.part(ell(x, y, 3.0, 2.4), YEL[0], YEL[1])
    s.part([leaf(*pol(x, y, 1.6, a), L, 2.4, a, sharp=1.2) for a in angs], EO, ow=0)


def aguia3():
    s = eagle()
    lift = F(0, 2)
    # cauda em leque, para tras
    s.part([leaf(50, 54, 19, 7, a) for a in (20, 38, 56)], RED[1], RED_DEEP)
    for a in (20, 38, 56):
        flame(s, *pol(50, 54, 14.5, a), 7, 4.4, a)
    # asa alta (atras) e asa baixa (a frente): pose de mergulho
    wing(s, (47, 33), (60, 10 + lift), 80, -20, 6, 16, 19, 9)
    wing(s, (37, 41), (21, 43 - lift), 105, 172, 5, 14, 16.5, 8.5)
    # pernas esticadas para a frente, garras separadas da cauda
    s.part(curve([(45, 57), (41, 63), (37, 67.5)], 3.4, 2.6), YEL[0], YEL[1])
    talon(s, 36, 69, (120, 165, 210, 40))
    s.part(curve([(39, 55), (33, 60), (28, 63)], 3.4, 2.6), YEL[0], YEL[1])
    talon(s, 26.5, 64, (115, 160, 205, 35))
    # corpo inclinado e calcoes de penas
    body = s.part([ell(42, 44, 10.5, 14.5, -18), ell(39.5, 55, 4.8, 5), ell(46, 56.5, 4.8, 5)], RED[0], RED[1], RED[2])
    s.inside(body, [ell(33, 30, 12, 9.5)], RED[1])
    belly = s.part(ell(38.5, 45.5, 6.2, 10.5, -18), ECR[0], ECR[1], ow=0)
    s.inside(belly, [ell(32, 31, 12, 9)], ECR[1])
    lines(s, [((35.4, 41.5), (36.8, 42.9), (38.2, 41.5)), ((39.6, 43.5), (41, 44.9), (42.4, 43.5)),
              ((36.2, 46.5), (37.6, 47.9), (39, 46.5)), ((40.2, 49.5), (41.6, 50.9), (43, 49.5)),
              ((37.6, 52.5), (39, 53.9), (40.4, 52.5))], ECR[1])
    # crista grande
    crest(s, 34.5, 19.5, [(-5.5, -1, 9, 5, -110), (3, 3, 14, 6, -15), (-2.5, -1.5, 12, 6, -80),
                          (0, 0, 17, 7.5, -48)])
    # bico aberto com lingua
    s.part(poly([(24.5, 26.5), (15.5, 28), (16, 32.5), (24.5, 32)]), RED_DEEP)
    s.part(leaf(23.5, 30.6, 6.5, 2.4, 172), RED[2], ow=0)
    s.part(poly([(24.5, 30.6), (17, 31.4), (14.8, 35), (19.5, 34.8), (24.5, 33.4)]), YEL[0], YEL[1], sd=(1.0, 1.4))
    # cabeca
    head = s.part(ell(31, 25.5, 9.6, 8.6), RED[0], RED[1], RED[2])
    s.part(ell(27.5, 28.6, 5.2, 4.0), ECR[0], ECR[1], ow=0, sd=(1.0, 1.2))
    s.inside(head, [leaf(29.4, 25, 8.5, 2.6, 66)], RED_DEEP)
    s.part(poly([(25, 21.5), (17, 22.8), (12.2, 26.2), (12.6, 31.6), (16.4, 28.4), (24.5, 28)]), YEL[0], YEL[1],
           sd=(1.2, 1.8))
    s.part(ell(20.6, 24.6, 0.8, 0.7), YEL[1], ow=0)
    eye_stamp(s, 24, 21, EYE3, YEL[0])
    return s.render()
