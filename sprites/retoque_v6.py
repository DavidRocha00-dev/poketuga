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

OPS = {
    'cao1': [('free', 1), ('map', *ALL, [(255, 218, 135)], (210, 164, 116)),
             ('s', 27, 34, [
                 "mKKKKmm",
                 "KOOOOKm",
                 "KWWKOOK",
                 "KWKKOWK",
                 "KOKKOWK",
                 "KOOOOKm",
                 "mKKKKmm"], D1),
             ('s', 17, 33, [
                 ".KK.",
                 "KWOK",
                 "KKOK",
                 "KKOK",
                 "KOOK",
                 ".KK."], D1),
             ('s', 20, 39, ["W"], D1)],
    'cao2': [('free', 1), ('map', *ALL, [(255, 207, 101)], (204, 170, 117)),
             ('s', 11, 10, [
                 ".KKKKK",
                 "KWYKYK",
                 "KYYKYK",
                 ".KKKK."], D2),
             ('s', 3, 14, [
                 "KWKK",
                 "KKKK",
                 "KKK."], D2),
             ('s', 3, 19, [
                 "K........K",
                 ".KKKKKKKK."], D2)],
    'lince1': [('map', *ALL, [(255, 195, 72)], (214, 144, 72)),
               ('s', 20, 37, [
        ".KK.",
        "KWGK",
        "KKGK",
        "KKGK",
        "KGGK",
        "KGGK",
        ".KK."], M1),
               ('s', 28, 39, [
                   "..KKK..",
                   ".KGGGK.",
                   "KGWKKGK",
                   "KGKKKGK",
                   "KGGKKGK",
                   ".KGGGK.",
                   "..KKK.."], M1)],
    'lince2': [('free', 1),
               ('s', 13, 21, [
                   "KKKKKK",
                   "KWGKGK",
                   "KGGKGK",
                   ".KKKK."], M2),
               ('s', 8, 22, [
                   "KKK",
                   "KGK",
                   ".K."], M2)],
}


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
        elif op[0] == 's':
            _, x0, y0, rows, leg = op
            a = im.copy().load()
            for j, row in enumerate(rows):
                for i, ch in enumerate(row):
                    x, y = x0 + i, y0 + j
                    if ch == '.' or not (0 <= x < w and 0 <= y < h) or not a[x, y][3]:
                        continue
                    if ch == 'F' and any(not (0 <= u < w and 0 <= v < h) or not a[u, v][3] for u, v in ((x - 1, y), (x + 1, y), (x, y - 1), (x, y + 1))):
                        continue
                    px[x, y] = leg[ch] + (255,)
