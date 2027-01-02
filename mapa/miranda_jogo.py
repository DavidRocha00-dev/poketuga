"""Miranda do Douro: planalto de xisto e terra castanha, a pique sobre o Douro. Planta: plantas/miranda.py. Cabecalho 89 (eventos 86, guioes 941, textos 629); Centro 293, loja 292.
Casas: 361 a, 363 b, 364 artesa. Casas de passagem: 105 (da Rota 5, eventos 102) e 172 (para a Rota 6, eventos 166)."""
import struct, sys, os
sys.path.insert(0, '/home/claude/plantas')
import miranda as PM, genmapa as G, volume as V, rota1_jogo as R1, rota3_jogo as R3, zona_jogo as ZJ, vreal_jogo as VR, guiao as GU, braga_jogo as BR, zona_tex as ZT, rota3_tex, edificios as ED, braganca_jogo as BG
from zona_jogo import N, S, O, L, B
from formas import D as TOPO
CAB, CAB_CENTRO, CAB_LOJA, CAB_R5, CAB_R6 = 89, 293, 292, 105, 172; CX, CY, AREA = 29, 7, 111; GUI, TXT = 941, 629
CASAS = {'a': 361, 'b': 363, 'Artesã das capas de honras': 364}; EV = {CAB: 86, CAB_CENTRO: 264, CAB_LOJA: 263, CAB_R5: 102, CAB_R6: 166, 361: 318, 363: 320, 364: 321}
FIG = [('burro', 8, 35), ('burro', 9, 38), ('candeeiro', 17, 27), ('candeeiro', 32, 27), ('candeeiro', 17, 32), ('candeeiro', 32, 32), ('banco', 20, 27), ('banco', 28, 27), ('poco', 36, 40), ('candeeiro', 37, 45), ('candeeiro', 20, 45), ('paus', 25, 30), ('candeeiro', 14, 25), ('banco', 39, 39), ('meda', 3, 39), ('cruzeiro', 33, 46)]
def altura(x, y):
    """cidade no patamar 1, como o planalto das duas rotas; o Douro corre um patamar abaixo a montante da barragem e dois a jusante."""
    if 42 <= x <= 55 and 52 <= y <= 53: return 1
    return (0 if y < 54 else -1) if 46 <= x <= 51 else 1
def grelha():
    g = PM.grelha()
    for y in range(PM.H):
        for x in range(PM.W):
            if g[y][x] == 'calcada' and not (17 <= x <= 35 and 26 <= y <= 33 or 18 <= x <= 35 and 43 <= y <= 45 or 34 <= x <= 35 and 17 <= y <= 45 or 12 <= x <= 13 and 21 <= y <= 29): g[y][x] = 'terra'
            if 42 <= x <= 55 and 52 <= y <= 53: g[y][x] = 'erva'
            if g[y][x] == 'jardim' and y >= 47: g[y][x] = 'erva'
            if x == 17 and y in (43, 46): g[y][x] = 'terra'
    return g
P = ZJ.planta(PM, altura=altura, grelha=grelha, FIGURAS=FIG, JARDINS=[q for q in PM.JARDINS if q[1] < 47], VINHA=[(15, 47, 24, 48)], MUROS=[(0, 22, 9, 22), (16, 19, 33, 19), (41, 28, 41, 44)])
_g = P.grelha
def grelha2():
    g = _g(); [g[y].__setitem__(x, 'vinha') for y in (47, 48) for x in range(15, 25)]; return g
P.grelha = grelha2
PLACAS = {1: (11, 13), 2: (16, 14), 3: (16, 30), 4: (32, 42), 5: (38, 43), 6: (41, 51), 7: (8, 43), 8: (24, 51)}
def catedral(F, q): ED.igreja_torres(F, q, None, h=3.4, ht=5.4, coruchel=True, rosa=True)
def museu(F, q): ED.solar(F, q, None, arco=True, brasao=True)
def camara(F, q): ED.solar(F, q, BR.CAL, frontao=True, relogio=True)
def casa(F, q): ED.casa_pedra(F, q, q['nome'] == 'b')
casa.chave = lambda q: 'casa pedra %d' % (q['nome'] == 'b')
def muro(F, a, b, a1, b1): (BG.muralha if b == 22 else ZJ.muro)(F, a, b, a1, b1)
def dique(s, F, q, c, r):
    a, b, a1, b1 = q[0], q[1], q[2] + 1, q[3] + 1
    if (a // 32, b // 32) != (c, r): return
    for x in range(a, a1, 2): F.tampo(TOPO, x, b, x + 2, b1, B + .07, uv=(0, 512, 0, 512))
    with ZJ.Solto(F, 'barragem', (a + a1) / 2, b1 - .5, None, V.BRAGA, h=B): ED.barragem(F, a, b, a1, b1, 2 * B)
def extra(s, F, c, r, aqui):
    if aqui(56, 52):
        with s.solto('cancela', 56.5, 53): ED.cancela(F, 56, 52)
def mais(s, t, poe, fecha, predio, res):
    ZJ.fecha_figuras(P, fecha); fecha(56, 52, 56, 53); fecha(42, 51, 55, 51); fecha(42, 54, 55, 54)
    (x0, y0, _, _), = PM.QUEDA; b = (x0 // 32, y0 // 32); r = bytearray(48); f = lambda v: int(round(v * 4096))      # a queda de agua do HeartGold, a sair das comportas
    struct.pack_into('<I3i3i3i', r, 0, 319, f((x0 + 3 - 32 * b[0] - 16) * 16), f((1 - B - .17) * 16), f((y0 - 32 * b[1] - 16 + .55) * 16), 0, 0, 0, f(.618), f(.61), f(1)); s.pred[b] = s.pred.get(b, b'') + bytes(r)
Z = ZJ.Zona('miranda', P, CX, CY, CAB, AREA, None, entram=CASAS, placas=PLACAS, mais=mais, desenhos={'se': catedral, 'museu': museu, 'solar': camara, 'casa': casa, 'ruina': ED.ruinas, 'arco': ED.arco_muralha, 'muro': muro, 'ponte': dique, 'extra': extra})
ZONAS = [Z]
def novas(pk):
    t = ZT.tons(pk, .9, (.78, .67, .55), ZT.PALHA, mais={'road01_r': lambda c: c}); g_, c, tr = t[('road01_r', 'road01_r')]; t[('road01_r', 'road01_r')] = (g_, ZT.bordo(ZT.PAL_XISTO)(c), tr)
    return {**t, ('road01', 'road01'): (ZT.xisto, ZT.PAL_XISTO, 0), ('slope', 'slope_pl'): (rota3_tex.rocha, ZT.molha(rota3_tex.PAL_ROCHA, (.96, .9, .86)), 0)}
TEXTURAS = [novas]
# ---------- textos ----------
g = GU.Guiao(GUI, TXT, 'miranda', 'Miranda do Douro: rua, casas e casas de passagem'); f = g.fala
PL = {1: g.placa('Miranda do Douro\\nMiranda de l Douro'), 2: g.placa('Ruínas do castelo\\nExplodiu em 1762'), 3: g.placa('Praça D. João III\\nTerra dos pauliteiros'), 4: g.placa('Concatedral\\nCasa do Menino Jesus da Cartolinha'), 5: g.placa('Miradouro das arribas\\nDo lado de lá é Espanha'), 6: g.placa('Barragem de Miranda\\nRio Douro'), 7: g.placa('Rota 6\\nMiranda do Douro - Peso da Régua'), 8: g.placa('Capas de honras\\nFeitas à mão')}
INS = {'Ruínas do castelo': f('O castelo foi pelos ares com a pólvora que tinha lá dentro.|Ficaram estas paredes.'), 'Museu da Terra de Miranda': f('Museu da Terra de Miranda.|Hoje a chave está com o vizinho. E o vizinho foi às compras.'), 'Câmara Municipal': f('Câmara Municipal de Miranda do Douro.|O relógio está certo. A porta é que está fechada.'), 'Concatedral': f('Lá dentro está o Menino Jesus da Cartolinha.|Tem um armário cheio de roupa! Hoje não se visita.')}
T_CAN = f('A fronteira está fechada. Do lado de lá é Espanha.'); T_POCO = f('Um poço de roda. A água vê-se lá muito no fundo.')
GN = [f('Bate, salta e roda! Um pau em cada mão.|É a dança dos pauliteiros!'), f('São dezasseis paus e oito homens.|Hoje faltaram quatro.'), f('Se falhas o tempo, levas com o pau nos dedos!'), f('A gaita de foles está com o meu primo.|Ensaiamos assim, a contar.'),
      f('Bien benidos a Miranda!|É mirandês. Quer dizer: sejam bem-vindos.'), f('Daqui à água são muitos metros.|Não te encostes ao muro!'), f('Alto! A fronteira está fechada.|Ordens de cima. Ninguém passa para Espanha.'), f('O burro de Miranda esteve quase a desaparecer.|Agora já há quem cuide deles, na estrada de Bragança.')]
CASA = {'a': f('A minha avó só fala mirandês comigo.|Quando se zanga é que fala português.'), 'b': f('Uma posta mirandesa é assim, desta grossura!|Só leva sal. Mais nada.'), 'Artesã das capas de honras': g.da('ITEM_SILK_SCARF', 'FLAG_GOT_SOFT_SAND_FROM_SANTOS', 'Uma capa de honras leva semanas a bordar.|Este lenço foi com o que sobrou do pano. Fica-te bem!', 'O lenço dá força aos golpes do tipo Normal.')}
PASS = [f('Boa viagem!'), f('Miranda fica do lado de cá.|Do lado de lá é o planalto.'), f('A Rota 6 desce até ao Douro.|Leva água. E um chapéu.'), f('Vens da Régua a pé?|Eu cá nem de carro!')]
def dados():
    g.gravar(); GU.nomes({'Blackthorn City': 'Miranda do Douro'})
    m = 'PIDGEOTTO STANTLER DODUO FURRET STANTLER GROWLITHE DODUO PONYTA FARFETCHD FURRET PHANPY FARFETCHD'.split()
    GU.selvagens('ENCDATA_T30_BLACKTHORN_CITY', (17, 17, 16, 17, 18, 18, 17, 18, 19, 18, 19, 19), m, m, 'HOOTHOOT STANTLER VENONAT ZUBAT NOCTOWL VENONAT HOOTHOOT MURKROW NOCTOWL ZUBAT PHANPY MURKROW'.split(), taxa=25)
    GU.traduz(632, {1: 'Nas arribas do Douro há aves que não se veem em mais lado nenhum.|Leva binóculos!', 2: 'Havia um golpe que eu queria muito ensinar ao meu Pokémon.|Primeiro tive de o fazer esquecer outro. Custou-me tanto!', 3: 'Dizem que antes da barragem o Douro aqui era uma fera.|Agora parece um lago.'})
    GU.traduz(630, {1: 'Um Revive acorda um Pokémon desmaiado.|Mas os golpes gastos não voltam. Para isso é preciso outra coisa.', 2: 'O Max Repel afasta os Pokémon fracos.|É o que dura mais tempo.'})
# ---------- eventos ----------
def eventos():
    q = Z.g_; pessoa, porta, placa = R1.pessoa, R1.porta, R1.placa; p_ = {p['nome']: VR.porta_tile(p) for p in P.PREDIOS if p['tipo'] not in ('passagem', 'arco')}; it = lambda i, n, b, p: GU.item(i, n, b, *q(p), R1)
    pl = [placa(PL[k], *q(p)) for k, p in PLACAS.items()] + [placa(t, *q(p_[n])) for n, t in INS.items()] + [placa(T_CAN, *q((56, 53)))] + [placa(T_POCO, *q((x, 41))) for x in (36, 37)]
    pe = [pessoa(0, 319, GN[0], *q((24, 29)), S, mov=18), pessoa(1, 345, GN[1], *q((26, 29)), S, mov=19), pessoa(2, 319, GN[2], *q((24, 31)), N, mov=19), pessoa(3, 345, GN[3], *q((26, 31)), N, mov=18), pessoa(4, 331, GN[4], *q((14, 13)), O), pessoa(5, 317, GN[5], *q((40, 41)), L), pessoa(6, 34, GN[6], *q((56, 52)), O), pessoa(7, 330, GN[7], *q((10, 35)), O)]
    pe += [it(8 + i, n, b, p) for i, ((n, b), p) in enumerate(zip([(7047, 1087), (7089, 1100), (7108, 1172)], PM.ITENS))]
    po = [porta(*q((12, 9)), CAB_R5, 0), porta(*q((13, 9)), CAB_R5, 0), porta(*q((6, 44)), CAB_R6, 1), porta(*q((6, 45)), CAB_R6, 1), porta(*q(p_['Centro Pokémon']), CAB_CENTRO, 0), porta(*q(p_['Loja']), CAB_LOJA, 0)] + [porta(*q(p_[n]), c, 0) for n, c in CASAS.items()]
    ev = {EV[CAB]: R1.ficheiro(pl, pe, po, [])}; F_ = {'a': 317, 'b': 328, 'Artesã das capas de honras': 331}
    for k, (n, c) in enumerate(CASAS.items()): ev[EV[c]] = R1.ficheiro([], [pessoa(0, F_[n], CASA[n], 5, 5, S)], [porta(4, 8, CAB, 6 + k)], [])
    ev[EV[CAB_R5]] = R1.ficheiro([], [pessoa(0, 0x18a, PASS[0], 1, 8, L, mov=17), pessoa(1, 319, PASS[1], 7, 7, O)], [porta(5, 12, CAB, 0), porta(5, 2, 42, 2)], [])
    ev[EV[CAB_R6]] = R1.ficheiro([], [pessoa(0, 0x149, PASS[0], 6, 4, S), pessoa(1, 330, PASS[2], 3, 6, L)], [porta(1, 7, 43, 0), porta(10, 7, CAB, 2)], [])
    return ev
def interiores(evs):
    sai = {}
    for k, velha, nova in ((EV[CAB_CENTRO], 6, 4), (EV[CAB_LOJA], 5, 5)): e = evs[k]; a = struct.pack('<2H', CAB, velha); assert e.count(a) == 1, k; sai[k] = e.replace(a, struct.pack('<2H', CAB, nova))
    return sai
REGRESSO = (10, CAB_CENTRO, CAB, (32 * CX + 6, 32 * CY + 18))
def cabecalhos(arm9, matrizes): ZJ.cabecalho_zona(arm9, CAB, AREA, GUI, TXT, EV, CASAS.values(), [(CAB_R5, 'NS'), (CAB_R6, 'EO')])
