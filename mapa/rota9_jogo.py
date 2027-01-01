"""Rota 9 (Porto - Aveiro), a primeira do Ato 2: praia do Senhor da Pedra, Espinho, castelo da Feira, Barrinha de Esmoriz, Ovar. Planta: plantas/rota9.py. Cabecalho 36 (eventos 33, guioes 232, textos 380).
Fica no segundo mapa do jogo (linhas 100 em diante). Casas: 169 pescadores de Espinho, 170 casa de azulejos de Ovar. Casa de passagem para o Porto: 389 (porto_jogo.py); para Aveiro: 102 (aveiro_jogo.py)."""
import struct, sys, os
sys.path.insert(0, '/home/claude/plantas')
import rota9 as P9, genmapa as G, volume as V, rota1_jogo as R1, zona_jogo as ZJ, vreal_jogo as VR, guiao as GU, braga_jogo as BR, zona_tex as ZT, rota3_jogo as R3, rota3_tex, vreal_tex, edificios as ED, ria_edificios as RE
from zona_jogo import N, S, O, L, B
AVEIRO = bool(os.environ.get('AVEIRO', '1'))
CAB, CX, CY, AREA, GUI, TXT, CAB_PORTO, CAB_AVEIRO = 36, 3, 101, 118, 232, 380, 389, 102
ESPINHO, OVAR = 'Casa de pescadores de Espinho: cura a equipa', 'Casa de azulejos de Ovar: troca de Pokémon'
CASAS = {ESPINHO: 169, OVAR: 170}; EV = {CAB: 33, 169: 163, 170: 164}
P9.PENHASCO[:] = [(5, 44, 27, 45), (5, 92, 27, 93), (5, 116, 22, 117)]; ESPOROES = list(P9.PENHASCO)
def grelha():
    g = P9.grelha()
    for a, b, c, d in ESPOROES:                                            # os esporoes sao pedras soltas em cima da areia e do mar, sem escarpa
        for y in range(b, d + 1):
            for x in range(a, c + 1): g[y][x] = 'agua' if x < 10 else 'areia' if x < 20 else 'erva'
    for y in range(156, 160):                                              # a mata acaba onde acaba a de Aveiro, do outro lado da divisao
        for x in (44, 45, 52, 53): g[y][x] = 'erva'
    return g
BARRACAS = [(14, 48), (16, 50), (14, 52), (16, 54), (14, 62), (16, 64), (12, 78), (14, 80), (16, 82), (13, 124), (15, 126)]
ARVORES = [(50, 46, 51, 51), (36, 51, 37, 52), (56, 66, 57, 71), (36, 104, 37, 107), (44, 116, 47, 119), (28, 116, 31, 119), (52, 142, 53, 143), (42, 148, 45, 151), (40, 20, 41, 21)][:0]
PENEDOS = [(24, 47), (26, 62), (23, 87), (26, 99), (44, 145), (51, 117), (37, 112), (52, 60), (33, 126), (22, 15)]
P = ZJ.planta(P9, grelha=grelha, CHAO_PREDIO=lambda x, y: 'terra' if x < 20 else 'erva', PENHASCO=[], FIGURAS=[('barco0', 12, 57), ('barco1', 15, 59), ('barco2', 11, 72), ('moliceiro', 27, 152), ('moliceiro', 35, 100), ('barco1', 12, 134)] + [('barraca%d' % (k % 3), x, y) for k, (x, y) in enumerate(BARRACAS)] + [('candeeiro', 51, 43), ('banco', 41, 79), ('banco', 47, 79), ('rede', 34, 42)], CASTANHEIROS=[])
def rede(F, x, y):
    """rede de pesca estendida a secar em tres estacas, com boias."""
    for k in (0, 1.1, 2.2): F.caixa_de(V.COR, V.tinta(11), x + k, y + .4, x + k + .1, y + .5, 1.15)
    for k in range(8): RE.cx(F, 8, x + .05 + .28 * k, y + .43, x + .08 + .28 * k, y + .46, .75, base=.3)
    for h in (.45, .7, .95): RE.cx(F, 8, x + .05, y + .43, x + 2.2, y + .46, .03, base=h)
    for k in range(4): V.torno(F, x + .3 + .55 * k, y + .5, [(.1, 1.0), (.1, 1.16)], V.COR, 6, RE.P((2, 4, 1, 2)[k]))
    V.sombra(F, x, y + .3, x + 2.3, y + .5, .08, .2)
ZJ.FIGURAS.update(**RE.variantes(RE.barraca, (1, 2, 3)), **RE.variantes(RE.barco, (2, 1, 3)), moliceiro=RE.moliceiro, rede=rede, sal=RE.montes_de_sal); ZJ.TAMANHO.update({**{'barraca%d' % k: (2, 1) for k in range(3)}, **{'barco%d' % k: (3, 1) for k in range(3)}}, moliceiro=(5, 1), rede=(3, 1), sal=(2, 2))
PLACAS = {1: (48, 11), 2: (26, 30), 3: (43, 42), 4: (35, 78), 5: (43, 94), 6: (43, 124), 7: (47, 155)}
def extra(s, F, c, r, aqui):
    VR.tabuleiro(F, s.extra.get('passadico', set()), 32 * c, 32 * r)
    RE.beira_mar(F, 'bridge_b', *s.mar, 32 * c, 32 * r)
    for k, (x, y) in enumerate(PENEDOS):
        if aqui(x, y): R3.fraga(F, x + .5, y + .55, .5, .42, .55 + .2 * (k % 3), k % 5, n=6); R3.fraga(F, x + .85, y + .75, .26, .2, .28, (k + 1) % 5, n=5)
    for a, b, a1, b1 in ESPOROES:                                            # esporao: blocos de pedra amontoados ate dentro do mar
        for k, x in enumerate(range(a, a1 + 1, 2)):
            if aqui(x, b):
                h = .75 + .35 * R3._h(x, b, 2); R3.fraga(F, x + .9, b + .6, 1.15, .75, h, k % 5, base=-.35 if x < 10 else 0, n=6); R3.fraga(F, x + .3 + .8 * R3._h(x, b, 4), b + 1.5, .95, .6, h * .8, (k + 2) % 5, base=-.35 if x < 10 else 0, n=6)
def mar(s, t):
    """(agua do mar, areia que lhe toca), com um mosaico de folga a volta."""
    ag = set((x, y) for y in range(-2, s.H + 2) for x in range(-2, 41) if t(x, y) == 'agua' and (x < 10 or y >= 148)); return ag, set((x, y) for y in range(-1, 148) for x in range(10, 20) if t(x, y) not in ('agua',) and any(q in ag for q in ((x - 1, y), (x, y + 1))))
def mais(s, t, poe, fecha, predio, res):
    s.mar = mar(s, t); P.SEM_MARGEM = [(x, y, x, y) for x, y in s.mar[1]]
    for k, (x, y) in enumerate(PENEDOS): fecha(x, y, x, y)
    ZJ.fecha_figuras(P, fecha)
    for q in ESPOROES: fecha(*q)
    for (x, y) in s.extra.get('passadico', ()):                             # tabuleiro por cima da lagoa: anda-se, e a agua ve-se dos lados
        if P9.AGUA[1][0] <= x <= P9.AGUA[1][2] and P9.AGUA[1][1] <= y <= P9.AGUA[1][3]: poe(x, y, 'agua'); res[(x, y)] = 0
Z = ZJ.Zona('rota9', P, CX, CY, CAB, AREA, None, entram=CASAS, placas=PLACAS, passagens=[(48, 159, 'S'), (49, 159, 'S')] if AVEIRO else [], mais=mais, desenhos={'pedracap': RE.senhor_da_pedra, ESPINHO: RE.palheiro(2), 'feira': RE.castelo_feira, 'extra': extra})
ZONAS = [Z]
def novas(pk):
    return {**ZT.tons(pk, .12, (1.0, .98, .94), alvo=(178, 204, 128)), ('slope', 'slope_pl'): (rota3_tex.rocha, ZT.molha(rota3_tex.PAL_ROCHA, (.86, .86, .88)), 0), ('beach_sub', 'beach_sub_pl'): (vreal_tex.tabuas, vreal_tex.PAL_TM, 0), ('pond_edge', 'pond_edge'): (RE.espuma, RE.pal_espuma(), 1)}
TEXTURAS = [novas]
# ---------- textos ----------
g = GU.Guiao(GUI, TXT, 'rota9', 'Rota 9: estrada, praia e casas'); f = g.fala
PL = {1: g.placa('Rota 9\\nPorto - Aveiro'), 2: g.placa('Praia do Senhor da Pedra\\nCuidado com a maré!'), 3: g.placa('Espinho\\nBairro dos pescadores'), 4: g.placa('Castelo de Santa Maria da Feira'), 5: g.placa('Barrinha de Esmoriz\\nPassadiço de madeira'), 6: g.placa('Ovar\\nCidade do azulejo'), 7: g.placa('Aveiro, a sul\\nComeça aqui a ria')}
T_CAP = f('A capela do Senhor da Pedra, no meio da praia!|Está fechada. Diz-se que nenhuma onda lhe entra pela porta.'); T_FEI = f('O Castelo da Feira, com quatro torres em bico.|Lá dentro preparam um banquete medieval. Só com convite!')
T_BAR = f('Um barco da arte xavega.|Puxava-se para terra à força de braços. E de bois!'); T_RED = f('Redes a secar.|Cheiram a mar. E a sardinha.')
GN = [f('Cheira a mar!|Daqui para baixo é sempre praia, até Aveiro.'), f('Estas barracas às riscas são da minha avó.|Alugam-se ao dia, com vista para as ondas.'), f('O passadiço foi feito para não se pisarem as dunas.|Há Pokémon que fazem lá o ninho.'), f('A água aqui é tão fria que até os Pokémon de Gelo se queixam!')]
CASA = {ESPINHO: g.cura('O meu marido anda no mar e eu fico com os miúdos e a sopa.|Há caldo também para os teus Pokémon.|Queres?', 'Pronto! Caldo de peixe levanta qualquer um.', 'Então leva ao menos um casaco. Há vento.'), OVAR: g.troca(2, 'FLAG_TRADE_OLIVINE_CITY_KRABBY_VOLTORB', 'Estes azulejos estão sempre a cair!|Só um Krabby os segura!|Trocas o teu pelo meu Voltorb?', 'Que pinças tão certeiras!|Trata bem do Voltorb. E não o abanes!', 'Isso não é um Krabby.|Há muitos na praia, é só lançar a cana.', 'Pena. Se mudares de ideias, cá estou.', 'O Krabby já me pregou três fiadas de azulejos!')}
TREINAM = {16: ('Zé Maria', 'SWIMMER_M', [('TENTACOOL', 24), ('STARYU', 24)], 'Nadei do Porto até aqui!|Bom... até ali.', 'Fiquei sem fôlego.', 'A corrente puxa muito. Não te afastes da areia.'),
           122: ('Albino', 'FISHERMAN', [('GOLDEEN', 23), ('KRABBY', 24), ('QWILFISH', 24)], 'Na lota vende-se o que o mar dá.|Hoje deu-me um adversário!', 'Escapou-se da rede.', 'De madrugada é que isto está animado.'),
           94: ('Marlene', 'SWIMMER_F', [('MARILL', 24), ('SEEL', 25)], 'A água está ótima! A sério!|Só tens de deixar de sentir os pés.', 'Brr! Agora é que tenho frio.', 'Mais um mergulho e vou-me embora.'),
           73: ('Delfim', 'BIRD_KEEPER_GS', [('WINGULL', 24), ('PELIPPER', 26)], 'Nas dunas há ninhos por todo o lado.|Quem passa, primeiro combate comigo!', 'Podes passar, mas pé ante pé.', 'O Pelipper leva-me o almoço no bico.'),
           27: ('Carminho', 'PICNICKER', [('SUNKERN', 24), ('FURRET', 25), ('SKIPLOOM', 25)], 'Trouxe toalha, lancheira e três Pokémon.|Falta só quem perca!', 'Afinal era eu.', 'Queres uma fatia de pão de ló? É de Ovar!')}
def dados():
    g.gravar(); GU.treinadores(TREINAM); GU.nomes({'Route 32': 'Rota 9'})
    m = 'WINGULL SANDSHREW KRABBY PIDGEOTTO FURRET WINGULL SUNKERN KRABBY SANDSLASH PELIPPER SHUCKLE PINSIR'.split()
    GU.selvagens('ENCDATA_R32_ROUTE_32', (23, 23, 23, 24, 24, 24, 23, 25, 24, 25, 25, 26), m, m, 'HOOTHOOT SANDSHREW KRABBY NOCTOWL DROWZEE ZUBAT HOOTHOOT KRABBY SANDSLASH NOCTOWL SHUCKLE DROWZEE'.split(),
        [(22, 26, 'TENTACOOL'), (22, 26, 'WINGULL'), (23, 26, 'STARYU'), (24, 27, 'SEEL'), (25, 28, 'TENTACRUEL')], [(10, 14, 'MAGIKARP'), (10, 14, 'KRABBY'), (12, 15, 'TENTACOOL'), (12, 15, 'KRABBY'), (13, 16, 'QWILFISH')], [(20, 22, 'KRABBY'), (20, 22, 'TENTACOOL'), (20, 22, 'KRABBY'), (20, 23, 'STARYU'), (21, 24, 'QWILFISH')], [(35, 40, 'KINGLER'), (35, 40, 'TENTACRUEL'), (35, 40, 'KRABBY'), (38, 40, 'GYARADOS'), (40, 40, 'LANTURN')])
def eventos():
    q = Z.g_; pessoa, porta, placa = R1.pessoa, R1.porta, R1.placa; tr = lambda i, fig, n, x, y, v, vi: pessoa(i, fig, 3000 + n - 1, *q((x, y)), v, treinador=1, vista=vi); it = lambda i, n, b, p: GU.item(i, n, b, *q(p), R1); p_ = {p['nome']: VR.porta_tile(p) for p in P.PREDIOS if p['tipo'] != 'passagem'}
    pl = [placa(PL[k], *q(p)) for k, p in PLACAS.items()] + [placa(T_CAP, *q(p_['Capela do Senhor da Pedra, numa rocha na praia'])), placa(T_FEI, *q(p_['Castelo de Santa Maria da Feira']))] + [placa(T_BAR, *q((x + k, y))) for n, x, y in P.FIGURAS if n[:5] == 'barco' for k in range(3)] + [placa(T_RED, *q((34 + k, 42))) for k in range(3)]
    pe = [pessoa(0, 34, GN[0], *q((44, 16)), S), pessoa(1, 331, GN[1], *q((18, 51)), O), pessoa(2, 319, GN[2], *q((39, 94)), L), pessoa(3, 330, GN[3], *q((18, 70)), O), tr(4, 342, 16, 29, 24, O, 3), tr(5, 347, 122, 53, 46, O, 3), tr(6, 343, 94, 44, 56, S, 2), tr(7, 323, 73, 56, 83, O, 3), tr(8, 346, 27, 25, 133, L, 3)]
    pe += [it(9 + i, n, b, p) for i, ((n, b), p) in enumerate(zip([(7226, 1254), (7151, 1205), (7167, 1114), (7032, 1239), (7227, 1255), (7245, 1261), (7040, 1083)], P9.ITENS))]
    po = [porta(*q((46, 9)), CAB_PORTO, 0), porta(*q((47, 9)), CAB_PORTO, 0)] + [porta(*q(p_[n]), c, 0) for n, c in CASAS.items()] + ([porta(*q((48, 159)), CAB_AVEIRO, 1), porta(*q((49, 159)), CAB_AVEIRO, 1)] if AVEIRO else [])
    ev = {EV[CAB]: R1.ficheiro(pl, pe, po, [])}; F_ = {169: 329, 170: 330}
    for k, c in enumerate(CASAS.values()): ev[EV[c]] = R1.ficheiro([], [pessoa(0, F_[c], CASA[{169: ESPINHO, 170: OVAR}[c]], 5, 5, S)], [porta(4, 8, CAB, 2 + k)], [])
    return ev
def cabecalhos(arm9, matrizes):
    ZJ.cabecalho_zona(arm9, CAB, AREA, GUI, TXT, EV, CASAS.values()); no_centro(arm9, matrizes, [CAB, *CASAS.values()], 15, 15)
def no_centro(arm9, matrizes, cabs, x, y):
    """terras do segundo mapa: numero da matriz e o sitio onde o boneco aparece no mapa da regiao (coluna, linha), tambem para as casas."""
    for k, c in enumerate(cabs):
        h = 0xF6BE0 + 24 * c; v = struct.unpack_from('<H', arm9, h + 2)[0]; struct.pack_into('<H', arm9, h + 2, v & 15 | x << 4 | y << 10)
        if k == 0: struct.pack_into('<H', arm9, h + 4, matrizes['centro'])
