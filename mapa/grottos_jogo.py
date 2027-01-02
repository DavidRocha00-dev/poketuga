"""Os Pokemon inventados no mapa: hidden grottos, arvores de cabecada e os que entram na erva e na pesca (dados()).
Hidden grottos: clareiras escondidas entre as arvores, cada uma com um Pokemon que so se defronta uma vez (documento "Onde se apanha cada Pokemon").
Mapa proprio (matriz 'clareira'): uma fila de blocos, um por grotto. Cabecalho 341 (eventos 312), guioes 92, textos 353 (eram da Ilex Forest).
A entrada e um arco de folhas (figura 'toca', 2 x 1 mosaicos) encostado a mata, com as portas viradas a norte: liga() poe-na em qualquer terra, sem mexer no ficheiro dela."""
import struct, types, os, re
import zona_jogo as ZJ, volume as V, rota1_jogo as R1, guiao as GU, zona_tex as ZT, rota3_jogo as R3, beira_edificios as BE, rota9_jogo as R9, serra_edificios as SE
from zona_jogo import N, S, O, L
from braga_jogo import FB
CAB, EVT, AREA, GUI, TXT = 341, 312, 126, 92, 353
# especie, nivel, terra, mosaico da esquerda da entrada (os dois de cima tem de ser mata), cenario, fala
G_ = [('THWACKEY', 5, 'entre', (58, 10), 'seara', 'Um lince com espigas no pelo está deitado ao sol.|Levantou uma orelha!'),
      ('DRIZZILE', 15, 'braga', (62, 40), 'noite', 'Dois olhos brilham no escuro das folhas.|É um lince com uma lua na testa!'),
      ('PANCHAM', 15, 'vreal', (30, 52), 'trasgo', 'Alguém está a esconder uma colher de pau.|Um trasgo! Foste apanhado a olhar!'),
      ('GREEDENT', 20, 'vreal', (38, 8), 'anta', 'Fica tudo gelado de repente.|Um lince branco olha para ti e vê-se a mata através dele!'),
      ('SPRITZEE', 16, 'rota4', (118, 30), 'careto', 'Abana-se um molho de fitas de lã.|Debaixo da máscara há qualquer coisa viva!'),
      ('MUDBRAY', 18, 'rota5', (10, 86), 'palha', 'Um burro felpudo mastiga palha sem pressa nenhuma.|Parou de mastigar. Está a olhar para ti!'),
      ('BINACLE', 20, 'rota7', (54, 2), 'furto', 'Uma fuinha está sentada em cima do que roubou das vinhas.|Não gostou nada da visita!'),
      ('CLAUNCHER', 25, 'porto', (114, 86), 'ferro', 'Um monte de ferro velho range no meio das ervas.|Não é ferro velho. Tem olhos!'),
      ('NOIVERN', 20, 'guarda', (48, 66), 'serra', 'Um cachorro felpudo dorme com o focinho debaixo da pata.|Acordou a rosnar!')]
VISTO = 'TM05_FROM_ROUTE_32_MAN TM89_FROM_BUGSY TM45_FROM_WHITNEY TM83_FROM_MOOMOO_FARM_WOMAN LOAN_SHUCKLE TM59_FROM_CLAIR PP_MAX_FROM_VERMILLION_CITY_MAN TYROGUE_FROM_KARATE_KING POWER_PLANT_MANAGERS_STORY TM19_FROM_ERIKA'.split()      # marcas do HeartGold que ja ninguem usa: escondido depois do combate
APANHADO = 'TM84_FROM_JANINE TM29_FROM_MR_PSYCHIC SACRED_ASH_FROM_ROUTE_2_LAB_AIDE TM47_FROM_ROUTE_28_CELEBRITY MAREEP_EGG_FROM_PRIMO WOOPER_EGG_FROM_PRIMO SLUGMA_EGG_FROM_PRIMO RAGECANDYBAR LURE_BALL_FROM_ROUTE_32_KURT_FAN HOENN_STARTER_FROM_STEVEN'.split()      # foi apanhado: depois da Liga so voltam os outros
def marca(n): return int(re.search(r'FLAG_GOT_%s, (\w+)' % n, open(GU.HG + '../asm/include/flags.inc').read()).group(1), 0)
def especie(n): return int(re.search(r'#define SPECIES_%s\s+(\d+)' % n, open(GU.HG + '../include/constants/species.h').read()).group(1))
# ---------- figuras ----------
UVT = lambda i: (lambda q: [(q[0], q[2]), (q[1], q[2]), (q[1], q[3]), (q[0], q[3])])(V.tinta(i)); CASCA = [(60, 80), (180, 80), (180, 210), (60, 210)]
LEVE = ((1, 0), (.9, .5))                                            # folhagem com poucas faces: a consola so desenha 2048 por imagem e as figuras sao as ultimas
def flor(F, x, h, z, c, r=.08):
    """corola: um losango inclinado para a camara com o olho amarelo."""
    V.f(F, V.COR, [(x - r, h, z), (x, h + r * .9, z - r * .5), (x + r, h, z), (x, h - r * .9, z + r * .5)], UVT(c), (0, .9, .5), (0, .6, 1)); e = r * .4; V.f(F, V.COR, [(x - e, h + .01, z + .02), (x, h + e + .01, z + .01), (x + e, h + .01, z + .02), (x, h - e + .01, z + .04)], UVT(4 if c != 4 else 11), (0, .9, .5), (0, .6, 1))
def toca(F, x, y):
    """entrada escondida: dois arbustos altos, ramos por cima a fechar o arco, heras penduradas e o escuro la dentro. 2 x 1."""
    m = x + 1; z = y + .16; q = [(0, 0), (120, 0), (120, 120), (0, 120)]; M = V.MOI
    e = .3 if V.ZONA[0] in V.LISAS else .05; a_ = 1.5 if e > .1 else 1.9
    V.f(F, V.DEN, [(x + e, a_, z), (x + 2 - e, a_, z), (x + 2 - e, 0, z + .02), (x + e, 0, z + .02)], q, (0, 1, 0), (0, 0, 1)); V.f(F, V.DEN, [(x + .1, .05, z), (x + 1.9, .05, z), (x + 1.6, .05, y + .84), (x + .4, .05, y + .84)], q, (0, 1, 0), (0, 1, 0))
    if V.ZONA[0] in V.LISAS:                                         # no Porto a memoria esta no limite: o mesmo arco com um terco das faces e so duas texturas
        for s in (-1, 1): V.moita(F, m + s * 1.2, z + .3, .5, .46, .85, 0, n=6, aneis=LEVE); V.moita(F, m + s * .96, z + .1, .5, .4, 1.1, .6, n=6, aneis=LEVE)
        V.moita(F, m, z + .05, .85, .36, .7, 1.5, n=7, aneis=LEVE)
        for a, h, d in ((-1.2, .6, .78), (1.28, .5, .78), (-.9, 1.3, .52), (.62, 2.0, .42), (-.3, 2.1, .4)): V.f(F, V.MET, [(m + a - .08, h, z + d), (m + a, h + .07, z + d - .04), (m + a + .08, h, z + d), (m + a, h - .07, z + d + .04)], [(8, 8), (60, 8), (60, 60), (8, 60)], (0, .9, .5), (0, .6, 1))
        return
    for s in (-1, 1):
        V.moita(F, m + s * 1.2, z + .3, .5, .46, .8, 0, mat=M, n=9); V.moita(F, m + s * 1.06, z + .12, .46, .4, .8, .62, mat=M, n=9); V.moita(F, m + s * .78, z + .06, .44, .36, .66, 1.24, mat=M, n=9); V.moita(F, m + s * 1.56, z + .42, .3, .28, .42, 0, n=7)
        V.torno(F, m + s * .74, z + .3, [(.11, 0), (.07, .5), (.06, 1.2)], V.POR, 6, CASCA)
    V.moita(F, m - .3, z + .04, .52, .34, .6, 1.62, mat=M, n=9); V.moita(F, m + .36, z + .06, .5, .34, .56, 1.6, mat=M, n=9)
    for a, l in ((-.46, .5), (-.2, .3), (.1, .42), (.44, .6)): V.f(F, V.OLI, [(m + a - .05, 1.66, z + .36), (m + a + .07, 1.66, z + .36), (m + a + .04, 1.66 - l, z + .4), (m + a - .02, 1.66 - l, z + .4)], [(0, 0), (40, 0), (40, 160), (0, 160)], (0, .6, .8), (0, 0, 1))      # heras
    for a, h, d, c in ((-1.2, .5, .74, 0), (-.92, .9, .5, 0), (1.3, .46, .76, 4), (1.02, 1.1, .5, 0), (-.5, 1.94, .36, 4), (.5, 1.98, .36, 0)): flor(F, m + a, h + .04, z + d + .04, c)      # florinhas: a unica pista
    V.sombra(F, x - .5, y + .2, x + 2.5, y + .8, .1, .25)
def arbusto(k):
    def f(F, x, y):
        M = (V.MOI, V.OLI)[k % 2]; V.moita(F, x + .42, y + .5, .46, .38, .62, 0, mat=M, n=8, aneis=LEVE); V.moita(F, x + .84, y + .66, .3, .26, .4, 0, mat=M, n=6, aneis=LEVE)
        for a, b, h in ((.2, .84, .2), (.5, .86, .32), (.34, .74, .48), (.9, .9, .2), (.68, .78, .26)): flor(F, x + a, h + .05, y + b + .03, (0, 4, 15)[k % 3], .07)
        V.sombra(F, x + .05, y + .3, x + 1.05, y + .9, .1, .2)
    return f
def flores(k):
    """flores do campo soltas: folhagem rasteira e seis corolas redondas."""
    def f(F, x, y):
        for a, b, r in ((.28, .4, .2), (.66, .58, .22), (.4, .76, .17)): V.moita(F, x + a, y + b, r, r * .8, .17, 0, n=5, aneis=((1, 0),))
        for i, (a, b, h) in enumerate(((.2, .36, .2), (.42, .5, .24), (.7, .44, .26), (.58, .7, .22), (.84, .72, .18), (.32, .86, .2))):
            flor(F, x + a, h + .05, y + b + .04, ((2, 0), (4, 2), (0, 7))[k][i % 2], .1)
    return f
def cogumelos(cor):
    def f(F, x, y):
        for a, b, r, h in ((.34, .5, .3, .5), (.76, .62, .2, .34), (.56, .86, .14, .2)):
            V.torno(F, x + a, y + b, [(r * .42, 0), (r * .34, h)], V.COR, 7, UVT(15)); V.torno(F, x + a, y + b, [(r, h - .03), (r * .92, h + r * .35), (r * .55, h + r * .7), (.01, h + r * .8)], V.COR, 9, UVT(cor))
            for t, k in ((.5, .6), (-.45, .5), (.05, .85)): u, w = x + a + r * t, y + b + r * k * .8; V.f(F, V.COR, [(u - .045, h + r * .5 + .05, w), (u + .045, h + r * .5 + .05, w), (u + .045, h + r * .3, w + .04), (u - .045, h + r * .3, w + .04)], UVT(0), (0, .8, .6), (0, .5, 1))
        V.sombra(F, x + .1, y + .4, x + .95, y + .95, .08, .2)
    return f
def cepo(F, x, y):
    """cepo velho com raizes e um rebento."""
    cx, cz = x + .55, y + .55; V.torno(F, cx, cz, [(.5, 0), (.4, .14), (.36, .5)], V.POR, 9, CASCA); V.disco(F, cx, cz, .36, .5, V.COR, 10, UVT(10)); V.disco(F, cx, cz, .2, .51, V.COR, 8, UVT(6))
    for a, b in ((-.5, .2), (.46, .26), (.05, .5)): V.moita(F, cx + a, cz + b, .2, .14, .16, 0, mat=V.POR, n=5, aneis=((1, 0),))
    V.moita(F, cx + .26, cz - .1, .16, .14, .22, .5, n=6); V.sombra(F, x + .1, y + .2, x + .98, y + .95, .1, .25)
def viga(F, x, y):
    """trelica de ferro velho, cinzenta e com ferrugem, caida no chao como um pedaco da ponte. 2 x 1."""
    A = (20, 120, 20, 120); z0, z1 = y + .2, y + .84
    for z in (z0, z1): F.caixa_de(V.ARD, A, x + .02, z - .07, x + 1.98, z + .07, .2); F.caixa_de(V.COR, V.tinta(8), x + .02, z - .07, x + 1.98, z - .03, .03, base=.2)
    for k in range(5): u = x + .1 + .42 * k; F.caixa_de(V.ARD, A, u, z0, u + .1, z1, .17)
    for k in range(4):
        u = x + .2 + .42 * k; a, b = (z0, z1) if k % 2 else (z1, z0); V.f(F, V.COR, [(u - .05, .21, a), (u + .07, .21, a), (u + .42, .21, b), (u + .3, .21, b)], UVT(9), (0, 1, 0), (0, 1, 0))
    for u, z in ((.3, z1), (1.1, z0), (1.5, z1), (.72, z0)): F.caixa_de(V.COR, V.tinta(11), x + u, z - .08, x + u + .24, z + .08, .215)      # ferrugem
    for k in range(5): F.caixa_de(V.COR, V.tinta(5), x + .12 + .42 * k, z1 - .03, x + .18 + .42 * k, z1 + .03, .25)      # rebites
    V.sombra(F, x + .02, y + .2, x + 1.98, y + .92, .08, .2)
def barril(F, cx, zf, r, l, base=0):
    """pipa deitada com o tampo virado para ca: bojo, dois aros e tampo claro."""
    import math
    n = 10; h = base + r; P = lambda k, q, z: (cx + q * math.cos(2 * math.pi * k / n), h + q * math.sin(2 * math.pi * k / n), z)
    for z_a, ra, z_b, rb, c in ((zf, r * .84, zf - l * .24, r * .97, 10), (zf - l * .24, r, zf - l * .34, r, 5), (zf - l * .34, r * .98, zf - l * .7, r * .98, 11), (zf - l * .7, r * .96, zf - l, r * .82, 10)):
        for k in range(n):
            if math.sin(2 * math.pi * (k + .5) / n) < -.5: continue
            m = 2 * math.pi * (k + .5) / n; V.f(F, V.COR, [P(k, rb, z_b), P(k + 1, rb, z_b), P(k + 1, ra, z_a), P(k, ra, z_a)], UVT(c), (math.cos(m), math.sin(m), .2), (math.cos(m), math.sin(m), .1))
    for q, c, d in ((r * .86, 5, 0), (r * .74, 6, .01)):
        for k in range(0, n, 2): V.f(F, V.COR, [(cx, h, zf + d), P(k, q, zf + d), P(k + 1, q, zf + d), P(k + 2, q, zf + d)], UVT(c), (0, .5, .85), (0, 0, 1))
    F.caixa_de(V.COR, V.tinta(11), cx - .05, zf, cx + .05, zf + .06, .1, base=h - r * .5)      # torneira
def pipas3(F, x, y): barril(F, x + .5, y + .86, .46, .8); barril(F, x + 1.48, y + .9, .46, .8); barril(F, x + .99, y + .8, .44, .74, .76); V.sombra(F, x + .05, y + .2, x + 1.95, y + .88, .1, .3)
def pipa1(F, x, y): barril(F, x + .5, y + .88, .47, .8); V.sombra(F, x + .05, y + .2, x + .97, y + .9, .1, .25)
def colheres(F, x, y):
    """o que o trasgo levou das casas: um tacho de cobre com as asas e a colher de pau encostada."""
    cx, cz = x + .46, y + .54; V.torno(F, cx, cz, [(.34, 0), (.46, .14), (.46, .6)], V.COR, 10, UVT(10)); V.torno(F, cx, cz, [(.49, .58), (.49, .66), (.33, .67)], V.COR, 10, UVT(4), tras=True); V.disco(F, cx, cz, .33, .66, V.COR, 10, UVT(5))
    for d in (-1, 1): F.caixa_de(V.COR, V.tinta(5), cx + d * .53 - .08, cz - .07, cx + d * .53 + .08, cz + .07, .09, base=.44)
    V.f(F, V.COR, [(cx - .02, .5, cz - .1), (cx + .1, .5, cz - .1), (cx + .46, 1.12, cz - .3), (cx + .36, 1.14, cz - .3)], UVT(6), V.LUZ, (0, .3, 1)); V.moita(F, cx + .43, cz - .3, .13, .08, .22, 1.06, mat=V.COR, n=6, aneis=LEVE) if False else V.f(F, V.COR, [(cx + .3, 1.2, cz - .3), (cx + .42, 1.06, cz - .29), (cx + .58, 1.2, cz - .3), (cx + .46, 1.36, cz - .31)], UVT(6), V.LUZ, (0, .3, 1))
    V.sombra(F, x + .04, y + .2, x + .92, y + .94, .1, .25)
ZJ.FIGURAS.update(toca=toca, cogu_v=cogumelos(2), cogu_a=cogumelos(1), cepo=cepo, **{'arbusto%d' % k: arbusto(k) for k in range(3)}, **{'flores%d' % k: flores(k) for k in range(3)}, viga=viga, colheres=colheres, pipas3=pipas3, pipa1=pipa1); ZJ.TAMANHO.update(toca=(2, 1), viga=(2, 1), pipas3=(2, 1))
CENAS = {  # figuras proprias (x, y dentro do bloco), lago (x, y, x1, y1, mosaicos cortados), contorno da mata
 'seara': ([('meda', 10, 12), ('meda', 19, 10)], None, 0),
 'noite': ([('cogu_a', 11, 12), ('cogu_a', 19, 10), ('cogu_a', 10, 14), ('cogu_a', 12, 10), ('cepo', 12, 15)], (18, 11, 22, 14, ((18, 11), (22, 14))), 1),
 'trasgo': ([('colheres', 18, 10), ('cogu_v', 11, 11), ('cogu_v', 20, 13), ('cepo', 10, 13)], None, 2),
 'anta': ([('anta', 18, 11), ('penedo0', 10, 13), ('penedo1', 12, 10), ('penedo2', 19, 15)], None, 0),
 'careto': ([('careto', 12, 10), ('careto', 19, 10), ('cepo', 11, 13), ('cogu_v', 20, 13)], None, 1),
 'palha': ([('meda', 19, 11), ('poco', 10, 12)], None, 2),
 'furto': ([('pipas3', 11, 11), ('pipa1', 19, 11), ('cepo', 20, 13), ('cogu_v', 11, 14)], None, 0),
 'ferro': ([('viga', 12, 9), ('viga', 18, 11), ('viga', 17, 15)], (8, 12, 12, 15, ((8, 15), (12, 12), (11, 12))), 2),
 'serra': ([('penedo2', 12, 10), ('penedo1', 17, 9), ('ovelha', 11, 14)], (18, 11, 22, 15, ((18, 15), (19, 15), (18, 14))), 1)}
if 'ovelha' not in ZJ.FIGURAS: ZJ.FIGURAS['ovelha'] = SE.ovelha
LARGS = ({8: (12, 19), 10: (10, 21), 12: (8, 23), 14: (8, 23), 16: (10, 21), 18: (12, 19)}, {6: (12, 17), 8: (10, 19), 10: (10, 23), 12: (8, 23), 14: (8, 23), 16: (10, 21), 18: (14, 19)}, {8: (10, 21), 10: (8, 21), 12: (8, 23), 14: (8, 23), 16: (8, 21), 18: (12, 17)})
def larg(k): return LARGS[CENAS[G_[k][4]][2]]
def grelha():
    g = [['arvore'] * (32 * len(G_)) for _ in range(32)]
    for k in range(len(G_)):
        for y in range(min(larg(k)), 32):
            a, b = larg(k).get(y // 2 * 2, (14, 17))
            for x in range(a, b + 1): g[y][32 * k + x] = 'terra' if y >= 19 and 15 <= x <= 16 else 'erva'
        q = CENAS[G_[k][4]][1]
        if q:
            for y in range(q[1], q[3] + 1):
                for x in range(q[0], q[2] + 1):
                    if (x, y) not in q[4]: g[y][32 * k + x] = 'agua'
    return g
def orla(k):
    """arbustos e flores junto a mata, diferentes em cada clareira e sem tapar o caminho do meio."""
    fixas, lago, _ = CENAS[G_[k][4]]; oc = set()
    for n, x, y in fixas: w, h = ZJ.TAMANHO.get(n, (1, 1)); oc |= set((x + i, y + j) for i in range(-1, w + 1) for j in range(-1, h + 1))
    if lago: oc |= set((x, y) for y in range(lago[1] - 1, lago[3] + 2) for x in range(lago[0] - 1, lago[2] + 2))
    sai = []
    for y in range(min(larg(k)), 20):
        a, b = larg(k)[y // 2 * 2]
        for x in range(a, b + 1):
            d = min(x - a, b - x); r = R3._h(x + 7 * k, y + 3 * k, 11)
            if (x, y) in oc or 13 <= x <= 18 and y > 9 or d > 3: continue
            if d == 1 and r < .42: sai.append(('arbusto%d' % ((x + y + k) % 3), x, y))
            elif d and r > .74: sai.append(('flores%d' % ((x + k) % 3), x, y))
    return sai
FIG = [(n, 32 * k + x, y) for k, q in enumerate(G_) for n, x, y in CENAS[q[4]][0] + orla(k)]
P = types.SimpleNamespace(W=32 * len(G_), H=32, PREDIOS=[], grelha=grelha, altura=lambda x, y: 0, FIGURAS=FIG)
def mais(s, t, poe, fecha, predio, res):
    ZJ.fecha_figuras(P, fecha)
    for k in range(len(G_)):
        for x in (15, 16): res[(32 * k + x, 23)] = ZJ.VIRADA['S']; fecha(32 * k + x, 24, 32 * k + x, 31)
        for x in (14, 17): fecha(32 * k + x, 20, 32 * k + x, 31)
Z = ZJ.Zona('clareira', P, 0, 0, CAB, AREA, None, mais=mais); Z.VIZ = []; ZONAS = [Z]; EV = {CAB: EVT}
def novas(pk): return {**ZT.tons(pk, .5, (.8, .9, .74), alvo=(92, 150, 62))}
TEXTURAS = [novas]
g = GU.Guiao(GUI, TXT, 'clareira', 'Hidden grottos: um guiao por Pokemon'); f = g.fala
for k, (e, n, *_, t) in enumerate(G_):
    a = g.m(t); g.novo('\tplay_se SEQ_SE_DP_SELECT\n\tlockall\n\tfaceplayer\n\tnpc_msg %d\n\tplay_cry SPECIES_%s, 0\n\twait_cry\n\tclosemsg\n\tsetflag FLAG_ENGAGING_STATIC_POKEMON\n\twild_battle SPECIES_%s, %d, 0\n\tclearflag FLAG_ENGAGING_STATIC_POKEMON\n\tsetflag FLAG_GOT_%s\n\tcheck_battle_won VAR_SPECIAL_RESULT\n\tcompare VAR_SPECIAL_RESULT, 0\n\tgoto_if_eq @perdeu\n\tget_static_encounter_outcome VAR_TEMP_x4001\n\tcompare VAR_TEMP_x4001, 4\n\tgoto_if_ne @foi\n\tsetflag FLAG_GOT_%s\n@foi:\n\thide_person %d\n\treleaseall\n\tend\n@perdeu:\n\twhite_out\n\treleaseall\n\tend\n' % (a, e, e, n, VISTO[k], APANHADO[k], k))
# ---------- arvores de cabecada ----------
import rota4_jogo, braganca_jogo, rota9_jogo, rota10_jogo
def pinhas(cor):
    def f(F, x, y):
        for a, b, r in ((.2, .3, .13), (.62, .22, .11), (.44, .62, .12)): V.moita(F, x + a, y + b, r, r * .8, r * 1.5, 0, mat=V.COR, n=6) if False else V.torno(F, x + a, y + b, [(r * .6, 0), (r, r * .6), (r * .7, r * 1.3), (.01, r * 1.8)], V.COR, 7, UVT(cor))
        V.sombra(F, x + .1, y + .2, x + .75, y + .7, .04, .1)
    return f
ZJ.FIGURAS.update(pinhas=pinhas(11), ouricos=pinhas(4), penas=pinhas(0)); ZJ.TAMANHO.update(penas=(0, 0), pinhas=(0, 0), ouricos=(0, 0))      # so decoracao: nao tapam o caminho
PINHEIROS = [(34, 16), (38, 16), (54, 20), (58, 20), (56, 74), (46, 118)]; MATA = [(32, 32), (36, 32), (60, 32), (64, 32), (70, 32), (86, 14)]      # mosaico em frente da arvore (a arvore ocupa os dois de cima)
CAST4 = [q for q in rota4_jogo.P.CASTANHEIROS]
OUR = ('Um castanheiro carregado de ouriços.|O teu Pokémon dá-lhe uma cabeçada?', 'HONEDGE', 14, 3, False, 'Caiu uma castanha. Só isso.|Mas lá em cima mexeu-se qualquer coisa!', 'De noite não cai nada daqui.|Devem estar todos a dormir.')
g4 = rota4_jogo.g.cabecada(*OUR); gb = braganca_jogo.g.cabecada(*OUR)
g9 = rota9_jogo.g.cabecada('Um pinheiro com pinhas roídas à volta do tronco.|O teu Pokémon dá-lhe uma cabeçada?', 'HELIOPTILE', 23, 4, None, 'Caíram duas pinhas roídas.|Alguém anda a comer cá em cima!')
g10 = rota10_jogo.g.cabecada('Há penas no chão e marcas de garras no tronco.|O teu Pokémon dá-lhe uma cabeçada?', 'KLEFKI', 27, 6, True, 'Abanou tudo e não caiu ninguém.|Lá em cima ouviu-se um bufo.', 'De dia não está aqui ninguém.|As marcas são de um bicho que caça de noite.')
rota9_jogo.P.FIGURAS = list(rota9_jogo.P.FIGURAS) + [('pinhas', x + d, y) for x, y in PINHEIROS for d in (0, 1)]; rota10_jogo.P.FIGURAS = list(rota10_jogo.P.FIGURAS) + [('penas', x + d, y) for x, y in MATA for d in (0, 1)]; rota4_jogo.P.FIGURAS = list(rota4_jogo.P.FIGURAS) + [('ouricos', x + d, y + 2) for x, y in CAST4 for d in (0, 1)]
ARVORES = {'rota4': (g4, [(x + d, y + 1) for x, y in CAST4 for d in (0, 1)]), 'braganca': (gb, [(x + d, y + 1) for x, y in braganca_jogo.PB.CASTANHEIROS for d in (0, 1)]), 'rota9': (g9, [(x + d, y - 1) for x, y in PINHEIROS for d in (0, 1)]), 'rota10': (g10, [(x + d, y - 1) for x, y in MATA for d in (0, 1)])}
# ---------- erva e pesca ----------
def encontro(chave, campo, trocas, niveis=None):
    """troca lugares de uma tabela: erva (speciesMorning, speciesDay, speciesNight) ou canas ({lugar: (min, max, especie)})."""
    p = GU.HG + 'Encounters.c'; e = open(p, encoding='utf-8').read(); i = e.index('    [%s] = {' % chave); j = e.index('\n    },\n', i); b = e[i:j]; m = re.search(r'\.%s = \{\n(.*?)\n\s*\},?\n' % campo, b, re.S); l = m.group(1).split('\n')
    for k, v in trocas.items(): l[k] = re.sub(r'SPECIES_\w+', 'SPECIES_' + v, l[k]) if isinstance(v, str) else re.sub(r'\{[^}]*\}', '{ %d, %d, SPECIES_%s }' % v, l[k])
    b = b[:m.start(1)] + '\n'.join(l) + b[m.end(1):]
    for k, n in (niveis or {}).items():
        q = re.search(r'\.levels = \{([^}]*)\}', b); v = [x.strip() for x in q.group(1).split(',') if x.strip()]; v[k] = str(n); b = b[:q.start(1)] + '\n                ' + ', '.join(v) + '\n            ' + b[q.end(1):]
    open(p, 'w', encoding='utf-8').write(e[:i] + b + e[j:])
def dados():
    g.gravar(); GU.nomes({'Ilex Forest': 'Clareira'})
    for md in (rota4_jogo, braganca_jogo, rota9_jogo, rota10_jogo): md.g.gravar()
    encontro('ENCDATA_R29_ROUTE_29', 'speciesNight', {1: 'BUNNELBY'}, {1: 4})                                 # Rota 1: Glimgrub, so de noite, um em cada cinco
    encontro('ENCDATA_R30_ROUTE_30', 'oldRodSlots', {1: (7, 9, 'FLETCHLING')})                                # Rota 2, rio Ave: Tadstick, na Cana Velha
    for c in ('speciesMorning', 'speciesDay'): encontro('ENCDATA_R32_ROUTE_32', c, {2: 'TYRANTRUM', 6: 'TYRANTRUM'})      # Rota 9, dunas: Storklet, de dia
    for c in ('ENCDATA_R32_ROUTE_32', 'ENCDATA_T24_CIANWOOD_CITY'): encontro(c, 'goodRodSlots', {1: (19, 21, 'AURORUS')})      # Rota 9 e Aveiro: Sardinky, na Boa Cana
SAIDAS = {}                                                          # preenchido por liga(): grotto -> (cabecalho, primeira porta)
def eventos(): return {EVT: R1.ficheiro([], [], [], [])}                                             # os da clareira saem em liga(), depois de se saber que portas ficaram la fora
def cabecalhos(arm9, matrizes):
    orig = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'orig', 'arm9.bin'), 'rb').read(); h = lambda k: 0xF6BE0 + 24 * k; pp = lambda o, v: struct.pack_into('<H', arm9, h(CAB) + o, v)
    arm9[h(CAB):h(CAB) + 24] = orig[h(117):h(117) + 24]; arm9[h(CAB)] = 255; arm9[h(CAB) + 1] = AREA; pp(4, matrizes['clareira']); pp(6, GUI); pp(8, 471); pp(10, TXT); pp(16, EVT)
def liga(terras, cels, mapas2, eventos2):
    """terras: nome -> (canto do mundo X, Y, cabecalho, ficheiro de eventos, altura(x, y)). Poe o arco e as portas em cada terra e escreve os eventos da clareira."""
    pe, po = [], []
    for k, (e, n, terra, (x, y), *_) in enumerate(G_):
        X, Y, cab, ev, alt = terras[terra]; c, l = (X + x) // 32, (Y % 3200 + y) // 32; cel = (c, l + (Y // 3200) * 100); fich = cels[cel][0]; m = mapas2[fich]; a, b, *r = struct.unpack_from('<4I', m, 0); i = 16 + (4 + struct.unpack_from('<H', m, 18)[0] if struct.unpack_from('<H', m, 16)[0] == 0x1234 else 0)
        lx, ly = (X + x) % 32, (Y + y) % 32; pm = bytearray(m[i:i + a]); assert lx < 31 and not any(struct.unpack_from('<H', pm, 2 * (ly * 32 + lx + d))[0] & 0x8000 for d in (0, 1)) and all(struct.unpack_from('<H', pm, 2 * ((ly - 1) * 32 + lx + d))[0] & 0x8000 for d in (0, 1)) if ly else True, ('a entrada nao esta encostada a mata', terra, x, y)
        for d in (0, 1): struct.pack_into('<H', pm, 2 * (ly * 32 + lx + d), ZJ.VIRADA['N'])
        V.ZONA[0] = 'sul' if terra == 'entre' else terra; F = FB(0, 0); F.h0 = 0
        with ZJ.Solto(F, 'toca', lx + 1, ly + .5, 'fig toca', V.BRAGA, h=alt(x, y)): toca(F, lx, ly)
        reg = V.tira_registos(F.q); assert len(reg) == 48; mapas2[fich] = struct.pack('<4I', a, b + 48, *r) + m[16:i] + bytes(pm) + m[i + a:i + a + b] + reg + m[i + a + b:]
        q = eventos2[ev]; o = 4 + 20 * struct.unpack_from('<I', q, 0)[0]; o += 4 + 32 * struct.unpack_from('<I', q, o)[0]; np = struct.unpack_from('<I', q, o)[0]; fim = o + 4 + 12 * np; Yr = Y % 3200
        eventos2[ev] = q[:o] + struct.pack('<I', np + 2) + q[o + 4:fim] + R1.porta(X + x, Yr + y, CAB, 2 * k) + R1.porta(X + x + 1, Yr + y, CAB, 2 * k + 1) + q[fim:]; assert len(eventos2[ev]) < 2048, ('eventos a mais', terra, len(eventos2[ev]))
        pe.append(R1.pessoa(k, 2500 + especie(e), k + 1, 32 * k + 15, 10, S, bandeira=marca(VISTO[k]))); po += [R1.porta(32 * k + 15 + d, 23, cab, np + d) for d in (0, 1)]
        print('grotto', k, e, terra, (x, y), 'ficheiro', fich, 'porta', np)
    eventos2[EVT] = R1.ficheiro([], pe, po, [])
    for t, (gu, ps) in ARVORES.items():
        X, Y, cab, ev, alt = terras[t]; q = eventos2[ev]; n = struct.unpack_from('<I', q, 0)[0]; eventos2[ev] = struct.pack('<I', n + len(ps)) + q[4:4 + 20 * n] + b''.join(R1.placa(gu, X + x, Y % 3200 + y) for x, y in ps) + q[4 + 20 * n:]; print('cabecadas', t, len(ps), 'eventos', len(eventos2[ev])); assert len(eventos2[ev]) < 2048, t
