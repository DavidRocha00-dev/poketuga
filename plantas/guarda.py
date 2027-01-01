"""Guarda, proposta. 64 x 96, celulas novas (15..16, 3..5). Entra a oeste por (6,75), sai a sul por (42,86) para a serra. A cidade mais alta: Se e judiaria no alto (1), com neve; o resto em baixo (0)."""
import base
W, H = 64, 96; CHAO = 'granito'; NEVE = [(0, 0, 63, 43)]
CALCADA = [(8, 24, 57, 29), (31, 30, 32, 40), (6, 37, 57, 38), (31, 44, 32, 74), (4, 57, 61, 58), (6, 75, 55, 76), (42, 77, 43, 86), (45, 12, 47, 23)]
ESCADA = [(31, 41, 32, 43)]
PENHASCO = [(0, 41, 63, 43)]
MATA = [(0, 0, 40, 5), (52, 0, 63, 5), (0, 6, 3, 40), (60, 6, 63, 40), (0, 59, 1, 71), (0, 80, 7, 95), (58, 60, 63, 95), (8, 92, 39, 95), (46, 90, 57, 95), (0, 44, 1, 56)]
MATA += [(8, 62, 11, 67), (46, 62, 55, 65), (20, 46, 29, 49), (6, 46, 9, 49), (50, 45, 57, 48)]
JARDINS = [(10, 30, 28, 30), (36, 30, 55, 30), (14, 59, 26, 60)]
ALTA = [(10, 79, 24, 89), (28, 80, 38, 90), (47, 79, 56, 87), (5, 10, 12, 20)]
PREDIOS = [dict(n=1, tipo='passagem', nome='Casa de passagem da Rota 11', x=0, y=72, w=6, h=7, portas=[(-1, 75), (6, 75)]), dict(n=2, tipo='centro', nome='Centro Pokémon', x=14, y=53, w=6, h=4, portas=[(16, 57)]), dict(n=3, tipo='loja', nome='Loja', x=5, y=53, w=6, h=4, portas=[(6, 57)]),
           dict(n=4, tipo='gelo', nome='Ginásio da Guarda (Gelo): curral de gelo', x=35, y=49, w=13, h=8, portas=[(41, 57)]), dict(n=5, tipo='segotica', nome='Sé da Guarda', x=15, y=14, w=13, h=10, portas=[(21, 24)]), dict(n=7, tipo='torre', nome='Torre de Menagem', x=44, y=6, w=5, h=6, portas=[(46, 12)]),
           dict(n=8, tipo='torre', nome='Torre dos Ferreiros', x=35, y=18, w=5, h=6, portas=[(37, 24)]), dict(n=9, tipo='solar', nome='Antiga Câmara', x=49, y=17, w=9, h=7, portas=[(53, 24)]), dict(n=11, tipo='museu', nome='Sanatório dos bons ares', x=51, y=50, w=9, h=7, portas=[(55, 57)]),
           dict(n=10, tipo='casa', nome='Casas da judiaria', x=8, y=32, w=5, h=5, portas=[(10, 37)]), dict(n=0, tipo='casa', nome='b', x=16, y=32, w=5, h=5, portas=[(18, 37)]), dict(n=0, tipo='casa', nome='c', x=24, y=32, w=5, h=5, portas=[(26, 37)]), dict(n=0, tipo='casa', nome='d', x=36, y=32, w=5, h=5, portas=[(38, 37)]), dict(n=0, tipo='casa', nome='e', x=44, y=32, w=5, h=5, portas=[(46, 37)]),
           dict(n=0, tipo='casa', nome='f', x=12, y=70, w=5, h=5, portas=[(14, 75)]), dict(n=13, tipo='casa', nome='Criadora de cães da serra', x=20, y=70, w=5, h=5, portas=[(22, 75)]), dict(n=0, tipo='casa', nome='g', x=47, y=70, w=5, h=5, portas=[(49, 75)]),
           dict(n=14, tipo='passagem', nome='Casa de passagem da Serra da Estrela', x=40, y=87, w=6, h=9, portas=[(42, 86), (42, 96)])]
FIGURAS = [('estatua', 30, 27), ('ovelha', 38, 62), ('ovelha', 41, 63), ('ovelha', 36, 64)]
ITENS = [(5, 11), (57, 13), (3, 66), (11, 88), (56, 78)]
PONTOS = [(6, 'Praça Velha, com D. Sancho I', 27, 28), (12, 'Estrada de Castelo Branco: fechada por agora', 61, 57), (15, 'Miradouro: encontro com a Ordem', 55, 38)]
INICIO = (6, 75); SAIDA = (42, 86)
def altura(x, y): return None if 41 <= y <= 43 else 1 if y <= 40 else 0
def grelha(): return base.fazer(globals())
