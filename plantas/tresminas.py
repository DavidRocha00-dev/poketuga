"""Minas romanas de Tresminas (gruta da Rota 4), proposta. 64 x 32 mosaicos, um piso. Entra-se por (8,30) e sai-se por (54,30), nos dois casos virado a sul."""
W, H = 64, 32
CHAO = [(4, 22, 13, 28), (8, 29, 9, 30), (8, 11, 9, 22), (4, 4, 15, 11), (15, 7, 41, 9), (27, 5, 32, 11), (41, 4, 54, 14), (46, 14, 48, 22), (44, 17, 50, 19), (42, 22, 58, 28), (54, 29, 55, 30),
        (21, 9, 22, 18), (15, 18, 31, 27), (54, 8, 60, 10)]
AGUA = [(44, 6, 50, 9)]
PREDIOS = []
PEDREGULHO = [(21, 13), (22, 13)]
FIGURAS = [('pilar', 29, 7), ('pilar', 30, 7), ('pedra', 6, 25), ('pedra', 12, 6), ('pedra', 45, 25), ('pedra', 53, 12), ('pedra', 18, 21), ('pedra', 28, 25)]
LUZ = [(28, 5, 31, 10)]
ITENS = [(4, 4), (60, 9), (57, 23), (16, 26), (30, 19), (23, 26)]
PONTOS = [(1, 'Entrada, do lado de Vila Real', 9, 29), (2, 'Mineiro: explica as minas e dá um item', 7, 24), (3, 'Sala das cavidades, com um item', 5, 7), (4, 'Galeria do Pilar: a direito, com um poço de luz', 25, 8), (5, 'Treinador 1', 37, 8),
          (6, 'Pedregulho: só passa com Força, mais tarde', 21, 11), (7, 'Câmara fechada, com três itens: mais tarde', 23, 22), (8, 'Lago subterrâneo, com pesca', 47, 7), (9, 'Item no fundo do desvio', 60, 9), (10, 'Galeria dos Alargamentos', 47, 18), (11, 'Treinador 2', 49, 24), (12, 'Saída para o planalto', 55, 29)]
INICIO = (8, 30)
def grelha():
    g = [['parede'] * W for _ in range(H)]
    for t, L in (('chao', CHAO), ('agua', AGUA)):
        for (x0, y0, x1, y1) in L:
            for y in range(y0, y1 + 1):
                for x in range(x0, x1 + 1): g[y][x] = t
    return g
