"""Planta da Rota 3 (Braga -> Vila Real), proposta. 96 x 64 mosaicos, celulas (21..23, 3..4): mesmas linhas de Braga (a rua leste de Braga e a linha 52-53). Fonte unica para a folha e para o jogo.
Tres alturas a leste do rio: 0 no vale, 1 na meia encosta, 2 no planalto do Alvao; so se muda de altura nas escadas."""
W, H = 96, 64
CAM = [(0, 52, 19, 53), (18, 26, 19, 53), (18, 26, 29, 27), (28, 26, 29, 45), (28, 44, 71, 45), (70, 36, 71, 45), (70, 26, 71, 31), (54, 26, 71, 27), (54, 20, 55, 27),
       (54, 10, 55, 15), (54, 10, 83, 11), (82, 10, 83, 15), (82, 20, 83, 31), (82, 36, 83, 45), (82, 44, 95, 45)]
LARGO = [(52, 24, 55, 25)]                                              # miradouro da queda de agua
PONTE = [(36, 44, 41, 45)]
AGUA = [(36, 0, 41, 63), (42, 37, 43, 40), (44, 36, 53, 40), (47, 20, 50, 31), (47, 0, 50, 15)]
QUEDA = [(47, 16, 50, 19), (47, 32, 50, 35)]
PENHASCO = [(42, 0, 43, 35), (44, 16, 95, 19), (44, 32, 95, 35)]
ESCADA = [(70, 32, 71, 35), (54, 16, 55, 19), (82, 16, 83, 19), (82, 32, 83, 35)]
CLAREIRAS = [(6, 14, 17, 25), (2, 40, 17, 47), (20, 30, 27, 41), (30, 16, 35, 57), (18, 16, 29, 25), (20, 46, 29, 57), (20, 42, 27, 45), (44, 41, 73, 49), (54, 36, 69, 40), (51, 20, 73, 31), (44, 20, 46, 31), (51, 2, 93, 15), (80, 20, 91, 31), (80, 36, 85, 49), (74, 24, 79, 29)]
ALTA = [(7, 15, 15, 21), (4, 41, 13, 46), (18, 36, 19, 38), (21, 31, 25, 39), (31, 18, 34, 25), (21, 49, 27, 55), (31, 48, 35, 55), (46, 47, 57, 49), (60, 44, 63, 45), (58, 38, 67, 41),
        (57, 22, 67, 24), (56, 29, 66, 30), (62, 26, 64, 27), (57, 12, 70, 14), (72, 10, 75, 11), (85, 22, 90, 30)]
MATA_EXTRA = [(74, 20, 79, 23), (74, 30, 79, 31), (74, 36, 79, 63), (26, 28, 27, 41), (20, 46, 29, 47), (28, 48, 29, 57)]
PREDIOS = [dict(n=1, tipo='passagem', nome='Casa de passagem de Braga', x=1, y=48, w=9, h=7, portas=[(0, 52), (10, 52)]),
           dict(n=4, tipo='penedo', nome='Casa do Penedo, entre rochedos (Fafe): entra-se', x=19, y=18, w=9, h=8, portas=[(23, 26)]),
           dict(n=12, tipo='casa', nome='Abrigo do pastor: descansa-se e cura-se a equipa', x=58, y=5, w=5, h=5, portas=[(60, 10)]),
           dict(n=18, tipo='passagem', nome='Casa de passagem de Vila Real', x=86, y=40, w=9, h=7, portas=[(85, 44), (95, 44)])]
EOLICAS = [(66, 5), (76, 5), (52, 6)]
ESPIGUEIROS = [(69, 7), (79, 7)]                                         # 3 x 2, virados a sul
MUROS = [(86, 6, 88, 6), (89, 7, 90, 7), (91, 8, 91, 9), (86, 14, 88, 14), (89, 13, 90, 13), (91, 11, 91, 12), (93, 9, 93, 11)]
RESSALTOS = []
RESSALTO_OESTE = [(76, 24, 76, 29), (27, 42, 27, 45)]                                      # so se passa de leste para oeste
ITENS = [(16, 15), (34, 56), (54, 37), (92, 10)]
PONTOS = [(2, 'Treinador 1, à saída de Braga', 15, 51), (3, 'Treinador 2, na encosta', 20, 33), (5, 'Item atrás da erva alta', 16, 15), (6, 'Rio Tâmega: pesca nas duas margens', 35, 34), (7, 'Ponte do Tâmega, em Mondim', 38, 44),
          (8, 'Treinador 3, no vale', 52, 46), (9, 'Fisgas de Ermelo: queda de água em dois saltos', 51, 34), (10, 'Miradouro da queda de água', 52, 25), (11, 'Treinador 4, na meia encosta', 67, 28),
          (13, 'Eólicas do Alvão', 77, 4), (14, 'Espigueiros de granito', 70, 8), (15, 'Fojo do lobo: muros em V, com um item no fundo', 88, 10), (16, 'Treinador 5, na descida', 81, 24), (17, 'Ressaltos: atalhos só para quem volta a Braga', 76, 26), (17, '', 26, 43), (19, 'Item no fim da margem', 34, 56)]
INICIO = (0, 52)
def altura(x, y):
    if x < 44: return 0
    return 2 if y <= 15 else 1 if 20 <= y <= 31 else 0 if y >= 36 else None       # None: penhasco ou escada
def grelha():
    g = [['arvore'] * W for _ in range(H)]
    def ret(t, x0, y0, x1, y1, so=None):
        for y in range(max(0, y0), min(H, y1 + 1)):
            for x in range(max(0, x0), min(W, x1 + 1)):
                if so is None or g[y][x] in so: g[y][x] = t
    for (x0, y0, x1, y1) in CAM: ret('erva', *(x0 - 2, y0 - 2, x1 + 2, y1 + 2))
    for r in CLAREIRAS: ret('erva', *r)
    for r in MATA_EXTRA: ret('arvore', *r)
    for r in PENHASCO: ret('penhasco', *r)
    for r in AGUA: ret('agua', *r)
    for r in QUEDA: ret('queda', *r)
    for r in CAM + LARGO: ret('terra', *r)
    for r in ESCADA: ret('escada', *r)
    for r in PONTE: ret('ponte', *r)
    for r in ALTA: ret('alta', *r, so=['erva', 'terra'])
    return g
