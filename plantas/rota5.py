"""Rota 5 (Braganca -> Miranda do Douro), proposta. 64 x 128, celulas (28..29, 3..6). Entra em (28,0), sai em (44,127). Planalto mirandes: aberto, pombais, burros; o vale do Sabor corta-o ao meio."""
import base
W, H = 64, 128
CAM = [(28, 0, 29, 15), (12, 14, 29, 15), (12, 14, 13, 33), (12, 32, 39, 33), (38, 32, 39, 47), (38, 51, 39, 71), (18, 70, 39, 71), (18, 70, 19, 91), (18, 90, 51, 91), (50, 90, 51, 107), (44, 106, 51, 107), (44, 106, 45, 127)]
LARGO = [(25, 28, 34, 31), (22, 86, 28, 89)]
PONTE = [(38, 58, 39, 63)]
AGUA = [(0, 58, 63, 63)]
PENHASCO = [(0, 48, 63, 50)]
ESCADA = [(38, 48, 39, 50)]
CLAREIRAS = [(6, 10, 34, 47), (32, 26, 57, 47), (8, 51, 57, 57), (8, 64, 57, 78), (12, 78, 57, 112), (36, 104, 58, 122)]
ALTA = [(22, 16, 34, 22), (7, 18, 10, 30), (15, 36, 34, 44), (42, 34, 54, 42), (12, 22, 13, 25), (10, 52, 30, 56), (44, 52, 56, 56), (44, 66, 56, 76), (10, 66, 16, 74), (28, 74, 38, 82), (36, 90, 41, 91), (54, 84, 57, 100), (22, 94, 44, 102), (47, 110, 56, 118)]
CASTANHEIROS = [(32, 12), (8, 40), (56, 30), (46, 60 + 4), (34, 86), (14, 96)]
PREDIOS = [dict(n=2, tipo='igreja', nome='Santo Cristo de Outeiro', x=16, y=24, w=7, h=7, portas=[(19, 31)]), dict(n=3, tipo='casa', nome='Casa de Outeiro', x=25, y=23, w=5, h=5, portas=[(27, 28)]),
           dict(n=9, tipo='casa', nome='Abrigo dos burros de Miranda: cura a equipa', x=23, y=81 + 0, w=5, h=5, portas=[(25, 86)])]
CAM += [(14, 31, 23, 31)]
FIGURAS = [('pombal', 46, 30), ('pombal', 54, 46), ('pombal', 48, 80), ('pombal', 30, 104), ('burro', 30, 84), ('burro', 33, 88)]
ESTACAS = []
MUROS = [(40, 28, 43, 28), (30, 80, 40, 80), (30, 92, 34, 92)]
RESSALTOS = []
ITENS = [(8, 46), (56, 44), (10, 57), (55, 78), (14, 100), (57, 120)]
PONTOS = [(1, 'Treinador 1, nos lameiros', 14, 20), (4, 'Pombais tradicionais, em ferradura', 49, 30), (5, 'Treinador 2', 37, 38), (6, 'Escadas para o vale', 39, 51), (7, 'Ponte e rio Sabor: pesca', 41, 57), (8, 'Treinador 3', 34, 72), (10, 'Cercado dos burros', 32, 87), (11, 'Treinador 4, no planalto', 45, 92), (12, 'Treinador 5', 49, 104)]
INICIO = (28, 0); SAIDA = (44, 127)
def altura(x, y): return None if 48 <= y <= 50 else 1 if y < 48 else 0
def grelha(): return base.fazer(globals(), 'arvore')
