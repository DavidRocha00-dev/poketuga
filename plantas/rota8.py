"""Rota 8 (Entre-os-Rios -> Porto), proposta. 96 x 64, celulas (18..20, 12..13). Entra em (95,11), sai em (0,4). So abre quando o nevoeiro levanta. A serra de Valongo obriga a passar para a margem sul e voltar pela barragem."""
import base
W, H = 96, 64
CAM = [(72, 11, 95, 12), (72, 11, 73, 21), (72, 34, 73, 45), (52, 44, 73, 45), (52, 38, 53, 57), (28, 56, 53, 57), (28, 36, 29, 57), (28, 18, 29, 23), (18, 18, 29, 19), (18, 17, 19, 19), (18, 8, 19, 13), (0, 4, 19, 5), (18, 4, 19, 9)]
PONTE = [(72, 22, 73, 33), (28, 24, 29, 35)]
AGUA = [(64, 22, 95, 25), (0, 24, 71, 33), (64, 26, 75, 33)]
QUEDA = [(26, 24, 27, 33)]
PENHASCO = [(0, 14, 37, 16), (36, 0, 37, 13)]
ESCADA = [(18, 14, 19, 16)]
CLAREIRAS = [(66, 6, 95, 21), (2, 1, 33, 13), (4, 17, 34, 23), (20, 34, 80, 62), (74, 28, 90, 58)]
MATA = [(38, 0, 63, 23)]
ALTA = [(84, 11, 88, 12), (76, 14, 90, 20), (66, 8, 70, 18), (76, 36, 88, 44), (62, 36, 70, 42), (56, 47, 70, 56), (32, 38, 50, 46), (32, 50, 48, 54), (21, 44, 26, 56), (6, 18, 15, 22), (4, 8, 15, 12), (22, 7, 33, 12)]
PREDIOS = [dict(n=5, tipo='solar', nome='Ourives da filigrana, em Gondomar', x=56, y=39 + 0, w=5, h=5, portas=[(58, 44)]), dict(n=8, tipo='xisto', nome='Casa de lousa, em Valongo: cura a equipa', x=22, y=0, w=5, h=5, portas=[(24, 5)])]
CAM += [(20, 5, 26, 6)]
FIGURAS = [('rabelo', 80, 23), ('lousa', 30, 3), ('lousa', 31, 9)]
ITENS = [(94, 20), (67, 7), (89, 56), (22, 60), (50, 61), (33, 21), (7, 23)]
PONTOS = [(1, 'Treinador 1, à saída da vila', 90, 11), (2, 'Ponte para a margem sul', 73, 27), (3, 'Treinador 2', 72, 40), (4, 'Clareira escondida, com um item', 84, 50), (6, 'Dois treinadores, a dobrar a serra', 45, 57), (7, 'Barragem de Crestuma', 29, 29), (9, 'Escadas para a serra de Valongo', 19, 17), (10, 'Pedreira de lousa, com fósseis', 31, 6), (11, 'Rio Douro: pesca', 40, 35)]
INICIO = (95, 11); SAIDA = (0, 4)
def altura(x, y): return 1 if x <= 35 and y <= 13 else None if x <= 37 and y <= 16 else 0
def grelha(): return base.fazer(globals(), 'arvore')
