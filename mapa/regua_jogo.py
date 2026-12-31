"""Peso da Regua: vila de terra e vinha virada ao Douro; so a rua da estacao e o cais sao de paralelo. Planta: plantas/regua.py. Cabecalho 87 (eventos 84, guioes 930, textos 620); Centro 246. A terra de origem nao tinha loja: 382 e uma copia da de Miranda.
Casas: 370 a, 371 b, 372 c, 373 tanoeiro. Casas de passagem: 171 (da Rota 6) e 390 (para a Rota 7, eventos 347)."""
import struct, sys, os
sys.path.insert(0, '/home/claude/plantas')
import regua as PR, genmapa as G, volume as V, rota1_jogo as R1, zona_jogo as ZJ, vreal_jogo as VR, guiao as GU, braga_jogo as BR, zona_tex as ZT, rota3_tex, edificios as ED, rota6_jogo as R6
from zona_jogo import N, S, O, L, B
from formas import D as TOPO
CAB, CAB_CENTRO, CAB_LOJA, CAB_R6, CAB_R7 = 87, 246, 382, 171, 390; CX, CY, AREA = 26, 10, 114; GUI, TXT = 930, 620
CASAS = {'a': 370, 'b': 371, 'c': 372, 'Tanoeiro, que faz as pipas': 373}; CAB_EST = 377; EV = {CAB: 84, CAB_CENTRO: 232, CAB_LOJA: 339, CAB_R6: 165, CAB_R7: 347, 370: 327, 371: 328, 372: 329, 373: 330, CAB_EST: 334}
def grelha():
    g = PR.grelha()
    for y in range(PR.H):
        for x in range(PR.W):
            if g[y][x] == 'calcada' and y < 44 or False: g[y][x] = 'terra'
            if y in (46, 49) and 6 <= x <= 50 or 47 <= y <= 48 and x in (32, 33, 40, 41): g[y][x] = 'calcada'
            if 46 <= x <= 47 and 30 <= y <= 31: g[y][x] = 'erva'
            if g[y][x] == 'alta' and y > 40: g[y][x] = 'erva'
    return g
MUROS = [(2, y, 25, y) for y in (5, 9)] + [(33, y, 49, y) for y in (4, 8)] + [(2, y, 7, y) for y in (14, 18, 22)] + [(12, 34, 26, 34), (31, 34, 44, 34)]
FIG = [('rabelo', 12, 55), ('rabelo', 22, 55), ('rabelo', 31, 56), ('pipas', 47, 51), ('pipas', 9, 51), ('pipas', 40, 15), ('pipas', 27, 52), ('candeeiro', 15, 46), ('candeeiro', 30, 46), ('candeeiro', 37, 46), ('candeeiro', 48, 46), ('candeeiro', 14, 53), ('candeeiro', 24, 53), ('candeeiro', 35, 53), ('candeeiro', 45, 53), ('banco', 18, 53), ('banco', 30, 53), ('banco', 44, 46), ('para_choques', 51, 47), ('cruzeiro', 31, 26), ('banco', 22, 46)]
P = ZJ.planta(PR, grelha=grelha, MUROS=MUROS, FIGURAS=FIG, VINHA=[q for q in PR.VINHA if q[1] != 35] + [(8, 35, 26, 35)], AMENDOEIRAS=[(4, 27), (3, 33)], CAIS=[(8, 53, 39, 53), (42, 53, 48, 53)], SEM_MARGEM=[(39, 53, 42, 53), (39, 54, 42, 54)])
PLACAS = {1: (27, 11), 2: (26, 43), 3: (39, 43), 4: (13, 29), 5: (31, 49), 6: (42, 49), 7: (13, 43), 8: (39, 16), 9: (32, 29)}
def casa(F, q): BR.casa(F, q, 1)
casa.chave = lambda q: 'casa z casa 1'
def casa_t(F, q): ED.casa_pedra(F, q, 1)
casa_t.chave = lambda q: 'casa pedra 1'
def museu(F, q): ED.solar(F, q, BR.CREME, arco=True, brasao=True)
def casa_douro(F, q): ED.solar(F, q, None, frontao=True, relogio=True)
def estacao(F, q): ED.estacao(F, dict(q, y=q['y'] - .97), porta=False)
def extra(s, F, c, r, aqui):
    for a, b in ((32, 34), (40, 42)):
        if aqui(a, 47):
            with s.solto('pranchas', a + 1, 48, 'pranchas r'): R6.pranchas(F, a, 47, b)
def ponte(s, F, q, c, r):
    a, b, a1, b1 = q[0], q[1], q[2] + 1, q[3] + 1
    if (a // 32, b // 32) != (c, r): return
    for z in range(b, b1, 2): F.tampo(TOPO, a, z, a1, z + 2, .07, uv=(0, 512, 0, 512))
    with ZJ.Solto(F, 'ponte de ferro', (a + a1) / 2, (b + b1) / 2, None, V.BRAGA, h=0): ED.ponte_ferro(F, a, a1, b, b1)
def mais(s, t, poe, fecha, predio, res): ZJ.fecha_figuras(P, fecha); fecha(40, 55, 41, 61); fecha(0, 47, 31, 48); fecha(34, 47, 39, 48); fecha(42, 47, 51, 48)
Z = ZJ.Zona('regua', P, CX, CY, CAB, AREA, None, entram=list(CASAS) + ['Estação da Régua'], placas=PLACAS, mais=mais, desenhos={'extra': extra, 'estacao': estacao, 'Museu do Douro': museu, 'camara': casa_douro, 'igreja': ED.igreja_cal, 'casa': casa, 'Tanoeiro, que faz as pipas': casa_t, 'ponte': ponte})
ZONAS = [Z]
def novas(pk):
    t = ZT.tons(pk, .42, (.92, .74, .6), mais={'road01_r': lambda c: c}); g_, c, tr = t[('road01_r', 'road01_r')]; t[('road01_r', 'road01_r')] = (g_, ZT.bordo(ZT.PAL_PARALELO)(c), tr)
    return {**t, ('road01', 'road01'): (ZT.paralelo, ZT.PAL_PARALELO, 0), ('beach_sub', 'beach_sub_pl'): (ZT.carril, ZT.PAL_CARRIL, 0), ('pond_un', 'beach_sub_pl'): (ZT.carril, ZT.PAL_CARRIL, 0)}
TEXTURAS = [novas]
g = GU.Guiao(GUI, TXT, 'regua', 'Peso da Regua: rua, casas e casas de passagem'); f = g.fala
PL = {1: g.placa('Peso da Régua\\nTerra de vinho e de rio'), 2: g.placa('Estação da Régua\\nLinha do Douro'), 3: g.placa('Museu do Douro'), 4: g.placa('Casa do Douro'), 5: g.placa('Cais da Régua\\nBarcos rabelos'), 6: g.placa('Ponte metálica\\nEstrada de Lamego: fechada'), 7: g.placa('Rota 7\\nPeso da Régua - Entre-os-Rios'), 8: g.placa('Tanoeiro\\nPipas novas e usadas'), 9: g.placa('Igreja matriz\\nSão Faustino')}
INS = {'Museu do Douro': f('Museu do Douro. Conta a história do vinho e do rio.|Hoje estão a mudar as salas.'), 'Casa do Douro': f('Casa do Douro. Lá dentro há vitrais enormes com as vindimas.|A porta não abre.'), 'Igreja matriz': f('Igreja de São Faustino.|Está fechada. Ouve-se alguém a afinar o órgão.')}
T_PIPAS = f('Pipas de vinho, umas em cima das outras.|Estão à espera de barco.'); T_PONTE = f('A ponte está fechada com uma corrente.')
GN = [f('A vindima começa em setembro.|Corta-se, carrega-se, pisa-se e canta-se!'), f('Antigamente o vinho descia o rio nos barcos rabelos.|Era perigoso! Havia pedras por todo o lado.'), f('A ponte de ferro está em obras.|Para Lamego, por aqui, não passa ninguém.'), f('Quem quiser rebuçados da Régua tem de os pedir na estação!|Mas hoje já se acabaram.'), f('A estrada para Entre-os-Rios vai sempre perto da água.|O Porto fica para lá disso.')]
CASA = {'a': f('A minha mãe esteve cinquenta anos na vindima.|Ainda hoje sobe os socalcos mais depressa do que eu.'), 'b': f('Quando o rio enche, a água chega à rua do cais.|Há marcas na parede com os anos das cheias.'), 'c': f('O meu Pokémon comeu um cacho inteiro!|Agora dorme há dois dias.'), 'Tanoeiro, que faz as pipas': g.da('ITEM_ROSE_INCENSE', 'FLAG_GOT_POISON_BARB_FROM_FRIEDA', 'Dobro a madeira com fogo e água. Uma pipa leva um dia inteiro.|Isto cheira a flores e estava dentro de uma. Leva!', 'Uma pipa bem feita dura cem anos.')}
PASS = [f('Boa viagem!'), f('A Régua fica do lado de cá.|Cheira a uvas, não cheira?'), f('Boa viagem!'), f('A linha do comboio e a estrada vão juntas até Entre-os-Rios.|O Marão é que não deixa ir a direito.')]
EST = [f('Bilhetes? Ainda não estamos a vender.|A linha está em obras. Quando abrir, sou eu que te atendo!'), f('O cais está fechado. Os comboios ainda não andam.|Por agora, só a pé.'), f('Estou à espera do comboio das três.|Das três de há dois anos.'), f('Lá fora, o relógio está certo.|O comboio é que nunca esteve.')]
TREINAM = {410: ('Abílio', 'SAILOR', [('WINGULL', 19), ('MACHOKE', 21)], 'Levei muito barco rabelo rio abaixo!|Um combate não me assusta.', 'Encalhei!', 'Nas curvas do rio é que se via quem sabia.')}
def dados():
    g.gravar(); GU.treinadores(TREINAM); GU.nomes({'Mahogany Town': 'Peso da Régua'})
    GU.traduz(624, {1: 'Vi umas pessoas esquisitas no cais, de noite.|Descarregavam caixas, muito caladas.', 2: 'Eu não deixo os meus Pokémon evoluir muito cedo.|Primeiro quero que aprendam uns certos golpes.', 3: 'Um Pokémon evoluído é mais forte.|Mas também demora mais a aprender golpes novos.'})
def eventos():
    q = Z.g_; pessoa, porta, placa = R1.pessoa, R1.porta, R1.placa; p_ = {p['nome']: VR.porta_tile(p) for p in P.PREDIOS if p['tipo'] != 'passagem'}; it = lambda i, n, b, p: GU.item(i, n, b, *q(p), R1)
    pl = [placa(PL[k], *q(p)) for k, p in PLACAS.items()] + [placa(t, *q(p_[n])) for n, t in INS.items()] + [placa(T_PIPAS, *q((x, y))) for n, x, y in FIG if n == 'pipas'] + [placa(T_PONTE, *q((41, 55)))]
    pe = [pessoa(0, 331, GN[0], *q((30, 14)), O), pessoa(1, 330, GN[1], *q((20, 50)), S), pessoa(2, 34, GN[2], *q((40, 54)), N), pessoa(3, 319, GN[3], *q((27, 46)), N), pessoa(4, 328, GN[4], *q((10, 46)), N), pessoa(5, 348, 3000 + 410 - 1, *q((16, 52)), N, treinador=1, vista=2), pessoa(6, 34, GN[2], *q((41, 54)), N)]
    pe += [it(7 + i, n, b, p) for i, ((n, b), p) in enumerate(zip([(7075, 1153), (7006, 1060), (7026, 1141), (7094, 1163)], PR.ITENS))]
    po = [porta(*q((28, 9)), CAB_R6, 0), porta(*q((29, 9)), CAB_R6, 0), porta(*q((6, 44)), CAB_R7, 1), porta(*q((6, 45)), CAB_R7, 1), porta(*q(p_['Centro Pokémon']), CAB_CENTRO, 0), porta(*q(p_['Loja']), CAB_LOJA, 0)] + [porta(*q(p_[n]), c, 0) for n, c in CASAS.items()] + [porta(*q(p_['Estação da Régua']), CAB_EST, 0)]
    ev = {EV[CAB]: R1.ficheiro(pl, pe, po, [])}; F_ = {'a': 317, 'b': 331, 'c': 319, 'Tanoeiro, que faz as pipas': 333}
    for k, (n, c) in enumerate(CASAS.items()): ev[EV[c]] = R1.ficheiro([], [pessoa(0, F_[n], CASA[n], 5, 5, S)], [porta(4, 8, CAB, 6 + k)], [])
    ev[EV[CAB_R6]] = R1.ficheiro([], [pessoa(0, 0x18a, PASS[0], 1, 8, L, mov=17), pessoa(1, 319, PASS[1], 7, 7, O)], [porta(5, 12, CAB, 0), porta(5, 2, 43, 2)], [])
    ev[EV[CAB_R7]] = R1.ficheiro([], [pessoa(0, 0x149, PASS[2], 6, 4, S), pessoa(1, 34, PASS[3], 3, 6, L)], [porta(1, 7, 44, 0), porta(10, 7, CAB, 2)], [])
    ev[EV[CAB_EST]] = R1.ficheiro([], [pessoa(0, 0x18a, EST[0], 1, 8, L, mov=17), pessoa(1, 34, EST[1], 5, 3, S), pessoa(2, 330, EST[2], 7, 7, O), pessoa(3, 331, EST[3], 4, 5, S)], [porta(5, 12, CAB, 10)], [])
    return ev
def interiores(evs):
    sai = {}
    for origem, destino, cab, velha, nova in ((EV[CAB_CENTRO], EV[CAB_CENTRO], CAB, 3, 4), (263, EV[CAB_LOJA], 89, 5, 5)): e = evs[origem]; a = struct.pack('<2H', cab, velha); assert e.count(a) == 1, origem; sai[destino] = e.replace(a, struct.pack('<2H', CAB, nova))
    return sai
REGRESSO = (8, CAB_CENTRO, CAB, (32 * CX + 35, 32 * CY + 44))
def cabecalhos(arm9, matrizes):
    ZJ.cabecalho_zona(arm9, CAB, AREA, GUI, TXT, EV, CASAS.values(), [(CAB_R7, 'EO'), (CAB_EST, 'NS')]); h = lambda k: 0xF6BE0 + 24 * k
    arm9[h(CAB_LOJA):h(CAB_LOJA) + 24] = arm9[h(292):h(292) + 24]; struct.pack_into('<H', arm9, h(CAB_LOJA) + 16, EV[CAB_LOJA]); arm9[h(CAB_LOJA) + 18] = arm9[h(CAB) + 18]; struct.pack_into('<H', arm9, h(CAB_R6) + 6, GUI); struct.pack_into('<H', arm9, h(CAB_R6) + 10, TXT)
    arm9[h(CAB)] = 39                                                     # a vila nao tinha erva alta: usa os selvagens da Rota 6
