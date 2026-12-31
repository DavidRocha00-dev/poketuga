"""Rota 7 (Peso da Regua -> Entre-os-Rios), proposta. 96 x 64, celulas (23..25, 11..12). Entra em (95,12), sai a oeste por (0,43), na estrada de leste de Entre-os-Rios. O Douro acompanha."""
import base
W, H = 96, 64
CAM = [(66, 12, 95, 13), (66, 4, 67, 13), (42, 4, 67, 5), (42, 4, 43, 25), (24, 24, 43, 25), (24, 24, 25, 44), (6, 43, 25, 44), (76, 14, 77, 20), (26, 40, 45, 41)]
LARGO = [(46, 22, 52, 23), (12, 40, 18, 42)]
CARRIL = [(46, 15, 95, 16)]
PENHASCO = [(44, 13, 45, 18)]
AGUA = [(56, 22, 95, 29), (56, 22, 63, 57), (0, 54, 63, 57)]
CLAREIRAS = [(62, 8, 95, 21), (38, 2, 64, 12), (30, 18, 55, 52), (8, 26, 30, 52), (18, 20, 44, 36), (0, 50, 55, 53)]
VINHA = [(68, 7, 90, 7), (68, 9, 90, 9), (46, 8, 60, 8), (46, 10, 60, 10)]
ALTA = [(80, 11, 86, 14), (68, 17, 74, 20), (79, 17, 92, 20), (52, 4, 57, 5), (44, 26, 54, 36), (28, 27, 40, 37), (26, 18, 40, 22), (9, 28, 20, 33), (28, 43, 44, 50), (8, 46, 22, 51), (48, 40, 54, 50)]
PREDIOS = [dict(n=3, tipo='solar', nome='Casa de Tormes, em Baião', x=47, y=17, w=5, h=5, portas=[(49, 22)]), dict(n=6, tipo='casa', nome='Barqueiro: cura a equipa', x=13, y=35, w=5, h=5, portas=[(15, 40)]),
           dict(n=9, tipo='passagem', nome='Casa de passagem de Entre-os-Rios', x=0, y=40, w=6, h=7, portas=[(-1, 43), (6, 43)])]
CAM += [(44, 22, 45, 23)]
FIGURAS = [('anta', 34, 31), ('rabelo', 58, 44), ('rabelo', 30, 55), ('pipas', 53, 24)]
ITENS = [(94, 20), (40, 2 + 1), (33, 33), (46, 51), (9, 26 + 1), (54, 38)]
PONTOS = [(1, 'Treinador 1', 88, 13), (2, 'Linha do Douro, com passagem de nível para a margem', 78, 18), (4, 'Treinador 2, nas vinhas', 48, 5), (5, 'Anta da Aboboreira, com um item', 37, 32), (7, 'Treinador 3', 25, 38), (8, 'Rio Douro: pesca, e barcos rabelos', 54, 46)]
INICIO = (95, 12); SAIDA = (6, 43)
def grelha(): return base.fazer(globals(), 'arvore')
