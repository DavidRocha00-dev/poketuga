"""Planta da Rota 4 (Vila Real -> Braganca), proposta. 128 x 64 mosaicos, celulas (24..27, 1..2), a norte de Vila Real. Entra em (13,63); sai em (121,40).
Alturas: vale 0; planalto de Tresminas 1 (so se la chega pela mina); alto da serra 2 (so para se ver)."""
W, H = 128, 64
CAM = [(13, 45, 14, 63), (13, 45, 29, 46), (28, 29, 29, 46), (46, 14, 47, 20), (46, 19, 63, 20), (62, 19, 63, 25), (62, 29, 63, 45), (62, 44, 89, 45), (88, 28, 89, 45), (88, 28, 111, 29), (110, 28, 111, 41), (96, 40, 121, 41)]
LARGO = [(64, 42, 70, 47), (80, 43, 84, 43), (98, 42, 107, 45)]
ATALHO = [(15, 53, 61, 54), (62, 46, 63, 54)]
PONTE = [(72, 44, 77, 45)]
AGUA = [(72, 0, 77, 63), (92, 7, 113, 21), (96, 5, 109, 6), (95, 22, 110, 23)]
AREIA = [(94, 24, 109, 26)]
PENHASCO = [(0, 26, 71, 28), (30, 11, 71, 13), (70, 0, 71, 25), (30, 14, 31, 25)]
ESCADA = [(62, 26, 63, 28)]
CLAREIRAS = [(6, 48, 24, 62), (8, 34, 27, 44), (20, 29, 31, 48), (16, 47, 30, 52), (32, 14, 69, 25), (56, 29, 71, 55), (78, 36, 91, 56), (86, 26, 113, 35), (90, 5, 115, 27), (92, 34, 121, 54), (30, 51, 60, 56), (114, 30, 121, 39), (78, 26, 87, 35)]
ALTA = [(13, 56, 14, 59), (7, 52, 11, 60), (16, 56, 22, 61), (9, 35, 16, 42), (19, 45, 23, 46), (21, 34, 26, 41), (33, 15, 41, 18), (34, 21, 43, 24), (49, 19, 52, 20), (60, 21, 61, 24), (57, 31, 61, 38), (57, 48, 60, 52), (34, 51, 41, 56), (80, 47, 88, 54), (79, 28, 86, 34), (90, 31, 100, 34), (102, 28, 106, 29), (113, 32, 119, 37), (112, 44, 119, 52), (94, 47, 102, 53)]
CASTANHEIROS = [(18, 36), (18, 40), (10, 44), (34, 52), (46, 51), (54, 51), (84, 36), (106, 32), (106, 48), (110, 50), (116, 54), (66, 50), (90, 50)]
PREDIOS = [dict(n=5, tipo='casa', nome='Casa dos arqueólogos: cura a equipa', x=54, y=14, w=5, h=5, portas=[(56, 19)]),
           dict(n=9, tipo='casa', nome='Casa de Murça', x=65, y=37, w=5, h=5, portas=[(67, 42)]), dict(n=13, tipo='solar', nome='Casa de Mirandela', x=80, y=38, w=5, h=5, portas=[(82, 43)]),
           dict(n=17, tipo='casa', nome='Casa do Careto, em Podence', x=97, y=35, w=5, h=5, portas=[(99, 40)]), dict(n=0, tipo='casa', nome='Podence', x=104, y=35, w=5, h=5, portas=[(106, 40)]),
           dict(n=20, tipo='passagem', nome='Casa de passagem de Bragança', x=122, y=37, w=6, h=7, portas=[(121, 40), (128, 40)])]
CORTA = [(63, 14, 69, 17)]
FIGURAS = [('porca', 67, 46), ('careto', 102, 44)]
MUROS = [(16, 50, 26, 50), (91, 36, 91, 43)]
RESSALTO_OESTE = [(48, 51, 48, 56)]
ITENS = [(9, 61), (31, 47), (33, 25), (69, 24), (59, 55), (79, 54), (113, 25), (120, 53)]
PONTOS = [(1, 'Souto de castanheiros, à saída de Vila Real', 18, 58), (2, 'Treinador 1', 16, 47), (3, 'Boca da mina de Tresminas (folha seguinte)', 29, 31), (4, 'Saída da mina, no planalto', 47, 15), (6, 'Corta de Covas: cratera romana a céu aberto', 66, 15), (7, 'Treinador 2, no planalto', 50, 22), (8, 'Escadas para o vale', 63, 27),
          (10, 'Porca de Murça, em granito', 69, 46), (11, 'Ponte Velha de Mirandela', 74, 44), (12, 'Rio Tua: pesca nas duas margens', 78, 52), (14, 'Treinador 3', 89, 37), (15, 'Albufeira do Azibo', 102, 21), (16, 'Praia do Azibo, com dois treinadores', 97, 25), (18, 'Largo dos caretos', 105, 44),
          (19, 'Atalho: só se salta para oeste', 48, 53)]
INICIO = (13, 63)
import tresminas as T4
MINA = ((28, 29), (46, 14))
def altura(x, y):
    if x >= 72: return 0
    if y >= 29: return 0
    if 14 <= y <= 25 and 32 <= x <= 69: return 1
    return None if y >= 26 or x >= 30 else 1
def grelha():
    g = [['arvore'] * W for _ in range(H)]
    def ret(t, x0, y0, x1, y1, so=None):
        for y in range(max(0, y0), min(H, y1 + 1)):
            for x in range(max(0, x0), min(W, x1 + 1)):
                if so is None or g[y][x] in so: g[y][x] = t
    for (x0, y0, x1, y1) in CAM + LARGO + ATALHO: ret('erva', x0 - 2, y0 - 2, x1 + 2, y1 + 2)
    for t, L in (('erva', CLAREIRAS), ('penhasco', PENHASCO), ('agua', AGUA), ('areia', AREIA), ('terra', CAM + LARGO), ('escada', ESCADA), ('ponte', PONTE)):
        for r in L: ret(t, *r)
    for r in ATALHO: ret('terra', *r, so=['erva'])
    for r in ALTA: ret('alta', *r, so=['erva', 'terra'])
    return g
