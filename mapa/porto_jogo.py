"""Porto e Gaia: a maior cidade do Ato 1. Baixa em granito escuro, calcada portuguesa so nos Aliados, lajes na Ribeira e em Gaia, pouco verde. Planta: plantas/porto.py. Cabecalho 77 (eventos 74, guioes 911, textos 604).
Centro 226, loja 227, ginasio 138 (guioes 913, textos 606). Casa de passagem para a Rota 9: 389."""
import struct, sys, os
sys.path.insert(0, '/home/claude/plantas')
import rota3_jogo as R3, porto as PP, genmapa as G, volume as V, rota1_jogo as R1, zona_jogo as ZJ, vreal_jogo as VR, guiao as GU, braga_jogo as BR, zona_tex as ZT, rota3_tex, edificios as ED, porto_edificios as PE
from zona_jogo import N, S, O, L, B, SLOT1, SLOT2
from formas import D as TOPO
CAB, CAB_CENTRO, CAB_LOJA, CAB_GIN, CAB_LESTE, CAB_SUL = 77, 226, 227, 138, 391, 389; CX, CY, AREA = 14, 11, 117; GUI, TXT, GUI_G, TXT_G = 911, 604, 913, 606
GIN, LELLO, BOLHAO, MAJ, CAVES, RIB, SB = 'Ginásio do Porto (Aço): ponte de ferro em obras', 'Livraria Lello', 'Mercado do Bolhão', 'Café Majestic', 'Caves do vinho do Porto', 'Casas da Ribeira', 'Estação de São Bento'
CASAS = {'a': 233, 'b': 128, 'c': 129, 'd': 231, 'e': 240, LELLO: 379, MAJ: 380, RIB: 381, CAVES: 383, BOLHAO: 386}; CAB_SB = 387
INT = {LELLO: (233, (5, 9)), MAJ: (231, (5, 10)), BOLHAO: (116, (5, 9)), CAVES: (163, (4, 9))}      # interiores do jogo original que se copiam (os outros sao a casa de sempre): cabecalho e porta
EV = {CAB: 74, CAB_CENTRO: 212, CAB_LOJA: 213, CAB_GIN: 134, 233: 219, 128: 125, 129: 126, 231: 217, 240: 226, 379: 336, 380: 337, 381: 338, 383: 340, 386: 343, CAB_SB: 344, CAB_SUL: 346}
PRACA = lambda x, y: y <= 44 and (x >= 36 or y >= 27 and x >= 28) or 48 <= y <= 55 and 14 <= x <= 81 or 66 <= y <= 76 and 32 <= x <= 79          # onde o chao e todo empedrado
ALIADOS = [(43, 11, 44, 26), (50, 11, 51, 26), (42, 28, 53, 30)]; LAJES = [(33, 48, 81, 55), (14, 48, 30, 55), (32, 66, 79, 76), (63, 43, 82, 44), (32, 42, 58, 43), (64, 31, 79, 32), (66, 18, 78, 19), (80, 18, 104, 19), (94, 43, 113, 44), (36, 9, 58, 10)]      # toda a beira-rio e passeios largos a frente dos predios grandes
BOSQUE = [(28, 20, 31, 25), (14, 16, 17, 19), (60, 2, 65, 7), (112, 4, 117, 7), (92, 4, 97, 11), (30, 29, 33, 32)]
VERDES = [(110, 2, 117, 12), (92, 2, 98, 17), (59, 2, 65, 9)]
def grelha():
    g = PP.grelha()
    for a, b, c, d in PP.JARDINS:
        if a in (64, 80, 60, 2):                                              # canteiros a menos: pouco verde, e mais folga na memoria
            for y in range(b, d + 1):
                for x in range(a, c + 1): g[y][x] = 'erva' if g[y][x] == 'jardim' else g[y][x]
    for y in range(PP.H):
        for x in range(PP.W):
            if g[y][x] == 'erva' and PRACA(x, y) and x < 120 and not any(a <= x <= c and b <= y <= d for a, b, c, d in VERDES): g[y][x] = 'calcada'
    for y in (45, 46, 47):
        for x in range(8): g[y][x] = 'penhasco'                               # a escarpa continua ate ao mar
    for a, b, c, d in BOSQUE:
        for y in range(b - 1, d + 2):
            for x in range(a - 1, c + 2):
                if g[y][x] == 'calcada' and x >= 0 and not (27 <= y <= 28 and x < 28 or 13 <= y <= 14): g[y][x] = 'erva'
        for y in range(b, d + 1):
            for x in range(a, c + 1):
                if g[y][x] in ('erva', 'calcada'): g[y][x] = 'arvore'
    for y in range(66, 70):
        for x in range(88, 92): g[y][x] = 'erva'                               # o quarto pe do arco fica a vista
    for y in range(86, 90):
        for x in range(114, 118): g[y][x] = 'erva'                               # recanto do Jardim do Morro: entrada da hidden grotto (grottos_jogo.py)
    return g
for q in PP.PREDIOS:
    if q['tipo'] == 'clerigos': q['portas'] = [(22, 27)]
    if q['nome'].startswith('Igreja do Carmo'): q['portas'] = [(4, 27)]
CAND = [(42, 16), (52, 16), (42, 24), (52, 24), (41, 32), (55, 32), (64, 34), (80, 34), (112, 34), (60, 20), (80, 21), (90, 21), (104, 21), (64, 44), (92, 44), (110, 44), (39, 52), (47, 52), (76, 52), (29, 51), (18, 51), (36, 69), (50, 69), (64, 69), (40, 77), (60, 77), (94, 87)]
RUA = {'farol': PE.farol, 'eletrico': PE.eletrico, 'cavaleiro': PE.cavaleiro, 'guindaste': PE.guindaste, 'cubo': PE.cubo, 'quiosque': PE.quiosque, 'esplanada': PE.esplanada}      # pecas desenhadas no modelo do chao
FIG = [('rabelo', 40, 61), ('rabelo', 53, 62), ('rabelo', 67, 61), ('farol', 4, 56), ('eletrico', 22, 53), ('cavaleiro', 47, 29), ('guindaste', 91, 41), ('cruzeiro', 76, 44), ('cubo', 62, 53), ('pipas', 64, 73), ('pipas', 77, 71), ('banco', 39, 20), ('banco', 53, 20), ('banco', 39, 26), ('banco', 53, 26), ('banco', 26, 49), ('banco', 67, 22), ('banco', 98, 22),
       ('quiosque', 80, 36), ('esplanada', 80, 39), ('esplanada', 82, 38), ('esplanada', 82, 35), ('quiosque', 82, 22), ('esplanada', 71, 22), ('esplanada', 74, 22), ('esplanada', 62, 25), ('esplanada', 38, 50 + 0)][:-1] + [('candeeiro', x, y) for x, y in CAND]
ZJ.TAMANHO.update(eletrico=(5, 2), farol=(1, 2), cubo=(2, 2), quiosque=(2, 2), esplanada=(2, 2))
P = ZJ.planta(PP, grelha=grelha, FIGURAS=FIG, ENCHE_RUA=True, CHAO_PASSAGEM='calcada', LAJEADO=set((x, y) for a, b, c, d in LAJES + ALIADOS for y in range(b + 1, d) for x in range(a + 1, c)), SEM_MARGEM=[(32, 66, 79, 66)], PONTE_FECHADA={(4, 56), (4, 57)}, JARDINS=[(8, 30, 14, 35) if q[0] == 8 else q for q in PP.JARDINS if q[0] not in (64, 80, 60, 2)], POUPA=('rota8',), CAIS=[(33, 55, 81, 55), (14, 55, 30, 55)], CHAO_PREDIO=lambda x, y: 'calcada' if PRACA(x, y) else 'erva')
PLACAS = {1: (120, 35), 2: (105, 43), 3: (42, 20), 4: (65, 30), 5: (59, 53), 6: (14, 51), 7: (83, 42), 8: (50, 74), 9: (86, 83), 10: (19, 27), 11: (108, 16), 12: (15, 12), 13: (48, 41), 14: (97, 87)}
def estacao(F, q): ED.estacao(F, dict(q, y=q['y'] - .97), porta=False)
def nada(F, q): pass                                                       # desenhado em extra(), casa a casa ou no chao
RIBEIRA = {RIB: ('creme', 'rosa', 'azulejo'), 'f': ('vermelha', 'cal', 'verde'), 'g': ('azulejo', 'creme', 'vermelha')}
def caves(F, q): PE.caves(F, q)
caves.chave = lambda q: 'caves'
def porta_caves(F, m, z, abre):
    if abre: V.porta_casa(F, m, z)
    else: F.vao(BR.PVERM, m - .75, m + .75, z, 0, 1.55)
def ponte(s, F, q, c, r):
    if q[2] - q[0] > q[3] - q[1]: return s.ponte(F, q, c, r)
    a, b, a1, b1 = q[0], q[1], q[2] + 1, q[3] + 1; y0 = 32 * r
    if a // 32 != c: return
    for z in range(max(b, y0), min(b1, y0 + 32), 2): F.tampo(TOPO, a, z, a1, min(z + 2, b1, y0 + 32), B + .07, uv=(0, 512, 0, 512))
    if r == 1:
        with V.NoChao(F, 'ponte Luis I', a + 1, 62, h=B): PE.ponte_luis(F, a, a1, 46, 78, B, 56, 66, 0)
    if r == 2:
        with V.NoChao(F, 'arco Luis I', a + 1, 64, h=B): PE.ponte_luis(F, a, a1, 46, 78, B, 56, 66, 1)
def extra(s, F, c, r, aqui):
    x0, y0 = 32 * c, 32 * r
    for x, z, rx, rz, h_, k in ((79.6, 77.9, .9, .8, 1.3, 2), (81.4, 78.0, 1.0, .8, 1.9, 5), (82.9, 77.7, .8, .8, 2.2, 4), (87.6, 78.0, 1.0, .8, 1.6, 3)):      # penedos no canto onde as duas escarpas se encontram
        if aqui(int(x), int(z)): R3.fraga(F, x, z, rx, rz, h_, k, n=6)
    if aqui(30, 75): F.tampo('slope', 30, 74.4, 32, 75.6, .09, uv=(0, 512, 0, 308))      # tapa o degrauzinho entre as duas rochas do cais de Gaia
    for q in P.PREDIOS:
        if not aqui(q['x'], q['y']): continue
        zf = q['y'] + q['h'] + .15 - .97; m = q['x'] + q['w'] / 2
        if q['nome'] in RIBEIRA:
            for k, cor in enumerate(RIBEIRA[q['nome']]):
                a = q['x'] + .1 + 3.62 * k; ab = q['nome'] == RIB and k == 1
                with s.solto('ribeira ' + cor, a + 1.8, zf - 1.5, 'ribeira %s %d' % (cor, ab)): PE.casa_ribeira(F, a, zf, cor, ab)
        if q['tipo'] == 'caves':
            with s.solto('porta caves', m, zf - .5, 'porta caves %d' % (q['nome'] == CAVES)): porta_caves(F, m, zf + (.0 if q['nome'] == CAVES else .01), q['nome'] == CAVES)
        if q['tipo'] == 'ferro':
            with V.NoChao(F, 'arco', m, zf, h=B): PE.arco_ginasio(F, q)
        if q['tipo'] == 'musica':
            with V.NoChao(F, 'musica', m, zf, h=B): PE.musica(F, q)
    for n, x, y in FIG:
        if n in RUA and aqui(x, y):
            with V.NoChao(F, n, x, y, h=s.nivel(x, y)): RUA[n](F, x, y)
    for a, b, z in ((56, 96, 33.05), (110, 118, 33.05), (96, 110, 33.05), (15, 30, 53.35)):                      # linha do eletrico
        u0, u1 = max(a, x0), min(b, x0 + 32)
        if u0 < u1 and y0 <= z < y0 + 32:
            with V.NoChao(F, 'carris', a, z, h=s.nivel(a, int(z)) + (.08 if z > 50 else 0)): PE.carris(F, u0, u1, z)
    for x in range(32, 80, 8):                                                # cais de Gaia: capeado de granito virado ao rio
        if aqui(x, 66): F.caixa(x, 65.94, x + 8, 66.3, .16)
    for mat, L_ in ((SLOT1, LAJES), (SLOT2, ALIADOS)):
        for a, b, a1, b1 in L_:
            u0, u1, w0, w1 = max(a, x0), min(a1 + 1, x0 + 32), max(b, y0), min(b1 + 1, y0 + 32)
            if u0 >= u1 or w0 >= w1: continue
            e = lambda v, lim, d: v + d if v == lim else v; h = s.nivel(a, b) + .08
            K = .1                                                            # lancil de granito a toda a volta, para a pedra nao acabar a direito
            for x in range(u0, u1, 8):
                X = min(x + 8, u1)
                for z in ((b + .2 - K) if w0 == b else None, (b1 + .8) if w1 == b1 + 1 else None):
                    if z is not None: F.tampo(TOPO, e(x, a, .1), z, e(X, a1 + 1, -.1), z + K, h + .02, uv=(0, (X - x) * 256, 0, 26))
            for z in range(w0, w1, 8):
                Z_ = min(z + 8, w1)
                for x in ((a + .2 - K) if u0 == a else None, (a1 + .8) if u1 == a1 + 1 else None):
                    if x is not None: F.tampo(TOPO, x, e(z, b, .1), x + K, e(Z_, b1 + 1, -.1), h + .02, uv=(0, 26, 0, (Z_ - z) * 256))
            for x in range(u0, u1, 8):
                for z in range(w0, w1, 8):
                    p, q, m, n = e(x, a, .2), e(min(x + 8, u1), a1 + 1, -.2), e(z, b, .2), e(min(z + 8, w1), b1 + 1, -.2); F.tampo(mat, p, m, q, n, h, uv=(int((p - x) * 256), int((q - x) * 256), int((m - z) * 256), int((n - z) * 256)))
def mais(s, t, poe, fecha, predio, res):
    fecha(37, 68, 48, 68); fecha(51, 68, 62, 68); fecha(65, 68, 76, 68)      # atras dos armazens de Gaia
    for q in P.PREDIOS:
        if q['nome'] in ('Capela das Almas', MAJ, 'a', 'b', 'c', 'd', 'e'): fecha(q['x'], q['y'] - 1, q['x'] + q['w'] - 1, q['y'] - 1)
    fecha(66, 9, 78, 10)                                                    # atras do Bolhao: a personagem desaparecia
    ZJ.fecha_figuras(P, fecha); fecha(46, 28, 48, 29)
Z = ZJ.Zona('porto', P, CX, CY, CAB, AREA, None, entram=list(CASAS) + [GIN, SB], placas=PLACAS, mais=mais,
            desenhos={'extra': extra, 'ponte': ponte, 'ferro': PE.ferro, 'camarap': PE.camara_porto, 'clerigos': PE.clerigos, LELLO: PE.lello, 'Capela das Almas': PE.almas, 'carmo': PE.igreja_azul, 'cristal': PE.cristal, 'musica': nada, 'estacao': estacao, BOLHAO: PE.bolhao, MAJ: PE.majestic, 'dragao': PE.dragao, 'se': PE.se_porto, 'camara': PE.bolsa, 'igreja': PE.sao_francisco, 'a': PE.narrow, 'ribeira': nada, 'caves': caves, 'pilar': PE.pilar})
for n_ in filter(None, os.environ.get('SEMP', '').split(',')): Z.desenhos[n_] = lambda F, q: F.caixa(q['x'] + .3, q['y'] + q['h'] - 2, q['x'] + 1, q['y'] + q['h'] - 1, 1)      # so para medir memoria
ZONAS = [Z]
PAL_CP = [(236, 232, 222), (222, 216, 206), (246, 244, 238), (204, 198, 190), (78, 78, 88), (96, 96, 104), (62, 62, 72), (184, 178, 172)] + [(0, 0, 0)] * 8
def portuguesa():
    """calcada portuguesa: pedrinhas brancas e uma onda preta larga. 32x32, repete."""
    import math
    g = [[0] * 32 for _ in range(32)]; h = rota3_tex._h
    for y in range(32):
        for x in range(32):
            v = (y + 5 * math.sin(2 * math.pi * x / 32)) % 32; preto = 6 <= v < 14; k = h(x // 2, y // 2, 3) % 6; c = (4, 5, 4, 6, 4, 5)[k] if preto else (0, 1, 2, 0, 1, 3)[k]
            if (x % 4 == 0 and (y // 4) % 2 == 0 or x % 4 == 2 and (y // 4) % 2) and not preto: c = 7 if h(x, y, 1) % 3 == 0 else 3
            g[y][x] = c
    return g
PAL_GRAN = ZT.molha(ZT.PAL_PARALELO, (.74, .75, .8)); PAL_LAJE = [(168, 164, 160), (156, 152, 150), (180, 176, 170), (144, 140, 140), (194, 190, 182), (112, 108, 112), (98, 94, 102), (162, 154, 146)] + [(0, 0, 0)] * 8
def lajeado():
    """lajes de granito retangulares, em fiadas desencontradas, com juntas finas. 32x32, repete."""
    h = rota3_tex._h; g = [[0] * 32 for _ in range(32)]
    for y in range(32):
        f, dy = y // 8, y % 8
        for x in range(32):
            u = (x + (0, 6, 11, 3)[f]) % 32; k, dx = u // 16, u % 16; c = (0, 1, 2, 7, 0)[h(k, f, 4) % 5]
            if h(x, y, 6) % 13 == 0: c = 3
            if dy == 7: c = 5 if h(x, f, 2) % 6 else 6
            elif dx == 15: c = 5
            elif dy == 0: c = 4
            g[y][x] = c
    return g
def novas(pk):
    t = ZT.tons(pk, .12, (.98, .94, .9), mais={'road01_r': lambda c: c}); g_, c, tr = t[('road01_r', 'road01_r')]; t[('road01_r', 'road01_r')] = (g_, ZT.bordo(PAL_GRAN)(c), tr)
    return {**t, ('road01', 'road01'): (ZT.paralelo, PAL_GRAN, 0), ('beach_sub', 'beach_sub_pl'): (lajeado, PAL_LAJE[:8] + V.CORES, 0), ('pond_un', 'beach_sub_pl'): (V.cores_lisas, PAL_LAJE[:8] + V.CORES, 0), ('pond_edge', 'pond_edge'): (portuguesa, PAL_CP, 0), ('slope', 'slope_pl'): (rota3_tex.rocha, ZT.molha(rota3_tex.PAL_ROCHA, (.96, .93, .9)), 0)}
TEXTURAS = [novas]
# ---------- textos ----------
g = GU.Guiao(GUI, TXT, 'porto', 'Porto e Gaia: ruas, casas e casa de passagem'); f = g.fala
PL = {1: g.placa('Porto\\nA cidade das pontes'), 2: g.placa('Ginásio do Porto\\nMestre: Engenheira Ferreira'), 3: g.placa('Avenida dos Aliados\\nCâmara do Porto'), 4: g.placa('Estação de São Bento\\nVinte mil azulejos'), 5: g.placa('Ribeira\\nCais e casas antigas'), 6: g.placa('Foz do Douro\\nPraia e farol'), 7: g.placa('Ponte Luís I\\nPara Gaia'), 8: g.placa('Cais de Gaia\\nCaves do vinho do Porto'), 9: g.placa('Rota 9\\nPorto - Aveiro'), 10: g.placa('Livraria Lello\\nTorre dos Clérigos'), 11: g.placa('Estádio do Dragão'), 12: g.placa('Palácio de Cristal\\nCasa da Música'), 13: g.placa('Palácio da Bolsa\\nSão Francisco'), 14: g.placa('Serra do Pilar\\nMiradouro')}
INS = {'Câmara do Porto': f('A Câmara do Porto. O relógio lá de cima acerta a cidade inteira.|Hoje já fechou.'), 'Torre dos Clérigos': f('A Torre dos Clérigos. São mais de duzentos degraus!|Está fechada. As tuas pernas agradecem.'), 'Igreja do Carmo, de azulejo': f('Entre as duas igrejas há uma casa com pouco mais de um metro.|A porta da igreja está fechada.'), 'Palácio de Cristal': f('Lá dentro prepara-se uma festa.|A porta só abre no dia.'), 'Casa da Música': f('Parece uma pedra que caiu do céu!|Estão a ensaiar. Não se pode entrar.'), 'Capela das Almas': f('A Capela das Almas, coberta de azulejo.|Está fechada, mas o melhor está cá fora.'),
       'Estádio do Dragão': f('O Estádio do Dragão. Hoje não há jogo.|Ouve-se a rega do relvado.'), 'Sé do Porto': f('A Sé do Porto. Daqui vê-se tudo até à Foz.|A porta grande está fechada.'), 'Palácio da Bolsa': f('O Palácio da Bolsa tem uma sala toda dourada.|Só com visita marcada!'), 'São Francisco': f('Por fora é pedra. Por dentro, dizem, é toda de ouro.|Está fechada.'), 'Mosteiro da Serra do Pilar': f('Uma igreja redonda! Não há outra assim no país.|Está fechada.'), 'f': f('Casas da Ribeira. Ninguém responde.'), 'g': f('Casas da Ribeira. Cheira a sardinha assada!'), 'h': f('Armazém de vinho do Porto. Está trancado.'), 'i': f('Armazém de vinho do Porto. Está trancado.')}
T_CUBO, T_CAV, T_ELE, T_FAR, T_PIP = f('Um cubo de bronze em cima de uma fonte.|Está ali em equilíbrio desde sempre!'), f('D. Pedro IV, a cavalo.|Deixou o coração à cidade do Porto. A sério!'), f('O elétrico da Foz.|O guarda-freio foi almoçar.'), f('O farol da barra. De noite, mostra aos barcos a entrada do Douro.'), f('Pipas de vinho do Porto.|Vieram do Douro e aqui ficam a envelhecer.')
GN = [f('Bem-vindo ao Porto!|Aqui trocamos os vês pelos bês, mas ninguém se perde.'), f('Uma francesinha leva pão, carne, queijo e molho picante.|Depois disso, só se combate no dia seguinte!'), f('As gaivotas cá são umas ladras.|Já me levaram três sandes. E um Pokémon meu ajudou-as!'), f('A ponte tem dois tabuleiros. Hoje só se passa pelo de cima.|O de baixo está em obras.'), f('O vinho faz-se no Douro, mas envelhece aqui, em Gaia.|Do lado de lá do rio dizem que é do Porto. Enfim!'), f('No São João, a cidade inteira anda à martelada.|Com martelos de plástico, claro.'), f('A Engenheira Ferreira anda a fechar aquele arco há meses.|Só lhe falta uma peça. E um bom combate.'), f('Quando há nevoeiro na barra, nem o farol se vê.|Esse que esteve no caminho não era nevoeiro normal.')]
CASA = {'a': f('A casa é estreita, mas tem quatro andares!|Passo o dia a subir e a descer escadas.'), 'b': f('Estes azulejos foram do meu bisavô.|Lavam-se com a chuva. No Porto não falta!'), 'c': f('Trabalho no estaleiro da ponte.|A Engenheira só usa Pokémon de Aço. O fogo derrete-lhes a teima!'), 'd': f('O meu neto quer ser treinador.|Eu disse-lhe: primeiro come a sopa.'), 'e': f('Para sul é Aveiro, a terra dos canais.|Vai-se sempre a ver o mar.'),
        LELLO: g.da('ITEM_BLACK_GLASSES', 'FLAG_GOT_BLACKGLASSES_FROM_DARK_CAVE_MAN', 'Bem-vindo à livraria! Cuidado com a escada, toda a gente tropeça a olhar para o teto.|Alguém deixou aqui estes óculos. Ficam-te bem!', 'Lê devagar. Os livros não fogem.'), MAJ: g.da('ITEM_TWISTED_SPOON', 'FLAG_GOT_TWISTEDSPOON_FROM_TUSCANY', 'Um cimbalino? É como cá se chama ao café.|Um cliente mexeu-o só com os olhos e entortou-me a colher. Leva-a!', 'Mexe sempre com calma.'),
        RIB: f('Quando o rio subia, tirávamos os móveis pela janela.|Agora tiramos fotografias.'), CAVES: f('Aqui fazem-se as pipas das caves. O lume verga a madeira e dá-lhe gosto.|As cheias dormem lá no fundo, às escuras. Fala baixo, que o vinho está a descansar!'), BOLHAO: g.cura('Ó filho, anda cá! Fruta, flores, peixe fresco!|Tenho aqui maçãs para os teus Pokémon.|Queres?', 'Vês? Até lhes brilham os olhos!', 'Então não sabes o que perdes!')}
VIS = [f('Vim só ver a escada.|Já li três livros sem dar por isso.'), f('Sento-me aqui todas as tardes, há quarenta anos.|O empregado já nem pergunta o que quero.'), f('Isto é um café ou um palácio?|Tenho medo de sujar a mesa.'), f('Venho cá pelos legumes e fico pela conversa.')]
SBT = [f('Os comboios ainda não andam.|Mas os azulejos valem a visita!'), f('Aqui conta-se a história de Portugal toda em azulejo.|Vinte mil! Eu contei.'), f('O meu comboio está atrasado.|Só não sei quantos anos.')]
PASS = [f('Boa viagem!'), f('Aveiro é já ali, sempre à beira do mar.|Leva protetor solar!')]
gg = GU.Guiao(GUI_G, TXT_G, 'gin3', 'Ginasio do Porto')
m_ = [gg.m(t) for t in ('Cuidado com a cabeça! Aqui ainda se constrói.|Sou a Engenheira Ferreira. Faço pontes de ferro e treino Pokémon de Aço.|Uma ponte aguenta-se se cada peça fizer a sua parte. Vamos ver se a tua equipa aguenta!', 'Nem um parafuso solto!|A tua equipa está bem calculada. Este crachá é teu.', GU.N + ' recebeu o crachá da Engenheira Ferreira!', 'Com três crachás já se atravessa muita ponte.|Leva também isto. É uma cauda que bate como uma viga.', 'Às vezes baixa a defesa do adversário. Usa-a com conta, peso e medida!', 'A peça que faltava ao arco já chegou.|Quando passares na ponte, lembra-te de mim.', 'A tua mochila está cheia! Arranja espaço e volta cá.',
    'O ginásio do Porto é de Aço! Golpes Normais e de Planta quase não lhes fazem mossa.|Fogo, Terra e Luta é que lhes doem.', 'Três crachás! A ponte é tua.', 'Ginásio do Porto\\nMestre: Engenheira Ferreira')]
gg.novo('\tplay_se SEQ_SE_DP_SELECT\n\tlockall\n\tfaceplayer\n\tcheck_badge BADGE_PLAIN, VAR_SPECIAL_RESULT\n\tcompare VAR_SPECIAL_RESULT, 1\n\tgoto_if_eq @ja\n\tnpc_msg %d\n\tclosemsg\n\ttrainer_battle 33, 0, 0, 0\n\tcheck_battle_won VAR_SPECIAL_RESULT\n\tcompare VAR_SPECIAL_RESULT, 0\n\tgoto_if_eq @perdeu\n\tgive_badge BADGE_PLAIN\n\tadd_special_game_stat 22\n\tsettrainerflag 566\n\tsettrainerflag 550\n\tnpc_msg %d\n\tbuffer_players_name 0\n\tnpc_msg %d\n\tplay_fanfare SEQ_ME_BADGE\n\twait_fanfare\n\tnpc_msg %d\n\tgoto @tm\n@ja:\n\tgoto_if_set FLAG_GOT_TM23_FROM_JASMINE, @depois\n@tm:\n\tgoto_if_no_item_space ITEM_TM023, 1, @cheio\n\tcallstd std_give_item_verbose\n\tsetflag FLAG_GOT_TM23_FROM_JASMINE\n\tnpc_msg %d\n\tgoto @fim\n@depois:\n\tnpc_msg %d\n\tgoto @fim\n@cheio:\n\tnpc_msg %d\n@fim:\n' % tuple(m_[:7]) + GU.FIM + '@perdeu:\n\twhite_out\n\treleaseall\n\tend\n')
gg.novo('\tplay_se SEQ_SE_DP_SELECT\n\tlockall\n\tfaceplayer\n\tcheck_badge BADGE_PLAIN, VAR_SPECIAL_RESULT\n\tcompare VAR_SPECIAL_RESULT, 1\n\tgoto_if_eq @ja\n\tnpc_msg %d\n' % m_[7] + GU.FIM + '@ja:\n\tnpc_msg %d\n' % m_[8] + GU.FIM); gg.novo('\tplaca_gin3 %d\n' % m_[9])
TREINAM = {33: ('Ferreira', 'LEADER_JASMINE', [('MAGNEMITE', 23, ['THUNDER_SHOCK', 'SONIC_BOOM', 'THUNDER_WAVE', 'SUPERSONIC']), ('SKARMORY', 24, ['METAL_CLAW', 'AIR_CUTTER', 'SAND_ATTACK', 'SWIFT']), ('STEELIX', 26, ['IRON_TAIL', 'ROCK_THROW', 'BIND', 'SCREECH'])], 'Vamos ver se a tua equipa aguenta!', 'Nem um parafuso solto!', 'Quando passares na ponte, lembra-te de mim.', ['ITEM_SUPER_POTION', 'ITEM_SUPER_POTION']),
           566: ('Amélia', 'LASS', [('MAGNEMITE', 22), ('ARON', 22)], 'Sou estagiária da Engenheira.|Ela diz que eu tenho de aprender com os erros. Anda daí!', 'Aprendi mais um bocadinho.', 'Os teus erros também servem. Mas não digas a ninguém.'),
           550: ('Ildefonso', 'GENTLEMAN', [('ONIX', 22), ('MAWILE', 23)], 'Rebites! Milhões de rebites!|E eu sei onde está cada um.', 'Afinal havia um solto.', 'A Engenheira não deixa passar nada. Vai com cuidado.')}
def dados():
    g.gravar(); gg.gravar(); GU.treinadores(TREINAM); GU.nomes({'Olivine City': 'Porto'})
    m = 'PIDGEOTTO WINGULL FURRET SNUBBULL GRIMER KOFFING PIDGEOTTO WINGULL MAGNEMITE FURRET MAGNEMITE SNUBBULL'.split()
    GU.selvagens('ENCDATA_T26_OLIVINE_CITY', (21, 21, 21, 22, 22, 22, 21, 23, 22, 23, 23, 24), m, m, 'HOOTHOOT GRIMER MURKROW KOFFING NOCTOWL ZUBAT GRIMER MURKROW MAGNEMITE NOCTOWL MAGNEMITE MURKROW'.split(),
        [(20, 24, 'WINGULL'), (20, 24, 'TENTACOOL'), (21, 24, 'TENTACOOL'), (22, 25, 'STARYU'), (24, 26, 'TENTACRUEL')], [(10, 13, 'MAGIKARP'), (10, 13, 'TENTACOOL'), (11, 14, 'MAGIKARP'), (11, 14, 'KRABBY'), (12, 15, 'KRABBY')], [(18, 20, 'KRABBY'), (18, 20, 'TENTACOOL'), (18, 20, 'MAGIKARP'), (20, 20, 'STARYU'), (20, 20, 'SHELLDER')], [(35, 40, 'KINGLER'), (35, 40, 'TENTACRUEL'), (35, 40, 'SHELLDER'), (38, 40, 'GYARADOS'), (40, 40, 'STARMIE')], taxa=25)
    GU.traduz(607, {1: 'Quanto mais tempo passares com os teus Pokémon, mais amigos ficam.', 2: 'Há Pokémon que brilham como um farol.|E outros levam-nos às costas por cima da água!|Já não imagino a vida sem eles.', 3: 'Em Aveiro há um homem que só fala do seu Pokémon raro.|Diz ele que é raro!'})
    GU.traduz(605, {1: 'Os teus Pokémon já sabem o golpe para andar em cima da água?|No Porto dava jeito.', 2: 'O meu Butterfree veio de um namorado que anda embarcado.|Trazia uma carta. Queres saber o que diz?|Não digo! É segredo.'})
# ---------- eventos ----------
def eventos():
    q = Z.g_; pessoa, porta, placa = R1.pessoa, R1.porta, R1.placa; p_ = {p['nome']: VR.porta_tile(p) for p in P.PREDIOS if p['tipo'] != 'passagem'}; it = lambda i, n, b, p: GU.item(i, n, b, *q(p), R1); trg = lambda i, fig, n, x, y, v, vi: pessoa(i, fig, 3000 + n - 1, x, y, v, treinador=1, vista=vi)
    pl = [placa(PL[k], *q(p)) for k, p in PLACAS.items()] + [placa(t, *q(p_[n])) for n, t in INS.items()] + [placa(T_CUBO, *q((x, y))) for x in (62, 63) for y in (53, 54)] + [placa(T_CAV, *q((x, 29))) for x in (46, 47, 48)] + [placa(T_ELE, *q((x, 54))) for x in range(22, 27)] + [placa(T_FAR, *q((4, 57)))] + [placa(T_PIP, *q(p)) for p in ((64, 73), (77, 71))]
    pe = [pessoa(0, 34, GN[0], *q((116, 35)), S), pessoa(1, 341, GN[1], *q((90, 32)), S), pessoa(2, 331, GN[2], *q((44, 32)), S), pessoa(3, 34, GN[3], *q((82, 44)), O), pessoa(4, 330, GN[4], *q((60, 74)), S), pessoa(5, 317, GN[5], *q((56, 44)), N), pessoa(6, 319, GN[6], *q((99, 43)), S), pessoa(7, 348, GN[7], *q((12, 54)), O)]
    pe += [it(8 + i, n, b, p) for i, ((n, b), p) in enumerate(zip([(7114, 1176), (7150, 1204), (7156, 1209), (7122, 1182), (7116, 1178), (7118, 1180)], PP.ITENS))]
    po = [porta(*q((121, 36)), CAB_LESTE, 0), porta(*q((121, 37)), CAB_LESTE, 0), porta(*q(p_['Centro Pokémon']), CAB_CENTRO, 0), porta(*q(p_['Loja']), CAB_LOJA, 0), porta(*q(p_[GIN]), CAB_GIN, 0), porta(*q((84, 86)), CAB_SUL, 1), porta(*q((85, 86)), CAB_SUL, 1), porta(*q(p_[SB]), CAB_SB, 0)] + [porta(*q(p_[n]), c, 0) for n, c in CASAS.items()]
    ev = {EV[CAB]: R1.ficheiro(pl, pe, po, [])}; F_ = {'a': 331, 'b': 330, 'c': 317, 'd': 331, 'e': 319, LELLO: 341, MAJ: 341, RIB: 330, CAVES: 328, BOLHAO: 329}
    for k, (n, c) in enumerate(CASAS.items()): 
        gente = {LELLO: [pessoa(0, 341, CASA[n], 5, 5, S), pessoa(1, 319, VIS[0], 9, 7, N)], MAJ: [pessoa(0, 341, CASA[n], 11, 5, O), pessoa(1, 331, VIS[1], 2, 6, L), pessoa(2, 317, VIS[2], 7, 9, N)], BOLHAO: [pessoa(0, 331, CASA[n], 2, 4, L), pessoa(1, 344, VIS[3], 8, 6, O)], CAVES: [pessoa(0, 328, CASA[n], 4, 6, S)]}.get(n) or [pessoa(0, F_[n], CASA[n], 5, 5, S)]
        ev[EV[c]] = R1.ficheiro([], gente, [porta(*INT.get(n, (0, (4, 8)))[1], CAB, 8 + k)], [])
    ev[EV[CAB_SB]] = R1.ficheiro([], [pessoa(0, 0x18a, SBT[0], 1, 8, L, mov=17), pessoa(1, 341, SBT[1], 4, 5, S), pessoa(2, 319, SBT[2], 7, 7, O)], [porta(5, 12, CAB, 7)], [])
    ev[EV[CAB_SUL]] = R1.ficheiro([], [pessoa(0, 0x18a, PASS[0], 1, 8, L, mov=17)] + [pessoa(1, 34, PASS[1], 8, 7, O)], [porta(5, 12, 36, 0), porta(5, 2, CAB, 5)], [])
    ev[EV[CAB_GIN]] = R1.ficheiro([placa(3, 4, 25), placa(3, 8, 25)], [pessoa(0, 357, 1, 6, 5, S), trg(1, 319, 566, 9, 15, O, 4), trg(2, 341, 550, 3, 23, L, 4), pessoa(3, 168, 2, 9, 25, S)], [porta(6, 27, CAB, 4)], [])
    return ev
def interiores(evs):
    sai = {}
    for k, velha, nova in ((EV[CAB_CENTRO], 1, 2), (EV[CAB_LOJA], 2, 3)): e = evs[k]; a = struct.pack('<2H', CAB, velha); assert e.count(a) == 1, k; sai[k] = e.replace(a, struct.pack('<2H', CAB, nova))
    sai[EV[CAB_CENTRO]] = GU.sem_gente(sai[EV[CAB_CENTRO]], [7]); return sai      # sem o rapaz da Ball Capsule (cena em ingles)
REGRESSO = (6, CAB_CENTRO, CAB, (32 * CX + 114, 32 * CY + 43))
def cabecalhos(arm9, matrizes):
    orig = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'orig', 'arm9.bin'), 'rb').read(); ZJ.cabecalho_zona(arm9, CAB, AREA, GUI, TXT, EV, CASAS.values(), [(CAB_SB, 'NS'), (CAB_SUL, 'NS')]); h = lambda k: 0xF6BE0 + 24 * k; pp = lambda k, o, v: struct.pack_into('<H', arm9, h(k) + o, v)
    for n, (o, _) in INT.items(): c = CASAS[n]; sec = arm9[h(CAB) + 18]; arm9[h(c):h(c) + 24] = orig[h(o):h(o) + 24]; pp(c, 6, GUI); pp(c, 8, 471); pp(c, 10, TXT); pp(c, 16, EV[c]); arm9[h(c)] = 255; arm9[h(c) + 18] = sec
    struct.pack_into('<H', arm9, h(CAB_CENTRO) + 8, 643); struct.pack_into('<H', arm9, h(CAB_GIN) + 8, 471)
    if os.environ.get('AR'): arm9[h(CAB) + 1] = int(os.environ['AR'])
