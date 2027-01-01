"""Viseu, proposta. 96 x 64, celulas novas (8..10, 4..5). Entra a oeste por (6,51), sai a leste por (89,19). A Se fica no alto (1), o Rossio em baixo (0)."""
import base
W, H = 96, 64; CHAO = 'lajes'
CALCADA = [(6, 50, 88, 52), (52, 27, 53, 49), (32, 15, 74, 20), (52, 21, 53, 23), (80, 19, 81, 49), (82, 19, 89, 20), (82, 34, 84, 35), (68, 27, 69, 49), (68, 21, 69, 23), (56, 53, 86, 61)]
CAM = [(14, 13, 15, 49), (8, 13, 21, 14), (8, 13, 9, 28), (20, 13, 21, 28), (8, 27, 21, 28)]
ESCADA = [(52, 24, 53, 26), (68, 24, 69, 26)]
PENHASCO = [(28, 24, 77, 26), (28, 2, 29, 23), (76, 2, 77, 23)]
AGUA = [(85, 28, 92, 33)]
MATA = [(0, 0, 95, 1), (0, 2, 3, 47), (4, 8, 25, 11), (4, 12, 5, 33), (24, 12, 25, 33), (4, 30, 13, 33), (16, 30, 25, 33), (0, 56, 53, 63), (88, 54, 95, 63), (78, 2, 95, 13), (54, 62, 87, 63)]
MATA += [(32, 34, 37, 39), (32, 28, 41, 29), (56, 28, 65, 31), (72, 28, 77, 31), (56, 42, 65, 43), (72, 42, 79, 43), (32, 2, 45, 3), (58, 2, 75, 3), (26, 38, 29, 41)]
JARDINS = [(33, 21, 40, 22), (56, 21, 64, 22), (24, 53, 50, 53), (44, 28, 49, 29), (86, 26, 92, 26)]
ALTA = [(84, 37, 93, 42), (6, 35, 12, 40), (18, 35, 24, 40)]
PREDIOS = [dict(n=1, tipo='passagem', nome='Casa de passagem da Rota 10', x=0, y=48, w=6, h=7, portas=[(-1, 51), (6, 51)]), dict(n=2, tipo='centro', nome='Centro Pokémon', x=56, y=46, w=6, h=4, portas=[(58, 50)]), dict(n=3, tipo='loja', nome='Loja', x=72, y=46, w=6, h=4, portas=[(73, 50)]),
           dict(n=4, tipo='se', nome='Sé de Viseu', x=34, y=6, w=11, h=9, portas=[(39, 15)]), dict(n=5, tipo='museu', nome='Museu Grão Vasco', x=47, y=8, w=11, h=7, portas=[(52, 15)]), dict(n=6, tipo='misericordia', nome='Igreja da Misericórdia', x=64, y=7, w=9, h=8, portas=[(68, 15)]),
           dict(n=8, tipo='arco', nome='Porta do Soar', x=50, y=32, w=6, h=2, portas=[(52, 34), (53, 34)], passa=[52, 53]), dict(n=9, tipo='camara', nome='Câmara Municipal', x=38, y=43, w=11, h=7, portas=[(43, 50)]), dict(n=12, tipo='xisto', nome='Oleiro do barro negro', x=58, y=34, w=5, h=5, portas=[(60, 39)]),
           dict(n=0, tipo='casa', nome='a', x=8, y=45, w=5, h=5, portas=[(10, 50)]), dict(n=0, tipo='casa', nome='b', x=18, y=45, w=5, h=5, portas=[(20, 50)]), dict(n=0, tipo='solar', nome='c', x=25, y=44, w=7, h=6, portas=[(28, 50)]), dict(n=0, tipo='casa', nome='d', x=83, y=45, w=5, h=5, portas=[(85, 50)]), dict(n=0, tipo='casa', nome='e', x=40, y=33, w=5, h=5, portas=[(42, 38)]), dict(n=0, tipo='casa', nome='f', x=72, y=33, w=5, h=5, portas=[(74, 38)]),
           dict(n=15, tipo='passagem', nome='Casa de passagem da Rota 11', x=90, y=16, w=6, h=7, portas=[(89, 19), (96, 19)])]
CALCADA += [(54, 39, 67, 40), (40, 38, 51, 39), (70, 38, 79, 39)]
CASTANHEIROS = [(88, 36), (93, 30), (86, 23)]
FIGURAS = [('viriato', 14, 20), ('cruzeiro', 60, 18), ('roda', 64, 57), ('barraca', 72, 55), ('barraca', 78, 55), ('barraca', 72, 60), ('barraca', 78, 60)]
ITENS = [(13, 23), (74, 22), (93, 35), (30, 48 - 20 + 10), (87, 60)]
PONTOS = [(7, 'Adro da Sé', 44, 18), (10, 'Rossio, com o painel de azulejos', 34, 52), (11, 'Rua Direita', 53, 42), (13, 'Feira de São Mateus, com roda gigante', 68, 60), (14, 'Mata do Fontelo: lago e erva alta', 84, 34), (16, 'Cava de Viriato: muralha de terra com a estátua', 14, 27)]
INICIO = (6, 51); SAIDA = (89, 19)
def altura(x, y): return None if (24 <= y <= 26 and 28 <= x <= 77) else 1 if (y <= 23 and 28 <= x <= 77) else 0
def grelha(): return base.fazer(globals())
