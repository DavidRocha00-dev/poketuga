from PIL import Image
"""Retoques a mao nas caras dos sprites gerados: carimbos ASCII pintados por cima do sprite ja convertido.
ops:  ('free', k)                      junta as k cores menos usadas as vizinhas (liberta lugares na paleta)
      ('map', x0, y0, x1, y1, [rgb..], rgb)   troca cores dentro de um retangulo
      ('s', x, y, [linhas], {letra: rgb})     carimbo; '.' nao mexe; a letra 'F' (limpar) nao pinta na borda da silhueta
As cores do carimbo sao usadas tal e qual: garantir que existem na paleta ou libertar lugares com 'free'."""
from collections import Counter

K1 = (70, 42, 20)
CAO1 = {'K': K1, 'W': (244, 243, 241), 'F': (224, 186, 122), 'M': (145, 112, 78), 'P': (255, 121, 127)}
K2, AMB = (48, 30, 20), (240, 168, 40)
CAO2 = {'K': K2, 'W': (240, 241, 245), 'F': (222, 177, 113), 'A': AMB, 'M': (160, 118, 71), 'B': (92, 67, 46)}
KL1 = (42, 39, 32)
LIN1 = {'K': KL1, 'W': (245, 233, 213), 'G': (113, 213, 21), 'g': (87, 142, 20), 'F': (208, 154, 91)}
KL2 = (44, 34, 25)
LIN2 = {'K': KL2, 'W': (237, 225, 210), 'G': (119, 218, 101), 'g': (84, 183, 83), 'F': (195, 137, 78)}

# --- ronda 3: desenhos antigos de C e D (aprovados no desenho), caras limpas a mao ---
C1 = {'K': (60, 37, 33), 'm': (94, 74, 71), 'W': (244, 242, 237), 'F': (210, 164, 117), 'O': (226, 130, 40), 'P': (255, 145, 155)}
C2 = {'K': (40, 30, 26), 'm': (78, 70, 62), 'W': (239, 232, 219), 'F': (205, 170, 119), 'A': (245, 180, 40)}
L1 = {'K': (41, 35, 28), 'W': (241, 219, 193), 'G': (120, 205, 60), 'F': (214, 147, 77), 'P': (255, 145, 136)}
L2 = {'K': (50, 32, 26), 'W': (255, 229, 200), 'G': (110, 205, 90), 'F': (204, 137, 78), 'N': (130, 66, 33)}
ALL = (0, 0, 79, 79)

# --- ronda 4: fontes em alta resolucao (hi/), cabecas maiores nas fases 2; so olhos/nariz a mao ---
D1 = {'K': (54, 41, 39), 'm': (86, 67, 65), 'W': (248, 245, 240), 'O': (200, 116, 48)}
D2 = {'K': (36, 28, 26), 'W': (236, 232, 221), 'Y': (255, 207, 101)}
M1 = {'K': (39, 35, 30), 'W': (239, 216, 190), 'G': (151, 212, 71)}
M2 = {'K': (38, 29, 26), 'W': (255, 238, 209), 'G': (130, 205, 70)}

# --- ronda 5: C e D novos de raiz (nos Figma 6:2..6:5); so reforco de olhos e presas nas fases 2 ---
E2 = {'K': (60, 58, 65), 'B': (33, 131, 231), 'L': (153, 199, 255), 'W': (224, 239, 250)}
N2 = {'K': (38, 39, 28), 'G': (41, 207, 24), 'W': (255, 224, 170)}

# --- ronda 6: lince novo com olhos dourados (cores Y/y postas por ACENTO em conv_all) ---
Q1 = {'K': (41, 30, 23), 'W': (252, 250, 245), 'R': (228, 36, 40), 'r': (150, 16, 28), 'F': (214, 157, 67)}
Q2 = {'K': (33, 34, 26), 'Y': (228, 36, 40), 'y': (150, 16, 28)}

# --- ronda 7: linha D nova (10:2 e 10:5); olhos num vermelho mais escuro, o lenco fica no vermelho vivo ---
G2 = {'W': (255, 228, 222), 'M': (255, 93, 83), 'D': (162, 15, 20)}

OPS = {
    'lince1': [('map', 26, 39, 49, 48, [(226, 30, 38), (184, 20, 30)], (162, 18, 26))],
    'lince2': [('map', 10, 32, 30, 40, [(249, 0, 4)], (162, 15, 20)),
               # gradiente esbranquicado de cima para baixo: branco-rosado -> rosa -> vermelho escuro
               ('s', 12, 36, [
                   "WW..",
                   "MM..",
                   ".D.D",
                   "..DD"], G2),
               ('s', 24, 33, [
                   ".....W",
                   "....W.",
                   "..W.M.",
                   ".MM...",
                   "DDD...",
                   ".DDD.."], G2)],
}


# --- formas regionais do lince (sk/dNfM.png): retoques de olhos pedidos pelo utilizador a 29/12 ---
_K2, _Y2 = (5, 16, 47), (250, 209, 35)
_K4, _B4 = (93, 34, 23), (116, 182, 219)
_R5 = (170, 22, 32)
_BR1, _BR2 = (89, 39, 23), (72, 41, 31)
_K6 = (37, 40, 31)
OPS.update({
    # noite fase 2: fenda preta no olho direito, espelho do esquerdo
    'd2f2': [('px', [(23, 31, _K2), (23, 32, _K2), (22, 32, _Y2)])],
    # seara fase 2: pupila escura ao centro do azul nos dois olhos
    'd4f2': [('px', [(17, 23, _K4), (17, 24, _K4), (24, 24, _B4), (25, 23, _K4), (25, 24, _K4)])],
})


# --- 29/12 00:40: Laranjal com branco a volta da iris vermelha; Vinha fase 2 com olhos simetricos e fenda de 2 pixeis ---
_L1 = {'B': (89, 39, 23), 'W': (249, 244, 228), 'R': (170, 22, 32), 'K': (58, 20, 16), 'F': (249, 225, 175)}
_L2 = {'B': (72, 41, 31), 'W': (250, 246, 236), 'R': (170, 22, 32)}
_V2 = {'K': (37, 40, 31), 'Y': (247, 211, 1)}
OPS.update({
    'd5f1': [('free', 2),
             ('s', 21, 39, [
                 "..BBB..",
                 ".BWWWB.",
                 "BWWRRWB",
                 "BWRRRWB",
                 "BWRKRWB",
                 "BWRRRWB",
                 "BWRRRWB",
                 ".BWWWB.",
                 "..BBB..",
                 ".FFFFF."], _L1),
             ('s', 35, 41, [
                 "..BBBB..",
                 ".BWWWWB.",
                 "BWWRRRWB",
                 "BWRRRRWB",
                 "BWRKKRWB",
                 "BWRKKRWB",
                 "BWRRRRWB",
                 "BWRRRRWB",
                 ".BWWWWB.",
                 "..BBBB.."], _L1)],
    'd5f2': [('free', 2),
             ('px', [(11, 33, _BR2), (14, 36, _BR2), (12, 39, _BR2)]),
             ('s', 11, 33, [
                 "BBBBB",
                 "BWRRB",
                 "BWRRB",
                 ".BBB."], _L2),
             ('s', 23, 33, [
                 "BBBBB",
                 "BRRWB",
                 "BRRWB",
                 ".BBB."], _L2),
             ('map', 11, 37, 16, 41, [(72, 41, 31), (97, 63, 60), (139, 58, 22)], (247, 227, 191)),
             ('map', 21, 37, 28, 41, [(72, 41, 31), (97, 63, 60), (139, 58, 22)], (247, 227, 191))],
    'd6f2': [('s', 10, 23, [
        "KKKKKK",
        "YYKKYY",
        "YYKKYY",
        ".YKKY.",
        ".KKKK."], _V2),
             ('s', 22, 23, [
                 "KKKKKK",
                 "YYKKYY",
                 "YYKKYY",
                 ".YKKY.",
                 ".KKKK."], _V2)],
})


# Conquistador fase 2 (16:3): testa limpa, coroa em amarelo vivo, olhos maiores e iguais dentro da mascara
_T7, _G7, _Y7, _K7 = (190, 132, 37), (246, 157, 0), (255, 216, 50), (28, 24, 28)
_Q7 = {'Y': _Y7, 'K': _K7}
OPS.update({
    'd7f2': [('free', 3),
             ('map', 10, 13, 31, 19, [_G7], _T7),
             ('map', 14, 7, 27, 12, [(66, 44, 33), (117, 77, 31)], _G7),
             ('map', 14, 7, 27, 12, [_T7, (198, 147, 86), (160, 105, 26), (248, 202, 150)], _Y7),
             ('map', 10, 21, 16, 24, [_G7, _Y7], _K7),
             ('map', 23, 21, 29, 24, [_G7, _Y7], _K7),
             ('s', 13, 21, [
                 "YYKY.",
                 "YYKYY",
                 ".YKYY"], _Q7),
             ('s', 22, 21, [
                 ".YKYY",
                 "YYKYY",
                 "YYKY."], _Q7)],
})


# Tormentas fase 2: risco no olho direito, espelho do esquerdo
OPS.update({'d8f2': [('px', [(27, 32, (126, 119, 33)), (27, 33, (126, 119, 33))])]})


# Conquistador fase 2: coroa larga POR CIMA das orelhas e lamina da cauda mais pontiaguda (pedido de 29/12 01:01)
_CR = {'K': _K7, 'Y': _Y7, 'G': _G7, 'R': (190, 30, 40)}
_CRK = {'K': _K7, 'Y': _Y7, 'G': _G7, 'R': (190, 30, 40), 'B': (5, 53, 178), 'W': (244, 222, 190)}
OPS.setdefault('d7f2', [])
OPS['d7f2'] += [
    # juba maior: espigoes creme a mais, para fora e para baixo (pedido de 29/12 01:12)
    ('mane', [[(33, 16), (43, 13), (37, 23)], [(35, 21), (45, 24), (36, 29)], [(34, 26), (43, 34), (32, 32)],
              [(9, 18), (0, 13), (5, 24)], [(6, 23), (0, 27), (6, 31)], [(8, 29), (0, 38), (12, 35)],
              [(12, 33), (12, 40), (18, 35)], [(24, 34), (29, 40), (31, 32)]], (244, 222, 190), _K7),
    # orelhas novas, mais compridas, por detras da coroa (pedido de 29/12 01:22)
    ('clear', 2, 0, 38, 12),
    ('poly', [(3, 14), (10, 14), (3, 0), (1, 0)], (190, 132, 37), _K7),
    ('poly', [(5, 13), (8, 13), (3, 5)], (244, 222, 190), (244, 222, 190)),
    ('poly', [(1, 0), (3, 0), (5, 5), (2, 5)], _K7, _K7),
    ('poly', [(37, 14), (30, 14), (37, 0), (39, 0)], (190, 132, 37), _K7),
    ('poly', [(35, 13), (32, 13), (37, 5)], (244, 222, 190), (244, 222, 190)),
    ('poly', [(39, 0), (37, 0), (35, 5), (38, 5)], _K7, _K7),
    # coroa real fechada, gerada no Figma como peca (no 19:2) e colada por cima da testa; evolucao da coroa de 3 pontas da fase 1
    ('paste', 'sk/coroa7.png', 7, 17, [_K7, _Y7, _G7, (160, 105, 26), (190, 30, 40), (120, 18, 30), (5, 53, 178), (244, 222, 190)], _K7),
    # lamina da cauda pontiaguda
    ('clear', 66, 0, 79, 26),
    ('poly', [(66, 26), (73, 26), (78, 15), (79, 2), (70, 14)], (124, 123, 120), _K7),
    ('line', [(68, 24), (71, 17), (75, 10), (78, 4)], (244, 222, 190)),
    ('line', [(69, 24), (72, 17), (75, 12)], (162, 158, 153)),
]


# Navegador fase 2 (18:2, gola de folhos): olhos dourados maiores e iguais, em espelho
_N9 = {'K': (30, 19, 13), 'Y': (255, 201, 44)}
OPS.update({'d9f2': [('s', 11, 24, [
    "KKKKKK",
    "KYYKYK",
    "KYYKYK",
    ".KYKYK",
    "..KKK."], _N9),
                     ('s', 21, 24, [
                         "KKKKKK",
                         "KYKYYK",
                         "KYKYYK",
                         "KYKYK.",
                         ".KKK.."], _N9)]})


OPS.pop('d7f2', None)    # Conquistador fase 2 = desenho 20:3 tal como veio do Figma, sem carimbos nem colagens (pedido de 29/12 01:28)


# Conquistador fase 2 novo (20:3) — pedido de 29/12 01:34: olhos angulosos e iguais (fenda nos dois), contorno entre a cara e a juba
_K7b, _Y7b = (30, 26, 41), (255, 204, 0)
_Q7b = {'Y': _Y7b, 'K': _K7b}
_CARA = [(205, 143, 41), (161, 108, 36), (122, 79, 32)]
_JUBA = [(246, 230, 186), (224, 203, 156), (195, 169, 120)]
OPS['d7f2'] = [
    ('contorno', 11, 22, 39, 34, _CARA, _JUBA, (83, 49, 26)),
    # olhos como vieram do desenho; so a fenda do olho esquerdo, em espelho da do direito (x 28 -> x 19)
    ('px', [(19, 25, _K7b), (19, 26, _K7b)]),
    # boca: como veio do desenho (pedido de 29/12 01:38: "volta a boca anterior")
]


# Moura Encantada fase 2: fundo dos olhos branco em vez de rosa-violeta (pedido de 29/12 01:42)
OPS['d10f2'] = [('map', 0, 0, 79, 79, [(227, 77, 236)], (255, 255, 255))]


# Moura Encantada fase 1: so a cor dos olhos passa de roxo a branco; o formato redondo fica como veio do desenho (pedido de 29/12 01:45)
OPS['d10f1'] = [('map', 0, 0, 79, 79, [(220, 34, 255)], (255, 255, 255))]


# Cao de agua, forma MEGA (ca3): olhos vermelho-escuros de furia em vez de azul-agua (pedido de 29/12 02:13)
OPS['ca3'] = [('map', 12, 33, 28, 37, [(40, 238, 252)], (170, 20, 28)),
              ('map', 12, 33, 28, 37, [(20, 202, 211), (39, 85, 136)], (112, 12, 22))]



# --- urso (rei fundador): 5 quinas em cruz nas fases 1 e 2 antigas (pedido: sempre 5 quinas) ---
_UB1, _UW1 = (27, 100, 203), (238, 229, 217)
_q1 = [(37, 56), (34, 59), (37, 59), (40, 59), (37, 62)]
OPS['urso1'] = [('map', 32, 55, 44, 63, [(27, 100, 203), (114, 94, 91)], _UW1),
                ('px', [(x + dx, y + dy, _UB1) for x, y in _q1 for dx in (0, 1) for dy in (0, 1)])]
_UB2, _UW2 = (11, 76, 180), (236, 227, 208)
_q2 = [(36, 35), (32, 39), (36, 39), (40, 39), (36, 43)]
OPS['urso2'] = [('map', 31, 35, 43, 45, [(11, 76, 180), (101, 100, 110), (72, 65, 73), (160, 160, 168)], _UW2),
                ('px', [(x + dx, y + dy, _UB2) for x, y in _q2 for dx in (0, 1, 2) for dy in (0, 1)] + [(x + 1, y + 2, _UB2) for x, y in _q2])]

OPS['urso2'] += [('px', [(31, 18, (236, 227, 208)), (33, 18, (39, 19, 15))])]   # olho: branco + iris laranja + pupila
OPS['urso3'] = [('px', [(36, 11, (255, 156, 36)), (36, 12, (255, 156, 36))])]       # olho: iris laranja ao lado do branco

# coroa na fase 2 do urso (agora fase final): liberta 1 cor (cinzento-escuro do contorno -> quase preto) e desenha a coroa entre as orelhas
_CK, _CY, _CO, _CR = (39, 19, 15), (255, 204, 51), (225, 134, 45), (217, 19, 0)
_COROA = ['.K.KK.K.',
          'KYKYYKYK',
          'KYYYYYOK',
          'KYYRRYOK',
          'KOOOOOOK',
          'KKKKKKKK']
OPS['urso2'] += [('map', 0, 0, 79, 79, [(54, 42, 46)], _CK),
                 ('S', 32, 2, _COROA, {'K': _CK, 'Y': _CY, 'O': _CO, 'R': _CR})]

OPS['urso2_v1'] = OPS.pop('urso2')   # retoques da fase 2 ANTIGA (quinas, olho, coroa); a fase 2 nova (7:2) ja traz tudo desenhado

# 29 dez 04:48: o utilizador fica com a fase 2 ANTIGA, SEM coroa; pede a pupila preta no olho.
# olho: branco a frente, pupila preta ao centro, iris laranja a volta (cima, atras e baixo)
OPS['urso2'] = OPS['urso2_v1'][:2] + [('px', [(31, 18, (236, 227, 208)), (32, 18, (39, 19, 15)), (33, 18, (225, 134, 45))])]

def _free(im, k):
    px = im.load()
    w, h = im.size
    c = Counter(px[x, y][:3] for y in range(h) for x in range(w) if px[x, y][3])
    order = [a for a, _ in sorted(c.items(), key=lambda t: t[1])]
    drop = order[:k]
    keep = [a for a in c if a not in drop]
    near = {d: min(keep, key=lambda q: sum((q[i] - d[i]) ** 2 for i in range(3))) for d in drop}
    for y in range(h):
        for x in range(w):
            p = px[x, y]
            if p[3] and p[:3] in near:
                px[x, y] = near[p[:3]] + (255,)


def retocar(im, n):
    px = im.load()
    w, h = im.size
    for op in OPS.get(n, []):
        if op[0] == 'free':
            _free(im, op[1])
        elif op[0] == 'map':
            _, x0, y0, x1, y1, src, dst = op
            for y in range(y0, y1 + 1):
                for x in range(x0, x1 + 1):
                    if px[x, y][3] and px[x, y][:3] in src:
                        px[x, y] = dst + (255,)
        elif op[0] == 'clear':
            _, x0, y0, x1, y1 = op
            for y in range(y0, y1 + 1):
                for x in range(x0, x1 + 1):
                    px[x, y] = (0, 0, 0, 0)
        elif op[0] == 'contorno':
            # linha de contorno na fronteira entre duas zonas de cor (ex.: cara e juba): pinta o pixel do lado 'de' que toca no lado 'para'
            _, x0, y0, x1, y1, de, para, cor = op
            antes = im.copy().load()
            for y in range(y0, y1 + 1):
                for x in range(x0, x1 + 1):
                    if antes[x, y][3] and antes[x, y][:3] in de:
                        if any(0 <= u < w and 0 <= v < h and antes[u, v][3] and antes[u, v][:3] in para
                               for u, v in ((x - 1, y), (x + 1, y), (x, y - 1), (x, y + 1))):
                            px[x, y] = cor + (255,)
        elif op[0] == 'paste':
            # cola uma peca (PNG com transparencia) com a base em (x, y_base), levando cada cor para a mais proxima da lista permitida
            _, path, x0, yb, allowed, *cont = op
            pc = Image.open(path).convert('RGBA')
            pw, ph = pc.size
            pp = pc.load()
            if cont:    # contorno por fora da peca, para nao comer os pormenores finos
                for j in range(-1, ph + 1):
                    for i in range(-1, pw + 1):
                        dentro = 0 <= i < pw and 0 <= j < ph and pp[i, j][3]
                        if dentro:
                            continue
                        if any(0 <= i + a < pw and 0 <= j + b < ph and pp[i + a, j + b][3] for a, b in ((1, 0), (-1, 0), (0, 1), (0, -1))):
                            x, y = x0 + i, yb - ph + 1 + j
                            if 0 <= x < w and 0 <= y < h:
                                px[x, y] = cont[0] + (255,)
            for j in range(ph):
                for i in range(pw):
                    c = pp[i, j]
                    x, y = x0 + i, yb - ph + 1 + j
                    if c[3] and 0 <= x < w and 0 <= y < h:
                        px[x, y] = min(allowed, key=lambda q: sum((q[t] - c[t]) ** 2 for t in range(3))) + (255,)
        elif op[0] == 'mane':
            # espigoes a mais numa juba: enche com a cor da juba e so contorna onde o espigao toca noutra coisa que nao a propria juba
            from PIL import ImageDraw
            _, polys, fill, line = op
            m = Image.new('L', im.size, 0)
            dm = ImageDraw.Draw(m)
            for p in polys:
                dm.polygon(p, fill=255)
            mp = m.load()
            claro = lambda c: c[3] and c[0] > 215 and c[1] > 190 and c[2] > 150
            antes = im.copy().load()
            for y in range(h):
                for x in range(w):
                    if mp[x, y]:
                        px[x, y] = fill + (255,)
            for y in range(h):
                for x in range(w):
                    if not mp[x, y]:
                        continue
                    for u, v in ((x - 1, y), (x + 1, y), (x, y - 1), (x, y + 1)):
                        if not (0 <= u < w and 0 <= v < h) or (not mp[u, v] and not claro(antes[u, v])):
                            px[x, y] = line + (255,)
                            break
        elif op[0] in ('poly', 'line'):
            from PIL import ImageDraw
            d = ImageDraw.Draw(im)
            if op[0] == 'poly':
                d.polygon(op[1], fill=op[2] + (255,), outline=op[3] + (255,))
            else:
                d.line(op[1], fill=op[2] + (255,))
            px = im.load()
        elif op[0] == 'px':
            for x, y, c in op[1]:
                if px[x, y][3]:
                    px[x, y] = c + (255,)
        elif op[0] in ('s', 'S'):
            _, x0, y0, rows, leg = op
            a = im.copy().load()
            for j, row in enumerate(rows):
                for i, ch in enumerate(row):
                    x, y = x0 + i, y0 + j
                    if ch == '.' or not (0 <= x < w and 0 <= y < h) or (op[0] == 's' and not a[x, y][3]):
                        continue
                    if ch == 'F' and any(not (0 <= u < w and 0 <= v < h) or not a[u, v][3] for u, v in ((x - 1, y), (x + 1, y), (x, y - 1), (x, y + 1))):
                        continue
                    px[x, y] = leg[ch] + (255,)
