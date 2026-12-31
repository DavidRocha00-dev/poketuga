"""Rota 12 (Serra da Estrela -> Coimbra), proposta. 128 x 64, celulas novas (10..13, 7..8). Entra em (127,43), sai em (0,19). Aldeias de xisto e o Mondego."""
import base
W, H = 128, 64
CAM = [(96, 43, 127, 44), (96, 22, 97, 44), (76, 22, 97, 23), (76, 22, 77, 51), (64, 50, 77, 51), (44, 50, 57, 51), (44, 34, 45, 51), (20, 34, 45, 35), (20, 19, 21, 35), (0, 19, 21, 20)]
PONTE = [(58, 50, 63, 51)]
AGUA = [(58, 0, 63, 63), (0, 56, 57, 63)]
PENHASCO = [(18, 42, 41, 46)]
CLAREIRAS = [(98, 24, 124, 42), (98, 45, 124, 60), (78, 26, 94, 58), (78, 8, 100, 20), (64, 10, 75, 48), (64, 53, 76, 61), (46, 20, 57, 48), (24, 22, 42, 33), (2, 8, 18, 17), (2, 23, 18, 54), (18, 47, 42, 55), (22, 36, 42, 41)]
ALTA = [(98, 26, 112, 32), (100, 48, 122, 58), (80, 27, 93, 38), (80, 43, 92, 56), (79, 10, 98, 19), (65, 12, 74, 24), (65, 32, 74, 46), (65, 54, 75, 60), (47, 22, 56, 32), (47, 38, 56, 47), (4, 9, 17, 16), (3, 25, 17, 36), (3, 42, 14, 53), (24, 50, 40, 54), (32, 23, 41, 30)]
PREDIOS = [dict(n=2, tipo='xisto', nome='Casa de xisto do Piódão: cura a equipa', x=101, y=38, w=5, h=5, portas=[(103, 43)]), dict(n=3, tipo='piodao', nome='Igreja branca do Piódão', x=108, y=36, w=7, h=7, portas=[(111, 43)]), dict(n=0, tipo='xisto', nome='a', x=117, y=38, w=5, h=5, portas=[(119, 43)])]
FIGURAS = [('moinho', 26, 26), ('moinho', 30, 31), ('moinho', 26, 32 + 8), ('livraria', 24, 47), ('livraria', 29, 47), ('livraria', 34, 47)]
ITENS = [(124, 25), (99, 59), (79, 57), (99, 9), (64, 61), (57, 21), (3, 9), (41, 55), (3, 53)]
PONTOS = [(1, 'Treinador 1', 124, 44), (4, 'Treinador 2', 97, 32), (5, 'Dois treinadores, na mata', 77, 36), (6, 'Ponte sobre o Alva: pesca', 60, 51), (7, 'Treinador 5', 45, 42), (8, 'Moinhos de Penacova', 28, 29), (9, 'Livraria do Mondego: rochas que parecem livros', 30, 49), (10, 'Rio Mondego: pesca', 16, 55), (11, 'Treinador 6, à chegada', 11, 20)]
INICIO = (127, 43); SAIDA = (0, 19)
def grelha(): return base.fazer(globals(), 'arvore')
