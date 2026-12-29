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

OPS = {
    'cao1': [('s', 22, 38, [
        ".FFFFFFFFFFFFFFFFFFF",
        "FKKKFFFFFFFFFKKKKKFF",
        "KWWKKFFFFFFFKWWKKKKF",
        "KWKKKFFFFFFFKWWKKKKF",
        "KKKKKFFFFFFFKKKKKKKF",
        "KKKMKFFFFFFFKKKKMMKF",
        "KMMMKFFFFFFFKKMMMMKF",
        "FKKKFMMMMMMFFKKKKKFF",
        "FFFMMKWKKMMMFFFFFFFF",
        "FFFMMKKKKMMMFFFFFFFF",
        "FFFMMMMKMMMMFFFFFFFF",
        "FFFMKMMKMMKMFFFFFFFF",
        "FFFFMKKPPKKMFFFFFFFF",
        "FFFFFFFPPPFFFFFFFFF."], CAO1)],
    'cao2': [('free', 2),
             ('map', 8, 21, 25, 34, [(92, 67, 46), (112, 83, 59)], (160, 118, 71)),
             ('s', 11, 14, [
                 ".BBBB",
                 "FKKKF",
                 "KWKAK",
                 "KAKAK",
                 "FKKKF",
                 "FFFFF",
                 "FFFFF"], CAO2),
             ('s', 18, 14, [
                 "FBBBBBBF",
                 "FFKKKKFF",
                 "FKWKKAKF",
                 "FKAKKAKF",
                 "FKAAAAKF",
                 "FFKKKKFF",
                 "FFFFFFFF"], CAO2),
             ('s', 8, 22, [
                 "..KKKKK........",
                 ".KKWKKKK.......",
                 ".KKKKKKK.......",
                 "..KKKKK........",
                 "....K..........",
                 "....K.........K",
                 ".K..K........K.",
                 "..KK.KKKKKKKK.."], CAO2)],
    'lince1': [('s', 25, 44, [
        "FKKKFF",
        "KGGGKF",
        "KWKGKF",
        "KKKGKF",
        "KGGGKF",
        "FKKKFF",
        "FFFFFF"], LIN1),
               ('s', 37, 44, [
                   "FFKKKFF",
                   "FKGGGKF",
                   "KGWKKGK",
                   "KGKKKGK",
                   "KGGKKGK",
                   "FKGGGKF",
                   "FFKKKFF",
                   "FFFFFFF"], LIN1)],
    'lince2': [('s', 12, 28, [
        "KKK..",
        "KWGKK",
        "KGKGK",
        ".KGGK",
        "..KKK"], LIN2),
               ('s', 22, 28, [
                   "...KKK",
                   ".KKWGK",
                   "KGKGGK",
                   "KGGGK.",
                   "KKKK.."], LIN2)],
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
