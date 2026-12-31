"""Gruta de gelo da Serra da Estrela, proposta. 64 x 64, um piso. Entra-se em (47,62), sai-se em (12,62), virado a sul nos dois casos. Dois tanques de gelo onde se escorrega; a camara do norte fica fechada ate a missao do pastor."""
from collections import deque
W, H = 64, 64; ESCURA = True
CHAO = [(40, 52, 56, 59), (47, 60, 48, 63), (47, 46, 48, 51), (41, 26, 42, 27), (26, 22, 50, 25), (18, 20, 29, 31), (22, 32, 23, 35), (12, 50, 13, 55), (6, 54, 20, 60), (12, 61, 13, 63), (52, 54, 60, 57), (22, 12, 23, 19), (12, 3, 34, 11), (4, 24, 17, 25), (4, 20, 8, 30)]
GELO = [(38, 28, 57, 45), (8, 36, 29, 49)]
AGUA = [(15, 4, 21, 7), (42, 55, 45, 57)]
PEDRAS = [(38, 30), (40, 40), (43, 37), (46, 32), (46, 41), (48, 29), (49, 32), (54, 39), (55, 45), (57, 30)] + [(8, 47), (12, 47), (14, 36), (19, 49), (20, 47), (21, 38), (23, 48), (26, 49), (27, 38), (27, 46)]      # escolhidas por procura: 7 deslizes no primeiro tanque, 7 no segundo; nunca se fica preso
PEDREGULHO = [(22, 16), (23, 16)]
PREDIOS = []
FIGURAS = [('cristal_', x, y) for x, y in PEDRAS] + [('cristal_', x, y) for x, y in ((19, 21), (28, 21), (13, 10), (33, 10), (55, 53), (7, 55))]
CAMINHO = [[(47, 46), (48, 46), (48, 30), (39, 30), (39, 45), (54, 45), (54, 40), (41, 40), (41, 27)], [(22, 35), (23, 35), (23, 47), (21, 47), (21, 39), (8, 39), (8, 36), (13, 36), (13, 50)]]
ITENS = [(60, 55), (5, 21), (7, 59), (28, 30)]; ITENS_TARDE = [(31, 4)]
PONTOS = [(1, 'Entrada, do lado do planalto', 48, 61), (2, 'Lago gelado, com pesca', 43, 54), (3, 'Primeiro tanque de gelo: escorrega-se até bater numa pedra', 48, 36), (4, 'Treinador 1', 38, 24), (5, 'Sala dos cristais, com treinador 2', 25, 27), (6, 'Desvio com um item', 6, 25), (7, 'Parede de gelo: só abre com a missão do pastor, mais tarde', 23, 15), (8, 'Câmara do norte: mais tarde', 25, 8), (9, 'Segundo tanque de gelo', 18, 43), (10, 'Treinador 3', 9, 57), (11, 'Saída para o vale', 13, 61)]
INICIO = (47, 62); SAIDA = (12, 62)
def grelha():
    g = [['parede'] * W for _ in range(H)]
    for t, L in (('chao', CHAO), ('gelo', GELO), ('agua', AGUA)):
        for (x0, y0, x1, y1) in L:
            for y in range(y0, y1 + 1):
                for x in range(x0, x1 + 1): g[y][x] = t
    return g
def deslizes(tanque, de, ate, pedras):
    """menor numero de deslizes de uma ponta a outra; None se nao ha saida. No gelo so se para contra uma pedra, uma parede, ou ao chegar ao chao firme."""
    g = grelha(); P = set(pedras) | set(PEDREGULHO); ok = lambda x, y: 0 <= x < W and 0 <= y < H and g[y][x] in ('chao', 'gelo') and (x, y) not in P
    vis = {de: 0}; ant = {}; f = deque([de])
    while f:
        q = f.popleft()
        if q in ate: c = [q]; [c.append(ant[c[-1]]) for _ in iter(lambda: c[-1] in ant, False)]; return vis[q], c[::-1]
        for a, b in ((0, 1), (0, -1), (1, 0), (-1, 0)):
            x, y = q; gelo = False
            while ok(x + a, y + b):
                x, y = x + a, y + b
                if g[y][x] == 'chao': break
                gelo = True
            if (x, y) != q and (x, y) not in vis: vis[(x, y)] = vis[q] + (1 if gelo else 0); ant[(x, y)] = q; f.append((x, y))
    return None
def alcance(de, pedras):
    """todos os mosaicos onde se pode ficar parado, para provar que nunca se fica preso"""
    g = grelha(); P = set(pedras) | set(PEDREGULHO); ok = lambda x, y: 0 <= x < W and 0 <= y < H and g[y][x] in ('chao', 'gelo') and (x, y) not in P
    adj = {}; f = [de]
    while f:
        q = f.pop()
        if q in adj: continue
        adj[q] = []
        if q != de and g[q[1]][q[0]] == 'chao': continue
        for a, b in ((0, 1), (0, -1), (1, 0), (-1, 0)):
            x, y = q
            while ok(x + a, y + b):
                x, y = x + a, y + b
                if g[y][x] == 'chao': break
            if (x, y) != q: adj[q].append((x, y)); f.append((x, y))
    return adj
