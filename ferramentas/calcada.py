"""Textura de calcada portuguesa (desenho e cores da imagem do Figma 10:2) para 32x32, 16 cores."""
from PIL import Image
BAS, BAS2 = (74, 75, 80), (56, 57, 64)          # basalto e sombra
CRE, CRE2, CIN = (234, 229, 218), (220, 213, 199), (191, 187, 180)   # calcario: claro, medio, cinza
PAL = [CRE, CRE2, CIN, BAS, BAS2]

def _h(x, y, s=0):
    v = (x * 73856093) ^ (y * 19349663) ^ (s * 83492791)
    return (v ^ (v >> 13)) * 1274126177 & 0xFFFF

def cell(n):
    """um losango num quadrado n x n (n = 16 ou 32); devolve indices da paleta."""
    k = n // 16                         # tamanho de cada pedra em pixeis
    g = [[0] * n for _ in range(n)]
    for y in range(n):
        for x in range(n):
            cx, cy = x // k, y // k     # pedra
            d = abs(cx - 7.5) + abs(cy - 7.5)
            h = _h(cx, cy, n)
            if d in (7, 8):   c = 3 if h % 5 else 4          # contorno do losango, 2 pedras
            elif d == 1:      c = 3                           # ponto central
            elif d <= 4:      c = 2 if h % 3 else 1           # miolo mais cinzento
            else:             c = 0 if h % 4 > 1 else (1 if h % 4 else 2)
            g[y][x] = c
    return g

def textura(variante):
    if variante == 'A':                 # periodo 16, pedras de 1 px
        c = cell(16)
        return [[c[y % 16][x % 16] for x in range(32)] for y in range(32)]
    return cell(32)                     # 'B': periodo 32, pedras de 2 px

def imagem(g, s=1):
    im = Image.new('RGB', (len(g[0]), len(g)))
    im.putdata([PAL[v] for r in g for v in r])
    return im.resize((im.width * s, im.height * s), Image.NEAREST) if s > 1 else im

if __name__ == '__main__':
    sh = Image.new('RGB', (2 * 330 + 10, 300), (40, 40, 40))
    for i, v in enumerate('AB'):
        t = imagem(textura(v))
        sh.paste(t.resize((256, 256), Image.NEAREST), (10 + i * 330, 10))
        til = Image.new('RGB', (64, 64))
        for a in range(2):
            for b in range(2): til.paste(t, (a * 32, b * 32))
        sh.paste(til, (270 + i * 330, 10)); t.save(f'calcada_{v}.png')
    sh.save('calcada_variantes.png')
