"""Porto e Gaia, proposta. 128 x 96, celulas (14..17, 11..13). Entra a leste por (128,36), sai a sul por (84,96) para a Rota 9 (Aveiro).
Duas alturas: a cidade alta (1), a Ribeira, a Foz e o cais de Gaia (0). A ponte Luis I liga as duas partes altas."""
import base
W, H = 128, 96
CALCADA = [(36, 9, 58, 10), (43, 11, 44, 27), (50, 11, 51, 27), (38, 28, 57, 31), (4, 27, 42, 28), (2, 13, 42, 14), (51, 18, 113, 19), (90, 3, 91, 30), (56, 31, 119, 32), (60, 33, 61, 44), (30, 42, 62, 43), (84, 33, 85, 44), (66, 43, 83, 44), (86, 43, 119, 44), (118, 19, 119, 44), (114, 36, 121, 37), (106, 13, 107, 17),
           (28, 29, 29, 43), (16, 38, 17, 44), (18, 38, 27, 39), (110, 18, 119, 19),
           (60, 48, 61, 52), (34, 53, 81, 55), (14, 48, 30, 50), (16, 51, 30, 55),
           (34, 66, 78, 68), (34, 75, 78, 76), (34, 69, 35, 74), (76, 69, 78, 74), (74, 80, 91, 81), (84, 82, 85, 86), (90, 82, 91, 89), (92, 88, 112, 89)]
PONTE = [(84, 45, 85, 79), (4, 56, 9, 57)]
AGUA = [(0, 45, 7, 95), (0, 56, 127, 65), (0, 66, 29, 95)]
AREIA = [(8, 48, 13, 55)]
PENHASCO = [(8, 45, 127, 47), (30, 77, 127, 79), (82, 48, 83, 55), (86, 48, 87, 55), (80, 66, 83, 76), (86, 66, 87, 76), (30, 66, 31, 76), (31, 48, 32, 55), (0, 45, 7, 47)]
ESCADA = [(60, 45, 61, 47), (16, 45, 17, 47), (76, 77, 77, 79)]
JARDINS = [(45, 11, 49, 27), (8, 30, 14, 36), (18, 30, 26, 31), (18, 35, 26, 36), (2, 15, 12, 16), (92, 82, 96, 86), (60, 11, 64, 12), (64, 34, 66, 41), (80, 34, 82, 41)]
MATA = [(0, 0, 35, 1), (59, 0, 89, 1), (92, 0, 127, 1), (0, 2, 1, 43), (120, 2, 127, 31), (120, 40, 127, 44), (88, 48, 127, 55), (88, 66, 127, 76), (30, 80, 71, 95), (72, 84, 81, 95), (114, 80, 127, 95), (88, 90, 113, 95), (2, 41, 13, 44)]
ALTA = [(18, 40, 26, 44), (32, 15, 40, 18)]
B = 'ribeira'
PREDIOS = [dict(n=1, tipo='passagem', nome='Casa de passagem da Rota 8', x=122, y=33, w=6, h=7, portas=[(121, 36), (128, 36)]), dict(n=2, tipo='centro', nome='Centro Pokémon', x=112, y=39, w=6, h=4, portas=[(114, 43)]), dict(n=3, tipo='loja', nome='Loja', x=56, y=14, w=6, h=4, portas=[(57, 18)]),
           dict(n=4, tipo='ferro', nome='Ginásio do Porto (Aço): ponte de ferro em obras', x=97, y=34, w=13, h=9, portas=[(103, 43)]), dict(n=5, tipo='camarap', nome='Câmara do Porto', x=40, y=0, w=15, h=9, portas=[(47, 9)]),
           dict(n=8, tipo='clerigos', nome='Torre dos Clérigos', x=20, y=18, w=7, h=9, portas=[(23, 27)]), dict(n=9, tipo='solar', nome='Livraria Lello', x=14, y=22, w=5, h=5, portas=[(16, 27)]), dict(n=10, tipo='carmo', nome='Igreja do Carmo, de azulejo', x=3, y=19, w=9, h=8, portas=[(7, 27)]),
           dict(n=11, tipo='cristal', nome='Palácio de Cristal', x=3, y=5, w=11, h=8, portas=[(8, 13)]), dict(n=12, tipo='musica', nome='Casa da Música', x=18, y=5, w=11, h=8, portas=[(23, 13)]),
           dict(n=13, tipo='estacao', nome='Estação de São Bento', x=66, y=24, w=11, h=7, portas=[(71, 31)]), dict(n=14, tipo='museu', nome='Mercado do Bolhão', x=66, y=11, w=13, h=7, portas=[(72, 18)]), dict(n=15, tipo='carmo', nome='Capela das Almas', x=81, y=11, w=7, h=7, portas=[(84, 18)]),
           dict(n=16, tipo='solar', nome='Café Majestic', x=93, y=13, w=3, h=5, portas=[(94, 18)]), dict(n=17, tipo='dragao', nome='Estádio do Dragão', x=99, y=3, w=15, h=10, portas=[(106, 13)]),
           dict(n=18, tipo='se', nome='Sé do Porto', x=68, y=34, w=11, h=9, portas=[(73, 43)]), dict(n=19, tipo='camara', nome='Palácio da Bolsa', x=34, y=34, w=13, h=8, portas=[(40, 42)]), dict(n=20, tipo='igreja', nome='São Francisco', x=50, y=35, w=7, h=7, portas=[(53, 42)]),
           dict(n=0, tipo='azul', nome='a', x=93, y=26, w=3, h=5, portas=[(94, 31)]), dict(n=0, tipo='azul', nome='b', x=98, y=26, w=5, h=5, portas=[(100, 31)]), dict(n=0, tipo='casa', nome='c', x=105, y=26, w=5, h=5, portas=[(107, 31)]), dict(n=0, tipo='azul', nome='d', x=112, y=26, w=5, h=5, portas=[(114, 31)]), dict(n=0, tipo='casa', nome='e', x=79, y=26, w=5, h=5, portas=[(81, 31)]),
           dict(n=21, tipo=B, nome='Casas da Ribeira', x=36, y=48, w=11, h=5, portas=[(41, 53)]), dict(n=0, tipo=B, nome='f', x=48, y=48, w=11, h=5, portas=[(53, 53)]), dict(n=0, tipo=B, nome='g', x=65, y=48, w=11, h=5, portas=[(70, 53)]),
           dict(n=26, tipo='caves', nome='Caves do vinho do Porto', x=37, y=69, w=13, h=6, portas=[(43, 75)]), dict(n=0, tipo='caves', nome='h', x=51, y=69, w=13, h=6, portas=[(57, 75)]), dict(n=0, tipo='caves', nome='i', x=65, y=69, w=11, h=6, portas=[(70, 75)]),
           dict(n=27, tipo='pilar', nome='Mosteiro da Serra do Pilar', x=98, y=80, w=13, h=8, portas=[(104, 88)]), dict(n=0, tipo='azul', nome='j', x=24, y=50, w=0, h=0, portas=[]), dict(n=29, tipo='passagem', nome='Casa de passagem da Rota 9', x=82, y=87, w=6, h=9, portas=[(84, 86), (84, 96)])]
PREDIOS = [p for p in PREDIOS if p['w']]
CHAFARIZ = [(62, 53)]
FIGURAS = [('rabelo', 38, 65), ('rabelo', 52, 65), ('rabelo', 66, 65), ('farol', 4, 56), ('eletrico', 22, 53), ('estatua', 47, 29), ('guindaste', 100, 46), ('cruzeiro', 78, 44)]
ITENS = [(3 + 6, 54), (26, 43), (115, 10), (36, 72), (112, 82), (89, 8)]
PONTOS = [(6, 'Avenida dos Aliados', 47, 20), (7, 'Praça da Liberdade', 53, 30), (22, 'Praça da Ribeira e cais', 62, 55), (23, 'Foz do Douro: praia, molhe e farol', 11, 52), (24, 'Ponte Luís I', 85, 60), (25, 'Cais de Gaia, com barcos rabelos', 60, 67), (28, 'Jardim do Morro', 92, 82)]
INICIO = (121, 36); SAIDA = (84, 86)
def altura(x, y):
    if 84 <= x <= 85 and 45 <= y <= 79: return 1
    if (45 <= y <= 47 and x >= 8) or (77 <= y <= 79 and x >= 30): return None
    return 1 if y <= 44 or y >= 80 else 0
def grelha(): return base.fazer(globals())
