"""Rota 9 (Porto -> Aveiro), proposta. 64 x 160, celulas novas (2..3, 0..4). Entra a norte por (46,9), sai a sul por (48,159). Sempre junto ao mar."""
import base
W, H = 64, 160
CAM = [(46, 9, 47, 19), (28, 18, 47, 19), (28, 18, 29, 41), (28, 40, 53, 41), (52, 40, 53, 57), (30, 56, 53, 57), (30, 56, 31, 77), (30, 76, 57, 77), (56, 76, 57, 91), (40, 90, 57, 91), (40, 90, 41, 95), (40, 112, 41, 123), (24, 122, 41, 123), (24, 122, 25, 141), (24, 140, 49, 141), (48, 140, 49, 159)]
PASSADICO = [(40, 96, 41, 111), (16, 28, 27, 29), (16, 66, 29, 67), (18, 130, 23, 131)]
AGUA = [(0, 0, 9, 159), (34, 98, 51, 109), (0, 148, 39, 159)]
AREIA = [(10, 0, 19, 147), (20, 20, 21, 34), (20, 60, 22, 80)]
PENHASCO = [(6, 44, 27, 45), (6, 92, 27, 93), (6, 116, 21, 117)]
CLAREIRAS = [(10, 12, 27, 147), (30, 22, 44, 38), (32, 42, 50, 54), (32, 60, 46, 74), (30, 80, 54, 88), (26, 94, 56, 114), (28, 126, 46, 138), (42, 118, 54, 134), (40, 143, 58, 156), (48, 20, 58, 36)]
ALTA = [(31, 22, 43, 26), (30, 30, 35, 37), (42, 28, 47, 37), (22, 32, 26, 40), (34, 43, 50, 47), (34, 50, 42, 54), (33, 61, 46, 65), (33, 67, 36, 74), (22, 68, 27, 78), (32, 80, 40, 87), (44, 80, 53, 88), (28, 96, 33, 110), (52, 100, 56, 112), (28, 128, 44, 137), (22, 100, 25, 112), (44, 122, 52, 132), (51, 143, 57, 155)]
PREDIOS = [dict(n=1, tipo='passagem', nome='Casa de passagem do Porto', x=44, y=0, w=6, h=9, portas=[(46, 9), (46, -1)]), dict(n=3, tipo='pedracap', nome='Capela do Senhor da Pedra, numa rocha na praia', x=11, y=22, w=5, h=6, portas=[(13, 28)], sobre='areia'),
           dict(n=5, tipo='palheiro', nome='Casa de pescadores de Espinho: cura a equipa', x=36, y=51 - 16, w=5, h=5, portas=[(38, 40)]), dict(n=7, tipo='feira', nome='Castelo de Santa Maria da Feira', x=38, y=66, w=13, h=10, portas=[(44, 76)]),
           dict(n=12, tipo='azul', nome='Casa de azulejos de Ovar: troca de Pokémon', x=33, y=117, w=5, h=5, portas=[(35, 122)])]
CLAREIRAS += [(10, 26, 17, 30)]
FIGURAS = [('barco', 14, 50), ('barco', 15, 56), ('moliceiro', 26, 152), ('boia', 4, 70)]
ITENS = [(12, 40), (12, 90), (50, 36), (55, 95), (11, 112), (12, 144), (57, 156)]
PONTOS = [(2, 'Treinador 1', 37, 19), (4, 'Praia: pesca, banhistas e um item', 14, 36), (6, 'Dois treinadores, na lota de Espinho', 53, 50), (8, 'Esporão de pedra: fecha a praia', 18, 93), (9, 'Treinador 4', 57, 84), (10, 'Passadiço sobre a Barrinha de Esmoriz', 40, 104), (11, 'Dunas com erva alta', 23, 106), (13, 'Treinador 5, no pinhal', 25, 134), (14, 'Começa a ria: primeiro moliceiro', 34, 146)]
CAM += [(18, 130, 19, 131)][:0]
MATA = [(36, 20, 39, 21), (48, 22, 51, 25), (44, 58, 47, 59), (52, 60, 55, 63), (52, 78, 53, 79), (28, 80, 29, 83), (44, 92, 47, 95), (44, 112, 49, 113), (28, 112, 33, 115), (26, 126, 27, 127), (46, 128, 47, 131), (42, 144, 45, 147), (42, 150, 43, 153)]
INICIO = (46, 9); SAIDA = (48, 159)
def grelha(): return base.fazer(globals(), 'arvore')
