"""Coimbra, proposta. 96 x 96, celulas novas (7..9, 7..9). Entra a leste por (89,19), sai a sul por (50,86) para a Rota 13 (Leiria, Ato 3). A Alta, com a universidade, em cima (1); a Baixa e Santa Clara em baixo (0)."""
import base
W, H = 96, 96; CHAO = 'calcario'
CALCADA = [(84, 19, 89, 20), (84, 21, 85, 57), (86, 41, 94, 42), (32, 16, 75, 21), (48, 22, 49, 39), (32, 40, 76, 42), (58, 43, 59, 44), (74, 43, 75, 44), (58, 48, 59, 57), (74, 48, 75, 49), (2, 58, 88, 60), (42, 61, 60, 65), (74, 61, 75, 65), (50, 74, 51, 86), (12, 84, 86, 85), (74, 74, 75, 75), (64, 74, 75, 75), (64, 76, 65, 84), (62, 48, 75, 49), (60, 50, 63, 51)][:-1]
CALCADA += [(60, 48, 61, 49)]
ESCADA = [(58, 45, 59, 47), (74, 45, 75, 47)]
PONTE = [(50, 66, 51, 73), (74, 66, 75, 73)]
PENHASCO = [(26, 0, 28, 47), (78, 0, 80, 47), (29, 45, 77, 47)]
AGUA = [(0, 66, 95, 73), (4, 78, 9, 82)]
JARDINS = [(33, 23, 46, 24), (52, 23, 60, 24), (87, 24, 93, 28), (87, 44, 93, 46), (14, 62, 24, 64), (62, 62, 72, 64), (13, 76, 14, 83)]
MATA = [(0, 0, 25, 9), (0, 10, 1, 49), (90, 0, 95, 13), (0, 88, 47, 95), (54, 88, 95, 95), (88, 74, 95, 87), (92, 50, 95, 65), (81, 0, 83, 12)]
MATA += [(32, 26, 45, 29), (52, 26, 75, 29), (30, 2, 47, 3), (56, 2, 75, 3), (88, 30, 93, 31), (62, 52, 63, 57)][:-1] + [(30, 62, 41, 65), (78, 62, 89, 65), (28, 78, 33, 83), (80, 78, 85, 83)]
CAM = [(14, 12, 15, 57), (6, 24, 23, 25)]
ALTA = [(4, 12, 11, 22), (18, 12, 24, 22), (4, 28, 11, 40), (18, 28, 24, 42)]
PREDIOS = [dict(n=1, tipo='passagem', nome='Casa de passagem da Rota 12', x=90, y=16, w=6, h=7, portas=[(89, 19), (96, 19)]), dict(n=2, tipo='centro', nome='Centro Pokémon', x=64, y=54, w=6, h=4, portas=[(66, 58)]), dict(n=3, tipo='loja', nome='Loja', x=71, y=54, w=6, h=4, portas=[(72, 58)]),
           dict(n=4, tipo='exame', nome='Ginásio de Coimbra (Psíquico): sala do exame', x=33, y=32, w=13, h=8, portas=[(39, 40)]), dict(n=5, tipo='universidade', nome='Universidade, com a torre da Cabra', x=33, y=6, w=15, h=10, portas=[(40, 16)]), dict(n=6, tipo='joanina', nome='Biblioteca Joanina', x=51, y=8, w=7, h=8, portas=[(54, 16)]), dict(n=7, tipo='misericordia', nome='Sé Nova', x=65, y=8, w=9, h=8, portas=[(69, 16)]),
           dict(n=9, tipo='sevelha', nome='Sé Velha', x=66, y=32, w=9, h=8, portas=[(70, 40)]), dict(n=10, tipo='casa', nome='Repúblicas de estudantes', x=51, y=35, w=5, h=5, portas=[(53, 40)]), dict(n=0, tipo='azul', nome='a', x=58, y=35, w=5, h=5, portas=[(60, 40)]),
           dict(n=11, tipo='estufa', nome='Jardim Botânico: estufa', x=88, y=34, w=7, h=7, portas=[(91, 41)]), dict(n=12, tipo='arco', nome='Arco de Almedina', x=56, y=50, w=6, h=2, portas=[(58, 52), (59, 52)], passa=[58, 59]), dict(n=13, tipo='santacruz', nome='Mosteiro de Santa Cruz', x=33, y=50, w=9, h=8, portas=[(37, 58)]), dict(n=14, tipo='camara', nome='Câmara Municipal', x=43, y=51, w=11, h=7, portas=[(48, 58)]),
           dict(n=15, tipo='estacao', nome='Estação', x=3, y=51, w=9, h=7, portas=[(7, 58)]), dict(n=0, tipo='casa', nome='b', x=17, y=53, w=5, h=5, portas=[(19, 58)]), dict(n=0, tipo='azul', nome='c', x=24, y=53, w=5, h=5, portas=[(26, 58)]), dict(n=0, tipo='casa', nome='d', x=79, y=53, w=5, h=5, portas=[(81, 58)]),
           dict(n=18, tipo='ruina', nome='Ruínas de Santa Clara-a-Velha', x=36, y=77, w=11, h=7, portas=[(41, 84)]), dict(n=19, tipo='pequenitos', nome='Portugal dos Pequenitos', x=54, y=76, w=9, h=8, portas=[(58, 84)]), dict(n=20, tipo='museu', nome='Convento de Santa Clara-a-Nova', x=68, y=77, w=11, h=7, portas=[(73, 84)]), dict(n=21, tipo='solar', nome='Quinta das Lágrimas', x=17, y=77, w=9, h=7, portas=[(21, 84)]),
           dict(n=23, tipo='passagem', nome='Casa de passagem da Rota 13', x=48, y=87, w=6, h=9, portas=[(50, 86), (50, 96)])]
FIGURAS = [('estatua', 53, 19), ('barco', 30, 69), ('barco', 62, 70)]
ITENS = [(4, 41), (24, 11), (76, 43), (93, 43), (11, 78), (86, 83)]
PONTOS = [(8, 'Pátio das Escolas', 45, 19), (16, 'Largo da Portagem, junto ao Mondego', 46, 63), (17, 'Ponte pedonal', 75, 70), (22, 'Fonte dos Amores: a lenda dos dois espíritos', 10, 80), (24, 'Choupal: mata com erva alta', 14, 22)]
CASTANHEIROS = [(4, 24 - 1 + 20), (20, 46), (9, 46)]
INICIO = (89, 19); SAIDA = (50, 86)
def altura(x, y):
    if 26 <= x <= 28 and y <= 47 or 78 <= x <= 80 and y <= 47 or 29 <= x <= 77 and 45 <= y <= 47: return None
    return 1 if 29 <= x <= 77 and y <= 44 else 0
def grelha(): return base.fazer(globals())
