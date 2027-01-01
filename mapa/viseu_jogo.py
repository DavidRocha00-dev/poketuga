"""Viseu: Se e Misericordia no alto, Porta do Soar, Rua Direita, Rossio com o painel de azulejos, Feira de Sao Mateus, mata do Fontelo e Cava de Viriato. Planta: plantas/viseu.py. Cabecalho 76 (eventos 73, guioes 885, textos 581).
Centro 185, loja 274 (copia da 227). Casas 275 a 282. Casas de passagem: 273 (Rota 10, em rota10_jogo.py) e 283 para a Rota 11 (fechada por agora)."""
import struct, sys, os
sys.path.insert(0, '/home/claude/plantas')
import viseu as PV, volume as V, rota1_jogo as R1, zona_jogo as ZJ, vreal_jogo as VR, guiao as GU, zona_tex as ZT, rota3_tex, vreal_tex, braga_jogo as BR, edificios as ED, ria_edificios as RE, beira_edificios as BE, rota9_jogo as R9
from zona_jogo import N, S, O, L
CAB, CX, CY, AREA, GUI, TXT = 76, 9, 105, 121, 885, 581; CAB_CENTRO, CAB_LOJA, CAB_OESTE, CAB_LESTE = 185, 274, 273, 283
MUSEU, OLEIRO = 'Museu Grão Vasco', 'Oleiro do barro negro'
CASAS = {n: 275 + k for k, n in enumerate([MUSEU, OLEIRO, 'a', 'b', 'c', 'd', 'e', 'f'])}; INT = {MUSEU: (233, (5, 9)), OLEIRO: (163, (4, 9))}
EV = {CAB: 73, CAB_CENTRO: 178, CAB_LOJA: 245, CAB_LESTE: 254, **{c: c - 29 for c in CASAS.values()}}
ROSSIO = (22, 53, 55, 59)
PRACA = lambda x, y: 31 <= x <= 74 and 14 <= y <= 22 or 7 <= x <= 88 and 49 <= y <= 52 or ROSSIO[0] <= x <= ROSSIO[2] and ROSSIO[1] <= y <= ROSSIO[3] or 40 <= x <= 82 and 38 <= y <= 40
def grelha():
    g = PV.grelha()
    for y in (0, 1):
        for x in (28, 29, 76, 77): g[y][x] = 'penhasco'
    for y in range(53, 60):
        for x in range(20, 56): g[y][x] = 'erva'
    for y in range(PV.H):
        for x in range(PV.W):
            if g[y][x] in ('erva', 'jardim') and PRACA(x, y): g[y][x] = 'calcada'
    for a, b, c, d in JARD:
        for y in range(b, d + 1):
            for x in range(a, c + 1): g[y][x] = 'jardim'
    for a, b, c, d in MATAS:
        for y in range(b, d + 1):
            for x in range(a, c + 1):
                if g[y][x] == 'erva': g[y][x] = 'arvore'
    return g
def altura(x, y): return None if 24 <= y <= 26 and 28 <= x <= 77 or x in (28, 29, 76, 77) and y <= 23 else 1 if y <= 23 and 28 <= x <= 77 else 0
JARD = [(33, 21, 40, 22), (56, 21, 64, 22), (44, 28, 49, 29), (86, 26, 92, 26), (24, 57, 31, 58), (36, 57, 43, 58), (47, 54, 52, 58), (54, 29, 55, 30)][:7]
MATAS = [(44, 41, 49, 42), (26, 28, 31, 31), (28, 34, 31, 37), (42, 30, 49, 31), (82, 22, 83, 31), (94, 24, 95, 35), (4, 42, 9, 43), (18, 42, 23, 43), (30, 4, 31, 13), (74, 4, 75, 13), (64, 42, 65, 45), (54, 42, 55, 45)]
CAND = [(33, 16), (45, 16), (61, 16), (66, 20), (51, 28), (67, 28), (50, 37), (70, 37), (51, 43), (79, 44), (12, 53), (22, 49), (35, 49), (50, 49), (63, 49), (80, 49), (23, 55), (45, 55), (57, 54), (87, 54), (57, 60), (87, 60), (79, 24), (84, 36)]
BANC = [(42, 16), (48, 21), (72, 21), (33, 56), (44, 56), (70, 41), (46, 41), (85, 34), (91, 35), (89, 25)]
TENDAS = [(60, 55, 0), (72, 55, 1), (78, 55, 2), (82, 58, 3), (72, 60, 2), (78, 60, 0), (59, 60, 1)]
COR = (RE.VERM, RE.AZ, RE.VERDE, RE.AMAR)
ZJ.FIGURAS.update(roda=BE.roda, viriato=BE.viriato, painel=BE.painel, **{'tenda%d' % k: BE.tenda(c) for k, c in enumerate(COR)}); ZJ.TAMANHO.update(roda=(5, 2), viriato=(3, 2), painel=(17, 1), **{'tenda%d' % k: (3, 1) for k in range(4)})
P = ZJ.planta(PV, grelha=grelha, altura=altura, ENCHE_RUA=True, CHAO_PASSAGEM='calcada', CHAO_PREDIO=lambda x, y: 'calcada' if PRACA(x, y) else 'erva', JARDINS=JARD, MUROS=[(45, 33, 49, 33), (56, 33, 57, 33), (63, 33, 66, 33)], FIGURAS=[('viriato', 13, 20), ('cruzeiro', 60, 18), ('roda', 65, 57), ('painel', 26, 54)] + [('tenda%d' % c, x, y) for x, y, c in TENDAS] + [('candeeiro', x, y) for x, y in CAND] + [('banco', x, y) for x, y in BANC])
PLACAS = {1: (8, 49), 2: (46, 18), 3: (58, 16), 4: (74, 16), 5: (54, 36), 6: (64, 38), 7: (37, 49), 8: (24, 53), 9: (58, 53), 10: (82, 33), 11: (13, 30), 12: (87, 21)}
CAVA = [(10, 15, 19, 17), (10, 17, 12, 24), (17, 17, 19, 24), (10, 24, 14, 26), (16, 24, 19, 26)]      # muralha de terra, em mosaicos [a, b, a1, b1[
def casa_b(F, q): BR.casa(F, q, 0 if q['nome'] == 'b' else 1)
casa_b.chave = lambda q: 'casa z casa %d' % (q['nome'] != 'b')
def casa_p(F, q): ED.casa_pedra(F, q, q['nome'] == 'a')
casa_p.chave = lambda q: 'casa pedra %d' % (q['nome'] == 'a')
def solar(F, q): ED.solar(F, dict(q, y=q['y'] - .97), None, brasao=True); V.porta_casa(F, q['x'] + 3.5, q['y'] + q['h'] - .8)
def extra(s, F, c, r, aqui):
    for a, b, a1, b1 in CAVA:
        if aqui(a, b): BE.talude(F, a + .1, b + .1, a1 - .1, b1 - .1, .95)
    remates(s, F, aqui)
def remates(s, F, aqui):
    """murete de granito na beira do planalto da Se e pedras no sope da escarpa."""
    for a, a1 in ((30, 32), (32, 42), (42, 51.6), (54.4, 64), (64, 67.6), (70.4, 76)):
        if aqui(int(a), 23): F.caixa(a, 23.62, a1, 23.95, .36, base=ZJ.B)
    for X in (30.0, 75.68):
        for z in range(2, 23, 7):
            if aqui(int(X), z): F.caixa(X, z, X + .32, min(z + 7, 23.62), .36, base=ZJ.B)
    for k, y in enumerate(range(3, 27, 3)):
        for x in (27.7, 78.25):
            if aqui(int(x), y): R9.R3.fraga(F, x, y + .5, .3, .34, .3 + .12 * (k % 3), k % 5, n=5)
def mais(s, t, poe, fecha, predio, res):
    ZJ.fecha_figuras(P, fecha)
    for a, b, a1, b1 in CAVA: fecha(a, b, a1 - 1, b1 - 1)
    for q in P.PREDIOS:
        if q['tipo'] not in ('passagem', 'centro', 'loja', 'arco'): fecha(q['x'], q['y'] - 1, q['x'] + q['w'] - 1, q['y'] - 1)
Z = ZJ.Zona('viseu', P, CX, CY, CAB, AREA, None, entram=list(CASAS), placas=PLACAS, mais=mais,
    desenhos={'extra': extra, 'muro': lambda F, a, b, a1, b1: VR.muralha(F, a, b - .1, a1), 'se': BE.se_viseu, 'misericordia': BE.misericordia, MUSEU: BE.grao_vasco, 'camara': BE.camara, 'arco': ED.arco_muralha, OLEIRO: casa_p, 'a': casa_p, 'b': casa_b, 'c': solar, 'd': casa_p, 'e': casa_b, 'f': casa_p})
ZONAS = [Z]
PAL_LV = [(214, 206, 190), (204, 196, 180), (222, 215, 200), (194, 186, 172), (182, 172, 156), (228, 222, 208), (150, 142, 130), (166, 158, 146)] + [(0, 0, 0)] * 8
def lajes():
    """chao de Viseu: lajes grandes de granito dourado, umas direitas e outras partidas ao meio, com juntas finas. 32x32, repete."""
    h = rota3_tex._h; g = [[0] * 32 for _ in range(32)]
    for y in range(32):
        for x in range(32):
            b, a = y // 16, ((x + 8 * (y // 16)) % 32) // 16; dx, dy = (x + 8 * b) % 16, y % 16; k = h(a, b, 5) % 4; c = (0, 1, 2, 0)[k]
            if k == 1: dy = dy % 8; c = (0, 3)[(y % 16) // 8]
            if h(x, y, 2) % 11 == 0: c = 3
            if h(x, y, 7) % 23 == 0: c = 4
            if dx == 0 or dy == 0: c = 5 if h(x, y, 1) % 3 else 2
            if dx == 15 or dy == (7 if k == 1 else 15): c = 6 if h(x, y, 3) % 5 else 7
            g[y][x] = c
    return g
PAL_GV = ZT.molha(ZT.PAL_PARALELO, (.98, .94, .86))
def novas(pk):
    t = ZT.tons(pk, .14, (.97, .97, .88), alvo=(146, 190, 110), mais={'road01_r': lambda c: c}); g_, c, tr = t[('road01_r', 'road01_r')]; t[('road01_r', 'road01_r')] = (g_, ZT.bordo(PAL_GV)(c), tr)
    return {**t, ('road01', 'road01'): (lajes, PAL_LV, 0), ('slope', 'slope_pl'): (rota3_tex.rocha, ZT.molha(rota3_tex.PAL_ROCHA, (1.04, 1.0, .92)), 0)}
TEXTURAS = [novas]
# ---------- textos ----------
g = GU.Guiao(GUI, TXT, 'viseu', 'Viseu: ruas, casas, feira e casa de passagem'); f = g.fala
PL = {1: g.placa('Viseu\\nA cidade de Viriato'), 2: g.placa('Sé de Viseu'), 3: g.placa('Museu Grão Vasco'), 4: g.placa('Igreja da Misericórdia'), 5: g.placa('Porta do Soar\\nEntrada da cidade velha'), 6: g.placa('Oleiro\\nBarro negro de Molelos'), 7: g.placa('Câmara Municipal'), 8: g.placa('Rossio\\nPainel das gentes da Beira'), 9: g.placa('Feira de São Mateus\\nHá mais de seiscentos anos'), 10: g.placa('Mata do Fontelo'), 11: g.placa('Cava de Viriato\\nMuralha de terra'), 12: g.placa('Rota 11\\nViseu - Guarda')}
T = {'Sé de Viseu': f('A Sé de Viseu. O teto por dentro parece atado com nós de corda!|Está fechada até à missa.'), 'Igreja da Misericórdia': f('A Misericórdia parece um bolo de noiva.|A porta está fechada.'), 'Câmara Municipal': f('A Câmara Municipal. Está tudo na feira.|Um papel diz: voltamos em outubro.')}
T_VIR = f('Viriato, o chefe dos lusitanos!|Dizem que nunca perdeu um combate de frente.'); T_PAI = f('Um painel de azulejos com as gentes da Beira: feirantes, lavradores e pastores.|Um deles parece mesmo o senhor da loja.'); T_ROD = f('A roda gigante! Lá de cima vê-se a Serra da Estrela.|A fila dá a volta à feira. Fica para depois.'); T_CRU = f('O cruzeiro do adro. A pedra está gasta de tanta gente lhe tocar.'); T_TEN = [f('Farturas quentinhas! Cheiram a canela.'), f('Enguias de barrica e pão de milho.|Vieram de Aveiro, como tu.'), f('Rifas! Sai sempre prémio.|Quase sempre é um penico de barro.'), f('Panelas, panelinhas e panelões.')]
GN = [f('Bem-vindo a Viseu! Aqui há uma rotunda em cada esquina.|Nesta, por acaso, não. Ainda estão a pensar onde a pôr.'), f('Daqui de cima vês a cidade toda.|As escadas é que custam. Para baixo, nem por isso!'), f('Chama-se Rua Direita e tem curvas.|Direita, aqui, quer dizer que vai direta ao sítio.'), f('Na mata do Fontelo há pavões a sério.|E Pokémon que fazem de conta que são pavões.'), f('Ninguém sabe ao certo quem fez esta muralha.|Uns dizem romanos, outros dizem mouros. Eu digo que deu muito trabalho!'),
      f('Na Guarda há um ginásio que é um frigorífico.|O mestre só sai de lá para aquecer as mãos.'), f('Uma névoa roubou o Mareep do meu tio, lá na serra.|Foi o que ele disse. Eu acho que foi um lobo. Mas um lobo não deixa gelo nas ervas...'), f('Vim só ver a feira e já tenho três balões e um penico.')]
FEI = [g.cura('Farturas! Uma dúzia para ti e outra para os teus Pokémon?|São quentinhas. Queres?', 'Vês? Açúcar e canela põem qualquer um de pé!', 'Então leva o cheiro, que é de graça.'), g.da('ITEM_RARE_CANDY', 'FLAG_GOT_RARE_CANDY_FROM_FAN_CLUB_CHAIRMAN', 'Uma rifa! Tira, tira!|Número sete... Olha, não é um penico! Que sorte a tua!', 'Só dou uma rifa por pessoa. Senão fico sem penicos.')]
CASA = {MUSEU: f('Grão Vasco pintou há quinhentos anos e as cores ainda parecem frescas.|Há um quadro com um rei mago que é índio do Brasil! Foi o primeiro do mundo.'), OLEIRO: g.da('ITEM_SOFT_SAND', 'FLAG_GOT_KINGS_ROCK_FROM_SLOWPOKE_WELL_MAN', 'O barro sai branco e a cozedura é que o faz negro. Abafa-se o forno com terra!|Leva um punhado desta areia fina. Os Pokémon de Terra gostam.', 'Não mexas nas panelas. Ainda estão quentes.'),
        'a': f('Moro à entrada da cidade. Vejo passar toda a gente.|Tu vens de Aveiro, não vens? Cheiras a sal.'), 'b': f('O meu filho quer ser treinador de Pokémon.|Eu queria que fosse doutor em Coimbra. Vamos ver.'), 'c': g.da('ITEM_BRIGHT_POWDER', 'FLAG_GOT_BRIGHTPOWDER_FROM_MARY', 'Esta casa tem brasão, frio e fantasmas. Tudo de família!|Encontrei este pó no sótão. Brilha no escuro. Fica com ele, que me assusta.', 'Com esse pó, os golpes dos outros às vezes falham.'),
        'd': f('Vivo ao pé da feira. Um mês por ano não durmo.|Nos outros onze tenho saudades.'), 'e': f('Cá em casa o vinho é do Dão.|Os meus Pokémon só bebem água, coitados.'), 'f': f('Para a Guarda sobe-se, sobe-se e sobe-se.|Quando achares que chegaste, ainda falta metade.')}
VIS = [f('Fiquei a olhar para o quadro e ele ficou a olhar para mim.|Pestanejei eu primeiro.'), f('Estou a aprender a fazer bilhas.|Esta era para ser uma bilha. Agora é um cinzeiro.')]
PASS = [f('Boa viagem!'), f('Nevou na estrada da Guarda e anda lá o limpa-neves.|Ainda não se passa. Volta em breve!')]
def dados():
    g.gravar(); GU.nomes({'Goldenrod City': 'Viseu'})
    m = 'PIDGEOTTO FURRET NUZLEAF SNUBBULL ROSELIA PIDGEOTTO STANTLER GLOOM NUZLEAF STANTLER ROSELIA PINSIR'.split()
    GU.selvagens('ENCDATA_UNUSED_045_UNKNOWN_045', (27, 27, 27, 28, 28, 28, 27, 29, 28, 29, 29, 30), m, m, 'NOCTOWL VENONAT NUZLEAF DUSKULL GLOOM NOCTOWL DUSKULL VENOMOTH STANTLER DUSKULL NOCTOWL VENOMOTH'.split(),
        [(26, 29, 'PSYDUCK'), (26, 29, 'MARILL'), (27, 30, 'PSYDUCK'), (27, 30, 'GOLDUCK'), (28, 31, 'GOLDUCK')], [(11, 15, 'MAGIKARP'), (11, 15, 'GOLDEEN'), (12, 15, 'GOLDEEN'), (12, 16, 'BARBOACH'), (13, 16, 'GOLDEEN')], [(22, 25, 'GOLDEEN'), (22, 25, 'MAGIKARP'), (22, 25, 'BARBOACH'), (23, 26, 'CORPHISH'), (23, 26, 'SEAKING')], [(35, 40, 'SEAKING'), (35, 40, 'WHISCASH'), (35, 40, 'GOLDEEN'), (38, 40, 'GYARADOS'), (40, 40, 'MILOTIC')], taxa=25)
    GU.traduz(583, {1: 'O Coliseu lá em cima serve para combates por ligação.|Os resultados ficam escritos nas costas do teu Cartão de Treinador.', 3: 'Quantas espécies de Pokémon haverá no mundo?|O Prof. Oak dizia cento e cinquenta. Depois perdeu a conta!', 5: 'Nem sempre ganha o Pokémon de nível mais alto.|O tipo conta muito!|E nenhum Pokémon é o mais forte de todos.'})
# ---------- eventos ----------
def eventos():
    q = Z.g_; pessoa, porta, placa = R1.pessoa, R1.porta, R1.placa; p_ = {p['nome']: VR.porta_tile(p) for p in P.PREDIOS if p['tipo'] != 'passagem'}; it = lambda i, n, b, p: GU.item(i, n, b, *q(p), R1); LE = 4 + len(CASAS)
    pl = [placa(PL[k], *q(p)) for k, p in PLACAS.items()] + [placa(t, *q(p_[n])) for n, t in T.items()] + [placa(T_VIR, *q((13 + i, 20 + j))) for i in (0, 1, 2) for j in (0, 1)] + [placa(T_PAI, *q((26 + k, 54))) for k in range(17)] + [placa(T_ROD, *q((65 + k, 58))) for k in range(5)] + [placa(T_CRU, *q((60, 18)))]
    pl += [placa(T_TEN[c], *q((x + k, y))) for x, y, c in TENDAS for k in range(3)]
    pe = [pessoa(0, 34, GN[0], *q((15, 53)), N), pessoa(1, 319, GN[1], *q((56, 20)), S), pessoa(2, 331, GN[2], *q((51, 36)), L), pessoa(3, 330, GN[3], *q((83, 32)), L), pessoa(4, 341, GN[4], *q((15, 28)), N), pessoa(5, 317, GN[5], *q((84, 21)), N), pessoa(6, 328, GN[6], *q((34, 56)), N), pessoa(7, 318, GN[7], *q((67, 59)), N), pessoa(8, 329, FEI[0], *q((63, 56)), S), pessoa(9, 332, FEI[1], *q((76, 61)), S)]
    pe += [it(10 + i, n, b, p) for i, ((n, b), p) in enumerate(zip([(7135, 1104), (7216, 1237), (7187, 1294), (7222, 1251), (7207, 1228)], PV.ITENS))]
    po = [porta(*q((6, 51)), CAB_OESTE, 1), porta(*q((6, 52)), CAB_OESTE, 1), porta(*q(p_['Centro Pokémon']), CAB_CENTRO, 0), porta(*q(p_['Loja']), CAB_LOJA, 0)] + [porta(*q(p_[n]), c, 0) for n, c in CASAS.items()] + [porta(*q((89, 19)), CAB_LESTE, 0), porta(*q((89, 20)), CAB_LESTE, 0)]
    ev = {EV[CAB]: R1.ficheiro(pl, pe, po, [])}; F_ = dict(zip(CASAS, (341, 328, 331, 326, 341, 330, 328, 325)))
    for k, (n, c) in enumerate(CASAS.items()):
        gente = {MUSEU: [pessoa(0, 325, CASA[n], 5, 5, S), pessoa(1, 319, VIS[0], 9, 7, N)], OLEIRO: [pessoa(0, 328, CASA[n], 4, 6, S), pessoa(1, 318, VIS[1], 7, 7, O)]}.get(n) or [pessoa(0, F_[n], CASA[n], 5, 5, S)]
        ev[EV[c]] = R1.ficheiro([], gente, [porta(*INT.get(n, (0, (4, 8)))[1], CAB, 4 + k)], [])
    ev[EV[CAB_LESTE]] = R1.ficheiro([], [pessoa(0, 0x149, PASS[0], 6, 4, S)] + [pessoa(1 + i, 34, PASS[1], 8, 6 + i, O) for i in range(3)], [porta(1, 7, CAB, LE), porta(10, 7, CAB, LE)], [])
    ev[EV[CAB_LOJA]] = R1.ficheiro([], [pessoa(0, 334, 1, 2, 6, L, mov=0), pessoa(1, 334, 4, 2, 4, L, mov=0)], [porta(4, 11, CAB, 3)], [])
    return ev
def interiores(evs):
    a = struct.pack('<2H', CAB, 5); e = evs[EV[CAB_CENTRO]]; assert e.count(a) == 1; return {EV[CAB_CENTRO]: e.replace(a, struct.pack('<2H', CAB, 2))}
REGRESSO = (5, CAB_CENTRO, CAB, (Z.GX + 58, Z.GY + 51))
def cabecalhos(arm9, matrizes):
    orig = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'orig', 'arm9.bin'), 'rb').read(); ZJ.cabecalho_zona(arm9, CAB, AREA, GUI, TXT, EV, CASAS.values(), [(CAB_LESTE, 'EO')]); h = lambda k: 0xF6BE0 + 24 * k; pp = lambda k, o, v: struct.pack_into('<H', arm9, h(k) + o, v); sec = arm9[h(CAB) + 18]; arm9[h(CAB)] = 45
    for n, (o, _) in INT.items(): c = CASAS[n]; arm9[h(c):h(c) + 24] = orig[h(o):h(o) + 24]; pp(c, 6, GUI); pp(c, 8, 471); pp(c, 10, TXT); pp(c, 16, EV[c]); arm9[h(c)] = 255; arm9[h(c) + 18] = sec
    arm9[h(CAB_LOJA):h(CAB_LOJA) + 24] = orig[h(227):h(227) + 24]; pp(CAB_LOJA, 16, EV[CAB_LOJA]); arm9[h(CAB_LOJA) + 18] = sec; pp(CAB_CENTRO, 8, 643)
    R9.no_centro(arm9, matrizes, [CAB, CAB_CENTRO, CAB_LOJA, CAB_LESTE, *CASAS.values()], 19, 16)
