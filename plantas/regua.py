"""Peso da Regua, proposta. 64 x 64, celulas (26..27, 10..11). Entra a norte por (28,-1), sai a oeste por (-1,44). Toda em socalcos de vinha, virada ao Douro."""
import base
W, H = 64, 64
CALCADA = [(28, 9, 29, 43), (6, 44, 50, 45), (10, 17, 44, 18), (6, 30, 46, 31), (10, 19, 11, 29), (32, 46, 33, 53), (8, 50, 48, 53), (40, 46, 41, 49)]
PONTE = [(40, 54, 41, 61)]
CAM = [(40, 62, 41, 63)]
CARRIL = [(0, 47, 51, 48)]
AGUA = [(52, 0, 59, 61), (0, 54, 59, 61)]
JARDINS = [(12, 32, 26, 33), (31, 32, 44, 33), (31, 11, 31, 15)]
VINHA = [(2, y, 25, y) for y in (4, 6, 8, 10)] + [(33, y, 49, y) for y in (3, 5, 7, 9)] + [(2, y, 7, y) for y in (13, 15, 17, 19, 21, 23)] + [(47, y, 50, y) for y in range(12, 36, 2)] + [(8, y, 26, y) for y in (35,)]
MATA = [(0, 0, 25, 1), (32, 0, 51, 1), (60, 0, 63, 63), (0, 62, 39, 63), (42, 62, 59, 63)]
ALTA = [(13, 20, 26, 21), (31, 20, 44, 21)]
PREDIOS = [dict(n=1, tipo='passagem', nome='Casa de passagem da Rota 6', x=26, y=0, w=6, h=9, portas=[(28, 9), (28, -1)]), dict(n=2, tipo='centro', nome='Centro Pokémon', x=33, y=40, w=6, h=4, portas=[(35, 44)]), dict(n=3, tipo='loja', nome='Loja', x=7, y=40, w=6, h=4, portas=[(8, 44)]),
           dict(n=4, tipo='estacao', nome='Estação da Régua', x=15, y=37, w=11, h=7, portas=[(20, 44)]), dict(n=5, tipo='solar', nome='Museu do Douro', x=40, y=37, w=11, h=7, portas=[(45, 44)]),
           dict(n=6, tipo='camara', nome='Casa do Douro', x=14, y=23, w=11, h=7, portas=[(19, 30)]), dict(n=7, tipo='igreja', nome='Igreja matriz', x=33, y=23, w=7, h=7, portas=[(36, 30)]),
           dict(n=0, tipo='casa', nome='a', x=13, y=12, w=5, h=5, portas=[(15, 17)]), dict(n=0, tipo='azul', nome='b', x=20, y=12, w=5, h=5, portas=[(22, 17)]), dict(n=8, tipo='casa', nome='Tanoeiro, que faz as pipas', x=34, y=12, w=5, h=5, portas=[(36, 17)]), dict(n=0, tipo='casa', nome='c', x=41, y=25, w=5, h=5, portas=[(43, 30)]),
           dict(n=13, tipo='passagem', nome='Casa de passagem da Rota 7', x=0, y=41, w=6, h=7, portas=[(-1, 44), (6, 44)])]
FIGURAS = [('rabelo', 12, 55), ('rabelo', 22, 55), ('pipas', 47, 51), ('pipas', 9, 51)]
ITENS = [(4, 20 + 4), (50, 11), (26, 20), (48, 50)]
PONTOS = [(9, 'Linha do Douro', 24, 47), (10, 'Cais, com barcos rabelos e treinador', 17, 52), (11, 'Ponte metálica: a estrada de Lamego está fechada', 41, 57), (12, 'Socalcos de vinha', 40, 6)]
INICIO = (28, 9); SAIDA = (6, 44)
def grelha(): return base.fazer(globals())
