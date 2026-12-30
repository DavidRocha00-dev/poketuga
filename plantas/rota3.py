"""Planta da Rota 3 (Braga -> Vila Real), proposta. 96 x 64 mosaicos, celulas (21..23, 3..4): mesmas linhas de Braga (a rua leste de Braga e a linha 52-53). Fonte unica para a folha e para o jogo.
Tres alturas a leste do rio: 0 no vale, 1 na meia encosta, 2 no planalto do Alvao; so se muda de altura nas escadas."""
W, H = 96, 64
CAM = [(6, 52, 19, 53), (18, 26, 19, 53), (18, 26, 29, 27), (28, 26, 29, 45), (28, 44, 71, 45), (70, 35, 71, 45), (70, 26, 71, 31), (54, 26, 71, 27), (54, 19, 55, 27),
       (54, 10, 55, 15), (54, 10, 83, 11), (82, 10, 83, 15), (82, 19, 83, 31), (82, 35, 83, 45), (82, 44, 89, 45)]
LARGO = [(52, 24, 55, 25)]                                              # miradouro da queda de agua
PONTE = [(36, 44, 41, 45)]
AGUA = [(36, 0, 41, 63), (42, 37, 43, 40), (44, 36, 53, 40), (47, 34, 50, 35), (47, 18, 50, 32), (47, 0, 50, 16)]
QUEDA = [(47, 17, 50, 17), (47, 33, 50, 33)]
PENHASCO = [(42, 0, 43, 34), (44, 16, 95, 18), (44, 32, 95, 34)]
ESCADA = [(70, 32, 71, 34), (54, 16, 55, 18), (82, 16, 83, 18), (82, 32, 83, 34)]
CLAREIRAS = [(18, 10, 35, 15), (9, 40, 17, 47), (20, 30, 27, 41), (30, 16, 35, 57), (18, 16, 29, 25), (20, 46, 29, 57), (20, 42, 27, 47), (44, 41, 73, 49), (54, 35, 69, 40), (51, 19, 73, 31), (44, 19, 46, 31), (51, 4, 91, 15), (80, 19, 91, 31), (80, 35, 85, 49), (74, 24, 79, 29)]
ALTA = [(20, 11, 29, 13), (10, 41, 15, 46), (18, 36, 19, 38), (21, 31, 24, 39), (31, 18, 34, 25), (21, 50, 27, 55), (31, 48, 34, 55), (46, 47, 57, 49), (60, 44, 63, 45), (58, 38, 67, 41),
        (57, 22, 67, 24), (56, 29, 66, 30), (62, 26, 64, 27), (57, 12, 70, 14), (72, 10, 75, 11), (85, 22, 90, 30)]
MATA_EXTRA = [(74, 20, 79, 23), (74, 30, 79, 31), (74, 35, 79, 63), (26, 28, 27, 41), (20, 48, 29, 49), (28, 50, 29, 57)]
PREDIOS = [dict(n=1, tipo='passagem', nome='Casa de passagem de Braga', x=0, y=49, w=6, h=7, portas=[(-1, 52), (6, 52)]),
           dict(n=4, tipo='penedo', nome='Casa do Penedo, entre rochedos (Fafe): entra-se', x=19, y=18, w=9, h=8, portas=[(23, 26)]),
           dict(n=12, tipo='casa', nome='Abrigo do pastor: descansa-se e cura-se a equipa', x=58, y=5, w=5, h=5, portas=[(60, 10)]),
           dict(n=18, tipo='passagem', nome='Casa de passagem de Vila Real', x=90, y=41, w=6, h=7, portas=[(89, 44), (96, 44)])]
EOLICAS = [(65, 6), (75, 6), (52, 7)]
ESPIGUEIROS = [(68, 7), (77, 7)]                                         # 5 x 2, virados a sul
MUROS = [(84, 7, 86, 7), (87, 8, 88, 8), (89, 9, 91, 9), (85, 14, 86, 14), (87, 13, 88, 13), (89, 12, 91, 12), (91, 10, 91, 11)]
RESSALTOS = []
RESSALTO_OESTE = [(76, 24, 76, 29), (27, 42, 27, 45)]                                      # so se passa de leste para oeste
ITENS = [(18, 11), (34, 53), (54, 37), (90, 10)]
PONTOS = [(2, 'Treinador 1, à saída de Braga', 15, 51), (3, 'Treinador 2, na encosta', 20, 33), (5, 'Item por trás da casa', 18, 11), (6, 'Rio Tâmega: pesca nas duas margens', 35, 34), (20, 'Gruta escondida: só mais tarde, a nadar', 45, 36), (7, 'Ponte do Tâmega, em Mondim', 38, 44),
          (8, 'Treinador 3, no vale', 52, 46), (9, 'Fisgas de Ermelo: queda de água em dois saltos', 51, 34), (10, 'Miradouro da queda de água', 52, 25), (11, 'Treinador 4, na meia encosta', 67, 28),
          (13, 'Eólicas do Alvão', 77, 4), (14, 'Espigueiros de granito', 70, 8), (15, 'Fojo do lobo: muros em V, com um item no fundo', 86, 10), (16, 'Treinador 5, na descida', 81, 24), (17, 'Ressaltos: atalhos só para quem volta a Braga', 76, 26), (17, '', 26, 43), (19, 'Item no fim da margem', 34, 53)]
GRUTA = (45, 35)                                                        # boca da gruta escondida, ao lado da queda de baixo: so se la chega a nadar
INICIO = (6, 52)
def altura(x, y):
    if x < 44: return 0
    return 2 if y <= 15 else 1 if 19 <= y <= 31 else 0 if y >= 35 else None       # None: penhasco ou escada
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
