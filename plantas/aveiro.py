"""Aveiro, proposta. 96 x 96, celulas novas (1..3, 5..7). Entra a norte por (80,9), sai a leste por (89,37) para a Rota 10. Ginasio 4 (Agua) numa ilha da ria: so la se chega de moliceiro."""
import base
W, H = 96, 96; CHAO = 'ondas'
CALCADA = [(80, 9, 81, 41), (82, 37, 89, 38), (30, 24, 79, 25), (32, 40, 79, 41), (47, 26, 48, 39), (72, 26, 73, 39), (38, 48, 79, 49), (38, 50, 39, 77), (40, 59, 90, 60), (62, 61, 63, 74), (78, 50, 79, 74), (40, 75, 86, 77), (47, 91, 61, 93), (12, 72, 30, 73), (12, 60, 13, 84), (12, 84, 30, 85), (14, 60, 20, 61)]
PONTE = [(47, 42, 48, 47), (72, 42, 73, 47), (31, 72, 37, 73)]
PASSADICO = [(4, 24, 29, 25), (16, 13, 17, 39), (6, 78, 11, 79)]
AGUA = [(0, 42, 79, 47), (0, 48, 4, 95), (32, 48, 37, 95), (38, 79, 75, 81), (38, 82, 45, 95), (64, 82, 75, 95), (46, 94, 63, 95)]
AREIA = [(5, 48, 10, 95)]
SALINA = [(4, 13, 15, 23), (18, 13, 29, 23), (4, 26, 15, 39), (18, 26, 29, 39)]
CARRIL = [(80, 48, 95, 49)]
JARDINS = [(74, 28, 79, 34), (50, 28, 56, 30), (64, 63, 66, 65), (40, 51, 45, 51)]
MATA = [(0, 0, 76, 9), (86, 0, 95, 31), (84, 42, 95, 45), (92, 50, 95, 95), (76, 82, 91, 95), (0, 10, 1, 41), (22, 54, 31, 65), (22, 90, 31, 95)]
MATA += [(32, 28, 35, 31), (58, 28, 69, 31), (52, 62, 59, 65), (68, 62, 75, 65), (82, 62, 89, 67), (42, 62, 49, 65), (76, 12, 77, 21), (34, 12, 45, 15), (58, 12, 71, 15)]
MATA += [(2, 10, 33, 11), (20, 48, 29, 51), (54, 66, 59, 67), (68, 66, 75, 67), (48, 10, 55, 11), (24, 88, 31, 89), (64, 32, 65, 33)]
CHAFARIZ = [(68, 27 + 20)][:0]
ALTA = [(14, 88, 21, 94), (15, 63, 21, 65)]
PREDIOS = [dict(n=1, tipo='passagem', nome='Casa de passagem da Rota 9', x=78, y=0, w=6, h=9, portas=[(80, 9), (80, -1)]), dict(n=2, tipo='centro', nome='Centro Pokémon', x=65, y=55, w=6, h=4, portas=[(67, 59)]), dict(n=3, tipo='loja', nome='Loja', x=72, y=55, w=6, h=4, portas=[(73, 59)]),
           dict(n=4, tipo='estaleiro', nome='Ginásio de Aveiro (Água): estaleiro de moliceiros, numa ilha', x=48, y=83, w=13, h=8, portas=[(54, 91)]), dict(n=7, tipo='artenova', nome='Museu Arte Nova', x=39, y=33, w=7, h=7, portas=[(42, 40)]),
           dict(n=8, tipo='azul', nome='Confeitaria dos ovos moles', x=66, y=35, w=5, h=5, portas=[(68, 40)]), dict(n=9, tipo='capela', nome='Capela de São Gonçalinho', x=50, y=17, w=7, h=7, portas=[(53, 24)]), dict(n=10, tipo='museu', nome='Mercado do peixe', x=36, y=17, w=9, h=7, portas=[(40, 24)]),
           dict(n=11, tipo='camara', nome='Câmara Municipal', x=49, y=52, w=11, h=7, portas=[(54, 59)]), dict(n=12, tipo='igreja', nome='Sé de Aveiro', x=41, y=52, w=7, h=7, portas=[(44, 59)]), dict(n=13, tipo='museu', nome='Museu de Santa Joana', x=41, y=68, w=11, h=7, portas=[(46, 75)]),
           dict(n=14, tipo='estacao', nome='Estação, com azulejos', x=80, y=52, w=11, h=7, portas=[(85, 59)]), dict(n=16, tipo='farolbarra', nome='Farol da Barra', x=14, y=52, w=5, h=8, portas=[(16, 60)]),
           dict(n=17, tipo='palheiro', nome='Casas às riscas da Costa Nova', x=14, y=67, w=5, h=5, portas=[(16, 72)]), dict(n=0, tipo='palheiro2', nome='b', x=20, y=67, w=5, h=5, portas=[(22, 72)]), dict(n=0, tipo='palheiro3', nome='c', x=26, y=67, w=5, h=5, portas=[(28, 72)]), dict(n=0, tipo='palheiro2', nome='d', x=16, y=79, w=5, h=5, portas=[(18, 84)]), dict(n=0, tipo='palheiro', nome='e', x=23, y=79, w=5, h=5, portas=[(25, 84)]),
           dict(n=0, tipo='artenova', nome='f', x=50, y=33, w=5, h=7, portas=[(52, 40)]), dict(n=0, tipo='azul', nome='g', x=57, y=35, w=5, h=5, portas=[(59, 40)]), dict(n=0, tipo='azul', nome='h', x=59, y=19, w=5, h=5, portas=[(61, 24)]), dict(n=0, tipo='casa', nome='i', x=66, y=19, w=5, h=5, portas=[(68, 24)]), dict(n=0, tipo='azul', nome='j', x=55, y=70, w=5, h=5, portas=[(57, 75)]), dict(n=0, tipo='casa', nome='k', x=66, y=70, w=5, h=5, portas=[(68, 75)]), dict(n=0, tipo='azul', nome='l', x=72, y=70, w=5, h=5, portas=[(74, 75)]), dict(n=0, tipo='casa', nome='m', x=81, y=70, w=5, h=5, portas=[(83, 75)]),
           dict(n=18, tipo='passagem', nome='Casa de passagem da Rota 10', x=90, y=34, w=6, h=7, portas=[(89, 37), (96, 37)])]
FIGURAS = [('moliceiro', 53, 44), ('moliceiro', 62, 45), ('moliceiro', 24, 44), ('moliceiro', 42, 85), ('sal', 9, 20), ('sal', 12, 30), ('sal', 23, 18), ('sal', 21, 34), ('sal', 27, 30)]
MINA = ((44, 77), (47, 92)); CUSTO_MINA = 12
ITENS = [(17, 13), (4, 25), (9, 92), (57, 27), (29, 85), (60, 93)]
PONTOS = [(5, 'Cais dos moliceiros: barco para o ginásio', 44, 78), (6, 'Canal central', 58, 46), (15, 'Salinas, com montes de sal e um treinador', 17, 25), (19, 'Praia da Barra: pesca', 8, 74)]
INICIO = (80, 9); SAIDA = (89, 37)
def grelha(): return base.fazer(globals())
