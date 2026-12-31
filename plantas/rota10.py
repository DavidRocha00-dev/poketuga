"""Rota 10 (Aveiro -> Viseu), proposta. 128 x 64, celulas novas (4..7, 5..6). Entra em (0,37), sai em (127,19). Sobe o vale do Vouga."""
import base
W, H = 128, 64
CAM = [(0, 37, 33, 38), (32, 37, 33, 52), (32, 51, 61, 52), (60, 36, 61, 52), (60, 36, 75, 37), (86, 36, 103, 37), (102, 12, 103, 37), (90, 12, 103, 13), (104, 19, 127, 20), (104, 29, 114, 30)]
PONTE = [(76, 36, 85, 37)]
AGUA = [(0, 24, 83, 29), (78, 30, 83, 47), (78, 42, 127, 47), (6, 44, 24, 57), (111, 9, 118, 12)]
PENHASCO = [(104, 0, 127, 8)]
QUEDA = [(113, 0, 116, 8)]
CLAREIRAS = [(2, 32, 36, 61), (26, 40, 58, 61), (38, 32, 74, 48), (86, 14, 100, 34), (86, 4, 101, 11), (86, 38, 108, 41), (104, 9, 125, 18), (104, 21, 125, 28), (62, 48, 74, 60)]
ALTA = [(6, 33, 14, 36), (18, 33, 28, 36), (26, 44, 31, 60), (34, 54, 46, 60), (50, 54, 60, 60), (40, 32, 56, 40), (62, 39, 72, 46), (64, 49, 73, 58), (88, 15, 99, 22), (88, 27, 99, 34), (88, 5, 98, 9), (116, 21, 124, 27), (105, 14, 110, 18)]
PREDIOS = [dict(n=4, tipo='estacao', nome='Antiga estação do Vouga', x=44, y=44, w=9, h=7, portas=[(48, 51)]), dict(n=10, tipo='termas', nome='Termas de São Pedro do Sul: cura a equipa', x=105, y=23, w=9, h=6, portas=[(109, 29)])]
FIGURAS = [('anta', 94, 10), ('barco', 14, 50)]
ITENS = [(3, 60), (57, 33), (73, 59), (87, 40), (100, 5), (124, 10)]
PONTOS = [(1, 'Treinador 1', 13, 38), (2, 'Pateira de Fermentelos: lagoa com pesca', 24, 47), (3, 'Treinador 2', 33, 45), (5, 'Treinador 3', 61, 44), (6, 'Ponte alta do comboio, hoje ecopista', 80, 37), (7, 'Rio Vouga: pesca', 77, 41), (8, 'Anta de Antelas', 92, 12), (9, 'Dois treinadores', 103, 25), (11, 'Cascata da Cabreia', 114, 13), (12, 'Treinador 6, à chegada', 118, 20)]
INICIO = (0, 37); SAIDA = (127, 19)
def grelha(): return base.fazer(globals(), 'arvore')
