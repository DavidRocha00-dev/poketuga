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

OPS = {
    'cao1': [('free', 2),
             ('map', 22, 36, 36, 48, [(60, 37, 33), (74, 58, 56), (108, 104, 106), (132, 102, 81)], (94, 74, 71)),
             ('s', 22, 38, [
                 "KKKm",
                 "KWOK",
                 "KKOK",
                 "KOOK",
                 "mKKm"], C1),
             ('s', 28, 38, [
                 "mKKKKm",
                 "KWWOOK",
                 "KWKKOK",
                 "KOKKOK",
                 "KOOOOK",
                 "mKKKKm"], C1),
             ('s', 22, 44, [
                 "WKK..",
                 "KKK..",
                 ".....",
                 "KPPK.",
                 ".PP.."], C1)],
    'cao2': [('free', 2),
             ('map', 4, 9, 27, 22, [(88, 79, 71), (113, 97, 77), (138, 131, 118)], (78, 70, 62)),
             ('s', 12, 12, [
                 "KKKKKK",
                 "KWAKAK",
                 "KAAKAK",
                 ".KKKK."], C2),
             ('s', 3, 18, [
                 "KWKK......",
                 "KKKK......",
                 "KKKK......",
                 "..........",
                 ".KKKKKKKKK"], C2)],
    'lince1': [('free', 1),
               ('map', 22, 36, 40, 47, [(170, 117, 63), (194, 134, 74)], (214, 147, 77)),
               ('s', 22, 41, [
                   "FKKF",
                   "KWGK",
                   "KKGK",
                   "KGGK",
                   "FKKF"], L1),
               ('s', 30, 40, [
                   "FFKKKFF",
                   "FKGGGKF",
                   "KGWKKGK",
                   "KGKKKGK",
                   "KGGKKGK",
                   "FKGGGKF",
                   "FFKKKFF"], L1)],
    'lince2': [('map', *ALL, [(96, 60, 66)], (88, 48, 28)),
               ('map', 9, 16, 21, 20, [(153, 101, 62), (139, 86, 47), (180, 121, 71), (199, 148, 102), (120, 89, 79), (148, 117, 100), (88, 48, 28)], (204, 137, 78)),
               ('map', 8, 21, 21, 39, [(120, 89, 79), (148, 117, 100)], (223, 198, 169)),
               ('map', 8, 21, 21, 39, [(182, 152, 129), (199, 148, 102), (235, 185, 144), (153, 101, 62), (180, 121, 71)], (255, 229, 200)),
               ('s', 9, 17, [
                   ".KKKKKK",
                   "KWGKGGK",
                   ".KGKGK.",
                   "..KKK.."], L2),
               ('s', 7, 20, [
                   "NNFFF",
                   "WWWWF",
                   "KKKKW",
                   ".WWWW"], L2),
               ('s', 12, 25, ["K", "K", "K", "K", "K", "K"], L2),
               ('s', 17, 24, ["K", "K", "K", "K", "K", "K", "K", "K"], L2)],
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
