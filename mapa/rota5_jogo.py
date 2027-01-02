"""Rota 5 (Braganca - Miranda do Douro): planalto mirandes, seco e aberto, cortado ao meio pelo vale do Sabor. Planta: plantas/rota5.py. Cabecalho 42 (eventos 39, guioes 247, textos 394). Casas: 214 Outeiro, 215 abrigo dos burros."""
import struct, sys, os
sys.path.insert(0, '/home/claude/plantas')
import rota5 as P5, genmapa as G, volume as V, rota1_jogo as R1, zona_jogo as ZJ, vreal_jogo as VR, guiao as GU, braga_jogo as BR, zona_tex as ZT, rota3_tex, edificios as ED
from zona_jogo import N, S, O, L, B
CAB, CX, CY, AREA, GUI, TXT = 42, 28, 3, 112, 247, 394; CASAS = {'Casa de Outeiro': 214, 'Abrigo dos burros de Miranda: cura a equipa': 215}; EV = {CAB: 39, 214: 201, 215: 202}
# o Sabor corre num vale fundo: desce-se um patamar a norte e sobem-se dois a sul (Miranda fica mais alta do que Braganca)
P5.PENHASCO[:] = [(0, 48, 63, 50), (0, 66, 63, 71)]; P5.ESCADA[:] = [(38, 48, 39, 50), (38, 66, 39, 71)]
P5.LARGO.append((23, 29, 25, 31)); P5.CAM[:] = [(38, 51, 39, 73) if q == (38, 51, 39, 71) else (18, 72, 39, 73) if q == (18, 70, 39, 71) else (18, 72, 19, 91) if q == (18, 70, 19, 91) else q for q in P5.CAM]
P5.ALTA[:] = [(44, 74, 56, 79) if q == (44, 66, 56, 76) else (10, 74, 16, 81) if q == (10, 66, 16, 74) else q for q in P5.ALTA]
def altura(x, y): return 0 if y < 48 else None if y <= 50 or 66 <= y <= 71 else -1 if y < 66 else 1
def grelha():
    g = P5.grelha()
    for y in range(86, 90): g[y][8:12] = ['erva'] * 4                         # recanto ao lado do cercado: entrada da hidden grotto (grottos_jogo.py)
    return g
P = ZJ.planta(P5, grelha=grelha, FUNDO=6, altura=altura, ALTA=P5.ALTA, FIGURAS=P5.FIGURAS + [('burro', 36, 90 - 3), ('meda', 44, 31), ('meda', 48, 44), ('meda', 8, 13), ('meda', 24, 105), ('meda', 30, 108), ('meda', 52, 81), ('meda', 12, 58 + 6), ('cruzeiro', 25, 32 - 2), ('poco', 31, 85 - 1)],
              CASTANHEIROS=[(32, 12), (8, 41), (56, 30), (46, 64), (40, 86), (14, 96)], MUROS=[(42, 28, 46, 28), (29, 80, 40, 80), (29, 92, 35, 92), (15, 46, 32, 46), (40, 24, 40, 30), (22, 104, 28, 104), (47, 109, 57, 109)])
P5.ALTA[:] = [(28, 75, 38, 78) if q == (28, 74, 38, 82) else (22, 94, 44, 102) if q == (22, 94, 44, 102) else q for q in P5.ALTA]
P.FIGURAS = [('pombal', 54, 44) if q == ('pombal', 54, 46) else q for q in P.FIGURAS if q != ('burro', 33, 88)] + [('burro', 33, 89)]
P.MUROS = [q for q in P.MUROS if q != (40, 24, 40, 30)] + [(41, 27, 41, 27)][:0]
PLACAS = {1: (27, 3), 2: (15, 30), 3: (41, 33), 4: (37, 46), 5: (41, 56), 8: (41, 64), 6: (21, 88), 7: (46, 122)}
def igreja(F, q): ED.igreja_torres(F, q, None, h=2.9, ht=4.5, coruchel=False, rosa=True)
def casa(F, q): ED.casa_pedra(F, q, q['n'] == 9)
casa.chave = lambda q: 'casa pedra %d' % (q['n'] == 9)
def mais(s, t, poe, fecha, predio, res): ZJ.fecha_figuras(P, fecha)
Z = ZJ.Zona('rota5', P, CX, CY, CAB, AREA, None, entram=CASAS, placas=PLACAS, passagens=[(28, 0, 'N'), (29, 0, 'N'), (44, 127, 'S'), (45, 127, 'S')], mais=mais, desenhos={'igreja': igreja, 'casa': casa})
ZONAS = [Z]
def novas(pk): return {**ZT.tons(pk, .85, (.88, .78, .66), ZT.PALHA), ('slope', 'slope_pl'): (rota3_tex.rocha, ZT.molha(rota3_tex.PAL_ROCHA, (1.0, .96, .9)), 0)}
TEXTURAS = [novas]
g = GU.Guiao(GUI, TXT, 'rota5', 'Rota 5: placas, gente, casas'); f = g.fala
PL = {1: g.placa('Rota 5\\nBragança - Miranda do Douro'), 2: g.placa('Santo Cristo de Outeiro\\nIgreja antiga'), 3: g.placa('Pombais tradicionais\\nCuidado com os ninhos'), 4: g.placa('Escadas para o vale\\nRio Sabor'), 5: g.placa('Rio Sabor\\nBom para a pesca'), 6: g.placa('Abrigo dos burros\\nEntra e descansa'), 8: g.placa('Escadas para o planalto\\nMiranda fica lá em cima'), 7: g.placa('Miranda do Douro\\nPela casa de passagem')}
T_IGR = f('Igreja do Santo Cristo de Outeiro. É grande demais para uma aldeia tão pequena.|A porta está fechada.'); T_POMBAL = f('Um pombal em forma de ferradura.|Lá dentro ouve-se: gru, gru, gru.'); T_BURRO = f('Um burro de Miranda. Tem o pelo comprido e um ar muito sossegado.|Olha para ti e continua a mastigar.')
GN = [f('Vêm de longe ver a igreja de Outeiro.|Eu moro aqui ao lado e só lá vou ao domingo.'), f('Os burros estão no cercado. Podes chegar-te, que não mordem.|Se estiveres cansado, entra no abrigo.'), f('O Sabor dantes corria à vontade.|Agora há dias em que nem se mexe.')]
CASA = {214: g.da('ITEM_HARD_STONE', 'FLAG_GOT_HARD_STONE_FROM_ARTHUR', 'Andei a lavrar e a terra só dá pedras!|Esta é das boas. Leva-a, que eu já tenho muitas.', 'Num Pokémon do tipo Rocha, essa pedra faz diferença.'), 215: g.cura('Aqui tratamos dos burros de Miranda. E dos Pokémon também!|Queres que tratemos dos teus?', 'Pronto! Até ficaram com o pelo a brilhar.', 'Está bem. Se mudares de ideias, já sabes.')}
TREINAM = {560: ('Lázaro', 'CAMPER', [('GROWLITHE', 17), ('DODUO', 17)], 'Dormi ao relento nos lameiros.|Acordei cheio de vontade de combater!', 'Devia ter dormido mais.', 'De noite aqui veem-se as estrelas todas.'),
           547: ('Evaristo', 'HIKER', [('GEODUDE', 17), ('MACHOP', 18), ('PHANPY', 18)], 'O planalto é todo plano.|Até chegares ao vale!', 'Caí por ali abaixo.', 'Desce devagar. As escadas são de pedra.'),
           555: ('Delfim', 'BIRD_KEEPER_GS', [('PIDGEOTTO', 18), ('FARFETCHD', 18)], 'Os pombais são da minha família há cem anos.|Os meus pássaros não perdem com ninguém!', 'Pronto, perderam contigo.', 'Vou dar-lhes milho, que bem merecem.'),
           562: ('Rosália', 'PICNICKER', [('FLAAFFY', 18), ('MUDBRAY', 18)], 'Vim fazer um piquenique com os burros!|Combates enquanto o pão não torra?', 'Queimou-se o pão!', 'Leva um bocado de queijo. É da terra.'),
           349: ('Anacleto', 'POKEFAN_M', [('MUDBRAY', 19), ('PONYTA', 19)], 'O meu Mirandonk é teimoso como um burro.|Ah, espera... Ele é um burro!', 'Hoje não quis andar, o teimoso.', 'Miranda é já ali à frente.')}
def dados():
    g.gravar(); GU.treinadores(TREINAM); GU.nomes({'Route 38': 'Rota 5'})
    m = 'PIDGEOTTO STANTLER DODUO FURRET STANTLER GROWLITHE DODUO PONYTA FARFETCHD MAREEP PHANPY TAUROS'.split()
    GU.selvagens('ENCDATA_R38_ROUTE_38', (16, 16, 15, 16, 17, 17, 16, 17, 18, 17, 18, 18), m, m, 'HOOTHOOT STANTLER VENONAT ZUBAT NOCTOWL VENONAT HOOTHOOT MURKROW NOCTOWL MAREEP PHANPY MURKROW'.split(),
        [(16, 19, 'GOLDEEN'), (16, 19, 'MARILL'), (17, 20, 'POLIWAG'), (18, 20, 'GOLDUCK'), (19, 21, 'POLIWHIRL')], [(10, 13, 'MAGIKARP'), (10, 13, 'MAGIKARP'), (11, 14, 'GOLDEEN'), (11, 14, 'POLIWAG'), (12, 15, 'POLIWAG')], [(18, 20, 'GOLDEEN'), (18, 20, 'POLIWAG'), (18, 20, 'MAGIKARP'), (20, 20, 'BARBOACH'), (20, 20, 'CORPHISH')], [(35, 40, 'SEAKING'), (35, 40, 'POLIWHIRL'), (35, 40, 'GOLDEEN'), (38, 40, 'GYARADOS'), (40, 40, 'WHISCASH')])
def eventos():
    q = Z.g_; pessoa, porta, placa = R1.pessoa, R1.porta, R1.placa; tr = lambda i, fig, n, x, y, v, vi: pessoa(i, fig, 3000 + n - 1, *q((x, y)), v, treinador=1, vista=vi); it = lambda i, n, b, p: GU.item(i, n, b, *q(p), R1); p_ = {p['nome']: VR.porta_tile(p) for p in P.PREDIOS}
    pl = [placa(PL[k], *q(p)) for k, p in PLACAS.items()] + [placa(T_IGR, *q(p_['Santo Cristo de Outeiro']))] + [placa(T_POMBAL, *q((x + d, y + 1))) for n, x, y in P.FIGURAS if n == 'pombal' for d in (0, 1)] + [placa(T_BURRO, *q((x, y))) for n, x, y in P.FIGURAS if n == 'burro']
    pe = [pessoa(0, 331, GN[0], *q((32, 29)), O), pessoa(1, 328, GN[1], *q((28, 88)), L), pessoa(2, 347, GN[2], *q((35, 57)), S), tr(3, 345, 560, 14, 20, O, 2), tr(4, 333, 547, 37, 38, L, 2), tr(5, 323, 555, 34, 74, N, 2), tr(6, 346, 562, 45, 92, N, 2), tr(7, 328, 349, 49, 104, L, 2)]
    pe += [it(8 + i, n, b, P5.ITENS[i]) for i, (n, b) in enumerate([(7066, 1276), (7111, 1173), (7092, 1161), (7064, 1145), (7045, 1085), (7103, 1267)])]
    po = [porta(*q((28, 0)), 245, 0), porta(*q((29, 0)), 245, 0), porta(*q((44, 127)), 105, 1), porta(*q((45, 127)), 105, 1)] + [porta(*q(p_[n]), c, 0) for n, c in CASAS.items()]
    ev = {EV[CAB]: R1.ficheiro(pl, pe, po, [])}; F_ = {214: 330, 215: 331}
    for k, c in enumerate(CASAS.values()): ev[EV[c]] = R1.ficheiro([], [pessoa(0, F_[c], CASA[c], 5, 5, S)], [porta(4, 8, CAB, 4 + k)], [])
    return ev
def cabecalhos(arm9, matrizes): ZJ.cabecalho_zona(arm9, CAB, AREA, GUI, TXT, EV, CASAS.values())
