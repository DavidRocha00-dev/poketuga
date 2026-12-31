"""Serra da Estrela, proposta. 96 x 96, celulas novas (14..16, 6..8). Entra a norte por (74,0), sai a oeste por (0,75). Tres alturas: Torre (2), planalto com neve (1), vale glaciar (0). Do planalto ao vale so pela gruta de gelo."""
import base
W, H = 96, 96; NEVE = [(0, 0, 95, 47)]; BOCAS = [(38, 33), (80, 47)]
CAM = [(74, 0, 75, 17), (56, 16, 75, 17), (56, 16, 57, 39), (12, 38, 57, 39), (38, 34, 39, 37), (12, 34, 13, 37), (12, 18, 13, 30), (12, 18, 35, 19), (80, 48, 81, 63), (52, 62, 81, 63), (52, 62, 53, 83), (46, 82, 53, 83), (24, 82, 39, 83), (24, 66, 25, 83), (10, 66, 25, 67), (10, 66, 11, 76), (0, 75, 11, 76)]
PONTE = [(40, 82, 45, 83)]
AGUA = [(62, 24, 84, 35), (40, 48, 45, 95), (56, 48, 63, 54)]
PENHASCO = [(0, 45, 95, 47), (4, 31, 48, 33), (46, 0, 48, 30), (4, 0, 6, 30)]
QUEDA = [(58, 45, 61, 47)]
ESCADA = [(12, 31, 13, 33)]
CLAREIRAS = [(7, 6, 45, 30), (6, 34, 55, 44), (58, 18, 90, 42), (49, 4, 72, 15), (76, 6, 90, 22), (48, 48, 90, 61), (54, 64, 86, 84), (26, 50, 39, 81), (6, 50, 25, 65), (12, 68, 23, 90), (26, 84, 39, 92), (46, 84, 60, 92), (46, 56, 51, 81)]
MATA = [(0, 0, 3, 44), (92, 0, 95, 44)]
ALTA = [(50, 5, 62, 13), (77, 7, 89, 20), (59, 19, 66, 22), (70, 37, 88, 42), (16, 41, 34, 44), (42, 35, 54, 37), (15, 21, 26, 28), (32, 21, 43, 28), (64, 50, 78, 55), (73, 56, 78, 60), (56, 66, 72, 80), (76, 66, 85, 82), (28, 52, 38, 64), (27, 68, 31, 80), (34, 67, 39, 74), (8, 52, 22, 64), (13, 70, 22, 88), (47, 58, 51, 72), (47, 85, 58, 91), (83, 50, 89, 60)]
PREDIOS = [dict(n=2, tipo='chale', nome='Abrigo de montanha: cura a equipa', x=64, y=10, w=7, h=6, portas=[(67, 16)]), dict(n=6, tipo='radar', nome='Torre: o ponto mais alto do continente', x=20, y=9, w=11, h=9, portas=[(25, 18)]), dict(n=11, tipo='xisto', nome='Cabana do pastor', x=66, y=57, w=5, h=5, portas=[(68, 62)]), dict(n=13, tipo='museu', nome='Lanifício do burel, em Manteigas', x=32, y=76, w=7, h=6, portas=[(35, 82)])]
FIGURAS = [('boaestrela', 52, 33 + 8), ('ovelha', 72, 58), ('barroco', 80, 14), ('barroco', 30, 24), ('barroco', 60, 70), ('barroco', 16, 60), ('boneco', 72, 20)]
MINA = ((38, 34), (80, 48)); CUSTO_MINA = 90
ITENS = [(8, 7), (44, 7), (91 - 1, 41), (54, 44), (90, 49), (57, 57), (59, 91), (7, 51), (16, 87)]
PONTOS = [(1, 'Treinador 1, na neve', 75, 11), (3, 'Lagoa Comprida: pesca', 72, 37), (4, 'Senhora da Boa Estrela, esculpida na rocha', 52, 42), (5, 'Treinador 2', 57, 31), (7, 'Escadas para a Torre: desvio opcional', 12, 32), (8, 'Boca da gruta de gelo', 41, 35), (9, 'Saída da gruta, já no vale', 83, 50), (10, 'Poço do Inferno, com queda de água', 60, 52), (12, 'Vale do Zêzere, com dois treinadores', 53, 75), (14, 'Treinador 5', 25, 74)]
INICIO = (74, 0); SAIDA = (0, 75)
def altura(x, y):
    if 45 <= y <= 47 or (31 <= y <= 33 and 4 <= x <= 48) or (y <= 30 and (4 <= x <= 6 or 46 <= x <= 48)): return None
    return 0 if y >= 48 else 2 if y <= 30 and 7 <= x <= 45 else 1
def grelha(): return base.fazer(globals(), 'arvore')
