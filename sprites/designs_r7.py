"""Iniciais originais (rascunho 7): sprites de combate de frente, motor v2.
Corpos como uma forma unica, jubas e penas desenhadas uma a uma, caras pixel a pixel.
Leao: Planta -> Planta/Fada | Dragao: Agua -> Agua/Dragao | Aguia: Fogo -> Fogo/Voador
"""
import math
from engine import Sprite, ell, poly, leaf, curve, blob, setup, CFG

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

# cor de linha de cada familia (linhas interiores) e contorno do lado da luz
LINES_LEAO = {FUR[0]: FUR_DEEP, FUR[1]: FUR_DEEP, CRM[0]: NOSE, LEAF[0]: LEAF[1], LEAF[2]: LEAF[1],
              PINK: NOSE, MOUTH: NOSE, NOSE: LO, WHITE: NOSE}
LINES_DRAGAO = {BLU[0]: BLU_DEEP, BLU[1]: BLU_DEEP, BEL[0]: BLU[1], FIN[0]: FIN_DEEP, FIN[1]: FIN_DEEP,
                HORN[0]: BLU_DEEP, MOUTH: DO, WHITE: BLU_DEEP}
LINES_AGUIA = {RED[0]: RED_DEEP, RED[1]: RED_DEEP, RED[2]: RED[1], ECR[0]: RED[1], YEL[0]: FLM[1],
               FLM[0]: RED[1]}
RIM_LEAO = {FUR[0]: FUR_DEEP, FUR[1]: FUR_DEEP, FUR[2]: FUR_DEEP, LEAF[0]: LEAF[1], LEAF[2]: LEAF[1],
            CRM[0]: NOSE, CRM[1]: NOSE, PINK: NOSE}
RIM_DRAGAO = {BLU[0]: BLU_DEEP, BLU[1]: BLU_DEEP, BLU[2]: BLU_DEEP, BEL[0]: BLU[1], BEL[1]: BLU[1],
              FIN[0]: FIN_DEEP, FIN[1]: FIN_DEEP, HORN[0]: BLU_DEEP, HORN[1]: BLU_DEEP}
RIM_AGUIA = {RED[0]: RED_DEEP, RED[1]: RED_DEEP, RED[2]: RED_DEEP, ECR[0]: RED[1], ECR[1]: RED[1],
             YEL[0]: FLM[1], YEL[1]: FLM[1], FLM[0]: RED[1], FLM[1]: RED[1], FLY: FLM[1]}

# ---------------- caras, pixel a pixel ----------------
# olhos fofos (fase 1): brilho grande em cima, iris colorida em baixo
CUTE_R = ['.KKKK.', 'KWWKKK', 'KWWWKK', 'KKWKKK', 'KKKKKK', 'KKIIKK', 'KIIIIK', '.KIIK.']
CUTE_L = ['.KKK.', 'KWWKK', 'KWWKK', 'KKKKK', 'KKKKK', 'KIIKK', 'KIIIK', '.KKK.']
# olho decidido (fase 2): sobrancelha inclinada, iris com pupila e brilho, a olhar para a esquerda
LOOK = ['.KKKK.', 'KWIIWK', 'KIKIWK', 'KIKIWK', '.KIIK.']
DET_R = ['...KKK', 'KKK...'] + LOOK
DET_L = ['KKK...', '...KKK'] + LOOK
# olho feroz (fase 3)
EYE3 = ['....KKK', '..KKWWK', 'KKIKWWK', '.KIKWK.', '..KKK..']
EYE3L = [r[::-1] for r in EYE3]
# focinhos
CAT = ['..NNN..', '...N...', '.B.B.B.', '..B.B..']
SNOUT2 = ['.NNNNN.', '..NNN..', '...N...', 'B..N..B', '.BB.BB.']
ROAR = ['.....NNNNNNN.....',
        '......NNNNN......',
        '..CCCC.NNN.CCCC..',
        '.CCCCCCCNCCCCCCC.',
        '.CCCCCCCBCCCCCCC.',
        'BBccccBBBBBccccBB',
        'BWWMMMMMMMMMMMWWB',
        'BWWMMMMMMMMMMMWWB',
        'BMWMMMPPPPPMMMWMB',
        'BMMMMPPPPPPPMMMMB',
        'BMWMMPPPPPPPMMWMB',
        '.BWWCCCCCCCCCWWB.',
        '.BCCCCCCCCCCCCCB.',
        '..BcccccccccccB..',
        '...BBBBBBBBBBB...']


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


def ring_specs(cx, cy, r, L, W, angles):
    return [(*pol(cx, cy, r, a), L, W, a) for a in angles]


def leaves(s, specs, base, shadow, hi=None, vein=None, **kw):
    """Folhas ou penas desenhadas uma a uma: cada uma fica com o seu contorno (e nervura, se pedida)."""
    for bx, by, L, W, ang in specs:
        s.part(leaf(bx, by, L, W, ang, **kw), base, shadow, hi)
        if vein and L >= 8:
            s.stroke([pol(bx, by, L * 0.2, ang), pol(bx, by, L * 0.72, ang)], vein)


def anchor(k, ax=40, ay=77):
    return (lambda dx, dy: (ax + dx * k, ay - dy * k)), (lambda v: v * k)


def face(s, x, y, rows, **legend):
    leg = {'K': s.outline, 'W': WHITE}
    leg.update(legend)
    s.stamp(x, y, rows, leg)


def cute_eye(s, cx, cy, rx, ry, iris):
    s.part(ell(cx, cy, rx, ry), s.outline, ow=0)
    s.part(ell(cx - rx * 0.28, cy - ry * 0.4, rx * 0.52, ry * 0.36), WHITE, ow=0)


def flower(s, x, y, r):
    s.part([ell(*pol(x, y, r * 0.62, a), r * 0.55, r * 0.55) for a in (-90, -18, 54, 126, 198)], PINK)
    s.part(ell(x, y, r * 0.42, r * 0.42), AMBER, ow=0)


def claws(s, pts, ang=155, L=3.2, W=1.9, color=None):
    s.part([leaf(x, y, L, W, ang, sharp=1.2) for x, y in pts], color or CRM[0])


def lines(s, segs, color, w=None):
    for seg in segs:
        s.stroke(list(seg), color)


def scales(s, mask, pts, color, r=1.3):
    for x, y in pts:
        s.stroke([(x - r, y - r * 0.5), (x, y + r * 0.55), (x + r, y - r * 0.5)], color)


def toes(s, x, y, color, n=2, gap=2.6, h=2.0):
    lines(s, [((x + (i - (n - 1) / 2) * gap, y), (x + (i - (n - 1) / 2) * gap, y + h)) for i in range(n)], color)


def flame(s, bx, by, L, W, ang):
    s.part(leaf(bx, by, L, W, ang, sharp=0.9, skew=0.7), FLM[0], FLM[1])
    x, y = pol(bx, by, 1.2, ang)
    s.part(leaf(x, y, L * 0.55, W * 0.5, ang, sharp=0.9, skew=0.7), FLY, ow=0)


def crest(s, x, y, specs):
    """Crista de chamas; no frame 2 as chamas esticam e inclinam (tremeluzir)."""
    for dx, dy, L, W, ang in specs:
        flame(s, x + dx, y + dy, L * F(1.0, 1.14), W * F(1.0, 0.92), ang + F(0, 6))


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
    lines(s, [(wrist, ((wrist[0] + t[0]) / 2, (wrist[1] + t[1]) / 2), t) for t in tips[1:]], bone or shadow)
    s.part(curve([shoulder, wrist, tips[0]], 3.0, 1.4), arm, arm_sh, arm_hi)
    return m


def wing(s, shoulder, wrist, a0, a1, n, L0, L1, W):
    """Asa de penas: primarias uma a uma com ponta em chama, secundarias, coberturas e braco."""
    sx, sy = shoulder
    wx, wy = wrist

    def at(t):
        return sx + (wx - sx) * t, sy + (wy - sy) * t, a0 + (a1 - a0) * t, L0 + (L1 - L0) * t

    for i in range(n):
        bx, by, ang, L = at(i / (n - 1))
        s.part(leaf(bx, by, L, W, ang, sharp=0.95), RED[1], RED_DEEP)
        x, y = pol(bx, by, L * 0.62, ang)
        s.part(leaf(x, y, L * 0.42, W * 0.72, ang, sharp=0.95), FLM[0], FLM[1], ow=0)
    for i in range(n - 1):
        bx, by, ang, L = at((i + 0.5) / (n - 1))
        s.part(leaf(bx, by, L * 0.6, W * 0.95, ang), RED[0], RED[1])
    cov = []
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
    # cauda com tufo (mexe no frame 2)
    tp = F([(53, 66), (62, 67.5), (68.5, 62), (67.5, 53.5)], [(53, 66), (63, 67), (70, 61.5), (69.5, 53)])
    s.part(curve(tp, 3.2, 2.6), FUR[0], FUR[1], FUR[2])
    tx, ty = tp[-1]
    leaves(s, [(tx, ty + 1, 8.5, 6, -140), (tx, ty + 1, 8.5, 6, -45)], LEAF[0], LEAF[1], vein=LEAF[1])
    leaves(s, [(tx, ty + 1.4, 10.5, 6.6, -92)], LEAF[2], LEAF[0], vein=LEAF[0])
    # corpo sentado: tronco, coxa e patas numa so forma
    body = s.part([ell(42, 58.5, 9.5, 10.5), ell(50.5, 63, 7.4, 7.2), ell(53, 70, 5.6, 2.9),
                   curve([(37.2, 57), (36.6, 63), (36, 68.5)], 6.6, 5.8), ell(35.5, 70.4, 4.5, 2.8),
                   curve([(43.6, 58), (43.3, 64), (43, 69)], 6.4, 5.6), ell(42.8, 70.8, 4.4, 2.8)],
                  FUR[0], FUR[1], FUR[2])
    s.inside(body, [ell(38, 45, 15.5, 12.5)], FUR[1])                      # sombra projetada pela cabeca
    s.inside(body, [leaf(53, 58, 5.2, 2.5, 62)], LEAF[0])                  # marca em folha na coxa
    bib = s.part([ell(39.6, 56.5, 5.6, 5.4), leaf(36.6, 58.5, 5.5, 3.4, 95), leaf(39.9, 59.5, 6, 3.4, 90),
                  leaf(43, 58.5, 5.5, 3.4, 85)], CRM[0], CRM[1], ow=0)
    s.inside(bib, [ell(38, 44.5, 15.5, 12.5)], CRM[1])
    lines(s, [((39.9, 63), (39.7, 66.5), (39.6, 69.8))], FUR_DEEP)         # entre as patas da frente
    lines(s, [((47, 58.6), (45.8, 62.6), (46.8, 67.2))], FUR_DEEP)         # arco da coxa
    for cx, cy in ((35.5, 70.4), (42.8, 70.8), (53.2, 70)):
        toes(s, cx, cy - 0.4, FUR_DEEP)
    # gola: duas folhas de cada lado do pescoco, o peito fica a vista
    leaves(s, [(27.5, 46.5, 9.5, 6.6, 152), (48.5, 47.5, 10, 6.6, 24)], LEAF[0], LEAF[1], vein=LEAF[1])
    leaves(s, [(29.5, 49, 8.5, 6, 118), (46.5, 50, 9, 6, 60)], LEAF[2], LEAF[0], vein=LEAF[0])
    # cabeca: cranio, tufos e orelhas pontiagudas numa so forma
    head = s.part([ell(38, 37, 15.5, 13), leaf(24.5, 42.5, 5.5, 4.5, 160), leaf(23.3, 38.5, 4.5, 3.6, 188),
                   leaf(51.5, 43, 5.5, 4.5, 20), leaf(52.7, 39, 4.5, 3.6, -8),
                   leaf(25.5, 31, 10.5, 9.5, -116), leaf(50.5, 30.5, 10.5, 9.5, -64)], FUR[0], FUR[1], FUR[2])
    s.part([leaf(25.7, 29.8, 6.6, 5, -114), leaf(50.3, 29.4, 6.6, 5, -66)], PINK, ow=0)
    s.inside(head, [leaf(38, 25, 7, 4.4, 90)], FUR[2])
    s.part(ell(33, 44.4, 8.4, 4.3), CRM[0], CRM[1], ow=0, sd=(1.1, 1.3))
    s.part([ell(24.6, 45, 2.3, 1.3), ell(47.4, 45.4, 2.6, 1.4)], PINK, ow=0)
    face(s, 25, 33, CUTE_L, I=AMBER)
    face(s, 39, 33, CUTE_R, I=AMBER)
    face(s, 30, 42, CAT, N=NOSE, B=NOSE)
    # rebento
    s.part(curve([(38, 25), (37.7, 20)], 1.4), LEAF[0])
    leaves(s, [(37.7, 20.5, 9.5, 6, -152 + F(0, -6)), (37.7, 20.5, 10, 6.4, -30 + F(0, 6))], LEAF[2], LEAF[0], vein=LEAF[0])
    return s.render()


def leao2():
    s = lion()
    # cauda
    tp = F([(61, 46), (69, 44), (72, 36), (68, 28)], [(61, 46), (70, 45), (74, 37.5), (71, 29)])
    s.part(curve(tp, 3.0, 2.4), FUR[0], FUR[1], FUR[2])
    tx, ty = tp[-1]
    leaves(s, [(tx, ty + 1, 11, 6.5, -158), (tx, ty + 1, 11, 6.5, -48)], LEAF[0], LEAF[1], vein=LEAF[1])
    leaves(s, [(tx, ty + 1.5, 13, 7.5, -100)], LEAF[2], LEAF[0], vein=LEAF[0])
    flower(s, tx, ty + 1.5, 2.3)
    # pata traseira afastada
    s.part([ell(48.5, 60, 3.6, 8.5), ell(47.5, 68.6, 4.4, 2.7)], FUR[1], FUR_DEEP)
    # corpo numa so forma: tronco, peito e as tres patas mais proximas
    far_leg = [curve([(39.5, 56), (39.2, 63), (38.8, 70.5)], 8.6, 6.4), ell(38.3, 72, 5, 2.9)]
    body = s.part([curve([(36, 50), (48, 47), (59, 48)], 21, 17), ell(32.5, 52, 10, 11.5),
                   ell(57, 54.5, 7.5, 8.5), curve([(58.2, 59), (59.6, 63.5), (58.6, 68.5)], 6.2, 4.6),
                   ell(57.6, 70, 4.9, 2.9),
                   curve([(39.5, 54), (39.2, 63), (38.8, 70.5)], 8.6, 6.4), ell(38.3, 72, 5, 2.9),
                   curve([(27.5, 54), (26.4, 64), (25.2, 71.5)], 9.4, 6.8), ell(24.4, 73, 5.5, 3)],
                  FUR[0], FUR[1], FUR[2])
    s.inside(body, far_leg, FUR[1])                                          # pata de tras do peito, na sombra
    s.inside(body, [ell(31, 41, 14.5, 12.5)], FUR[1])                        # sombra projetada pela cabeca
    s.inside(body, [leaf(47, 39, 6.5, 2.5, 80), leaf(53, 39.5, 7, 2.5, 82), leaf(58.5, 41.5, 6, 2.4, 86),
                    leaf(60, 49, 6, 2.3, 100)], LEAF[0])                     # veios no dorso e na coxa
    lines(s, [((51.6, 49.5), (50.2, 55), (52, 60.5))], FUR_DEEP)             # arco da coxa
    lines(s, [((34.6, 57.5), (35.3, 62))], FUR_DEEP)                         # peito / pata
    for cx, cy in ((57.6, 70), (38.3, 72), (24.4, 73)):
        toes(s, cx, cy - 0.4, FUR_DEEP)
    # juba: folhas grandes, uma a uma
    back = ring_specs(30, 34, 7, 13.5, 10.5, [-155, -110, -65, -20, 25, 70, 115, 160])
    leaves(s, back[::2], LEAF[0], LEAF[1], vein=LEAF[1])
    leaves(s, back[1::2], LEAF[0], LEAF[1], vein=LEAF[1])
    leaves(s, ring_specs(30, 36, 8, 9, 8, [35, 145, 90]), LEAF[2], LEAF[0], vein=LEAF[0])   # madeixas claras do queixo
    # cabeca de frente, com as orelhas a sair por cima da juba
    head = s.part([ell(30, 34, 12.5, 11), leaf(18.5, 38.5, 5, 4, 165), leaf(41.5, 38.5, 5, 4, 15),
                   leaf(22.5, 28, 10.5, 8.5, -118), leaf(37.5, 27.5, 10.5, 8.5, -62)], FUR[0], FUR[1], FUR[2])
    s.part([leaf(23, 26.8, 6.5, 4.4, -116), leaf(37, 26.4, 6.5, 4.4, -64)], PINK, ow=0)
    s.inside(head, [leaf(30, 23.5, 6, 3.8, 90)], FUR[2])
    s.part(ell(28.5, 39.6, 7.2, 4.4), CRM[0], CRM[1], ow=0, sd=(1.0, 1.2))
    face(s, 20, 28, DET_L, I=AMBER)
    face(s, 32, 28, DET_R, I=AMBER)
    face(s, 25, 37, SNOUT2, N=NOSE, B=NOSE)
    # coroa de rebentos e flores
    leaves(s, [(30, 24, 7.5, 4.6, -135 + F(0, -5)), (30, 24, 7.5, 4.6, -45 + F(0, 5))], LEAF[2], LEAF[0], vein=LEAF[0])
    flower(s, 42, 27, 2.4)
    flower(s, 19, 44.5, 2.3)
    return s.render()


def leao3():
    s = lion()
    # cauda em chicote
    tp = F([(64, 44), (70, 40), (72, 30), (67, 21)], [(64, 44), (71, 41), (73.5, 31), (69.5, 21.5)])
    s.part(curve(tp, 3.8, 2.6), FUR[0], FUR[1], FUR[2])
    tx, ty = tp[-1]
    leaves(s, [(tx, ty + 1, 12, 6.5, -165), (tx, ty + 1, 12, 6.5, -55)], LEAF[0], LEAF[1], vein=LEAF[1], sharp=1.1)
    leaves(s, [(tx, ty + 1.5, 15, 7.5, -100)], LEAF[2], LEAF[0], vein=LEAF[0], sharp=1.1)
    flower(s, tx, ty + 1.5, 2.4)
    # pata traseira afastada
    s.part([ell(52, 61, 4.2, 9.5), ell(50.5, 70.4, 5.4, 3)], FUR[1], FUR_DEEP)
    # corpo numa so forma
    far_leg = [curve([(43.5, 56), (43, 63), (42.4, 71.5)], 10.5, 7.8), ell(42, 73, 6.5, 3.3)]
    body = s.part([curve([(38, 50), (51, 46), (63, 47.5)], 25, 20), ell(33, 52, 13, 13.5),
                   ell(61, 53.5, 9, 10), curve([(62.2, 59), (64, 64), (62.6, 69.5)], 7.4, 5.4),
                   ell(61.6, 71.2, 6.3, 3.3),
                   curve([(43.5, 53), (43, 63), (42.4, 71.5)], 10.5, 7.8), ell(42, 73, 6.5, 3.3),
                   curve([(27, 53), (24, 63.5), (21.2, 72)], 11.5, 8.4), ell(20, 73.6, 7.3, 3.5)],
                  FUR[0], FUR[1], FUR[2])
    s.inside(body, far_leg, FUR[1])
    s.inside(body, [ell(29, 39, 18.5, 15.5)], FUR[1])
    s.inside(body, [leaf(49, 36.5, 7.5, 2.7, 78), leaf(55.5, 37, 8, 2.7, 82), leaf(61.5, 39.5, 7, 2.6, 86),
                    leaf(64.5, 46.5, 7, 2.6, 100), leaf(60, 46, 6, 2.4, 100)], LEAF[0])
    lines(s, [((54.6, 47), (52.8, 53.5), (54.8, 60))], FUR_DEEP)
    lines(s, [((37.2, 57.5), (38, 63))], FUR_DEEP)
    claws(s, [(57, 72), (59.6, 72.8), (62.2, 73.1)])
    claws(s, [(37.4, 74), (40, 74.8), (42.6, 75.1)])
    claws(s, [(14.8, 74.6), (17.6, 75.5), (20.4, 75.8)])
    s.part(curve([(19.3, 65), (24, 66.6), (29, 65.4)], 1.7), LEAF[0], LEAF[1])     # pulseira de trepadeira
    # juba: seis madeixas grandes uma a uma, espinhos, madeixas do peito, madeixas claras
    leaves(s, ring_specs(28, 30, 8, 19, 13, [-165, -120, -75, -30, 15, 60]), LEAF[0], LEAF[1], vein=LEAF[1], sharp=1.0)
    s.part(ring(28, 30, 15, 13, 2.8, [-142, -97, -52, -7], sharp=1.3), NOSE)
    leaves(s, [(20, 42, 15, 9, 105), (37, 42, 14, 9, 65), (29, 44, 16, 9.5, 88)], LEAF[0], LEAF[1], vein=LEAF[1], sharp=1.0)
    leaves(s, ring_specs(28, 30, 11.5, 12, 9.5, [-150, -30, 35, 145]), LEAF[2], LEAF[0], vein=LEAF[0], sharp=1.0)
    # cabeca grande com orelhas
    head = s.part([ell(28, 29.5, 15, 13), leaf(18.5, 22.5, 10, 8, -120), leaf(37.5, 21.5, 10, 8, -60)],
                  FUR[0], FUR[1], FUR[2])
    s.part([leaf(19, 21.4, 6, 4.2, -118), leaf(37, 20.6, 6, 4.2, -62)], PINK, ow=0)
    s.inside(head, [leaf(28, 17, 6.5, 4, 90)], FUR[2])
    lines(s, [((32, 30.2), (35.4, 31.6)), ((14, 31.6), (17, 30.4))], FUR[1])        # rugas de rosnar
    face(s, 29, 23, EYE3, I=AMBER)
    face(s, 18, 23, EYE3L, I=AMBER)
    face(s, 16, 31, ROAR, N=NOSE, B=NOSE, C=CRM[0], c=CRM[1], M=MOUTH, P=PINK)
    # duas flores grandes e coroa afiada
    flower(s, 44, 22.5, 2.9)
    flower(s, 11.5, 30.5, 2.9)
    leaves(s, [(26, 18, 8, 4.4, -125 + F(0, -5)), (30, 18, 8, 4.4, -58 + F(0, 5))], LEAF[2], LEAF[0], vein=LEAF[0], sharp=1.1)
    leaves(s, [(28, 18.4, 11, 5, -92)], LEAF[0], LEAF[1], vein=LEAF[1], sharp=1.1)
    return s.render()


# =====================================================================
# DRAGAO
# =====================================================================
def dragao1():
    s = dragon()
    # cauda enrolada com barbatana
    leaves(s, [(66.5, 53, 8, 6, -118), (66.5, 53, 9, 7.5, -62)], FIN[0], FIN[1])
    s.part(curve([(51, 66), (60.5, 68.5), (68, 62.5), (66.5, 52.5)], 5.2, 2.2), BLU[0], BLU[1], BLU[2])
    # asinhas (batem no frame 2)
    wa = F(0, -16)
    leaves(s, [(50.5, 53.5, 8, 5.2, -14 + wa), (49.5, 52, 11, 7.5, -50 + wa)], FIN[0], FIN[1])
    # corpo numa so forma: tronco, coxa e pes
    body = s.part([ell(43.5, 59.5, 10, 9.5), ell(50, 63.2, 6.4, 6.4), ell(51.5, 69.6, 6, 3), ell(37, 69.8, 5.4, 3)],
                  BLU[0], BLU[1], BLU[2])
    s.inside(body, [ell(37, 43.5, 15.5, 12.5)], BLU[1])
    belly = s.part(ell(40.8, 61, 6.2, 7.4), BEL[0], BEL[1], ow=0)
    s.inside(belly, [ell(37, 44, 15.5, 12.5)], BEL[1])
    lines(s, [((35.6, 59.5), (45.6, 59.5)), ((35.2, 63.5), (46.2, 63.5))], BEL[1])
    lines(s, [((47.2, 59.2), (46.2, 63.2), (47.2, 67))], BLU_DEEP)           # arco da coxa
    toes(s, 37, 69.5, BLU_DEEP)
    toes(s, 51.5, 69.3, BLU_DEEP)
    s.part(curve([(37.5, 55.5), (34.6, 58.5), (32.6, 61.2)], 5.2, 3.8), BLU[0], BLU[1], BLU[2])   # bracinho
    # chifres de bebe e um folho de cada lado
    s.part([ell(30, 25, 2.2, 3.4, -15), ell(42.5, 24.5, 2.2, 3.4, 15)], HORN[0], HORN[1])
    leaves(s, [(48, 37.5, 13, 8.5, -16), (24, 38.5, 9.5, 7, -166)], FIN[0], FIN[1])
    # cabeca grande e focinho curto
    head = s.part([ell(36, 38, 15.5, 13), ell(28.5, 43.5, 8.5, 6)], BLU[0], BLU[1], BLU[2])
    s.inside(head, [ell(36.5, 30.8, 2.2, 2.4), poly([(34.5, 30.2), (38.5, 30.2), (36.5, 26)])], BEL[0])
    face(s, 45, 40, ['...L', '....', '....', '.L..', '....', 'L...'], L=BLU[2])          # sardas
    face(s, 23, 41, ['K...K'])                                                             # narinas
    lines(s, [((22.5, 46.3), (27, 48.3), (33, 47.1))], DO)                                 # boca
    s.part(poly([(24.8, 47.2), (27.8, 48.2), (26.2, 51.4)]), WHITE, outline=DO)            # dentinho
    s.part(ell(40.8, 46.2, 2.6, 1.4), PINK, ow=0)
    face(s, 26, 33, CUTE_L, I=DYEL)
    face(s, 39, 33, CUTE_R, I=DYEL)
    return s.render()


def dragao2():
    s = dragon()
    # asa com tres dedos e membrana em arco (bate no frame 2)
    d = F(0, -2.5)
    bat_wing(s, (47, 46), (57, 23 + d * 0.4), [(76, 23 + d), (75.5, 36 + d), (67, 46.5 + d * 0.6)], (55, 50),
             FIN[0], FIN[1], BLU[1], BLU_DEEP)
    s.part(leaf(57, 22.5 + d * 0.4, 4.2, 2.2, -115, sharp=1.2), HORN[0])
    # cauda com barbatana
    leaves(s, [(69.5, 46.5, 11, 8.5, -150), (69.5, 46.5, 8, 6, -80)], FIN[0], FIN[1])
    tail = s.part(curve([(56, 60), (66, 67), (75, 61), (74, 50), (69, 46)], 6.0, 2.0), BLU[0], BLU[1], BLU[2])
    scales(s, tail, [(63, 63.8), (67.5, 64.6), (71.5, 61.5)], BLU[1])
    # pe afastado
    s.part([ell(39, 66, 4.4, 6.5), ell(37, 72, 6, 3)], BLU[1], BLU_DEEP)
    # crista dorsal, uma a uma
    leaves(s, [(33.5, 31.5, 7, 4.2, -30), (37, 38, 7.5, 4.6, -40), (41, 44, 7.5, 4.6, -45)], FIN[0], FIN[1], sharp=1.0)
    # tronco, peito e pescoco numa so forma
    body = s.part([ell(46, 55, 13, 12), ell(40.5, 51.5, 8, 9), curve([(42, 49), (35, 41), (30, 32)], 9.5, 7.5)],
                  BLU[0], BLU[1], BLU[2])
    s.inside(body, [ell(27, 31, 11, 8)], BLU[1])
    scales(s, body, [(49, 47.5), (53, 49.5), (51, 52.5), (55.5, 53), (36.5, 39), (39.5, 43.5)], BLU[1])
    belly = s.part([ell(41.5, 57.5, 7.6, 9), curve([(37, 49), (31.5, 41), (27.5, 34.5)], 3.6, 3.0)], BEL[0], BEL[1], ow=0)
    s.inside(belly, [ell(25, 32.5, 10, 6.5)], BEL[1])
    lines(s, [((35.5, 54.5), (47, 54.5)), ((35, 58.5), (48, 58.5)), ((36.5, 62.5), (47, 62.5))], BEL[1])
    # perna proxima com garras, braco com cotovelo
    leg = s.part([ell(51, 62.5, 6.8, 8.3), ell(48, 72, 7.2, 3.2)], BLU[0], BLU[1], BLU[2])
    scales(s, leg, [(52, 60), (54.5, 63)], BLU[1])
    claws(s, [(42.4, 72.8), (45.2, 73.6), (48, 73.9)], color=HORN[0], L=2.8)
    s.part(curve([(38.5, 50), (35.6, 54), (33.8, 57.6)], 5.2, 3.6), BLU[0], BLU[1], BLU[2])
    claws(s, [(32.4, 58), (34, 59)], color=HORN[0], L=2.4, ang=140)
    # chifres e barbatanas da cabeca
    s.part([curve([(30, 22), (35, 16.5), (40.5, 14.5)], 2.4, 0.9), curve([(26, 21), (29, 15), (33.5, 12)], 2.4, 0.9)],
           HORN[0], HORN[1])
    leaves(s, [(32.5, 31, 8.5, 5, 22), (33, 28, 12, 7, -12)], FIN[0], FIN[1])
    # cabeca
    head = s.part([ell(26, 27.5, 10, 8.2), ell(18, 30.5, 7.2, 4.8)], BLU[0], BLU[1], BLU[2])
    s.inside(head, [ell(27.5, 21.8, 1.6, 1.7), poly([(26, 21.4), (29, 21.4), (27.5, 18.4)])], BEL[0])
    face(s, 13, 28, ['K'])
    lines(s, [((12.5, 32.9), (17.5, 34.5), (23.5, 32.9))], DO)
    s.part(poly([(15.2, 33.6), (17.8, 34.3), (16.4, 37)]), WHITE, outline=DO)
    face(s, 21, 21, DET_R, I=DYEL)
    return s.render()


def dragao3():
    s = dragon()
    d = F(0, 3)
    # asa de tras: um tom mais escura e afastada do pescoco
    bat_wing(s, (45, 44), (42, 16 + d * 0.3), [(51, 5 + d), (57, 17 + d), (55, 31 + d * 0.6)], (51, 42),
             FIN[1], FIN_DEEP, BLU[1], BLU_DEEP, bone=FIN_DEEP)
    # cauda com lamina e espuma
    leaves(s, [(72, 50, 9, 6, -172), (72, 50, 9.5, 7, -72), (72, 50, 13, 8.5, -122)], FIN[0], FIN[1], sharp=1.1)
    s.part([leaf(*pol(72, 50, 8.5, -122), 4.5, 3.6, -122), leaf(*pol(72, 50, 6, -72), 3.5, 3, -72)], BEL[0], ow=0)
    tail = s.part(curve([(57, 61), (67, 70), (75, 63), (72, 50)], 7.5, 2.2), BLU[0], BLU[1], BLU[2])
    scales(s, tail, [(64, 66), (68.5, 66.8), (72.3, 63.5), (73.2, 58.5)], BLU[1])
    # perna afastada
    s.part([ell(37.5, 66, 5, 8), ell(34.5, 72.8, 7, 3.2)], BLU[1], BLU_DEEP)
    # crista dorsal em onda, com espuma nas pontas
    for x, y, L, W, a in [(33.5, 24.5, 7.5, 4.6, -12), (36, 31, 8.5, 5, -22), (38.5, 38, 9, 5, -32), (43.5, 44.5, 8.5, 5, -48)]:
        s.part(leaf(x, y, L, W, a, sharp=1.2, skew=0.6), FIN[0], FIN[1])
        s.part(leaf(*pol(x, y, L * 0.58, a), L * 0.4, W * 0.5, a), BEL[0], ow=0)
    # asa proxima com tres dedos
    bat_wing(s, (50, 45), (59, 17 + d * 0.3), [(73, 6 + d), (77, 20 + d), (74, 34 + d * 0.6)], (62, 47),
             FIN[0], FIN[1], BLU[0], BLU[1], BLU[2])
    s.part(leaf(59, 16.5 + d * 0.3, 5, 2.4, -120, sharp=1.2), HORN[0])
    # tronco, peito e pescoco em S numa so forma
    body = s.part([ell(46, 55, 15, 13), ell(40, 50.5, 9, 10), curve([(41, 48), (34, 41), (31, 32), (29, 24)], 11.5, 8.5)],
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
    s.part(curve([(38, 48.5), (34.6, 53), (32.6, 57.2)], 6, 4), BLU[0], BLU[1], BLU[2])
    claws(s, [(30.4, 57.4), (32.2, 58.6), (34, 59)], color=HORN[0], L=3.0, ang=135)
    # chifres longos e barbatanas da cara
    s.part([curve([(30, 11.5), (38, 7), (47, 7.5)], 3.0, 0.9), curve([(27, 9.5), (33, 3.8), (42, 2.6)], 3.0, 0.9)],
           HORN[0], HORN[1])
    leaves(s, [(31, 23.5, 11, 6, 44), (32, 19, 15, 8.5, 12)], FIN[0], FIN[1], sharp=1.1, skew=0.6)
    s.part(leaf(*pol(32, 19, 9, 12), 5.5, 4, 12), BEL[0], ow=0)
    # boca aberta: interior, maxilar, cabeca
    s.part(poly([(5, 20.5), (24.5, 20.5), (25.5, 27), (10.5, 31.5), (6, 27.5)]), MOUTH)
    s.part(ell(14.5, 30, 8.8, 2.9, 13), BLU[0], BLU[1])
    head = s.part([ell(24, 16, 11, 8.6), ell(13, 17.6, 10.2, 4.3, -5)], BLU[0], BLU[1], BLU[2])
    s.inside(head, [ell(27, 10.8, 1.9, 1.9), poly([(25.2, 10.4), (28.8, 10.4), (27, 7)])], BEL[0])
    for x, y in ((6, 22), (10, 22), (14, 22), (18, 21), (22, 21)):
        face(s, x, y, ['WW', 'WW', '.W'])
    for x, y in ((8, 25), (12, 26), (16, 27), (20, 27)):
        face(s, x, y, ['W.', 'WW'])
    face(s, 5, 15, ['K'])
    lines(s, [((14.5, 13.4), (18, 14.4))], BLU[1])
    face(s, 19, 12, EYE3, I=DYEL)
    return s.render()


# =====================================================================
# AGUIA
# =====================================================================
def aguia1():
    s = eagle()
    # cauda
    leaves(s, [(50, 65, 8, 4.6, 25), (50, 66.5, 7, 4.2, 50)], RED[1], RED_DEEP)
    # pes
    for x in (35, 45):
        s.part(ell(x, 71, 4.2, 2.2), YEL[0], YEL[1])
        toes(s, x, 70.4, YEL[1], h=1.8)
    # corpo-ovo e barriga fofa
    body = s.part(ell(40, 58.5, 12, 11.5), RED[0], RED[1], RED[2])
    s.inside(body, [ell(39, 43.5, 14, 12)], RED[1])
    belly = s.part([ell(38, 61, 7.5, 7), leaf(33, 57, 5, 3.4, -110), leaf(37.5, 55.5, 5.5, 3.4, -90),
                    leaf(42, 56.5, 5, 3.4, -70)], ECR[0], ECR[1], ow=0)
    s.inside(belly, [ell(39, 43, 14, 12)], ECR[1])
    lines(s, [((34.5, 60.5), (35.7, 61.7), (36.9, 60.5)), ((39.5, 61.5), (40.7, 62.7), (41.9, 61.5)),
              ((36.5, 64.5), (37.7, 65.7), (38.9, 64.5))], ECR[1])
    # asas coladas ao corpo, em gota, com duas penas marcadas
    for bx, by, ang, sg in ((29.5, 51, 100, -1), (50.5, 51, 80, 1)):
        s.part(leaf(bx, by, 14, 7.6, ang, skew=1.2), RED[1], RED_DEEP)
        lines(s, [((bx - sg * 0.3, by + 5), (bx - sg * 1.2, by + 9.5)), ((bx + sg * 1.5, by + 4.5), (bx + sg * 1.0, by + 9))],
              RED_DEEP)
    # crista (tremeluz no frame 2)
    crest(s, 38, 28, [(-4, -0.5, 6.5, 4.4, -125), (4, -0.5, 6.5, 4.4, -55), (0, 0, 12, 6.5, -90)])
    # cabeca grande com tufos
    s.part([ell(38, 39, 14.5, 12.5), leaf(25, 44, 5, 4, 165), leaf(51, 44.5, 5, 4, 15)], RED[0], RED[1], RED[2])
    s.part(ell(34, 42.5, 8.4, 6), ECR[0], ECR[1], ow=0, sd=(1.1, 1.3))
    s.part(poly([(31, 40.6), (37, 40.6), (34, 45.4)]), YEL[0], YEL[1], sd=(1.0, 1.4))
    face(s, 26, 34, CUTE_L, I=YEL[0])
    face(s, 39, 34, CUTE_R, I=YEL[0])
    return s.render()


def aguia2():
    s = eagle()
    lift = F(0, -2.5)
    # cauda com pontas em chama, pena a pena
    for a in (40, 76, 58):
        s.part(leaf(45, 58, 16, 6, a), RED[1], RED_DEEP)
        flame(s, *pol(45, 58, 12.5, a), 6, 3.8, a)
    # asas semiabertas dos dois lados
    wing(s, (47, 40), (60, 31 + lift), 82, 18, 5, 14, 17, 7.8)
    wing(s, (34, 40), (21, 31 + lift), 98, 162, 5, 14, 17, 7.8)
    # patas e garras
    s.part([ell(36.5, 66.5, 2.2, 5), ell(44, 66.5, 2.2, 5), ell(35, 71.6, 4.8, 2.3), ell(42.6, 71.6, 4.8, 2.3)],
           YEL[0], YEL[1])
    toes(s, 35, 71.2, FLM[1], h=1.8)
    toes(s, 42.6, 71.2, FLM[1], h=1.8)
    # calcoes de penas e corpo
    s.part([ell(37.3, 62.4, 4.9, 5.4), ell(45.2, 62.4, 4.9, 5.4)], RED[1], RED_DEEP)
    body = s.part(ell(40.5, 49, 11.5, 15.5), RED[0], RED[1], RED[2])
    s.inside(body, [ell(36, 31, 12, 9.5)], RED[1])
    belly = s.part([ell(38.5, 51, 6.8, 10), leaf(34.6, 43.5, 5.5, 3.4, -105), leaf(38.6, 42, 6, 3.4, -90),
                    leaf(42.4, 43.2, 5.5, 3.4, -75)], ECR[0], ECR[1], ow=0)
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
    face(s, 23, 26, ['D'], D=YEL[1])
    lines(s, [((20.4, 30.4), (24, 29.6), (27.6, 29.8))], YEL[1])
    face(s, 28, 21, DET_R, I=YEL[0])
    return s.render()


def talon(s, x, y, angs, L=5.5):
    s.part(ell(x, y, 3.0, 2.4), YEL[0], YEL[1])
    s.part([leaf(*pol(x, y, 1.6, a), L, 2.4, a, sharp=1.2) for a in angs], EO, ow=0)


def aguia3():
    s = eagle()
    lift = F(0, 2)
    # cauda em leque, para tras, pena a pena
    for a in (20, 56, 38):
        s.part(leaf(50, 54, 19, 7, a), RED[1], RED_DEEP)
        flame(s, *pol(50, 54, 14.5, a), 7, 4.4, a)
    # asa alta (atras) e asa baixa (a frente): pose de mergulho
    wing(s, (47, 33), (60, 10 + lift), 80, -20, 6, 16, 19, 9)
    wing(s, (37, 41), (21, 43 - lift), 105, 172, 5, 14, 16.5, 8.5)
    # pernas esticadas para a frente, garras separadas da cauda
    s.part(curve([(45, 57), (41, 63), (37, 67.5)], 3.4, 2.6), YEL[0], YEL[1])
    talon(s, 36, 69, (120, 165, 210, 40))
    s.part(curve([(39, 55), (33, 60), (28, 63)], 3.4, 2.6), YEL[0], YEL[1])
    talon(s, 26.5, 64, (115, 160, 205, 35))
    # calcoes de penas e corpo inclinado
    s.part([ell(39.3, 55.4, 5, 5.4), ell(46.2, 56.8, 5, 5.4)], RED[1], RED_DEEP)
    body = s.part(ell(42, 44, 10.5, 14.5, -18), RED[0], RED[1], RED[2])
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
    face(s, 20, 24, ['D'], D=YEL[1])
    face(s, 24, 21, EYE3, I=YEL[0])
    return s.render()
