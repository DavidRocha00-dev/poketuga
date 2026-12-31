"""Texturas proprias da Rota 3 (pacote novo, acrescentado ao fim): rocha da serra no lugar da vinha e metal branco no lugar do rebordo da calcada."""
def _h(a, b, s=0):
    v = (a * 73856093) ^ (b * 19349663) ^ (s * 83492791); return ((v ^ (v >> 13)) * 1274126177) & 0xFFFF
PAL_ROCHA = [(158, 146, 124), (142, 130, 110), (176, 164, 140), (194, 184, 160), (120, 108, 92), (98, 88, 76), (78, 70, 62), (210, 202, 180), (132, 138, 104), (112, 122, 86)] + [(0, 0, 0)] * 6
def rocha():
    """fraga de granito partida em blocos: cada bloco com luz em cima e a esquerda, sombra em baixo e fendas escuras. Repete a cada 32 pixeis."""
    n = 32; S = [(3, 4), (15, 2), (26, 6), (8, 12), (21, 13), (31, 16), (13, 21), (2, 25), (24, 24)]
    def perto(x, y):
        d = sorted((min(abs(x - a), n - abs(x - a)) ** 2 * .8 + min(abs(y - b), n - abs(y - b)) ** 2 * 1.35, k) for k, (a, b) in enumerate((p[0] % n, p[1] % n) for p in S)); return d
    dono = [[None] * n for _ in range(n)]; fenda = [[0] * n for _ in range(n)]
    for y in range(n):
        for x in range(n): d = perto(x, y); dono[y][x] = d[0][1]; fenda[y][x] = d[1][0] ** .5 - d[0][0] ** .5
    g = [[0] * n for _ in range(n)]
    for y in range(n):
        for x in range(n):
            k = dono[y][x]; base = (0, 0, 2, 1)[_h(k, 7, 3) % 4]; c = base
            if _h(x, y, 8) % 9 == 0: c = {0: 1, 1: 4, 2: 0}[base]
            if dono[(y + 1) % n][x] != k: c = 5
            elif dono[y][(x + 1) % n] != k: c = 4
            elif dono[(y + 2) % n][x] != k: c = 4
            elif dono[(y - 1) % n][x] != k: c = 7 if _h(x, y, 2) % 3 else 3
            elif dono[y][(x - 1) % n] != k or dono[(y - 2) % n][x] != k: c = 3
            if dono[(y + 1) % n][x] != k and dono[y][(x + 1) % n] != k: c = 6
            g[y][x] = c
    for i in range(6):                                            # manchas de musgo
        x, y = _h(i, 3, 4) % n, _h(i, 4, 4) % n
        for a, b in ((0, 0), (1, 0), (0, 1), (2, 0), (1, 1)):
            if g[(y + b) % n][(x + a) % n] in (0, 1, 2): g[(y + b) % n][(x + a) % n] = 8 if a else 9
    return g
PAL_METAL = [(246, 248, 250), (222, 227, 233), (196, 203, 212), (168, 176, 188), (208, 62, 54), (22, 20, 26), (40, 36, 40), (62, 56, 56), (120, 176, 156), (92, 146, 132), (74, 92, 124), (56, 70, 98), (236, 192, 84), (206, 156, 60), (96, 102, 116), (76, 82, 96)]
def metal():
    """quatro quadrantes de 8 x 8: branco com sombra (torre e pas), cinzento (cabina), vermelho (ponta das pas), escuro (boca da gruta)."""
    g = [[0] * 16 for _ in range(16)]
    for y in range(8):
        for x in range(8): g[y][x] = (0, 0, 0, 0, 1, 1, 2, 2)[x]; g[y][x + 8] = (1, 1, 1, 2, 2, 2, 3, 3)[y]; g[y + 8][x] = 4; g[y + 8][x + 8] = 5 if y > 1 else 6
    g = [r + r for r in g] * 2                                  # 32x32: o mesmo desenho quatro vezes; no ultimo quarto, cores lisas: cobre, ferro azul, amarelo e ardosia
    for y in range(16, 32):
        for x in range(16, 32): c = 8 + 2 * ((x >= 24) + 2 * (y >= 24)); g[y][x] = c + (y % 8 > 5)
    return g
if __name__ == '__main__':
    from PIL import Image
    g = rocha(); im = Image.new('RGB', (96, 96)); [im.putpixel((x, y), PAL_ROCHA[g[y % 32][x % 32]]) for y in range(96) for x in range(96)]; im.resize((768, 768), 0).save('/tmp/rocha.png')
