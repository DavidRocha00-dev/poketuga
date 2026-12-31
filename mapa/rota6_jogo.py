"""Rota 6 (Miranda do Douro - Peso da Regua): planalto das amendoeiras em cima, vale do Douro com vinha e comboio em baixo. Planta: plantas/rota6.py. Cabecalho 43 (eventos 40, guioes 249, textos 396). Casa: 384 Quinta do Douro (eventos 341). Casa de passagem para a Regua: 171 (eventos 165)."""
import struct, sys, os
sys.path.insert(0, '/home/claude/plantas')
import rota6 as P6, genmapa as G, volume as V, rota1_jogo as R1, zona_jogo as ZJ, vreal_jogo as VR, guiao as GU, braga_jogo as BR, zona_tex as ZT, rota3_tex, edificios as ED
from zona_jogo import N, S, O, L, B
CAB, CX, CY, AREA, GUI, TXT, CAB_PASS = 43, 25, 8, 113, 249, 396, 171; CASAS = {'Quinta do Douro: cura a equipa': 384}; EV = {CAB: 40, 384: 341, CAB_PASS: 165}
P6.PENHASCO[:] = [(50, 28, 127, 30), (50, 0, 52, 30)]                    # a serra acaba num esporao de rocha a oeste
def altura(x, y): return None if (28 <= y <= 30 and x >= 50) or (50 <= x <= 52 and y <= 30) else 1 if y < 28 and x > 52 else 0
P6.VINHA[:] = [(24, 34, 40, 34), (24, 36, 40, 36)] + [q for q in P6.VINHA if not (q[0] == 24 and q[1] < 40)]
def grelha():
    g = P6.grelha()
    for y in range(P6.H):
        for x in range(120, P6.W):
            if g[y][x] == 'agua': g[y][x] = 'arvore'                       # o rio mete-se por tras da mata: a leste ja e Miranda
    return g
P = ZJ.planta(P6, altura=altura, grelha=grelha, FIGURAS=[('cavalo' if x % 2 else n, x, y) for n, x, y in P6.FIGURAS] + [('banco', 105, 23), ('banco', 111, 23), ('candeeiro', 43, 41), ('candeeiro', 56, 41), ('banco', 46, 40 + 1), ('banco', 52, 41), ('pipas', 32, 31), ('para_choques', 83, 48), ('cruz_andre', 22, 46), ('cruz_andre', 19, 50), ('poco', 16, 52)],
              MUROS=[(23, 41, 40, 41), (104, 26, 114, 26)], AMENDOEIRAS=P6.AMENDOEIRAS + [(118, 34), (112, 40), (66, 28 - 20)][:2])
PLACAS = {1: (125, 11), 2: (103, 11), 3: (76, 26), 4: (103, 22), 5: (83, 34), 6: (43, 38), 7: (29, 31), 8: (59, 60), 9: (19, 46)}
def torre(F, q): ED.torre_faces(F, q)
def quinta(F, q): ED.casa_pedra(F, q, 1)
quinta.chave = lambda q: 'casa pedra 1'
def mais(s, t, poe, fecha, predio, res): ZJ.fecha_figuras(P, fecha); [fecha(x + 1, 31, x + 1, 31) for n, x, y in P6.FIGURAS]; fecha(0, 48, 19, 49); fecha(22, 48, 83, 49)
def pranchas(F, a, y, b):
    """estrado de madeira entre os carris, para passar a linha a pe."""
    for z, d in ((y + .02, .4), (y + .74, .56), (y + 1.56, .42)):
        x = a
        while x < b: F.caixa_de(V.POR, (60, 180, 80, 210), x + .02, z, x + .48, z + d, .07); x += .5
def extra(s, F, c, r, aqui):
    if aqui(20, 48):
        with s.solto('pranchas', 21, 49): pranchas(F, 20, 48, 22)
    if (c, r) == (3, 1): F.lado('tree01_un', 127.97, 31, 64, -.1, B + .1, leste=False, uv=(316, 356, 700, 740))      # Miranda fica um patamar acima: escuro de mata por tras das arvores
Z = ZJ.Zona('rota6', P, CX, CY, CAB, AREA, None, entram=CASAS, placas=PLACAS, passagens=[(127, 12, 'L'), (127, 13, 'L'), (60, 63, 'S'), (61, 63, 'S')], mais=mais, desenhos={'torre': torre, 'estacao': ED.estacao, 'casa': quinta, 'extra': extra})
ZONAS = [Z]
def novas(pk): return {**ZT.tons(pk, .5, (.95, .8, .66)), ('slope', 'slope_pl'): (rota3_tex.rocha, ZT.molha(rota3_tex.PAL_ROCHA, (1.0, .92, .84)), 0), ('beach_sub', 'beach_sub_pl'): (ZT.carril, ZT.PAL_CARRIL, 0), ('pond_un', 'beach_sub_pl'): (ZT.carril, ZT.PAL_CARRIL, 0)}
TEXTURAS = [novas]
g = GU.Guiao(GUI, TXT, 'rota6', 'Rota 6: placas, gente, quinta e casa de passagem'); f = g.fala
PL = {1: g.placa('Rota 6\\nMiranda do Douro - Peso da Régua'), 2: g.placa('Torre de Freixo\\nTem sete lados. Conta-os!'), 3: g.placa('Escadas para o vale\\nCôa, Pinhão e Régua'), 4: g.placa('Penedo Durão\\nMiradouro sobre o Douro'), 5: g.placa('Gravuras do Côa\\nNão tocar na pedra!'), 6: g.placa('Estação do Pinhão\\nLinha do Douro'), 7: g.placa('Quinta do Douro\\nEntra e descansa'), 8: g.placa('Peso da Régua\\nPela casa de passagem'), 9: g.placa('Pare, escute e olhe!\\nPassagem de nível')}
T_TORRE = f('A Torre do Galo, em Freixo de Espada à Cinta.|Contas os lados... seis... sete! A porta está fechada.'); T_EST = f('Estação do Pinhão. Os azulejos mostram as vindimas e os barcos.|O próximo comboio está atrasado. Só um bocadinho.')
T_GRAV = [f('Um auroque riscado na pedra.|Quem o fez viveu aqui há mais de vinte mil anos.'), f('Um cavalo riscado na pedra.|Parece que tem duas cabeças. Está a mexer-se!')]; T_PIPAS = f('Pipas de vinho empilhadas. Cheiram a uva.')
GN = [f('Em fevereiro isto fica tudo cor-de-rosa e branco.|É das amendoeiras. Vem gente de todo o lado!'), f('Lá em baixo é o Douro.|Às vezes passam aqui aves enormes, sem bater as asas uma única vez.'), f('Trabalho na estação há trinta anos.|Sei os azulejos todos de cor. O horário é que não.'), f('Vim ver as gravuras de noite, com uma lanterna.|É quando se veem melhor!')]
CASA = {384: g.cura('Bem-vindo à quinta! Andamos na poda, mas há sempre lugar à mesa.|Queres que tratemos dos teus Pokémon?', 'Pronto, já estão bons!|Leva umas amêndoas para o caminho.', 'Então bebe um copo de água, ao menos.')}
TREINAM = {556: ('Serafim', 'BIRD_KEEPER_GS', [('PIDGEOTTO', 19), ('NATU', 19), ('FEAROW', 20)], 'Do planalto até se vê o ninho das águias!|Os meus também voam alto.', 'Hoje voaram baixinho.', 'No Penedo Durão é que se vê bem o rio.'),
           561: ('Leonel', 'CAMPER', [('SANDSLASH', 20)], 'Montei a tenda debaixo de uma amendoeira.|Acordei todo cor-de-rosa!', 'Murchei.', 'As escadas para o vale são já a oeste.'),
           365: ('Firmo', 'SUPER_NERD', [('SMEARGLE', 19), ('KABUTO', 20)], 'Estas gravuras têm mais de vinte mil anos!|O meu Smeargle quer aprender com elas.', 'Isto também vai ficar gravado.', 'Quase fizeram aqui uma barragem. Ficava tudo debaixo de água!'),
           571: ('Odete', 'POKEFAN', [('SKIPLOOM', 19), ('SUNFLORA', 20)], 'O comboio só passa daqui a uma hora.|Dá tempo para um combate!', 'E dá tempo para outro... Não, deixa estar.', 'Lá vem ele! Ah, não. Era o vento.'),
           322: ('Bernardino', 'FISHERMAN', [('POLIWHIRL', 19), ('GOLDEEN', 19), ('MARILL', 20)], 'O peixe do Douro é manhoso. Eu também!', 'Fui eu que mordi o anzol.', 'Na Régua há barcos com pipas em cima. Vais gostar.')}
def dados():
    g.gravar(); GU.treinadores(TREINAM); GU.nomes({'Route 39': 'Rota 6'})
    m = 'PIDGEOTTO SKIPLOOM SPEAROW GIRAFARIG SKIPLOOM TEDDIURSA AIPOM FEAROW SUNKERN GIRAFARIG TEDDIURSA HERACROSS'.split()
    GU.selvagens('ENCDATA_R39_ROUTE_39', (17, 17, 17, 18, 18, 18, 17, 19, 18, 19, 19, 20), m, m, 'HOOTHOOT VENONAT NOCTOWL GIRAFARIG ZUBAT TEDDIURSA AIPOM MURKROW NOCTOWL VENONAT TEDDIURSA HERACROSS'.split(),
        [(17, 20, 'GOLDEEN'), (17, 20, 'MARILL'), (18, 21, 'POLIWHIRL'), (18, 21, 'GOLDUCK'), (20, 22, 'SEAKING')], [(10, 13, 'MAGIKARP'), (10, 13, 'GOLDEEN'), (11, 14, 'MAGIKARP'), (11, 14, 'POLIWAG'), (12, 15, 'BARBOACH')], [(18, 20, 'GOLDEEN'), (18, 20, 'BARBOACH'), (18, 20, 'MAGIKARP'), (20, 20, 'CORPHISH'), (20, 20, 'POLIWAG')], [(35, 40, 'SEAKING'), (35, 40, 'WHISCASH'), (35, 40, 'GOLDEEN'), (38, 40, 'GYARADOS'), (40, 40, 'CRAWDAUNT')])
def eventos():
    q = Z.g_; pessoa, porta, placa = R1.pessoa, R1.porta, R1.placa; tr = lambda i, fig, n, x, y, v, vi: pessoa(i, fig, 3000 + n - 1, *q((x, y)), v, treinador=1, vista=vi); it = lambda i, n, b, p: GU.item(i, n, b, *q(p), R1); p_ = {p['nome']: VR.porta_tile(p) for p in P.PREDIOS}
    pl = [placa(PL[k], *q(p)) for k, p in PLACAS.items()] + [placa(T_TORRE, *q(p_['Torre de Freixo, com sete lados'])), placa(T_EST, *q(p_['Estação do Pinhão, com azulejos'])), placa(T_PIPAS, *q((32, 31)))] + [placa(T_GRAV[x % 2], *q((x + d, y))) for n, x, y in P6.FIGURAS for d in (0, 1)]
    pe = [pessoa(0, 331, GN[0], *q((80, 21)), S), pessoa(1, 317, GN[1], *q((109, 25)), S), pessoa(2, 341, GN[2], *q((47, 42 - 1 + 0)), N) if False else pessoa(2, 341, GN[2], *q((55, 38)), S), pessoa(3, 319, GN[3], *q((101, 33)), N), tr(4, 323, 556, 118, 14, N, 2), tr(5, 345, 561, 86, 21, S, 2), tr(6, 338, 365, 95, 34, S, 2), tr(7, 329, 571, 58, 41, N, 2), tr(8, 347, 322, 38, 54, N, 2)]
    pe += [it(9 + i, n, b, P6.ITENS[i]) for i, (n, b) in enumerate([(7093, 1162), (7112, 1174), (7024, 1139), (7076, 1154), (7005, 1059), (7071, 1149), (7057, 1096)])]
    po = [porta(*q((127, 12)), 172, 0), porta(*q((127, 13)), 172, 0), porta(*q((60, 63)), CAB_PASS, 1), porta(*q((61, 63)), CAB_PASS, 1)] + [porta(*q(p_[n]), c, 0) for n, c in CASAS.items()]
    ev = {EV[CAB]: R1.ficheiro(pl, pe, po, []), EV[384]: R1.ficheiro([], [pessoa(0, 331, CASA[384], 5, 5, S)], [porta(4, 8, CAB, 4)], [])}
    return ev
def cabecalhos(arm9, matrizes): ZJ.cabecalho_zona(arm9, CAB, AREA, GUI, TXT, EV, CASAS.values(), [(CAB_PASS, 'NS')])
