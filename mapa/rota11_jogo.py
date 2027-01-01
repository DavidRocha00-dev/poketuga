"""Rota 11 (Viseu - Guarda): planalto de granito com anta, ovelhas, ponte sobre o Mondego novo, barrocos e o castelo de Celorico num patamar. Planta: plantas/rota11.py.
Cabecalho 38 (eventos 35, guioes 237, textos 384). Casa: 284 queijaria. Casas de passagem: 283 (Viseu, em viseu_jogo.py) e 285 (Guarda, em guarda_jogo.py)."""
import struct, sys, os
sys.path.insert(0, '/home/claude/plantas')
import rota11 as PR, volume as V, rota1_jogo as R1, zona_jogo as ZJ, vreal_jogo as VR, guiao as GU, zona_tex as ZT, rota3_jogo as R3, rota3_tex, edificios as ED, beira_edificios as BE, serra_edificios as SE, neve_tex as NT, rota9_jogo as R9
from zona_jogo import N, S, O, L, B
CAB, CX, CY, AREA, GUI, TXT, CAB_VISEU, CAB_GUARDA = 38, 12, 105, 122, 237, 384, 283, 285
QUEIJO, CASTELO = 'Queijaria da serra: cura a equipa', 'Castelo de Celorico da Beira'
CASAS = {QUEIJO: 284}; EV = {CAB: 35, 284: 255}
MATAS = [(58, 40, 61, 43), (62, 58, 65, 59), (2, 46, 3, 49), (24, 52, 27, 53), (104, 24, 109, 27), (64, 20, 67, 25), (78, 6, 81, 9), (40, 46, 41, 47), (56, 34, 59, 35), (90, 4, 93, 7)]
def grelha():
    g = PR.grelha()
    for y in range(PR.H):                                                        # a margem nao pode cair na divisao entre blocos (x = 32): o rio anda entre 29 e 35 e a ponte com ele
        for x in range(28, 38):
            if g[y][x] == 'alta' and x >= 28: g[y][x] = 'erva'
    for a, b, c, d in MATAS:
        for y in range(b, d + 1):
            for x in range(a, c + 1):
                if g[y][x] == 'erva': g[y][x] = 'arvore'
    return g
ZJ.FIGURAS.update(ovelha=SE.ovelha, cao_serra=SE.cao_serra, giesta=SE.giesta, **{'barroco%d' % k: SE.barroco(k) for k in range(3)}, **{'penedo%d' % k: BE.penedo(k) for k in range(3)}); ZJ.TAMANHO.update({'barroco%d' % k: (2, 2) for k in range(3)})
BARR = [(50, 48), (58, 54), (106, 20), (116, 45), (90, 44), (62, 48), (44, 31 + 2), (101, 23), (66, 16), (20, 53 + 7), (80, 51), (106, 41 + 4)][:9]
PENE = [(53, 51), (61, 52), (57, 49), (54, 57), (64, 51), (109, 18), (88, 46), (113, 46), (119, 46), (12, 36), (7, 35), (27, 16), (76, 12), (92, 15), (38, 50), (104, 46), (121, 37), (24, 40), (59, 37 + 1)]
GIEST = [(23, 20), (26, 19), (18, 22), (3, 22), (47, 48), (55, 53), (65, 47), (66, 52), (75, 18), (101, 18), (111, 26), (94, 35), (81, 45), (102, 45), (110, 42), (122, 42), (40, 38), (39, 45)]
P = ZJ.planta(PR, grelha=grelha, REFAZ=[(0, 2), (0, -1)], CHAO_PREDIO=lambda x, y: 'erva', NEVA=lambda x, y: y <= 9 and x >= 122, TROCA=NT.TROCA, MOLDE=NT.molde,
    FIGURAS=[('anta', 9, 34), ('ovelha', 13, 48), ('ovelha', 16, 49), ('ovelha', 11, 49), ('ovelha', 17, 47), ('cao_serra', 9, 48)] + [('barroco%d' % (k % 3), x, y) for k, (x, y) in enumerate(BARR)] + [('penedo%d' % (k % 3), x, y) for k, (x, y) in enumerate(PENE)] + [('giesta', x, y) for x, y in GIEST] + [('banco', 73, 19), ('banco', 95, 19)])
PLACAS = {1: (4, 18), 2: (13, 35), 3: (28, 47), 4: (37, 47), 5: (77, 19), 6: (55, 50), 7: (122, 41)}
def mais(s, t, poe, fecha, predio, res):
    ZJ.fecha_figuras(P, fecha)
    for q in P.PREDIOS: fecha(q['x'], q['y'] - 1, q['x'] + q['w'] - 1, q['y'] - 1)
def extra(s, F, c, r, aqui):
    """fragas no sope e na beira do patamar do castelo."""
    for k, (x, z, r, h) in enumerate(((60.05, 29.6, .6, 2.7), (60.0, 30.6, .62, 1.9), (60.2, 31.6, .7, 1.2), (60.9, 32.1, .6, .7), (59.5, 31.9, .4, .45))):
        if aqui(int(x), int(z)): R3.fraga(F, x, z, r, .62, h, k, n=7)            # canto de rocha no fim do patamar
    for k, x in enumerate(range(63, 127, 4)):
        if 68 <= x <= 72 or 96 <= x <= 100 or not aqui(x, 32): continue
        R3.fraga(F, x + .6 * (k % 3), 32.15, .55, .42, .5 + .2 * (k % 3), k % 5, n=5)
Z = ZJ.Zona('rota11', P, CX, CY, CAB, AREA, None, entram=CASAS, placas=PLACAS, passagens=[(0, 19, 'O'), (0, 20, 'O'), (127, 43, 'L'), (127, 44, 'L')], mais=mais, desenhos={QUEIJO: SE.queijaria, CASTELO: SE.celorico, 'extra': extra})
ZONAS = [Z]
def novas(pk): return {**ZT.tons(pk, .62, (.88, .84, .8), alvo=(186, 196, 112)), **ZT.erva_seca(pk, (1.5, 1.06, .62)), ('slope', 'slope_pl'): (rota3_tex.rocha, ZT.molha(rota3_tex.PAL_ROCHA, (.96, .96, .98)), 0), **NT.texturas(pk)}
TEXTURAS = [novas]
# ---------- textos ----------
g = GU.Guiao(GUI, TXT, 'rota11', 'Rota 11: estrada, queijaria e casa de passagem da Guarda'); f = g.fala
PL = {1: g.placa('Rota 11\\nViseu - Guarda'), 2: g.placa('Anta de Carapito\\nA maior da Beira'), 3: g.placa('Queijaria da Serra\\nProva-se sem compromisso'), 4: g.placa('Rio Mondego\\nNasce na serra e vai até ao mar'), 5: g.placa('Castelo de Celorico da Beira'), 6: g.placa('Barrocos\\nNão empurrar'), 7: g.placa('Guarda, a leste\\nAgasalhe-se')}
T_ANTA = f('A anta de Carapito. Há riscos na pedra que parecem sóis!|Alguém os fez há cinco mil anos.'); T_CAST = f('O Castelo de Celorico. O portão está trancado.|Um letreiro diz: a guarda foi chamada à Guarda. A sério.'); T_OV = f('Uma ovelha bordaleira. É dela que vem o queijo da serra.|Está a mastigar e a olhar para ti.'); T_CAO = f('Um cão da Serra da Estrela. É maior do que tu, sentado.|Deixa-te passar. Por enquanto.'); T_BAR = f('Um penedo enorme em cima de outro.|Parece que cai com um sopro. Está assim há milhares de anos.')
GN = [f('Conto as ovelhas todas as noites.|Ontem faltavam três. Hoje encontrei gelo no sítio onde elas dormem.'), f('Pescar aqui é fácil. O difícil é não cair.|O Mondego ainda é pequeno. Lá em Coimbra já é um senhor rio!'), f('Deste castelo via-se o inimigo a um dia de distância.|Hoje só se vê a minha sogra. Também dá tempo para fugir.'), f('Lá em cima já há neve na beira da estrada.|Na Guarda usam-na para tudo. Até têm um ginásio com ela!'), f('Os penedos grandes chamam-se barrocos.|Os pequenos não se chamam. Tropeça-se neles.')]
CASA = {QUEIJO: g.cura('Queijo da serra, amanteigado, feito esta manhã!|Uma fatia levanta qualquer um, e os teus Pokémon também.|Queres provar?', 'Ora aí está! Até rebolam de contentes.', 'Não sabes o que perdes. Fica mais para mim!')}
VIS = f('Vim comprar um queijo para a minha mãe.|Já comi metade. Vou ter de comprar outro.')
PASS = [f('Boa viagem!'), f('A Guarda é a cidade dos cinco efes: forte, farta, fria, fiel e formosa.|Hoje está sobretudo fria.')]
TREINAM = {79: ('Abílio', 'RANCHER', [('MILTANK', 28), ('FLAAFFY', 29)], 'Alto! Andas a levar-me as ovelhas?|Não? Então prova-o em combate!', 'Está bem, não foste tu.', 'Se vires três ovelhas com um chocalho azul, são minhas.'),
           63: ('Lurdes', 'PICNICKER', [('ROSELIA', 28), ('FURRET', 28), ('GLOOM', 29)], 'Trouxe pão centeio e queijo da serra.|Só falta um bom combate para abrir o apetite!', 'Ganhei fome e perdi o combate.', 'O queijo come-se à colher. Não é defeito!'),
           67: ('Silvério', 'HIKER', [('GRAVELER', 29), ('ONIX', 28), ('SUDOWOODO', 30)], 'Cheguei aqui acima sem parar uma vez!|Dá-me só... um minuto... pronto!', 'Afinal precisava de dois minutos.', 'O castelo fica já ali. E depois desce-se outra vez!'),
           68: ('Gonçalo', 'CAMPER', [('MIGHTYENA', 29), ('NUZLEAF', 30)], 'Finjo que sou o alcaide deste castelo.|E tu és o invasor!', 'O castelo é teu. Mas está trancado.', 'O verdadeiro alcaide atirou uma truta ao inimigo! Foi assim que ganhou.'),
           69: ('Benedita', 'BIRD_KEEPER_GS', [('SKARMORY', 30), ('NOCTOWL', 29)], 'Daqui os meus pássaros apanham vento de Espanha!|Segura o chapéu!', 'O vento mudou.', 'Lá para a serra, o vento traz gelo.'),
           70: ('Isidro', 'HIKER', [('PILOSWINE', 30), ('GOLEM', 31)], 'Desço da Guarda a pé todos os dias.|E todos os dias alguém me faz perder tempo!', 'Hoje fui eu que perdi.', 'Só falta uma subidinha. Mentira, são três.')}
def dados():
    g.gravar(); GU.treinadores(TREINAM); GU.nomes({'Route 34': 'Rota 11'})
    m = 'PIDGEOTTO FLAAFFY NUZLEAF GRAVELER MILTANK STANTLER PIDGEOTTO FLAAFFY SNUBBULL GRAVELER STANTLER TAUROS'.split()
    GU.selvagens('ENCDATA_R34_ROUTE_34', (28, 28, 28, 29, 29, 29, 28, 30, 29, 30, 30, 31), m, m, 'NOCTOWL FLAAFFY GOLBAT GRAVELER MIGHTYENA HOUNDOUR NOCTOWL FLAAFFY MIGHTYENA HOUNDOUR STANTLER ABSOL'.split(),
        [(27, 30, 'MARILL'), (27, 30, 'POLIWHIRL'), (28, 31, 'GOLDUCK'), (28, 31, 'MARILL'), (29, 32, 'POLIWHIRL')], [(12, 16, 'MAGIKARP'), (12, 16, 'GOLDEEN'), (13, 16, 'BARBOACH'), (13, 17, 'GOLDEEN'), (14, 17, 'POLIWAG')], [(24, 27, 'GOLDEEN'), (24, 27, 'BARBOACH'), (24, 27, 'POLIWHIRL'), (25, 28, 'SEAKING'), (25, 28, 'CORPHISH')], [(35, 40, 'SEAKING'), (35, 40, 'WHISCASH'), (35, 40, 'POLIWHIRL'), (38, 40, 'GYARADOS'), (40, 40, 'MILOTIC')], taxa=25)
def eventos():
    q = Z.g_; pessoa, porta, placa = R1.pessoa, R1.porta, R1.placa; tr = lambda i, fig, n, x, y, v, vi: pessoa(i, fig, 3000 + n - 1, *q((x, y)), v, treinador=1, vista=vi); it = lambda i, n, b, p: GU.item(i, n, b, *q(p), R1); p_ = {p['nome']: VR.porta_tile(p) for p in P.PREDIOS}
    pl = [placa(PL[k], *q(p)) for k, p in PLACAS.items()] + [placa(T_ANTA, *q((9 + k, 34 + j))) for k in range(3) for j in range(2)] + [placa(T_CAST, *q(p_[CASTELO]))]
    for n, x, y in P.FIGURAS:
        t = T_OV if n == 'ovelha' else T_CAO if n == 'cao_serra' else T_BAR if n[:7] == 'barroco' else None
        if t: pl += [placa(t, *q((x + a, y + b))) for a in range(ZJ.TAMANHO.get(n, (1, 1))[0]) for b in range(ZJ.TAMANHO.get(n, (1, 1))[1])]
    pe = [pessoa(0, 41, GN[0], *q((19, 47)), S), pessoa(1, 347, GN[1], *q((29, 46)), L), pessoa(2, 330, GN[2], *q((87, 22)), N), pessoa(3, 331, GN[3], *q((114, 42)), S), pessoa(4, 317, GN[4], *q((56, 47)), S),
          tr(5, 41, 79, 11, 18, S, 2), tr(6, 346, 63, 46, 42, O, 2), tr(7, 333, 67, 72, 26, O, 2), tr(8, 345, 68, 92, 22, N, 2), tr(9, 323, 69, 97, 22, N, 2), tr(10, 333, 70, 112, 45, N, 2)]
    pe += [it(11 + i, n, b, p) for i, ((n, b), p) in enumerate(zip(ITENS, PR.ITENS))]
    po = [porta(*q((0, 19)), CAB_VISEU, 1), porta(*q((0, 20)), CAB_VISEU, 1), porta(*q(p_[QUEIJO]), CASAS[QUEIJO], 0), porta(*q((127, 43)), CAB_GUARDA, 0), porta(*q((127, 44)), CAB_GUARDA, 0)]
    return {EV[CAB]: R1.ficheiro(pl, pe, po, []), EV[284]: R1.ficheiro([], [pessoa(0, 329, CASA[QUEIJO], 5, 5, S), pessoa(1, 318, VIS, 2, 6, L)], [porta(4, 8, CAB, 2)], [])}
def marcas():
    """a marca de cada objeto do chao vem das tabelas do hg-engine (mesmo nome nos dois ficheiros)."""
    import re
    a = {int(n): k.upper() for k, n in re.findall(r'std_itemball_(\w+), (\d+)', open(GU.HG + '../asm/include/std_scripts.inc').read())}; b = {k: int(n) for k, n in re.findall(r'FLAG_HIDE_ITEMBALL_(\w+), (\d+)', open(GU.HG + '../asm/include/flags.inc').read())}
    return lambda n: (n, b[a[n]])
ITENS = [marcas()(n) for n in (7012, 7097, 7039, 7170, 7161, 7220, 7086)]
def cabecalhos(arm9, matrizes):
    arm9[0xF6BE0 + 24 * CAB + 20] = 0
    ZJ.cabecalho_zona(arm9, CAB, AREA, GUI, TXT, EV, CASAS.values()); R9.no_centro(arm9, matrizes, [CAB, *CASAS.values()], 21, 16)
