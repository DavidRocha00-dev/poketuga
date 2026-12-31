"""Miranda do Douro, proposta. 64 x 64, celulas (29..30, 7..8). Entra a norte por (12,-1) e sai a oeste por (-1,44). A cidade acaba a pique sobre o Douro; do outro lado e Espanha."""
import base
W, H = 64, 64
CALCADA = [(12, 9, 13, 45), (6, 44, 38, 45), (12, 15, 38, 16), (5, 18, 11, 19), (4, 28, 11, 29), (14, 30, 35, 31), (17, 26, 33, 33), (18, 43, 33, 43), (34, 17, 35, 44), (36, 25, 39, 26), (36, 37, 39, 38), (36, 46, 37, 53), (24, 52, 41, 53)]
PONTE = [(42, 52, 55, 53)]
CAM = [(56, 52, 58, 53)]
AGUA = [(46, 0, 51, 63)]
QUEDA = [(46, 54, 51, 56)]
PENHASCO = [(42, 0, 45, 63), (52, 0, 55, 63)]
JARDINS = [(20, 28, 22, 29), (28, 28, 30, 29), (15, 40, 17, 42), (15, 47, 24, 48), (37, 28, 39, 29)]
MATA = [(0, 0, 9, 11), (16, 0, 41, 5), (0, 48, 13, 63), (14, 56, 41, 63), (56, 0, 63, 51), (56, 54, 63, 63), (0, 20, 1, 40), (60, 52, 63, 53)]
ALTA = [(16, 50, 21, 54), (2, 32, 6, 38)]
PREDIOS = [dict(n=1, tipo='passagem', nome='Casa de passagem da Rota 5', x=10, y=0, w=6, h=9, portas=[(12, 9), (12, -1)]), dict(n=2, tipo='centro', nome='Centro Pokémon', x=4, y=14, w=6, h=4, portas=[(6, 18)]), dict(n=3, tipo='loja', nome='Loja', x=4, y=24, w=6, h=4, portas=[(5, 28)]),
           dict(n=4, tipo='ruina', nome='Ruínas do castelo', x=18, y=8, w=11, h=7, portas=[(23, 15)]), dict(n=5, tipo='arco', nome='Porta gótica da muralha', x=10, y=21, w=6, h=2, portas=[(12, 23), (13, 23)], passa=[12, 13]),
           dict(n=6, tipo='museu', nome='Museu da Terra de Miranda', x=17, y=20, w=7, h=6, portas=[(20, 26)]), dict(n=7, tipo='solar', nome='Câmara Municipal', x=25, y=20, w=7, h=6, portas=[(28, 26)]),
           dict(n=9, tipo='se', nome='Concatedral', x=20, y=34, w=11, h=9, portas=[(25, 43)]), dict(n=0, tipo='casa', nome='a', x=36, y=20, w=5, h=5, portas=[(38, 25)]), dict(n=0, tipo='casa', nome='b', x=36, y=32, w=5, h=5, portas=[(38, 37)]),
           dict(n=10, tipo='casa', nome='Artesã das capas de honras', x=26, y=47, w=5, h=5, portas=[(28, 52)]), dict(n=14, tipo='passagem', nome='Casa de passagem da Rota 6', x=0, y=41, w=6, h=7, portas=[(-1, 44), (6, 44)])]
MUROS = [(2, 22, 9, 22), (16, 19, 33, 19)]
CALCADA_ = 0
FIGURAS = [('burro', 8, 35)]
ITENS = [(20, 53), (30, 7), (40, 48)]
PONTOS = [(8, 'Praça D. João III, com pauliteiros a dançar', 25, 31), (11, 'Miradouro sobre as arribas', 40, 40), (12, 'Barragem de Miranda, com queda de água', 48, 52), (13, 'Fronteira com Espanha: fechada por um guarda', 57, 53)]
INICIO = (12, 9); SAIDA = (6, 44)
def altura(x, y): return None if (42 <= x <= 45 or 52 <= x <= 55) and not 52 <= y <= 53 else 0
def grelha(): return base.fazer(globals())
