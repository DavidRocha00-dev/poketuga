"""Rota 7 (Peso da Regua - Entre-os-Rios): serra do Marao a descer para o rio, linha do Douro, a anta da Aboboreira. Planta: plantas/rota7.py. Cabecalho 44 (eventos 41, guioes 252, textos 399). Casa: 385 Barqueiro. Casas de passagem: 390 (Regua, em regua_jogo.py) e 392 (Entre-os-Rios, eventos 349)."""
import struct, sys, os
sys.path.insert(0, '/home/claude/plantas')
import rota7 as P7, genmapa as G, volume as V, rota1_jogo as R1, zona_jogo as ZJ, vreal_jogo as VR, guiao as GU, braga_jogo as BR, zona_tex as ZT, rota3_tex, edificios as ED
from zona_jogo import N, S, O, L, B
CAB, CX, CY, AREA, GUI, TXT, CAB_PASS = 44, 23, 11, 115, 252, 399, 392; CASAS = {'Barqueiro: cura a equipa': 385}; EV = {CAB: 41, 385: 342, CAB_PASS: 349}
def grelha():
    g = P7.grelha()
    for y in range(P7.H):
        for x in range(P7.W):
            if g[y][x] == 'penhasco': g[y][x] = 'erva'
            if x >= 88 and g[y][x] == 'agua' and y < 30 and x >= 92: pass
    return g
P7.PENHASCO[:] = []
P7.ALTA[:] = [q for q in P7.ALTA if q != (26, 18, 40, 22)] + [(31, 18, 38, 20), (27, 21, 38, 22)]
P = ZJ.planta(P7, grelha=grelha, FIGURAS=[('anta', 33, 30), ('rabelo', 60, 44), ('rabelo', 60, 33), ('cruz_andre', 75, 14), ('cruz_andre', 78, 17), ('pipas', 53, 24), ('candeeiro', 19, 42), ('banco', 20, 45), ('meda', 20, 36), ('cruzeiro', 41, 23)], CASTANHEIROS=[(22, 28), (45, 38), (9, 26), (60, 6), (72, 10)], MUROS=[(46, 7, 60, 7), (68, 10, 90, 10), (40, 14, 40, 20)], ITENS=P7.ITENS)
PLACAS = {1: (93, 11), 2: (75, 11), 3: (48, 3), 4: (46, 21), 5: (36, 26), 6: (11, 41), 7: (8, 42)}
def tormes(F, q): ED.solar(F, q, None, brasao=True, arco=True)
def barqueiro(F, q): BR.casa(F, q, 1)
barqueiro.chave = lambda q: 'casa z casa 1'
def extra(s, F, c, r, aqui):
    if aqui(44, 12):
        with ZJ.Solto(F, 'tunel', 46, 16, None, V.ROTA3, h=0): ED.tunel(F, 44, 12)
        with s.solto('boca', 47.5, 16.5): ED.boca_tunel(F)
    if aqui(76, 15):
        with s.solto('pranchas', 77, 16): ZJ.pranchas(F, 76, 15, 78)
def mais(s, t, poe, fecha, predio, res): ZJ.fecha_figuras(P, fecha); fecha(44, 8, 45, 11); fecha(44, 12, 48, 18); fecha(46, 15, 75, 16); fecha(78, 15, 95, 16); fecha(33, 32, 33, 32)
Z = ZJ.Zona('rota7', P, CX, CY, CAB, AREA, None, entram=CASAS, placas=PLACAS, passagens=[(95, 12, 'L'), (95, 13, 'L')], mais=mais, desenhos={'solar': tormes, 'casa': barqueiro, 'extra': extra})
ZONAS = [Z]
def novas(pk):
    t = ZT.tons(pk, .3, (.94, .8, .66), mais={'road01_r': lambda c: c}); g_, c, tr = t[('road01_r', 'road01_r')]; t[('road01_r', 'road01_r')] = (g_, ZT.bordo(ZT.PAL_PARALELO)(c), tr)
    return {**t, ('slope', 'slope_pl'): (rota3_tex.rocha, rota3_tex.PAL_ROCHA, 0), ('road01', 'road01'): (ZT.paralelo, ZT.PAL_PARALELO, 0), ('beach_sub', 'beach_sub_pl'): (ZT.carril, ZT.PAL_CARRIL, 0), ('pond_un', 'beach_sub_pl'): (ZT.carril, ZT.PAL_CARRIL, 0)}
TEXTURAS = [novas]
g = GU.Guiao(GUI, TXT, 'rota7', 'Rota 7: placas, gente, casa do barqueiro e casa de passagem'); f = g.fala
PL = {1: g.placa('Rota 7\\nPeso da Régua - Entre-os-Rios'), 2: g.placa('Linha do Douro\\nCuidado com o comboio!'), 3: g.placa('Serra do Marão\\nVinhas em socalcos'), 4: g.placa('Casa de Tormes\\nSanta Cruz do Douro, Baião'), 5: g.placa('Anta da Aboboreira\\nNão subir às pedras'), 6: g.placa('Barqueiro do Douro\\nEntra e descansa'), 7: g.placa('Entre-os-Rios\\nPela casa de passagem')}
T_TORMES = f('Casa de Tormes. Aqui um homem rico da cidade provou arroz de favas e nunca mais quis outra coisa.|A porta está fechada.'); T_ANTA = f('Uma anta com mais de cinco mil anos.|As pedras são enormes. Ninguém sabe ao certo como as levantaram.')
GN = [f('Para lá do Marão mandam os que lá estão!|É o que se diz por aqui.'), f('Já fui barqueiro. Hoje só vejo o rio a passar.|O meu genro é que cura os Pokémon, ali em casa.'), f('Na serra da Aboboreira há dezenas de antas.|Esta é a mais bonita.')]
CASA = {385: g.cura('Entra, entra! Isto é casa de barqueiro.|Queres que tratemos dos teus Pokémon?', 'Prontos para mais uma viagem!', 'Está bem. A porta fica aberta.')}
PASS = [f('Boa viagem!'), f('Entre-os-Rios é já do lado de lá.|Foi de lá que saíste? Que grande volta!')]
NEVOA = g.novo('\tlockall\n\tnpc_msg %d\n\twait_button\n\tclosemsg\n\tsetflag FLAG_GOT_MAGNET_FROM_SUNNY\n\tsetvar VAR_UNK_40F1, 1\n\treleaseall\n\tend\n' % g.m('Ao longe, para os lados do Porto, o nevoeiro está a levantar!|A estrada do Porto, em Entre-os-Rios, já deve estar aberta.'))                                    # quem chega da Regua abre as duas estradas de Entre-os-Rios
TREINAM = {551: ('Zeferino', 'HIKER', [('GRAVELER', 21), ('MACHOKE', 21)], 'Atravessei o Marão a pé.|De inverno! Achas que me ganhas?', 'O Marão foi mais fácil.', 'Lá em cima, em janeiro, neva a sério.'),
           548: ('Custódio', 'BLACK_BELT', [('MACHOKE', 21), ('TYROGUE', 20)], 'Pisei uvas o mês inteiro.|Olha-me para estas pernas!', 'As pernas já não são o que eram.', 'Pisar uvas é duas horas de um lado para o outro. Sem parar!'),
           563: ('Alzira', 'PICNICKER', [('VULPIX', 21), ('CLEFAIRY', 21)], 'Dizem que a anta é a casa de uma moura encantada.|Não a vi. Vi-te a ti!', 'A moura não me ajudou.', 'À noite ouve-se cantar lá dentro. É o vento. Acho eu.'),
           320: ('Hermínio', 'FISHERMAN', [('GOLDEEN', 20), ('POLIWHIRL', 21), ('SEAKING', 22)], 'Lampreia só na primavera!|No resto do ano, combato.', 'Escorregou-me das mãos.', 'O rio aqui já cheira a casa, não cheira?')}
def dados():
    g.gravar(); GU.treinadores(TREINAM); GU.nomes({'Route 42': 'Rota 7'})
    m = 'PIDGEOTTO GIRAFARIG GRAVELER FURRET SKIPLOOM STANTLER AIPOM PIDGEOTTO MACHOP GIRAFARIG STANTLER HERACROSS'.split()
    GU.selvagens('ENCDATA_R42_ROUTE_42', (19, 19, 19, 20, 20, 20, 19, 21, 20, 21, 21, 22), m, m, 'HOOTHOOT VENONAT NOCTOWL GRAVELER ZUBAT STANTLER MURKROW NOCTOWL MACHOP GOLBAT STANTLER MURKROW'.split(),
        [(19, 22, 'GOLDEEN'), (19, 22, 'MARILL'), (20, 23, 'POLIWHIRL'), (20, 23, 'GOLDUCK'), (22, 24, 'SEAKING')], [(10, 13, 'MAGIKARP'), (10, 13, 'GOLDEEN'), (11, 14, 'MAGIKARP'), (11, 14, 'POLIWAG'), (12, 15, 'BARBOACH')], [(18, 20, 'GOLDEEN'), (18, 20, 'BARBOACH'), (18, 20, 'MAGIKARP'), (20, 20, 'CORPHISH'), (20, 20, 'POLIWAG')], [(35, 40, 'SEAKING'), (35, 40, 'WHISCASH'), (35, 40, 'GOLDEEN'), (38, 40, 'GYARADOS'), (40, 40, 'CRAWDAUNT')])
def eventos():
    q = Z.g_; pessoa, porta, placa = R1.pessoa, R1.porta, R1.placa; tr = lambda i, fig, n, x, y, v, vi: pessoa(i, fig, 3000 + n - 1, *q((x, y)), v, treinador=1, vista=vi); it = lambda i, n, b, p: GU.item(i, n, b, *q(p), R1); p_ = {p['nome']: VR.porta_tile(p) for p in P.PREDIOS if p['tipo'] != 'passagem'}
    pl = [placa(PL[k], *q(p)) for k, p in PLACAS.items()] + [placa(T_TORMES, *q(p_['Casa de Tormes, em Baião']))] + [placa(T_ANTA, *q((x, 31))) for x in (33, 34, 35)]
    pe = [pessoa(0, 330, GN[0], *q((62, 7)), S), pessoa(1, 330, GN[1], *q((17, 43 + 3)), N), pessoa(2, 319, GN[2], *q((31, 26)), L), tr(3, 333, 551, 88, 14, N, 2), tr(4, 344, 548, 48, 6, N, 2), tr(5, 346, 563, 26, 38, O, 2), tr(6, 347, 320, 38, 39, S, 2)]
    I_ = [P7.ITENS[0], P7.ITENS[1], (34, 33), P7.ITENS[3], (11, 27), P7.ITENS[5]]; pe += [it(7 + i, n, b, I_[i]) for i, (n, b) in enumerate([(7133, 1102), (7160, 1212), (7139, 1108), (7119, 1181), (7138, 1107), (7164, 1216)])]
    po = [porta(*q((95, 12)), 390, 0), porta(*q((95, 13)), 390, 0), porta(*q((6, 43)), CAB_PASS, 1), porta(*q((6, 44)), CAB_PASS, 1)] + [porta(*q(p_[n]), c, 0) for n, c in CASAS.items()]
    ev = {EV[CAB]: R1.ficheiro(pl, pe, po, [R1.gatilho(NEVOA, *q((7, 43)), 1, 2, 0x40F1, 0)]), EV[385]: R1.ficheiro([], [pessoa(0, 328, CASA[385], 5, 5, S)], [porta(4, 8, CAB, 4)], [])}
    ev[EV[CAB_PASS]] = R1.ficheiro([], [pessoa(0, 0x149, PASS[0], 6, 4, S), pessoa(1, 331, PASS[1], 3, 6, L)], [porta(1, 7, 60, PORTA_ENTRE), porta(10, 7, CAB, 2)], [])
    return ev
PORTA_ENTRE = 5                                                           # ancora em Entre-os-Rios (a seguir as portas de origem)
def cabecalhos(arm9, matrizes): ZJ.cabecalho_zona(arm9, CAB, AREA, GUI, TXT, EV, CASAS.values(), [(CAB_PASS, 'EO')])
