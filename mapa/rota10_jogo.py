"""Rota 10 (Aveiro - Viseu): vale do Vouga. Pateira de Fermentelos, antiga estacao, ponte alta do comboio, anta de Antelas, cascata da Cabreia e termas de Sao Pedro do Sul. Planta: plantas/rota10.py.
Cabecalho 37 (eventos 34, guioes 236, textos 383). Casas: 271 estacao, 272 termas. Casas de passagem: 99 (Aveiro, em aveiro_jogo.py) e 273 (Viseu)."""
import struct, sys, os
sys.path.insert(0, '/home/claude/plantas')
import rota10 as PR, volume as V, rota1_jogo as R1, zona_jogo as ZJ, vreal_jogo as VR, guiao as GU, zona_tex as ZT, rota3_jogo as R3, rota3_tex, vreal_tex, edificios as ED, ria_edificios as RE, beira_edificios as BE, rota9_jogo as R9
from zona_jogo import N, S, O, L, B
CAB, CX, CY, AREA, GUI, TXT, CAB_AVEIRO, CAB_VISEU = 37, 5, 106, 120, 236, 383, 99, 273
EST, TER = 'Antiga estação do Vouga', 'Termas de São Pedro do Sul: cura a equipa'
CASAS = {EST: 271, TER: 272}; EV = {CAB: 34, 271: 242, 272: 243, CAB_VISEU: 244}
QD = (113, 4, 116, 6)
def _rocha(x, y): return 0 <= y <= 6 and (107 <= x <= 109 or 120 <= x <= 122) or 4 <= y <= 6 and 110 <= x <= 119 and not 113 <= x <= 116
def altura(x, y): return None if _rocha(x, y) else 1 if y <= 3 and 110 <= x <= 119 else 0
def grelha():
    g = PR.grelha()
    for y in range(9):
        for x in range(104, 128): g[y][x] = 'penhasco' if _rocha(x, y) else 'arvore' if y <= 3 or x > 123 or x < 106 else 'erva'
        for x in range(113, 117): g[y][x] = 'queda' if 4 <= y <= 6 else 'agua'
    for y in range(24, 30): g[y][0] = g[y][1] = 'arvore'                          # o rio nasce da mata: do lado de Aveiro nao ha agua
    for y in range(7, 10):
        for x in range(92, 99): g[y][x] = 'erva'                                 # a erva alta furava a laje da anta
    for y in range(33, 36):
        for x in range(104, 118): g[y][x] = 'erva'
    return g
def bateira(F, x, y): F.h0 -= .42; RE.barco(F, x, y, 3); F.h0 += .42
ZJ.FIGURAS.update(bateira=bateira, tanque=BE.tanque, **{'penedo%d' % k: BE.penedo(k) for k in range(3)}); ZJ.TAMANHO.update(bateira=(3, 1), tanque=(3, 2))
MATAS = [(2, 58, 11, 61), (36, 42, 41, 45), (54, 42, 57, 45), (90, 38, 93, 39), (98, 38, 105, 41), (86, 23, 87, 26), (120, 14, 125, 17), (104, 21, 107, 22), (30, 40, 31, 43), (70, 60, 73, 61)]
def mata(g):
    for a, b, c, d in MATAS:
        for y in range(b, d + 1):
            for x in range(a, c + 1):
                if g[y][x] == 'erva': g[y][x] = 'arvore'
    return g
PENEDOS = [(109, 9), (110, 12), (120, 10), (119, 8), (112, 14), (26, 50), (5, 47), (75, 40), (86, 39), (58, 41), (100, 27), (107, 7), (122, 7)]
P = ZJ.planta(PR, grelha=lambda: mata(grelha()), altura=altura, PENHASCO=[], QUEDA=[], FIGURAS=[('anta', 94, 10), ('bateira', 13, 49), ('bateira', 9, 54), ('tanque', 106, 31), ('tanque', 111, 31), ('banco', 41, 49), ('banco', 54, 50), ('candeeiro', 43, 50), ('candeeiro', 53, 49), ('banco', 72, 35), ('banco', 87, 35), ('banco', 119, 11), ('candeeiro', 104, 28), ('candeeiro', 114, 28)] + [('penedo%d' % (k % 3), x, y) for k, (x, y) in enumerate(PENEDOS)], CHAO_PREDIO=lambda x, y: 'erva')
PLACAS = {1: (3, 36), 2: (27, 43), 3: (55, 53), 4: (74, 35), 5: (92, 11), 6: (110, 10), 7: (103, 28), 8: (124, 18), 9: (59, 37)}
PLACAS[7] = (101, 29)
def estacao(F, q): ED.estacao(F, dict(q, y=q['y'] - .97), porta=False)
def ponte(s, F, q, c, r):
    a, b, a1, b1 = q[0], q[1], q[2] + 1, q[3] + 1
    if (a // 32, b // 32) != (c, r): return
    for x in range(a, a1, 2): F.tampo('sea_rock', x, b, x + 2, b1, .07, uv=(0, 512, 0, 512))
    with ZJ.Solto(F, 'ponte comboio', (a + a1) / 2, (b + b1) / 2, None, V.BRAGA, h=0): BE.ponte_comboio(F, a, a1, b, b1)
def extra(s, F, c, r, aqui):
    if aqui(QD[0], QD[1]):                                                      # paredes de rocha por tras e dos lados da cascata
        a, b = QD[0], QD[2] + 1; z = QD[1]
        F.sul('slope', a - .8, b + .8, z + .3, -.6, B + .02, uv=(0, 1434, 0, 680)); F.agua(a, z + .3, b, z + 3.05, -.5); F.agua(a, z - .02, b, z + .32, B - .5 + .44)
        for x, l in ((a - .16, True), (b + .16, False)): F.lado('slope', x, z, z + 3, -.6, B, leste=l, uv=(0, 768, 0, 680)); F.lado('slope', x, z, z + 3, -.6, B, leste=not l, uv=(0, 768, 0, 680))
        for k, (x, zz, rx, h) in enumerate(((a - .3, z + 2.9, .8, .9), (b + .3, z + 2.9, .8, 1.0), (a + .2, z + 3.6, .45, .35), (b - .3, z + 3.7, .5, .4))): R3.fraga(F, x, zz, rx, rx * .8, h, k, base=-.45, n=7)
        for x in (a - .2, b + .2): R3.fraga(F, x, z + .3, .62, .5, .95, 2, base=B - .6, n=7)      # tapa os cantos de cima
def mais(s, t, poe, fecha, predio, res):
    ZJ.fecha_figuras(P, fecha)
    x0, y0 = QD[0], QD[1]; bb = (x0 // 32, y0 // 32); f = lambda v: int(round(v * 4096)); rg = bytearray(48)      # a queda de agua animada do HeartGold, a medida
    struct.pack_into('<I3i3i3i', rg, 0, 319, f((x0 + 2 - 32 * bb[0] - 16) * 16), f((1 - .17) * 16), f((y0 - 32 * bb[1] - 16 + .02) * 16), 0, 0, 0, f(.412), f(.61), f(1)); s.pred[bb] = s.pred.get(bb, b'') + bytes(rg)
    for q in P.PREDIOS: fecha(q['x'], q['y'] - 1, q['x'] + q['w'] - 1, q['y'] - 1)
Z = ZJ.Zona('rota10', P, CX, CY, CAB, AREA, None, entram=CASAS, placas=PLACAS, passagens=[(0, 37, 'O'), (0, 38, 'O'), (127, 19, 'L'), (127, 20, 'L')], mais=mais, desenhos={EST: estacao, TER: BE.termas_sul, 'extra': extra, 'ponte': ponte})
ZONAS = [Z]
def novas(pk): return {**ZT.tons(pk, .16, (.94, .97, .88), alvo=(132, 186, 104)), ('slope', 'slope_pl'): (rota3_tex.rocha, ZT.molha(rota3_tex.PAL_ROCHA, (.92, .94, .9)), 0), ('beach_sub', 'beach_sub_pl'): (vreal_tex.tabuas, vreal_tex.PAL_TM, 0)}
TEXTURAS = [novas]
# ---------- textos ----------
g = GU.Guiao(GUI, TXT, 'rota10', 'Rota 10: estrada, estacao, termas e casa de passagem de Viseu'); f = g.fala
PL = {1: g.placa('Rota 10\\nAveiro - Viseu'), 2: g.placa('Pateira de Fermentelos\\nA maior lagoa natural da região'), 3: g.placa('Antiga Estação do Vouga'), 4: g.placa('Ponte do Comboio\\nHoje só para quem anda a pé'), 5: g.placa('Anta de Antelas\\nCinco mil anos'), 6: g.placa('Cascata da Cabreia'), 7: g.placa('Termas de São Pedro do Sul\\nÁgua quente desde os romanos'), 8: g.placa('Viseu, a leste\\nCidade de Viriato'), 9: g.placa('Ecopista do Vouga\\nSempre junto ao rio')}
T_ANTA = f('Uma anta. As pedras de dentro têm pinturas vermelhas!|Quem as pintou nunca viu uma Poké Ball.'); T_BAT = f('Uma bateira de fundo chato, para andar na lagoa.'); T_TAN = f('Um tanque romano. A água sai a mais de sessenta graus!|Nem penses em pôr lá o pé.')
GN = [f('A Pateira está cheia de Pokémon de Água.|Ao fim da tarde ouvem-se todos ao mesmo tempo!'), f('O comboio passava aqui a deitar fumo.|O meu avô chamava-lhe o Vouguinha.'), f('Da ponte vê-se o rio todo.|Não olhes para baixo se tens vertigens!'), f('Atrás da cascata não há gruta nenhuma.|Já lá fui ver. Três vezes. Molhei-me sempre.'), f('Eu venho às termas por causa dos ossos.|O meu Slowpoke vem por causa do almoço.')]
CASA = {EST: g.da('ITEM_METAL_COAT', 'FLAG_GOT_UPGRADE_FROM_SAFFRON_CITY_GUARD', 'Fui chefe desta estação quarenta anos. Nunca um comboio saiu atrasado!|Guardei um bocado da última locomotiva. Leva-o, que a ti faz mais falta.', 'Os Pokémon de Aço dão-se bem com esse metal.'), TER: g.cura('Bem-vindo às termas! A água aqui levanta mortos. É uma maneira de dizer.|Um banho quente faz bem a qualquer Pokémon.|Queres experimentar?', 'Saíram todos vermelhinhos e como novos!', 'Fica para a próxima. A água não foge.')}
VIS = f('Estou de molho desde as nove da manhã.|Já pareço uma passa.')
PASS = [f('Boa viagem!'), f('Viseu é terra de granito e de boa gente.|E em setembro há feira!')]
TREINAM = {75: ('Duarte', 'CAMPER', [('NUZLEAF', 26), ('LOMBRE', 26)], 'Montei a tenda ao pé da lagoa. Os mosquitos agradeceram!', 'Perdi, e ainda por cima estou a coçar-me.', 'Leva repelente. Do dos mosquitos, também.'),
           57: ('Gaspar', 'FISHERMAN', [('POLIWHIRL', 26), ('CARVANHA', 25), ('SEAKING', 27)], 'Chiu! Assustas os peixes!|Agora vais ter de combater, para compensar.', 'Os peixes fugiram e tu ganhaste. Que dia!', 'Na Pateira pesca-se melhor ao nascer do sol.'),
           310: ('Rodrigo', 'BIKER', [('MIGHTYENA', 27), ('MACHOKE', 27)], 'A ecopista é para andar devagar.|Mas ninguém disse nada sobre combater depressa!', 'Furei!', 'Vou a pé. Faz bem às pernas.'),
           61: ('Casimiro', 'HIKER', [('GRAVELER', 27), ('NOSEPASS', 27)], 'Esta anta tem cinco mil anos e eu quase!|Vamos lá ver quem aguenta mais.', 'As pedras ganham sempre. Eu, nem por isso.', 'Cuidado nas subidas. Para a serra é pior!'),
           77: ('Mafalda', 'PICNICKER', [('GLOOM', 27), ('ROSELIA', 28)], 'Trouxe vitela de Lafões para o lanche!|Quem ganhar fica com a maior fatia.', 'Pronto, a fatia é tua.', 'Isto come-se com arroz de forno.'),
           217: ('Bernardo', 'BIRD_KEEPER_GS', [('SWELLOW', 28), ('NOCTOWL', 28)], 'Os meus pássaros já avistaram Viseu.|E já te avistaram a ti!', 'Asas caídas, hoje.', 'É já ali! Vê-se a Sé lá no alto.')}
def dados():
    g.gravar(); GU.treinadores(TREINAM); GU.nomes({'Route 33': 'Rota 10'})
    m = 'PIDGEOTTO GLOOM LOMBRE FURRET NUZLEAF MARILL PIDGEOTTO LOMBRE WEEPINBELL NUZLEAF ROSELIA SCYTHER'.split()
    GU.selvagens('ENCDATA_R33_ROUTE_33', (26, 26, 26, 27, 27, 27, 26, 28, 27, 28, 28, 29), m, m, 'NOCTOWL GLOOM LOMBRE POLIWHIRL NUZLEAF VENONAT NOCTOWL LOMBRE VENOMOTH NUZLEAF ZUBAT GOLBAT'.split(),
        [(25, 28, 'POLIWAG'), (25, 28, 'MARILL'), (26, 29, 'POLIWHIRL'), (26, 29, 'PSYDUCK'), (27, 30, 'GOLDUCK')], [(11, 15, 'MAGIKARP'), (11, 15, 'POLIWAG'), (12, 15, 'GOLDEEN'), (12, 16, 'BARBOACH'), (13, 16, 'POLIWAG')], [(22, 25, 'GOLDEEN'), (22, 25, 'POLIWAG'), (22, 25, 'CARVANHA'), (23, 26, 'POLIWHIRL'), (23, 26, 'CORPHISH')], [(35, 40, 'SEAKING'), (35, 40, 'POLIWHIRL'), (35, 40, 'SHARPEDO'), (38, 40, 'GYARADOS'), (40, 40, 'CRAWDAUNT')], taxa=25)
def eventos():
    q = Z.g_; pessoa, porta, placa = R1.pessoa, R1.porta, R1.placa; tr = lambda i, fig, n, x, y, v, vi: pessoa(i, fig, 3000 + n - 1, *q((x, y)), v, treinador=1, vista=vi); it = lambda i, n, b, p: GU.item(i, n, b, *q(p), R1); p_ = {p['nome']: VR.porta_tile(p) for p in P.PREDIOS}
    pl = [placa(PL[k], *q(p)) for k, p in PLACAS.items()] + [placa(T_ANTA, *q((94 + k, 10 + j))) for k in range(3) for j in range(2)] + [placa(T_TAN, *q((x + k, y))) for x in (106, 111) for y in (31, 32) for k in range(3)]
    pe = [pessoa(0, 331, GN[0], *q((25, 53)), O), pessoa(1, 341, GN[1], *q((50, 53)), N), pessoa(2, 319, GN[2], *q((74, 38)), L), pessoa(3, 317, GN[3], *q((112, 15)), N), pessoa(4, 330, GN[4], *q((108, 31 + 3)), N), tr(5, 345, 75, 13, 39, N, 2), tr(6, 347, 57, 34, 45, O, 2), tr(7, 328, 310, 59, 45, L, 2), tr(8, 333, 61, 101, 15, L, 2), tr(9, 346, 77, 104, 25, O, 2), tr(10, 323, 217, 113, 21, N, 2)]
    pe += [it(11 + i, n, b, p) for i, ((n, b), p) in enumerate(zip([(7102, 1171), (7184, 1125), (7127, 1187), (7132, 1192), (7225, 1253), (7131, 1191)], PR.ITENS))]
    po = [porta(*q((0, 37)), CAB_AVEIRO, 1), porta(*q((0, 38)), CAB_AVEIRO, 1)] + [porta(*q(p_[n]), c, 0) for n, c in CASAS.items()] + [porta(*q((127, 19)), CAB_VISEU, 0), porta(*q((127, 20)), CAB_VISEU, 0)]
    ev = {EV[CAB]: R1.ficheiro(pl, pe, po, [])}
    ev[242] = R1.ficheiro([], [pessoa(0, 341, CASA[EST], 5, 5, S)], [porta(4, 8, CAB, 2)], []); ev[243] = R1.ficheiro([], [pessoa(0, 325, CASA[TER], 5, 5, S), pessoa(1, 331, VIS, 2, 6, L)], [porta(4, 8, CAB, 3)], [])
    ev[EV[CAB_VISEU]] = R1.ficheiro([], [pessoa(0, 0x149, PASS[0], 6, 4, S), pessoa(1, 330, PASS[1], 8, 6, O)], [porta(1, 7, CAB, 4), porta(10, 7, 76, 0)], [])
    return ev
def cabecalhos(arm9, matrizes):
    arm9[0xF6BE0 + 24 * CAB + 20] = 0                                             # a Route 33 original tinha chuva permanente
    ZJ.cabecalho_zona(arm9, CAB, AREA, GUI, TXT, EV, CASAS.values(), [(CAB_VISEU, 'EO')]); R9.no_centro(arm9, matrizes, [CAB, *CASAS.values(), CAB_VISEU], 17, 16)
