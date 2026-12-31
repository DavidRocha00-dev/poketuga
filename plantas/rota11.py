"""Rota 11 (Viseu -> Guarda), proposta. 128 x 64, celulas novas (11..14, 4..5). Entra em (0,19), sai em (127,43). Planalto de granito, com o Mondego ainda novo; o castelo fica num patamar (1)."""
import base
W, H = 128, 64
CAM = [(0, 19, 21, 20), (20, 19, 21, 49), (20, 48, 29, 49), (36, 48, 45, 49), (44, 36, 45, 49), (44, 36, 71, 37), (70, 32, 71, 37), (70, 20, 71, 28), (70, 20, 99, 21), (98, 20, 99, 28), (98, 32, 99, 44), (98, 43, 127, 44)]
PONTE = [(30, 48, 35, 49)]
AGUA = [(30, 0, 35, 63)]
PENHASCO = [(60, 29, 127, 31), (60, 0, 62, 28)]
ESCADA = [(70, 29, 71, 31), (98, 29, 99, 31)]
CLAREIRAS = [(2, 8, 18, 34), (4, 34, 28, 60), (38, 30, 58, 34), (38, 40, 68, 60), (64, 4, 110, 27), (80, 34, 97, 52), (102, 34, 122, 56), (24, 14, 29, 40)]
ALTA = [(4, 9, 16, 17), (4, 23, 17, 32), (6, 36, 18, 46), (8, 51, 26, 59), (24, 22, 28, 38), (40, 51, 54, 59), (47, 40, 62, 46), (40, 31, 56, 34), (64, 6, 76, 16), (74, 23, 94, 27), (94, 6, 108, 17), (102, 36, 114, 41), (104, 47, 120, 55), (82, 36, 95, 42), (84, 46, 96, 51)]
PREDIOS = [dict(n=4, tipo='casa', nome='Queijaria da serra: cura a equipa', x=23, y=43, w=5, h=5, portas=[(25, 48)]), dict(n=9, tipo='castelo', nome='Castelo de Celorico da Beira', x=79, y=11, w=11, h=9, portas=[(84, 20)])]
FIGURAS = [('anta', 9, 34), ('ovelha', 13, 48), ('ovelha', 16, 49), ('ovelha', 11, 49), ('barroco', 50, 48), ('barroco', 58, 54), ('barroco', 106, 20), ('barroco', 116, 45), ('barroco', 90, 44)]
ITENS = [(3, 33), (9, 58), (28, 15), (66, 58), (109, 5), (83, 49), (121, 35)]
PONTOS = [(1, 'Treinador 1', 11, 19), (2, 'Anta de Carapito', 9, 35), (3, 'Ovelhas e cão da serra', 13, 47), (5, 'Ponte antiga sobre o Mondego: pesca', 33, 49), (6, 'Treinador 2', 45, 42), (7, 'Penedos de granito, com itens escondidos', 57, 51), (8, 'Escadas para o castelo, com um treinador', 70, 26), (10, 'Dois treinadores, no terreiro', 94, 21), (11, 'Treinador 6, à chegada', 112, 44)]
INICIO = (0, 19); SAIDA = (127, 43)
def altura(x, y): return None if (29 <= y <= 31 and x >= 60) or (60 <= x <= 62 and y <= 28) else 1 if (y <= 28 and x >= 60) else 0
def grelha(): return base.fazer(globals(), 'arvore')
