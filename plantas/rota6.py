"""Rota 6 (Miranda do Douro -> Peso da Regua), proposta. 128 x 64, celulas (25..28, 8..9). Entra em (127,12), sai a sul por (60,63). Planalto em cima (1), vale do Douro em baixo (0)."""
import base
W, H = 128, 64
CAM = [(96, 12, 127, 13), (96, 12, 97, 23), (108, 14, 109, 25), (74, 22, 97, 23), (74, 22, 75, 27), (74, 31, 75, 40), (76, 35, 106, 36), (20, 39, 75, 40), (20, 32, 21, 53), (20, 52, 61, 53), (60, 52, 61, 63)]
LARGO = [(104, 23, 114, 25)]
CARRIL = [(0, 48, 83, 49)]
AGUA = [(84, 44, 127, 51), (84, 44, 91, 63)]
PENHASCO = [(60, 28, 127, 30)]
ESCADA = [(74, 28, 75, 30)]
CLAREIRAS = [(70, 8, 127, 27), (64, 31, 121, 43), (14, 30, 72, 47), (14, 50, 72, 58), (62, 41, 83, 60), (92, 52, 95, 53)]
MATA = [(64, 0, 127, 5)]
VINHA = [(24, 33, 40, 33), (24, 35, 40, 35), (24, 37, 40, 37), (15, 33, 18, 33), (15, 36, 18, 36), (15, 39, 18, 39), (15, 42, 18, 42), (15, 45, 18, 45), (24, 43, 34, 43), (24, 45, 34, 45), (24, 47, 34, 47)]
JARDINS = [(43, 42, 48, 43), (52, 42, 57, 43)]
ALTA = [(112, 8, 124, 11), (99, 15, 106, 21), (111, 15, 122, 20), (84, 10, 94, 20), (76, 11, 82, 19), (82, 24, 100, 26), (64, 32, 72, 37), (84, 35, 88, 36), (78, 38, 100, 41), (64, 42, 80, 47), (56, 31, 63, 36), (40, 53, 58, 57), (64, 53, 82, 58), (22, 55, 34, 57)]
AMENDOEIRAS = [(106, 9), (92, 8), (80, 8), (72, 14), (72, 20), (116, 23), (110, 32), (116, 36)]
PREDIOS = [dict(n=2, tipo='torre', nome='Torre de Freixo, com sete lados', x=98, y=7, w=5, h=5, portas=[(100, 12)]), dict(n=8, tipo='estacao', nome='Estação do Pinhão, com azulejos', x=44, y=32, w=11, h=7, portas=[(49, 39)]),
           dict(n=10, tipo='casa', nome='Quinta do Douro: cura a equipa', x=24, y=27 + 0, w=5, h=5, portas=[(26, 32)])]
CAM += [(20, 32, 28, 32)]
FIGURAS = [('gravura', 88, 31), ('gravura', 93, 31), ('gravura', 98, 31), ('gravura', 103, 31)]
MUROS = [(23, 41, 40, 41)]
RESSALTOS = [(100, 14 + 0, 100, 14)][:0]
ITENS = [(124, 24), (71, 26), (120, 41), (105, 40), (81, 57), (33, 56), (15, 57)]
PONTOS = [(1, 'Treinador 1, no planalto', 118, 12), (3, 'Amendoeiras em flor', 82, 9), (4, 'Penedo Durão: miradouro sobre o Douro', 112, 25), (5, 'Treinador 2', 86, 22), (6, 'Escadas para o vale', 76, 27), (7, 'Gravuras do Côa na rocha, com um treinador', 95, 34), (9, 'Linha do Douro e passagem de nível', 21, 49), (11, 'Socalcos de vinha', 29, 45), (12, 'Treinador 4', 57, 40), (13, 'Rio Douro: pesca', 100, 43), (14, 'Treinador 5, à chegada', 45, 53)]
INICIO = (127, 12); SAIDA = (60, 63)
def altura(x, y): return None if 28 <= y <= 30 and x >= 60 else 1 if y < 28 and x >= 60 else 0
def grelha(): return base.fazer(globals(), 'arvore')
