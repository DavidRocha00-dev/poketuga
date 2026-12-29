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
# olho de la em vistas a tres quartos (mais estreito)
LOOK4 = ['.KK.', 'KIWK', 'KIWK', '.KK.']
FAR_DET = ['KK..', '..KK'] + LOOK4
FAR3 = ['KK...', 'KWKK.', 'KWIKK', '.KKK.']
# focinhos
BEAK3 = ['...KKK...', '..KYYYK..', '.KYYYYYK.', 'KYYYYYYYK', 'KYDYYYDYK', 'KYYYYYYYK', 'KKYYYYYKK', 'KMKYYYKMK',
         'KMMKYKMMK', 'KMMMKMMMK', 'KMTTTTTMK', '.KDDDDDK.', '..KKKKK..']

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


def bird_foot(s, x, y, angs, L=4.6, claw=1.5, W=2.4):
    """Pe de ave: dedos amarelos pontiagudos em leque, com a ponta clara (garra)."""
    m = s.part([ell(x, y, 2.2, 1.9)] + [leaf(x, y, L, W, a, sharp=1.0) for a in angs], YEL[0], YEL[1])
    s.inside(m, [ell(*pol(x, y, L - claw * 0.55, a), claw, claw) for a in angs], ECR[0])


def wing(s, shoulder, wrist, a0, a1, n, L0, L1, W, sharp=0.95, skew=0.85):
    """Asa de penas: primarias uma a uma com ponta em chama, secundarias, coberturas e braco."""
    sx, sy = shoulder
    wx, wy = wrist

    def at(t):
        return sx + (wx - sx) * t, sy + (wy - sy) * t, a0 + (a1 - a0) * t, L0 + (L1 - L0) * t

    for i in range(n):
        bx, by, ang, L = at(i / (n - 1))
        s.part(leaf(bx, by, L, W, ang, sharp=sharp, skew=skew), RED[1], RED_DEEP)
        x, y = pol(bx, by, L * 0.6, ang)
        s.part(leaf(x, y, L * 0.44, W * 0.72, ang, sharp=sharp, skew=skew), FLM[0], FLM[1], ow=0)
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
    # cauda com tufo e flor
    tp = F([(62, 47), (69.5, 44.5), (72, 36.5), (68, 28.5)], [(62, 47), (70.5, 45.5), (74, 38), (71, 29.5)])
    s.part(curve(tp, 3.0, 2.4), FUR[0], FUR[1], FUR[2])
    tx, ty = tp[-1]
    leaves(s, [(tx, ty + 1, 11, 6.5, -158), (tx, ty + 1, 11, 6.5, -48)], LEAF[0], LEAF[1], vein=LEAF[1])
    leaves(s, [(tx, ty + 1.5, 13, 7.5, -100)], LEAF[2], LEAF[0], vein=LEAF[0])
    flower(s, tx, ty + 1.5, 2.3)
    # pata traseira de la
    s.part([curve([(53.5, 57), (54, 64), (53, 68.5)], 5.8, 4.8), ell(52, 70.3, 4.8, 2.7)], FUR[1], FUR_DEEP)
    # tronco
    torso = s.part(ell(49, 49.5, 14, 10.5), FUR[0], FUR[1], FUR[2])
    s.inside(torso, [leaf(47, 40.5, 6.5, 2.5, 80), leaf(53, 41, 7, 2.5, 82), leaf(58.5, 43, 6, 2.4, 86)], LEAF[0])
    # pata traseira de ca: coxa, canela e pata
    hind = s.part([ell(57, 54.5, 8, 9), curve([(58.6, 60), (60.4, 64.5), (59.4, 69)], 6, 4.8), ell(58.4, 70.8, 5.6, 3)],
                  FUR[0], FUR[1], FUR[2])
    s.inside(hind, [leaf(60.5, 49.5, 6, 2.3, 100)], LEAF[0])
    toes(s, 58.2, 70.4, FUR_DEEP)
    # pata da frente direita: ombro, perna e pata
    s.part([ell(40, 55.5, 5.2, 6.6), curve([(40, 57), (40.2, 64.5), (40.2, 70)], 8.2, 6.6), ell(39.8, 72.2, 5.6, 3)],
           FUR[0], FUR[1], FUR[2])
    toes(s, 39.6, 71.8, FUR_DEEP)
    # peito virado para nos, com tufo claro
    chest = s.part(ell(32, 52.5, 10.5, 11.5), FUR[0], FUR[1], FUR[2])
    s.inside(chest, [ell(30, 40, 15, 12.5)], FUR[1])
    fluff = s.part([ell(34.2, 53.5, 4.2, 5), leaf(31.8, 56, 5.5, 3.2, 96), leaf(34.4, 57, 6, 3.2, 90),
                    leaf(37, 56, 5.5, 3.2, 84)], CRM[0], CRM[1], ow=0)
    s.inside(fluff, [ell(30, 41, 15, 12.5)], CRM[1])
    # pata da frente esquerda (a mais proxima)
    s.part([ell(25.5, 56, 5.6, 7), curve([(25, 58), (24.2, 65.5), (23.6, 71)], 9, 7), ell(22.8, 73.2, 6, 3.2)],
           FUR[0], FUR[1], FUR[2])
    toes(s, 22.6, 72.8, FUR_DEEP)
    # juba: folhas grandes, uma a uma
    back = ring_specs(30, 34, 7, 13.5, 10.5, [-155, -110, -65, -20, 25, 70, 115, 160])
    leaves(s, back[::2], LEAF[0], LEAF[1], vein=LEAF[1])
    leaves(s, back[1::2], LEAF[0], LEAF[1], vein=LEAF[1])
    leaves(s, ring_specs(30, 36, 8, 9, 8, [35, 145, 90]), LEAF[2], LEAF[0], vein=LEAF[0])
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
    # cauda em chicote com tufo afiado
    tp = F([(66, 45), (72, 41), (74.5, 31), (70, 22)], [(66, 45), (72.5, 42), (75.5, 32.5), (71, 23)])
    s.part(curve(tp, 3.8, 2.6), FUR[0], FUR[1], FUR[2])
    tx, ty = tp[-1]
    leaves(s, [(tx, ty + 1, 12, 6, -165), (tx, ty + 1, 11, 6, -55)], LEAF[0], LEAF[1], vein=LEAF[1], sharp=1.25)
    leaves(s, [(tx, ty + 1.5, 15, 7, -100)], LEAF[2], LEAF[0], vein=LEAF[0], sharp=1.25)
    flower(s, tx, ty + 1.5, 2.4)
    # garupa, atras do peito
    rump = s.part(ell(57, 50, 12.5, 11.5), FUR[0], FUR[1], FUR[2])
    s.inside(rump, [leaf(55, 40, 7.5, 2.7, 80), leaf(61, 41, 7.5, 2.7, 84), leaf(66, 44.5, 6, 2.5, 92)], LEAF[0])
    # pata traseira de ca
    hind = s.part([ell(63.5, 56, 7.6, 9.6), curve([(65.5, 62), (67.5, 66.5), (66.5, 70)], 6.4, 5.2), ell(65.5, 72, 6.2, 3.1)],
                  FUR[0], FUR[1], FUR[2])
    s.inside(hind, [leaf(66.5, 50, 6.5, 2.4, 100)], LEAF[0])
    claws(s, [(61, 72.8), (63.6, 73.6), (66.2, 73.9)])
    # pata da frente direita: ombro, perna grossa, pata com garras
    s.part([ell(47.5, 57, 6.6, 8.6), curve([(48, 59), (49.8, 66.5), (50.4, 71.5)], 10, 8.2), ell(51.2, 73.6, 7.2, 3.3)],
           FUR[0], FUR[1], FUR[2])
    claws(s, [(47.4, 75), (50.4, 75.6), (53.4, 75.4)], ang=110)
    # peito largo, virado para nos
    chest = s.part(ell(36, 53.5, 14, 13.5), FUR[0], FUR[1], FUR[2])
    s.inside(chest, [ell(32, 42, 19, 15)], FUR[1])
    # pata da frente esquerda, com garras e pulseira de trepadeira
    s.part([ell(25, 57, 7, 9), curve([(24, 59), (21.4, 66.5), (20, 72)], 10.6, 8.6), ell(18.8, 74, 7.6, 3.4)],
           FUR[0], FUR[1], FUR[2])
    claws(s, [(13.6, 75), (16.6, 75.9), (19.6, 76.1)])
    s.part(curve([(16.2, 65.5), (21, 67.2), (26.2, 66)], 1.7), LEAF[0], LEAF[1])
    # juba afiada: madeixas grandes, espinhos, madeixas do peito e madeixas claras
    leaves(s, ring_specs(32, 30, 8, 20, 12, [-170, -132, -94, -56, -18, 20, 160]), LEAF[0], LEAF[1], vein=LEAF[1], sharp=1.25)
    s.part(ring(32, 30, 15, 14, 2.8, [-151, -113, -75, -37, 1], sharp=1.4), NOSE)
    leaves(s, [(22, 42, 15, 8.5, 112), (42, 42, 15, 8.5, 68), (32, 44, 17, 9, 90)], LEAF[0], LEAF[1], vein=LEAF[1], sharp=1.25)
    leaves(s, ring_specs(32, 30, 12, 12, 9, [-150, -30, 30, 150]), LEAF[2], LEAF[0], vein=LEAF[0], sharp=1.2)
    # cabeca de frente com orelhas
    head = s.part([ell(32, 30, 15.5, 13.5), leaf(22, 22.5, 10, 8, -122), leaf(42, 22.5, 10, 8, -58)],
                  FUR[0], FUR[1], FUR[2])
    s.part([leaf(22.4, 21.4, 6, 4.2, -120), leaf(41.6, 21.4, 6, 4.2, -60)], PINK, ow=0)
    s.inside(head, [leaf(32, 17.5, 6.5, 4, 90)], FUR[2])
    lines(s, [((28.5, 27), (30.5, 28.8), (32.5, 27))], FUR_DEEP)                    # sobrolho carregado
    lines(s, [((38.5, 31.5), (41.5, 32.8)), ((20.5, 32.8), (23.5, 31.5))], FUR[1])  # rugas de rosnar
    face(s, 20, 24, EYE3L, I=AMBER)
    face(s, 34, 24, EYE3, I=AMBER)
    face(s, 23, 32, ROAR, N=NOSE, B=NOSE, C=CRM[0], c=CRM[1], M=MOUTH, P=PINK)
    # flores e coroa afiada
    flower(s, 48, 20.5, 2.9)
    flower(s, 14.5, 37, 2.9)
    leaves(s, [(30, 18.5, 8, 4.2, -125 + F(0, -5)), (34, 18.5, 8, 4.2, -55 + F(0, 5))], LEAF[2], LEAF[0], sharp=1.25)
    leaves(s, [(32, 19, 12, 5, -90)], LEAF[0], LEAF[1], sharp=1.25)
    return s.render()


# =====================================================================
# DRAGAO
# =====================================================================
def dragao1():
    s = dragon()
    # cauda com barbatana afiada
    T = F((68.5, 48.5), (70, 48))
    leaves(s, [(T[0], T[1] + 0.5, 8, 5.5, -50), (T[0], T[1] + 0.5, 9.5, 6, -112)], FIN[0], FIN[1], sharp=1.1)
    s.part(curve([(55, 60), (63, 65), (70, 59), T], 5.6, 2.2), BLU[0], BLU[1], BLU[2])
    # espinhos do dorso e asinha (bate no frame 2)
    leaves(s, [(55.5, 51.5, 5.5, 4, -50), (50, 48.5, 6.5, 4.6, -62), (44.5, 48, 6.5, 4.6, -72)], FIN[0], FIN[1], sharp=1.1)
    # pata traseira de la
    s.part([ell(46, 63.5, 3.6, 6), ell(45.5, 69.2, 4.6, 2.6)], BLU[1], BLU_DEEP)
    # tronco
    torso = s.part(ell(46, 56, 12, 9.5), BLU[0], BLU[1], BLU[2])
    scales(s, torso, [(47, 50.5), (52, 51.5), (56, 55)], BLU[1])
    # pata traseira de ca: coxa e pe
    s.part([ell(52.5, 59.5, 6.6, 7.2), ell(53, 69.6, 5.4, 2.8)], BLU[0], BLU[1], BLU[2])
    toes(s, 52.8, 69.3, BLU_DEEP)
    # pata da frente direita
    s.part([curve([(38.5, 57), (38.8, 64), (39, 69)], 6.8, 6), ell(38.4, 70.8, 5, 2.8)], BLU[0], BLU[1], BLU[2])
    toes(s, 38.2, 70.5, BLU_DEEP)
    # peito virado para nos, com placas
    chest = s.part(ell(32.5, 55, 9, 9.5), BLU[0], BLU[1], BLU[2])
    s.inside(chest, [ell(30, 40.5, 14.5, 12.5)], BLU[1])
    belly = s.part(ell(31, 56.5, 6, 7.5), BEL[0], BEL[1], ow=0)
    s.inside(belly, [ell(30, 41, 14.5, 12.5)], BEL[1])
    lines(s, [((26, 54.5), (36, 54.5)), ((25.5, 58.5), (36.5, 58.5)), ((26.5, 62.5), (35.5, 62.5))], BEL[1])
    # pata da frente esquerda (a mais proxima)
    s.part([curve([(27, 58), (26, 64.5), (25.4, 69.5)], 7, 6.2), ell(24.6, 71.2, 5.2, 2.9)], BLU[0], BLU[1], BLU[2])
    toes(s, 24.4, 70.9, BLU_DEEP)
    # folhos afiados atras da cabeca, chifres de bebe
    fa = F(0, -7)
    leaves(s, [(39.5, 39.5, 8, 5, 24 + fa), (41, 35.5, 10, 5.5, -2 + fa), (40, 31, 11, 6, -28 + fa)], FIN[0], FIN[1], sharp=1.15)
    s.part(leaf(17.5, 37, 5.5, 4.2, -168, sharp=1.1), FIN[0], FIN[1])
    s.part([ell(25.5, 23.5, 2.2, 3.4, -18), ell(36.5, 22.5, 2.3, 3.6, 12)], HORN[0], HORN[1])
    # cabeca grande virada para nos, focinho curto
    head = s.part([ell(30, 35.5, 14.5, 12.5), ell(21.5, 42, 8, 5.6)], BLU[0], BLU[1], BLU[2])
    s.inside(head, [ell(27.5, 28, 2.1, 2.3), poly([(25.6, 27.4), (29.4, 27.4), (27.5, 23.4)])], BEL[0])
    face(s, 17, 40, ['K...K'])
    lines(s, [((15.5, 44.8), (20, 46.6), (26.5, 46))], DO)
    s.part(poly([(18.6, 45.6), (21.4, 46.4), (19.9, 49.4)]), WHITE, outline=DO)
    s.part(ell(34.5, 43, 2.6, 1.4), PINK, ow=0)
    face(s, 39, 38, ['..L', '...', 'L..'], L=BLU[2])
    face(s, 19, 31, CUTE_L, I=DYEL)
    face(s, 31, 30, CUTE_R, I=DYEL)
    return s.render()


def dragao2():
    s = dragon()
    d = F(0, -2.5)
    # asa de la (mais escura)
    bat_wing(s, (40, 44), (41, 17 + d * 0.4), [(51, 8 + d), (56, 20 + d), (53, 33 + d * 0.6)], (48, 42),
             FIN[1], FIN_DEEP, BLU[1], BLU_DEEP, bone=FIN_DEEP)
    # cauda com barbatana afiada
    T = (73.5, 44)
    leaves(s, [(T[0], T[1] + 0.5, 8, 5.5, -170), (T[0], T[1] + 0.5, 9, 6, -60), (T[0], T[1] + 0.5, 11, 6.5, -115)],
           FIN[0], FIN[1], sharp=1.15)
    tail = s.part(curve([(59, 55), (68, 63), (76, 57), T], 6.5, 2.2), BLU[0], BLU[1], BLU[2])
    scales(s, tail, [(65.5, 60.5), (70, 61), (74, 56.5)], BLU[1])
    # espinhos do dorso
    leaves(s, [(58.5, 46.5, 6.5, 4.2, -52), (53, 43.5, 7.5, 4.6, -65), (47, 43, 7.5, 4.6, -75)], FIN[0], FIN[1], sharp=1.15)
    # asa de ca, com tres dedos
    bat_wing(s, (47, 45), (57, 22 + d * 0.4), [(74, 17 + d), (76.5, 30 + d), (69, 40 + d * 0.6)], (57, 48),
             FIN[0], FIN[1], BLU[0], BLU[1], BLU[2])
    s.part(leaf(57, 21.5 + d * 0.4, 4.6, 2.4, -110, sharp=1.2), HORN[0])
    # pata traseira de la
    s.part([curve([(52.5, 59), (53, 65.5), (52, 69.5)], 5.8, 4.8), ell(51, 71.2, 4.8, 2.6)], BLU[1], BLU_DEEP)
    # tronco
    torso = s.part(ell(48, 53, 13, 10.5), BLU[0], BLU[1], BLU[2])
    scales(s, torso, [(49, 46.5), (54, 47.5), (58, 51), (52, 50.5)], BLU[1])
    # pata traseira de ca: coxa, canela e pe com garras
    s.part([ell(56, 57.5, 7.6, 8.6), curve([(57.5, 62.5), (59.2, 66.5), (58, 70)], 5.8, 4.8), ell(57, 71.6, 5.8, 2.9)],
           BLU[0], BLU[1], BLU[2])
    claws(s, [(52.4, 72.4), (54.8, 73.2), (57.2, 73.5)], color=HORN[0], L=2.8)
    # pata da frente direita
    s.part([ell(41, 55.5, 5, 6.5), curve([(41, 57), (41.5, 65), (41.6, 70.5)], 7.4, 6.2), ell(41, 72.4, 5.4, 2.9)],
           BLU[0], BLU[1], BLU[2])
    claws(s, [(36.6, 73.2), (39, 74), (41.4, 74.3)], color=HORN[0], L=2.8)
    # peito e pescoco, com placas ate ao queixo
    chest = s.part([ell(33.5, 53, 10, 11), curve([(34, 46), (31, 40), (29, 34)], 12, 10)], BLU[0], BLU[1], BLU[2])
    s.inside(chest, [ell(27, 32, 12, 10)], BLU[1])
    belly = s.part([ell(31.5, 55, 6.4, 8.6), curve([(31.5, 47), (28.5, 41), (26, 36.5)], 5.5, 4.4)], BEL[0], BEL[1], ow=0)
    s.inside(belly, [ell(25.5, 33, 12, 9)], BEL[1])
    lines(s, [((26, 52.5), (37, 52.5)), ((25.5, 56.5), (37.5, 56.5)), ((26.5, 60.5), (36.5, 60.5)),
              ((27.5, 46.8), (34, 45.6)), ((25.6, 42), (31.6, 40.4))], BEL[1])
    # pata da frente esquerda (a mais proxima)
    s.part([ell(26.5, 56, 5.4, 7), curve([(26, 58), (24.8, 65.5), (24, 71)], 8, 6.6), ell(23, 73, 5.8, 3)],
           BLU[0], BLU[1], BLU[2])
    claws(s, [(18.4, 73.8), (20.8, 74.7), (23.2, 75)], color=HORN[0], L=2.8)
    # chifres e folhos afiados
    s.part([curve([(30, 20), (35, 14), (41, 11.5)], 2.6, 0.9), curve([(24.5, 19.5), (27.5, 13), (32.5, 9.5)], 2.6, 0.9)],
           HORN[0], HORN[1])
    leaves(s, [(36, 32.5, 9, 5, 26), (37, 28.5, 11, 5.5, 0), (36, 24, 12, 6, -25)], FIN[0], FIN[1], sharp=1.15)
    # cabeca virada para nos
    head = s.part([ell(27, 27.5, 11.5, 10), ell(17.5, 33, 8.4, 5.4)], BLU[0], BLU[1], BLU[2])
    s.inside(head, [ell(23.5, 21.3, 1.7, 1.8), poly([(22, 20.8), (25, 20.8), (23.5, 17.8)])], BEL[0])
    face(s, 12, 31, ['K..K'])
    lines(s, [((10.5, 35.6), (16, 37.4), (23, 36.2))], DO)
    s.part(poly([(13.6, 36.4), (16.2, 37.2), (14.8, 39.8)]), WHITE, outline=DO)
    face(s, 16, 22, FAR_DET, I=DYEL)
    face(s, 27, 21, DET_R, I=DYEL)
    return s.render()


def dragao3():
    s = dragon()
    d = F(0, 3)
    # asa esquerda, aberta por tras da cabeca
    bat_wing(s, (37, 42), (26, 12 + d * 0.3), [(8, 5 + d), (3, 18 + d), (8, 30 + d * 0.6)], (22, 38),
             FIN[0], FIN[1], BLU[1], BLU_DEEP)
    s.part(leaf(26, 11.5 + d * 0.3, 5.5, 2.6, -75, sharp=1.25), HORN[0])
    # cauda com lamina e espinhos
    T = (74, 50.5)
    leaves(s, [(T[0], T[1], 7.5, 5, -170), (T[0], T[1], 7, 5.5, -62), (T[0], T[1], 10.5, 6.5, -112)], FIN[0], FIN[1], sharp=1.25)
    leaves(s, [(69.5, 62.5, 5.5, 3.4, -65), (74.5, 57.5, 5, 3.4, -25)], FIN[0], FIN[1], sharp=1.25)
    tail = s.part(curve([(64, 56), (71.5, 65.5), (76, 58.5), T], 7, 2.4), BLU[0], BLU[1], BLU[2])
    scales(s, tail, [(68.5, 62), (72.5, 62), (74.5, 57.5)], BLU[1])
    # espinhos do dorso
    leaves(s, [(61, 41.5, 8, 4.6, -62), (56, 40, 9, 5, -75)], FIN[0], FIN[1], sharp=1.25)
    # asa direita, bem aberta
    bat_wing(s, (51, 42), (61, 13 + d * 0.3), [(76, 5 + d), (76.5, 19 + d), (71.5, 31 + d * 0.6)], (61, 42),
             FIN[0], FIN[1], BLU[0], BLU[1], BLU[2])
    s.part(leaf(61, 12.5 + d * 0.3, 5.5, 2.6, -105, sharp=1.25), HORN[0])
    # garupa
    rump = s.part(ell(59, 52, 11, 10.5), BLU[0], BLU[1], BLU[2])
    scales(s, rump, [(60, 45.5), (65, 47.5), (62.5, 50.5)], BLU[1])
    # pata traseira de ca
    s.part([ell(64.5, 57.5, 7.4, 9.2), curve([(66.5, 63), (68.2, 67), (67.4, 70.5)], 6.2, 5), ell(66.5, 72.4, 6.2, 3)],
           BLU[0], BLU[1], BLU[2])
    claws(s, [(62, 73.4), (64.6, 74.2), (67.2, 74.5)], color=HORN[0], L=3.4, W=2.1)
    # pata da frente direita, com espinho no cotovelo
    s.part(leaf(56.5, 60.5, 7, 3.6, -22, sharp=1.25), FIN[0], FIN[1])
    s.part([ell(52.5, 56, 6, 8), curve([(53, 58), (55, 66), (55.5, 71)], 9, 7.4), ell(56.5, 73.2, 6.8, 3.2)],
           BLU[0], BLU[1], BLU[2])
    claws(s, [(52.6, 74.6), (55.6, 75.2), (58.6, 75)], color=HORN[0], L=3.6, W=2.2, ang=110)
    # peito e pescoco grosso, com placas ate ao queixo
    chest = s.part([ell(42, 53, 12.5, 13), curve([(42, 44), (40, 37), (37, 30)], 15, 12)], BLU[0], BLU[1], BLU[2])
    s.inside(chest, [ell(32, 27.5, 14, 11)], BLU[1])
    belly = s.part([ell(41, 55, 8, 10.5), curve([(40.5, 46), (38, 39), (35, 33.5)], 7, 5.5)], BEL[0], BEL[1], ow=0)
    s.inside(belly, [ell(31, 28.5, 14, 10.5)], BEL[1])
    lines(s, [((34, 50.5), (48.5, 50.5)), ((33.5, 54.5), (49, 54.5)), ((34, 58.5), (48.5, 58.5)), ((35.5, 62.5), (47, 62.5)),
              ((36, 45.6), (44, 44.4)), ((34.5, 41), (41.5, 39.4)), ((33, 36.6), (39, 35))], BEL[1])
    # pata da frente esquerda, com espinho no cotovelo
    s.part(leaf(26.5, 61, 7, 3.6, -158, sharp=1.25), FIN[0], FIN[1])
    s.part([ell(31, 57, 6.4, 8.4), curve([(30, 59), (27, 66.5), (25.5, 71.5)], 9.6, 7.8), ell(24, 73.6, 7.2, 3.3)],
           BLU[0], BLU[1], BLU[2])
    claws(s, [(19, 74.4), (21.8, 75.3), (24.6, 75.6)], color=HORN[0], L=3.6, W=2.2)
    # chifres longos e afiados
    s.part([curve([(38, 13.5), (45, 8.5), (53, 8.5)], 3.2, 0.8), curve([(34, 11.5), (39, 5.5), (46, 2.5)], 3.2, 0.8)],
           HORN[0], HORN[1])
    # barbatanas afiadas da cara
    leaves(s, [(40, 28, 11, 6, 40), (40, 19, 11, 5.5, -22), (41, 23.5, 14, 7, 8)], FIN[0], FIN[1], sharp=1.25)
    # boca aberta a rugir: interior, maxilar de baixo, cabeca com focinho comprido
    s.part(poly([(12.5, 25.5), (34, 28), (34, 31.5), (19, 36.5), (14.5, 37)]), MOUTH)
    s.part(blob([(35, 29), (38, 32.5), (33, 36.5), (22, 40.5), (15.5, 39.5), (14, 36.5), (19, 35), (28, 32)]),
           BLU[0], BLU[1])
    head = s.part(blob([(10.5, 22.5), (12.5, 19), (18, 17.5), (24, 14), (31, 11), (39, 13), (43, 20), (41, 27),
                        (34, 29.5), (26, 27.5), (17, 27), (12, 26)]), BLU[0], BLU[1], BLU[2])
    s.inside(head, [ell(35.5, 15.2, 1.7, 1.7), poly([(33.9, 14.8), (37.1, 14.8), (35.5, 12.2)])], BEL[0])
    for x, y in ((13, 27), (17, 28), (21, 28), (25, 28), (29, 29)):
        face(s, x, y, ['WW', 'WW', '.W'])
    for x, y in ((16, 34), (20, 33), (24, 32)):
        face(s, x, y, ['W.', 'WW'])
    face(s, 13, 21, ['K'])
    face(s, 20, 16, FAR3, I=DYEL)
    face(s, 28, 16, EYE3, I=DYEL)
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
        s.part(ell(x, 71, 4.2, 2.2), YEL[0], YEL[1], sd=(0.7, 0.9))
        toes(s, x, 70.6, YEL[1], h=1.6)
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
    # cauda em leque, atras das patas
    for a in (58, 122, 90):
        s.part(leaf(40.5, 60, 15, 6, a, sharp=1.0), RED[1], RED_DEEP)
        flame(s, *pol(40.5, 60, 11.5, a), 6, 3.8, a)
    # asas semiabertas dos dois lados
    wing(s, (47, 39), (60, 26 + lift), 100, 52, 5, 13, 18, 8)
    wing(s, (34, 39), (21, 26 + lift), 80, 128, 5, 13, 18, 8)
    # pernas e pes definidos, com dedos e garras
    for x0, fx, angs in ((36.5, 35, (150, 105, 60)), (44.5, 46, (120, 75, 30))):
        s.part(curve([(x0, 61), ((x0 + fx) / 2, 65.5), (fx, 69)], 3.2, 2.6), YEL[0], YEL[1])
        bird_foot(s, fx, 69.6, angs)
    # calcoes de penas e corpo
    s.part([ell(36.5, 61, 5, 5.6), ell(44.5, 61, 5, 5.6)], RED[1], RED_DEEP)
    body = s.part(ell(40.5, 48.5, 11.5, 15), RED[0], RED[1], RED[2])
    s.inside(body, [ell(39, 31.5, 12, 10)], RED[1])
    belly = s.part([ell(40, 51, 7, 10), leaf(36, 43.5, 5.5, 3.4, -105), leaf(40, 42, 6, 3.4, -90),
                    leaf(44, 43.2, 5.5, 3.4, -75)], ECR[0], ECR[1], ow=0)
    s.inside(belly, [ell(39, 32.5, 12, 9.5)], ECR[1])
    lines(s, [((35.6, 47.5), (37, 48.9), (38.4, 47.5)), ((41.6, 47.5), (43, 48.9), (44.4, 47.5)),
              ((38.6, 51.5), (40, 52.9), (41.4, 51.5)), ((35.8, 55.5), (37.2, 56.9), (38.6, 55.5)),
              ((41.8, 55.5), (43.2, 56.9), (44.6, 55.5))], ECR[1])
    # crista de chama
    crest(s, 39, 18.5, [(-5, 1, 8.5, 4.6, -122), (5, 1, 8.5, 4.6, -58), (0, 0, 13, 6.5, -90)])
    # cabeca de frente, com tufos, riscas de falcao e bico adunco
    head = s.part([ell(39, 27, 11, 10), leaf(28.5, 31, 4.5, 3.6, 170), leaf(49.5, 31, 4.5, 3.6, 10)],
                  RED[0], RED[1], RED[2])
    s.part(ell(38, 30.5, 7.5, 5.4), ECR[0], ECR[1], ow=0, sd=(1.0, 1.2))
    s.inside(head, [leaf(45, 28, 7, 2.4, 80), leaf(31, 28, 7, 2.4, 100)], RED_DEEP)
    s.part(poly([(34.5, 27.5), (41.5, 27.5), (41.2, 31.5), (37.6, 37), (35.4, 35), (34.2, 31)]), YEL[0], YEL[1],
           sd=(1.2, 1.6))
    lines(s, [((35, 32.6), (38, 33.5), (40.8, 32))], FLM[1])
    face(s, 36, 29, ['D..D'], D=YEL[1])
    face(s, 29, 21, DET_L, I=YEL[0])
    face(s, 42, 21, DET_R, I=YEL[0])
    return s.render()


def aguia3():
    s = eagle()
    lift = F(0, 2)
    # cauda em leque
    for a in (52, 128, 71, 109, 90):
        s.part(leaf(40.5, 55, 16, 6.6, a, sharp=1.1), RED[1], RED_DEEP)
        flame(s, *pol(40.5, 55, 11.5, a), 7, 4.2, a)
    # asas abertas e altas, penas afiadas
    wing(s, (47, 37), (59, 13 + lift), 84, -26, 7, 16, 20, 9, sharp=1.15, skew=0.6)
    wing(s, (34, 37), (22, 13 + lift), 96, 206, 7, 16, 20, 9, sharp=1.15, skew=0.6)
    # pernas esticadas e garras abertas
    s.part(curve([(45.5, 58), (48.5, 63.5), (50, 67.5)], 3.6, 3.0), YEL[0], YEL[1])
    bird_foot(s, 50.5, 68.5, (130, 85, 40), L=7.5, claw=2.0, W=3.2)
    s.part(curve([(35.5, 58), (32.5, 63.5), (31, 67.5)], 3.6, 3.0), YEL[0], YEL[1])
    bird_foot(s, 30.5, 68.5, (50, 95, 140), L=7.5, claw=2.0, W=3.2)
    # calcoes de penas e corpo
    s.part([ell(36, 56.5, 5.4, 6), ell(45, 56.5, 5.4, 6)], RED[1], RED_DEEP)
    body = s.part(ell(40.5, 45, 11, 14.5), RED[0], RED[1], RED[2])
    s.inside(body, [ell(39, 30.5, 12, 10)], RED[1])
    belly = s.part([ell(40, 47.5, 6.6, 10), leaf(36.4, 40, 5.5, 3.4, -105), leaf(40, 38.6, 6, 3.4, -90),
                    leaf(43.6, 39.8, 5.5, 3.4, -75)], ECR[0], ECR[1], ow=0)
    s.inside(belly, [ell(39, 31, 12, 9.5)], ECR[1])
    lines(s, [((35.8, 44.5), (37.2, 45.9), (38.6, 44.5)), ((41.4, 44.5), (42.8, 45.9), (44.2, 44.5)),
              ((38.6, 48.5), (40, 49.9), (41.4, 48.5)), ((36, 52.5), (37.4, 53.9), (38.8, 52.5)),
              ((41.2, 52.5), (42.6, 53.9), (44, 52.5))], ECR[1])
    # crista em labareda
    crest(s, 39, 18.5, [(-7, 2, 8, 4.6, -135), (7, 2, 8, 4.6, -45), (-3.5, 0.5, 11, 5.5, -108), (3.5, 0.5, 11, 5.5, -72),
                        (0, 0, 14, 7, -90)])
    # cabeca de frente, com tufos e riscas
    head = s.part([ell(39, 26, 10.5, 9.5), leaf(29, 29.5, 4.5, 3.6, 172), leaf(49, 29.5, 4.5, 3.6, 8)],
                  RED[0], RED[1], RED[2])
    s.part(ell(38.5, 29, 6.8, 4.6), ECR[0], ECR[1], ow=0, sd=(1.0, 1.2))
    s.inside(head, [leaf(44.8, 26.5, 7, 2.4, 78), leaf(32.2, 26.5, 7, 2.4, 102)], RED_DEEP)
    # bico adunco aberto a gritar
    face(s, 34, 23, BEAK3, Y=YEL[0], D=YEL[1], M=RED_DEEP, T=RED[2])
    face(s, 29, 20, EYE3L, I=YEL[0])
    face(s, 41, 20, EYE3, I=YEL[0])
    return s.render()
