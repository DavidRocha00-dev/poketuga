"""Planta da Rota 2 (Guimaraes -> Braga), proposta. 64 x 64 mosaicos, celulas (19..20, 6..7): mesmas linhas de Guimaraes. Fonte unica para a app e para o jogo."""
W, H = 64, 64
CAM = [(54, 53, 63, 54), (54, 49, 55, 54), (54, 34, 55, 39), (38, 34, 55, 35), (38, 20, 39, 35), (12, 20, 39, 21), (12, 13, 13, 21), (12, 13, 43, 14), (42, 0, 43, 14)]
LARGO = [(3, 18, 13, 19), (44, 13, 49, 14)]                     # adro das termas; caminho da Citania
PONTE = [(38, 26, 39, 29)]
AGUA = [(0, 24, 25, 27), (24, 26, 55, 29), (56, 26, 57, 27)]
CLAREIRAS = [(2, 12, 11, 23), (46, 10, 61, 21), (16, 15, 35, 23), (30, 30, 37, 39), (56, 32, 61, 39), (44, 50, 53, 58), (20, 6, 33, 12), (40, 22, 53, 25)]
ALTA = [(44, 51, 51, 57), (46, 36, 51, 37), (56, 33, 60, 37), (31, 33, 36, 37), (42, 34, 44, 35), (41, 23, 44, 24), (24, 20, 27, 21), (30, 22, 35, 24), (15, 15, 21, 16), (22, 7, 31, 11), (30, 13, 33, 14), (56, 18, 60, 19)]
PREDIOS = [dict(n=1, tipo='passagem', nome='Casa de passagem de Guimarães', x=52, y=40, w=6, h=9, portas=[(54, 49), (54, 39)]),
           dict(n=5, tipo='termas', nome='Termas das Taipas', x=3, y=13, w=7, h=5, portas=[(6, 18)]),
           dict(n=11, tipo='passagem', nome='Casa de passagem de Braga', x=40, y=2, w=6, h=9, portas=[(42, 11), (42, 1)])]
CASTRO = [(51, 14), (55, 13), (58, 15), (50, 17), (54, 17), (47, 16)]             # casas redondas de pedra em ruina, 2x2
RESSALTOS = [(14, 17, 45, 17)]
MUROS = [(46, 33, 51, 33)]
TANQUES = [(3, 21, 6, 22)]
PONTOS = [(2, 'Treinador 1, no cruzamento', 47, 35), (3, 'Rio Ave: pesca nas duas margens', 41, 30), (4, 'Ponte das Taipas, em granito', 38, 27), (6, 'Tanque de água quente', 5, 22), (7, 'Treinador 2, junto às termas', 17, 20),
          (8, 'Socalco: só se desce, atalho no regresso', 26, 17), (9, 'Citânia de Briteiros: casas redondas em ruína', 54, 16), (10, 'Treinador 3, na subida da Falperra', 28, 14), (12, 'Item atrás da erva alta', 32, 7), (13, 'Item no fundo da clareira', 44, 50)]
INICIO = (63, 53)
EXTRA = {'caminho': CAM}
def grelha():
    g = [['arvore'] * W for _ in range(H)]
    def ret(t, x0, y0, x1, y1, so=None):
        for y in range(max(0, y0), min(H, y1 + 1)):
            for x in range(max(0, x0), min(W, x1 + 1)):
                if so is None or g[y][x] in so: g[y][x] = t
    par = lambda r: (r[0] - r[0] % 2, r[1] - r[1] % 2, r[2] + 1 - r[2] % 2, r[3] + 1 - r[3] % 2)
    for (x0, y0, x1, y1) in CAM: ret('erva', *par((x0 - 3, y0 - 3, x1 + 3, y1 + 3)))
    for r in CLAREIRAS: ret('erva', *r)
    ret('arvore', 0, 0, 39, 5); ret('arvore', 46, 0, 63, 11)                       # a mata encosta as casas de passagem
    ret('arvore', 0, 30, 29, 63); ret('arvore', 58, 40, 63, 49); ret('arvore', 44, 40, 51, 47)
    ret('arvore', 46, 22, 63, 23)                                                 # separa a Citania da margem do rio
    ret('arvore', 54, 30, 63, 31); ret('arvore', 56, 24, 63, 29)                 # o rio perde-se debaixo das copas
    for r in AGUA: ret('agua', *r)
    for r in CAM + LARGO: ret('terra', *r)
    for r in PONTE: ret('ponte', *r)
    for r in ALTA: ret('alta', *r, so=['erva', 'terra'])
    for r in TANQUES: ret('agua', *r)
    return g
