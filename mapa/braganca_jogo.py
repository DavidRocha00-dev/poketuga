"""Braganca: cidade em baixo (terra batida, praca da Se em pedra) e cidadela em cima (lajes gastas). Planta: plantas/braganca.py. Cabecalho 78 (eventos 75, guioes 920, textos 612); Centro 81, loja 79, ginasio 80 (guioes 922, textos 614).
Casas: 83 a, 84 b, 85 c, 86 d, 133 e, 295 Museu da Mascara. Casa de passagem para a Rota 5: 103 (eventos 100)."""
import struct, sys, os, math
sys.path.insert(0, '/home/claude/plantas')
import braganca as PB, genmapa as G, volume as V, rota1_jogo as R1, rota3_jogo as R3, zona_jogo as ZJ, vreal_jogo as VR, guiao as GU, braga_jogo as BR, zona_tex as ZT, rota3_tex
from zona_jogo import N, S, O, L, ROCHA, SLOT1, SLOT2, SLOT3, B
from formas import G as GRANITO, D as TOPO
from braga_jogo import CAL, SILHAR, JN, JCASA, SINO, ROSA, ARCO, PVERM, PVERDE, PMAD, RELOGIO, CREME
CAB, CAB_CENTRO, CAB_LOJA, CAB_GIN, CAB_PASS = 78, 81, 79, 80, 103; CX, CY, AREA = 28, 1, 110
CASAS = {'a': 83, 'b': 84, 'c': 85, 'd': 86, 'e': 133, 'Museu da Máscara e do Traje': 295}; GIN = 'Ginásio de Bragança (Fantasma), oficina de máscaras'
EV = {CAB: 75, CAB_CENTRO: 78, CAB_LOJA: 76, CAB_GIN: 77, CAB_PASS: 100, 83: 80, 84: 81, 85: 82, 86: 83, 133: 129, 295: 266}; GUI, TXT, GUI_G, TXT_G = 920, 612, 922, 614
NEGRO = (160, 240, 170, 240); VERM = [(20, 150), (100, 150), (100, 220), (20, 220)]
class Planta: pass
P = Planta(); P.__dict__.update({k: getattr(PB, k) for k in dir(PB) if not k.startswith('__')})
def grelha():
    """em baixo as ruas sao de terra; so a praca da Se e calcada. Na cidadela, tudo em lajes."""
    PB.JARDINS[:] = P.JARDINS; g = PB.grelha()
    for y in range(PB.H):
        for x in range(PB.W):
            if g[y][x] == 'agua' and x < 2: g[y][x] = 'arvore'
            if g[y][x] == 'calcada' and not (x >= 32 and y <= 28) and not (12 <= x <= 25 and 30 <= y <= 39): g[y][x] = 'terra'
    return g
P.grelha = grelha; P.JARDINS = [(34, 26, 38, 26) if q == (38, 26, 42, 26) else (51, 26, 55, 26) if q == (47, 26, 51, 26) else q for q in PB.JARDINS]; P.MUROS = [(32, 28, 39, 28), (50, 28, 74, 28)]
PLACAS = {1: (3, 42), 2: (12, 36), 3: (43, 33), 4: (46, 25), 5: (27, 53), 6: (22, 21), 7: (35, 16)}
# ---------- edificios ----------
def se(F, q):
    """Antiga Se: fachada de cal baixa e larga, portal renascentista de granito, janelao e torre do relogio a direita."""
    x, zf = q['x'], q['y'] + q['h'] + .15; a, b = x + .3, x + 6.4; m = (a + b) / 2 - .45
    F.bloco(CAL, a, zf - 6, b, zf, 3.0, topo=False, acaba=True); F.telhado_ns(a - .1, zf - 6.1, b + .1, zf - .05, 3.0, 4.3, empena=False); F.empena_sul(a, b, zf + .02, 3.0, 4.35)
    for u in (a, b - .34): F.parede(SILHAR, u, u + .34, zf + .06, 0, 3.0)
    V.moldura(F, a - .06, b + .06, zf + .02, 2.84, 3.05, .13); F.vao(PMAD, m - .7, m + .7, zf + .04, 0, 1.7)
    for u in (m - 1.02, m + 1.02): V.bloco3(F, SILHAR, u - .2, u + .2, zf - .1, zf + .3, 0, .3); V.coluna(F, u, zf + .12, .13, .3, 1.8, 4)
    V.moldura(F, m - 1.25, m + 1.25, zf + .06, 1.8, 2.02, .2); F.empena_sul(m - 1.15, m + 1.15, zf + .22, 2.02, 2.55); F.vao(ROSA, m - .42, m + .42, zf, 3.05, 3.85)
    for u in (a + .5, b - 1.4): F.vao(JN, u, u + .9, zf, 1.1, 2.3)
    t0, t1 = x + 6.5, x + 8.8; F.caixa(t0, zf - 2.4, t1, zf - .05, 4.7)
    for h_ in (1.6, 3.1): V.moldura(F, t0, t1, zf - .05, h_, h_ + .16, .09)
    F.vao(SINO, t0 + .6, t1 - .6, zf - .05, 3.35, 4.55); F.vao(RELOGIO, t0 + .68, t1 - .68, zf - .05, 1.95, 2.85); F.vao(JCASA, t0 + .75, t1 - .75, zf - .05, .55, 1.3)
    F.caixa(t0 - .1, zf - 2.5, t1 + .1, zf + .05, .18, base=4.7); F.piramide(t0 + .35, zf - 2.1, t1 - .35, zf - .35, 4.88, 6.2); V.sombra(F, a, zf - 6, b, zf + .1, .2, .5); V.sombra(F, t0, zf - 2.4, t1, zf + .1, .25, .9)
def museu_abade(F, q):
    """Museu do Abade de Bacal: antigo paco episcopal, comprido, de cal com molduras de granito e brasao."""
    x, zf = q['x'], q['y'] + q['h'] + .15; w = q['w']; m = x + w / 2; VR.corpo(F, CAL, x + .15, x + w - .15, zf - 3.6, zf, 2.9)
    for u in (.5, 1.6, 4.5, 5.6): F.vao(JN, x + u, x + u + .9, zf, 1.6, 2.65); F.vao(JCASA, x + u, x + u + .9, zf, .4, 1.15)
    F.vao(ARCO, m - .7, m + .7, zf, 0, 1.4); V.bloco3(F, SILHAR, m - .42, m + .42, zf, zf + .14, 1.75, 2.6); V.anel(F, m, 2.18, .16, .2, .09, zf + .14, .08, 0, 360, 8); V.moldura(F, x + .15, x + w - .15, zf + .02, 1.38, 1.5, .07); V.sombra(F, x + .15, zf - 3.6, x + w - .15, zf + .1, .22, .7)
def graca_morais(F, q):
    """Centro de Arte Graca Morais: solar de granito ligado a um corpo branco e liso, moderno, com um janelao."""
    x, zf = q['x'], q['y'] + q['h'] + .15; F.caixa(x + .2, zf - 3.6, x + 3.9, zf, 2.8, topo=False); F.telhado_ew(x + .1, zf - 3.7, x + 4.0, zf + .1, 2.8, 3.7); F.vao(PVERDE, x + 2.85, x + 3.7, zf, 0, 1.5)
    for u in (.5, 1.65): F.vao(JN, x + u, x + u + .9, zf, .4, 1.3); F.vao(JCASA, x + u, x + u + .9, zf, 1.75, 2.5)
    F.vao(JCASA, x + 2.85, x + 3.7, zf, 1.75, 2.5); V.moldura(F, x + .2, x + 3.9, zf, 2.6, 2.8, .12); V.moldura(F, x + .2, x + 3.9, zf, 1.5, 1.63, .07)
    F.bloco(CAL, x + 4.0, zf - 4.2, x + 6.8, zf - .25, 2.5); V.vidraca(F, 'egrass', (0, 128, 0, 60), x + 4.4, x + 6.4, zf - .25, .5, 2.0) if False else [F.vao(JN, x + 4.35 + .72 * k, x + 5.07 + .72 * k, zf - .25, .45, 1.95) for k in range(3)]
    F.caixa_de(V.MET, (8, 60, 8, 60), x + 3.95, zf - 4.25, x + 6.88, zf - .15, .3, base=2.42); F.caixa_de(V.MET, (140, 220, 60, 100), x + 4.2, zf - 4.0, x + 6.63, zf - .4, .04, base=2.72); V.moldura(F, x + 4.0, x + 6.8, zf - .22, 2.3, 2.42, .07); V.sombra(F, x + .2, zf - 4, x + 6.8, zf + .05, .22, .7)
def sao_vicente(F, q):
    """Igreja de Sao Vicente: granito, portal simples, sineira ao meio e painel de azulejo do general ao lado."""
    x, zf = q['x'], q['y'] + q['h'] + .15; a, b = x + .4, x + 6.6; m = (a + b) / 2; F.caixa(a, zf - 5, b, zf, 2.9, topo=False); F.telhado_ns(a - .1, zf - 5.1, b + .1, zf + .06, 2.9, 4.3)
    F.vao(PVERM, m - .7, m + .7, zf, 0, 1.6); V.anel(F, m, 1.09, .74, .54, .11, zf, .14); F.vao(ROSA, m - .5, m + .5, zf, 1.95, 2.95); F.sul(BR.AZUL, a + .5, a + 1.75, zf + .05, .5, 1.6); F.vao(JN, b - 1.5, b - .6, zf, .9, 2.0)
    for u in (a + .1, b - .1): V.bloco3(F, SILHAR, u - .22, u + .22, zf, zf + .26, 0, 2.4)
    F.caixa(m - .75, zf - .6, m + .75, zf - .05, 1.15, base=3.9); F.vao(SINO, m - .5, m + .5, zf - .05, 3.95, 4.95); F.piramide(m - .8, zf - .65, m + .8, zf, 5.05, 5.7); V.sombra(F, a, zf - 5, b, zf + .15, .22, .8)
def santa_maria(F, q):
    """Igreja de Santa Maria: portal barroco entre colunas torcidas, cal e granito."""
    x, zf = q['x'], q['y'] + q['h'] + .15; a, b = x + .3, x + 4.7; m = x + 2.5; F.bloco(CAL, a, zf - 4.6, b, zf, 2.9, topo=False, acaba=True); F.telhado_ns(a - .08, zf - 4.7, b + .08, zf, 2.9, 4.0, empena=False); F.empena_sul(a - .02, b + .02, zf + .04, 2.9, 4.05)
    for u in (a, b - .3): F.parede(SILHAR, u, u + .3, zf + .06, 0, 2.9)
    F.vao(PMAD, m - .55, m + .55, zf, 0, 1.55)
    for u in (m - 1.2, m - .82, m + .82, m + 1.2):
        V.bloco3(F, SILHAR, u - .15, u + .15, zf, zf + .3, 0, .3); V.torno(F, u, zf + .15, [(.12, .3), (.17, .55), (.1, .8), (.17, 1.05), (.1, 1.3), (.16, 1.55), (.14, 1.72)], V.PED, 7)
    V.moldura(F, m - 1.45, m + 1.45, zf + .06, 1.72, 1.94, .22); F.vao(JN, m - .45, m + .45, zf, 2.05, 2.95); F.empena_sul(m - .7, m + .7, zf + .16, 1.94, 2.2)
    F.caixa(m - .06, zf - .12, m + .06, zf, .6, base=4.0); F.caixa(m - .22, zf - .12, m + .22, zf, .12, base=4.32); V.sombra(F, a, zf - 4.6, b, zf + .2, .2, .7)
def domus(F, q):
    """Domus Municipalis: casa romanica baixa, sem igual: paredes lisas de granito e, por baixo do beiral, uma fita de arquinhos abertos a toda a volta."""
    x, zf = q['x'], q['y'] + q['h'] + .1; w = q['w']; a, b = x + .3, x + w - .3; F.caixa(a, zf - 3.8, b, zf, 2.5, topo=False)
    n = 9; e = (b - a - .4) / n
    for k in range(n): c = a + .2 + e * (k + .5); F.sul(V.MET, c - .19, c + .19, zf + .03, 1.55, 2.12, uv=(160, 240, 170, 240)); V.anel(F, c, 2.05, .19, .16, .07, zf, .1, 0, 180, 4)
    for k in range(n + 1): c = a + .2 + e * k; V.bloco3(F, SILHAR, c - .07, c + .07, zf, zf + .1, 1.5, 2.1)
    V.moldura(F, a - .03, b + .03, zf + .01, 1.36, 1.52, .12); V.moldura(F, a - .06, b + .06, zf + .01, 2.36, 2.54, .15); F.telhado_ew(a - .15, zf - 3.95, b + .15, zf + .16, 2.52, 3.3)
    F.vao(PMAD, x + w / 2 - .5, x + w / 2 + .5, zf, 0, 1.2); V.sombra(F, a, zf - 3.8, b, zf + .1, .2, .6)
def castelo(F, q):
    """Castelo: cerca com ameias, quatro cubelos redondos e a Torre de Menagem, alta, com janela gotica e guaritas nos cantos."""
    x, zf = q['x'], q['y'] + q['h'] + .1; w = q['w']; a, b = x + .7, x + w - .7; m = x + w / 2
    F.caixa(a, zf - .9, b, zf, 2.2); F.caixa(a, zf - 7.4, a + .8, zf - .9, 2.2, sul=False); F.caixa(b - .8, zf - 7.4, b, zf - .9, 2.2, sul=False)
    k = a + .8
    while k < b - 1: 
        if abs(k + .27 - m) > 1.1: V.ameia(F, k, k + .55, zf - .34, zf, 2.2, .42)
        k += .92
    V.moldura(F, a + .8, b - .8, zf, 1.95, 2.14, .1)
    for u, v in ((a + .2, zf - .3), (b - .2, zf - .3)):
        V.torno(F, u, v, [(.98, 0), (.9, .3), (.88, 2.5), (1.0, 2.6), (1.0, 2.95)], V.PED, 12, topo=V.LAJE)
        for i in range(5): t = math.pi * (i + .5) / 5; F.caixa(u + .86 * math.cos(t) - .16, v + .86 * math.sin(t) - .14, u + .86 * math.cos(t) + .16, v + .86 * math.sin(t) + .1, .36, base=2.95)
        V.seteira(F, u, v + .9, 1.1)
    F.vao(PMAD, m - .72, m + .72, zf, 0, 1.6); V.anel(F, m, 1.05, .8, .62, .13, zf, .16)
    t0, t1, z1 = m - 2.1, m + 2.1, zf - 2.1; F.caixa(t0, z1 - 3.9, t1, z1, 7.0); V.moldura(F, t0, t1, z1, 6.55, 6.8, .16)
    for h_ in (2.6, 4.7): V.moldura(F, t0, t1, z1, h_, h_ + .14, .07)
    for u in range(7):
        if u % 2 == 0 or True: V.ameia(F, t0 + .32 + u * .54, t0 + .62 + u * .54, z1 - .32, z1, 7.0, .42)
    for u in (t0 + .1, t1 - .1): V.torno(F, u, z1 - .1, [(.2, 5.7), (.44, 6.15), (.44, 7.3), (.5, 7.38), (.5, 7.6)], V.PED, 9, topo=V.LAJE)
    F.vao(ROSA, m - .55, m + .55, z1, 5.05, 6.3); V.anel(F, m, 5.68, .62, .66, .12, z1, .14, 0, 360, 10)
    for u in (m - 1.2, m + 1.2): V.seteira(F, u, z1, 3.4); V.seteira(F, u, z1, 5.2)
    F.vao(JN, m - .4, m + .4, z1, 3.05, 4.2); V.sombra(F, a, zf - 7.4, b, zf + .15, .3, 1.1)
def oficina(F, q):
    """Ginasio: oficina de mascaras em madeira e granito, com uma mascara enorme de lata e chifres na fachada e chocalhos no beiral."""
    x, zf = q['x'], q['y'] + q['h'] - .82; w = q['w']; a, b = x + .3, x + w - .3; m = x + 4.5
    F.caixa(a, zf - 4.0, b, zf, 2.7, topo=False); F.telhado_ew(a - .2, zf - 4.15, b + .2, zf + .2, 2.7, 3.7); F.parede(SILHAR, a, b, zf + .04, 0, .5)
    for u in (a + .1, m - 1.25, m + 1.25, b - .1): F.caixa_de(V.POR, (60, 180, 80, 210), u - .13, zf, u + .13, zf + .16, 2.65)
    for u in (a + .75, b - 1.75): F.vao(JN, u, u + 1.0, zf, .8, 1.9)
    V.porta_casa(F, m, zf); F.caixa_de(V.POR, (60, 180, 80, 210), m - 1.35, zf, m + 1.35, zf + .2, .22, base=1.62)
    F.caixa(m - 1.6, zf - 1.2, m + 1.6, zf + .1, 2.1, base=2.6, topo=False); F.telhado_ns(m - 1.8, zf - 2.0, m + 1.8, zf + .2, 4.65, 5.7, empena=False); F.empena_sul(m - 1.6, m + 1.6, zf + .12, 4.65, 5.65)      # empena que segura a mascara
    AMA = [(196, 40), (204, 40), (204, 48), (196, 48)]; zm = zf + .16
    V.torno(F, m, zm - .7, [(.5, 1.95), (.92, 2.35), (1.12, 2.95), (1.12, 3.6), (.95, 4.1), (.55, 4.45), (.1, 4.55)], V.MET, 16, VERM)      # cara vermelha, bojuda
    for s in (-1, 1):
        V.moita(F, m + s * .42, zm + .3, .27, .12, .36, 3.28, mat=V.TER, n=8, aneis=((.7, 0), (1, .5), (.7, 1))); F.sul(V.MET, m + s * .42 - .14, m + s * .42 + .14, zm + .47, 3.34, 3.56, uv=NEGRO)
        V.torno(F, m + s * .78, zm + .12, [(.24, 3.9), (.22, 4.35)], V.OUT, 7, AMA); V.torno(F, m + s * 1.06, zm + .12, [(.23, 4.2), (.2, 4.75)], V.OUT, 7, AMA); V.torno(F, m + s * 1.12, zm + .12, [(.19, 4.65), (.12, 5.15), (.02, 5.6)], V.OUT, 7, AMA)
    F.caixa_de(V.MET, (30, 90, 155, 210), m - .13, zm + .3, m + .13, zm + .75, .62, base=2.75); V.moita(F, m, zm + .28, .52, .14, .3, 2.3, mat=V.TER, n=10, aneis=((.8, 0), (1, .5), (.8, 1))); F.sul(V.MET, m - .4, m + .4, zm + .46, 2.38, 2.52, uv=NEGRO)
    for u in (a + .5, a + 1.4, b - 1.4, b - .5): V.torno(F, u, zf + .24, [(.17, 2.18), (.13, 2.42), (.05, 2.55)], V.PED, 7)
    V.sombra(F, a, zf - 4.0, b, zf + .2, .25, .8)
def porta_vila(F, q):
    """Porta da Vila: dois torreoes quadrados e um arco por onde se passa para a cidadela."""
    x, y = q['x'], q['y']; zf = y + 1.9
    for a, b in ((x - .02, x + 3.9), (x + 6.1, x + 10.02)):
        F.caixa(a, zf - 1.1, b, zf, 2.2); V.moldura(F, a, b, zf, 1.92, 2.1, .1); V.seteira(F, (a + b) / 2, zf, 1.2); u = a + .15
        while u < b - .4: V.ameia(F, u, u + .5, zf - .34, zf, 2.2, .38); u += .86
    F.caixa(x + 3.9, zf - 1.0, x + 6.1, zf, .5, base=1.75); V.anel(F, x + 5, 1.15, 1.1, .66, .16, zf - .02, .1, 0, 180, 8)
def muralha(F, a, b, a1, b1):
    F.caixa(a, b + .25, a1 + 1, b + .85, 1.2); u = a + .15
    while u < a1 + .5: V.ameia(F, u, u + .5, b + .55, b + .85, 1.2, .36); u += .9
    V.sombra(F, a, b + .25, a1 + 1, b + .85, .15, .3)
def pelourinho_berrao(F, x, y):
    """pelourinho espetado num berrao de granito."""
    cx, cz = x + .5, y + .6; F.caixa(cx - 1.0, cz - .42, cx + 1.0, cz + .42, .2)
    for a in (-.55, .45):
        for b in (-.2, .2): F.caixa(cx + a - .12, cz + b - .1, cx + a + .12, cz + b + .1, .4, base=.18)
    V.moita(F, cx - .02, cz, .8, .34, .74, .46, mat=V.PED, n=12, aneis=((.86, 0), (1, .3), (.94, .7), (.5, 1))); V.moita(F, cx - .84, cz + .04, .3, .27, .5, .5, mat=V.PED, n=8, aneis=((.7, 0), (1, .4), (.5, 1)))
    F.caixa(cx - 1.22, cz - .06, cx - 1.0, cz + .16, .22, base=.56)
    V.torno(F, cx, cz, [(.13, 1.05), (.11, 2.6), (.22, 2.72), (.22, 2.86)], V.PED, 8); F.caixa(cx - .5, cz - .09, cx + .5, cz + .09, .18, base=2.86); F.piramide(cx - .16, cz - .16, cx + .16, cz + .16, 3.04, 3.5); V.sombra(F, cx - .8, cz - .45, cx + .8, cz + .45, .12, .3)
def extra(s, F, c, r, aqui): pass
ZJ.FIGURAS['berrao'] = pelourinho_berrao
def mais(s, t, poe, fecha, predio, res):
    for (_, x, y) in PB.FIGURAS: fecha(x, y, x, y)
    for (x, y) in PB.CASTANHEIROS: fecha(x, y, x + 1, y + 1)
Z = ZJ.Zona('braganca', P, CX, CY, CAB, AREA, None, entram=list(CASAS) + [GIN], placas=PLACAS, passagens=[(0, 40, 'O'), (0, 41, 'O')], mais=mais,
            desenhos={'se': se, 'Museu do Abade de Baçal': museu_abade, 'Centro de Arte Graça Morais': graca_morais, 'Igreja de São Vicente': sao_vicente, 'Igreja de Santa Maria': santa_maria, 'domus': domus, 'castelo': castelo, 'mascara': oficina, 'arco': porta_vila, 'muro': muralha, 'extra': extra})
ZONAS = [Z]
def novas(pk):
    t = ZT.tinge(pk, ZT.seca(.62), mais={'road01_r': lambda c: c}); g, c, tr = t[('road01_r', 'road01_r')]; t[('road01_r', 'road01_r')] = (g, ZT.bordo(ZT.PAL_GASTA)(c), tr)
    return {**t, ('road01', 'road01'): (ZT.pedra_gasta, ZT.PAL_GASTA, 0), ('slope', 'slope_pl'): (rota3_tex.rocha, rota3_tex.PAL_ROCHA, 0)}
TEXTURAS = [novas]
# ---------- textos ----------
g = GU.Guiao(GUI, TXT, 'braganca', 'Braganca: rua, casas e casa de passagem'); f = g.fala
PL = {1: g.placa('Bragança\\nA cidade dos caretos'), 2: g.placa('Praça da Sé'), 3: g.placa('Cidadela\\nCastelo, Domus e ginásio'), 4: g.placa('Ginásio de Bragança\\nMestre: Chocalho'), 5: g.placa('Rota 5\\nBragança - Miranda do Douro'), 6: g.placa('Souto do norte\\nErva alta mais à frente'), 7: g.placa('Domus Municipalis\\nAberta só ao vento')}
INS = {'Antiga Sé': f('A antiga Sé de Bragança.|Já há outra, muito maior. A porta está trancada.'), 'Museu do Abade de Baçal': f('Museu do Abade de Baçal.|O abade juntou tanta coisa que já não cabe gente. Está fechado.'), 'Centro de Arte Graça Morais': f('Centro de Arte Contemporânea Graça Morais.|Estão a pendurar os quadros. Volta noutro dia.'),
       'Igreja de São Vicente': f('Igreja de São Vicente.|Dizem que foi aqui que Pedro e Inês se casaram às escondidas.'), 'Domus Municipalis': f('Domus Municipalis. Tem uma fita de janelinhas a toda a volta.|Por baixo há uma cisterna. A porta não abre.'), 'Igreja de Santa Maria': f('Igreja de Santa Maria.|As colunas da porta parecem torcidas à mão. Está fechada.'), 'Castelo e Torre de Menagem': f('Castelo de Bragança.|A Torre de Menagem está fechada. Lá de cima via-se Espanha.')}
T_CRUZ, T_BER = f('Um cruzeiro de granito, com muitos anos em cima.'), f('O pelourinho está espetado nas costas de um porco de pedra!|É um berrão. É muito mais velho do que o castelo.')
GN = [f('Nove meses de inverno e três de inferno!|É assim o tempo, cá em Trás-os-Montes.'), f('O ginásio é lá em cima, dentro das muralhas.|Sobe as escadas da Porta da Vila.'), f('O Mestre Chocalho faz as máscaras dos caretos.|Nunca ninguém lhe viu a cara.'), f('Aqui na cidadela ainda mora gente!|Fecha-se a porta da muralha e é tudo nosso.'), f('O Fervença nasce ali para cima e passa pelo meio da cidade.|Dá peixe pequeno, mas dá.'), f('Os Pokémon do tipo Normal não acertam nos do tipo Fantasma.|E o contrário também é verdade. Pensa nisso!')]
CASA = {'a': f('Butelo com casulas! É o prato do entrudo.|Enche tanto que só voltas a comer na Páscoa.'), 'b': g.da('ITEM_LEFTOVERS', 'FLAG_GOT_TM37_FROM_ROUTE_27_WOMAN', 'Sobrou tanta comida do almoço...|Leva, leva! Não se deita comida fora.', 'Se tiveres frio, chega-te à lareira.'), 'c': f('O meu filho foi para Miranda.|Diz que lá falam outra língua. O mirandês!'), 'd': f('No Natal, os rapazes solteiros mascaram-se e correm as aldeias.|Os velhos fingem que não têm medo.'),
        'e': f('Para Miranda é pela ponte e depois sempre a sul.|Vai agasalhado.'), 'Museu da Máscara e do Traje': g.da('ITEM_SPELL_TAG', 'FLAG_GOT_SPELL_TAG_FROM_CELADON_CITY_MAN', 'Cada máscara destas é de uma aldeia diferente.|São de madeira, de lata, de couro... Esta fita veio presa numa. Fica com ela.', 'Põe a fita num Pokémon Fantasma. Dá-se bem com ela.')}
PASS = [f('Boa viagem!'), f('A estrada para Miranda já abriu!|Tem mais de cem anos de buracos.'), f('Do outro lado é o planalto mirandês. Só vento e burros!')]
# ginasio
gg = GU.Guiao(GUI_G, TXT_G, 'gin2', 'Ginasio de Braganca. O chao invisivel e do jogo original: quem sai do caminho volta a entrada')
m_ = [gg.m(t) for t in ('...|Ouviste os chocalhos? São os meus Pokémon a acordar.|Chamam-me Mestre Chocalho. Faço máscaras há tantos anos que já não sei qual é a minha cara.|Mostra-me a tua!', 'Tiraste-me a máscara...|Por baixo há só um velho que gosta de combater. Toma. É teu.', GU.N + ' recebeu o crachá do Mestre Chocalho!', 'Com dois crachás, até os Pokémon mais teimosos te começam a ouvir.|Leva também isto. Queima sem fazer fogo.', 'Usa-o num adversário forte. Fica com metade da força!', 'No Entrudo volto a pôr a máscara.|Tu já não precisas de fugir de mim.', 'A tua mochila está cheia! Arranja espaço e volta cá.',
    'O chão desta oficina está às escuras. Só há um caminho certo.|Se pisares fora dele, voltas para aqui!|O Mestre usa Pokémon Fantasma. Os golpes do tipo Normal não lhes fazem nada!', 'Conseguiste! Até os chocalhos ficaram calados.', 'Ginásio de Bragança\\nMestre: Chocalho')]
gg.novo('\tecruteak_gym_init\n\tend\n')
gg.novo('\tplay_se SEQ_SE_DP_SELECT\n\tlockall\n\tfaceplayer\n\tcheck_badge BADGE_HIVE, VAR_SPECIAL_RESULT\n\tcompare VAR_SPECIAL_RESULT, 1\n\tgoto_if_eq @ja\n\tnpc_msg %d\n\tclosemsg\n\ttrainer_battle 31, 0, 0, 0\n\tcheck_battle_won VAR_SPECIAL_RESULT\n\tcompare VAR_SPECIAL_RESULT, 0\n\tgoto_if_eq @perdeu\n\tgive_badge BADGE_HIVE\n\tadd_special_game_stat 22\n\tsettrainerflag 88\n\tsettrainerflag 89\n\tsettrainerflag 87\n\tsettrainerflag 82\n\tnpc_msg %d\n\tbuffer_players_name 0\n\tnpc_msg %d\n\tplay_fanfare SEQ_ME_BADGE\n\twait_fanfare\n\tnpc_msg %d\n\tgoto @tm\n@ja:\n\tgoto_if_set FLAG_GOT_TM30_FROM_MORTY, @depois\n@tm:\n\tgoto_if_no_item_space ITEM_TM061, 1, @cheio\n\tcallstd std_give_item_verbose\n\tsetflag FLAG_GOT_TM30_FROM_MORTY\n\tnpc_msg %d\n\tgoto @fim\n@depois:\n\tnpc_msg %d\n\tgoto @fim\n@cheio:\n\tnpc_msg %d\n@fim:\n' % tuple(m_[:7]) + GU.FIM + '@perdeu:\n\twhite_out\n\treleaseall\n\tend\n')
gg.novo('\tscrcmd_609\n\tlockall\n\tplay_se SEQ_SE_DP_GYURU\n\tapply_movement obj_player, @roda\n\twait_movement\n\tfade_screen 6, 1, 0, RGB_BLACK\n\twait_fade\n\twarp MAP_T27GYM0101, 0, 16, 49, DIR_NORTH\n\tfade_screen 6, 1, 1, RGB_BLACK\n\twait_fade\n\treleaseall\n\tend\n\t.balign 4\n@roda:\n' + '\tstep 1, 2\n\tstep 2, 2\n\tstep 0, 2\n\tstep 3, 2\n' * 3 + '\tstep 69, 0\n\tstep_end\n\t.balign 4\n')
gg.novo('\tplay_se SEQ_SE_DP_SELECT\n\tlockall\n\tfaceplayer\n\tcheck_badge BADGE_HIVE, VAR_SPECIAL_RESULT\n\tcompare VAR_SPECIAL_RESULT, 1\n\tgoto_if_eq @ja\n\tnpc_msg %d\n' % m_[7] + GU.FIM + '@ja:\n\tnpc_msg %d\n' % m_[8] + GU.FIM); gg.novo('\tsetvar VAR_UNK_4079, 1\n\tend\n'); gg.novo('\tplaca_gin2 %d\n' % m_[9])
TREINAM = {31: ('Chocalho', 'LEADER_MORTY', [('SHUPPET', 17, ['KNOCK_OFF', 'NIGHT_SHADE', 'WILL_O_WISP']), ('SABLEYE', 18, ['FAKE_OUT', 'NIGHT_SHADE', 'FURY_SWIPES', 'LEER']), ('HAUNTER', 20, ['HYPNOSIS', 'LICK', 'NIGHT_SHADE', 'CONFUSE_RAY'])], 'Mostra-me a tua cara!', 'Tiraste-me a máscara...', 'No Entrudo volto a pôr a máscara.', ['ITEM_SUPER_POTION']),
           88: ('Tibério', 'SAGE', [('GASTLY', 16), ('GASTLY', 17)], 'Cuidado com o chão!|E comigo também.', 'Afinal o chão era o menos.', 'Eu próprio já caí umas vinte vezes.'), 89: ('Libânia', 'MEDIUM', [('DUSKULL', 17)], 'Os espíritos disseram que vinhas.|Não disseram é que eras tão novo.', 'Isso também não me disseram!', 'Eles agora estão a rir-se de mim.'),
           87: ('Firmino', 'SAGE', [('SHUPPET', 16), ('MISDREAVUS', 17)], 'Vês o caminho? Eu também não.', 'Vi estrelas!', 'Ao Mestre chega-se pela esquerda. Ou seria pela direita?'), 82: ('Felismina', 'MEDIUM', [('GASTLY', 15), ('DUSKULL', 16)], 'Ouves os chocalhos?|É mau sinal. Para ti!', 'Era para mim, afinal.', 'Se ouvires chocalhos à noite, não abras a porta.'),
           84: ('Hilário', 'CAMPER', [('GROWLITHE', 16), ('STANTLER', 17)], 'Vim às castanhas e encontrei um treinador.|Serve!', 'Bem me disseram para ficar só pelas castanhas.', 'Este souto é dos melhores da terra fria.')}
def dados():
    g.gravar(); gg.gravar(); GU.treinadores(TREINAM)
    GU.selvagens('ENCDATA_T27_ECRUTEAK_CITY', (14, 15, 14, 15, 15, 16, 15, 16, 17, 15, 17, 16), 'LEDYBA PIDGEOTTO SENTRET NATU GROWLITHE FURRET LEDIAN STANTLER PIDGEOTTO NATU STANTLER GIRAFARIG'.split(), 'PIDGEOTTO SENTRET FURRET NATU GROWLITHE HOPPIP SUNKERN STANTLER PIDGEOTTO NATU STANTLER GIRAFARIG'.split(), 'HOOTHOOT GASTLY SPINARAK MURKROW HOOTHOOT SPINARAK GASTLY NOCTOWL MURKROW GASTLY NOCTOWL MISDREAVUS'.split(),
        [(14, 18, 'MARILL'), (14, 18, 'PSYDUCK'), (15, 18, 'MARILL'), (16, 19, 'POLIWAG'), (17, 20, 'GOLDUCK')], [(10, 13, 'MAGIKARP'), (10, 13, 'POLIWAG'), (11, 14, 'MAGIKARP'), (11, 14, 'POLIWAG'), (12, 15, 'GOLDEEN')], [(18, 20, 'POLIWAG'), (18, 20, 'MAGIKARP'), (18, 20, 'GOLDEEN'), (20, 20, 'POLIWAG'), (20, 20, 'CORPHISH')], [(35, 40, 'POLIWHIRL'), (35, 40, 'SEAKING'), (35, 40, 'GOLDEEN'), (38, 40, 'GYARADOS'), (40, 40, 'CRAWDAUNT')], taxa=25)
    GU.traduz(613, {1: 'O meu Eevee evoluiu para Espeon.|Mas o Eevee do meu amigo evoluiu para Umbreon!|Tratámos deles da mesma maneira... Porque será?', 2: 'Se usares um Revive, um Pokémon desmaiado acorda logo.'})
    GU.traduz(615, {1: f'Bill: Olá, eu sou o Bill. E tu, quem és?|Ah, {GU.N}?', 2: 'Sabias que fui eu que inventei o sistema de guardar Pokémon?|Mas sozinho não tinha conseguido. Tenho amigos em todo o mundo a ajudar.|Bom, tenho de ir andando. Adeus!', 3: 'Fui ver a Domus Municipalis.|É tão antiga e está inteirinha!', 4: 'O Mestre Chocalho dá-me arrepios.|E os Pokémon dele ainda mais!', 5: 'Dizem que nos lagos do Sabor já se viu um Gyarados vermelho.|Cheira-me a história de pescador!'}); GU.nomes({'Ecruteak City': 'Bragança'})
# ---------- eventos ----------
def eventos():
    q = Z.g_; pessoa, porta, placa = R1.pessoa, R1.porta, R1.placa; p_ = {p['nome']: VR.porta_tile(p) for p in P.PREDIOS if p['tipo'] != 'passagem'}; it = lambda i, n, b, p: GU.item(i, n, b, *q(p), R1); tr = lambda i, fig, n, x, y, v, vi: pessoa(i, fig, 3000 + n - 1, x, y, v, treinador=1, vista=vi)
    pl = [placa(PL[k], *q(p)) for k, p in PLACAS.items()] + [placa(t, *q(p_[n])) for n, t in INS.items()] + [placa(T_CRUZ, *q((18, 33))), placa(T_BER, *q((42, 18)))]
    pe = [pessoa(0, 330, GN[0], *q((16, 33)), L), pessoa(1, 326, GN[1], *q((40, 41)), S), pessoa(2, 317, GN[2], *q((50, 24)), O, mov=3, rx=2, rz=0), pessoa(3, 331, GN[3], *q((40, 15)), S), pessoa(4, 347, GN[4], *q((36, 46)), S), pessoa(5, 319, GN[5], *q((58, 24)), O), tr(6, 332, 84, *q((21, 9)), S, 2)]
    pe += [it(7 + i, n, b, p) for i, ((n, b), p) in enumerate(zip([(7055, 1093), (7056, 1095), (7087, 1098), (7090, 1101)], PB.ITENS))]
    po = [porta(*q((0, 40)), 104, 1), porta(*q((0, 41)), 104, 1), porta(*q(p_['Centro Pokémon']), CAB_CENTRO, 0), porta(*q(p_['Loja']), CAB_LOJA, 0), porta(*q(p_[GIN]), CAB_GIN, 0), porta(*q((28, 54)), CAB_PASS, 1), porta(*q((29, 54)), CAB_PASS, 1)] + [porta(*q(p_[n]), c, 0) for n, c in CASAS.items()]
    ev = {EV[CAB]: R1.ficheiro(pl, pe, po, [])}; F_ = {'a': 37, 'b': 331, 'c': 328, 'd': 317, 'e': 332, 'Museu da Máscara e do Traje': 341}
    for k, (n, c) in enumerate(CASAS.items()): ev[EV[c]] = R1.ficheiro([], [pessoa(0, F_[n], CASA[n], 5, 5, S)], [porta(4, 8, CAB, 7 + k)], [])
    ev[EV[CAB_PASS]] = R1.ficheiro([], [pessoa(0, 0x18a, PASS[0], 1, 8, L, mov=17), pessoa(1, 34, PASS[1], 4, 5, S), pessoa(2, 319, PASS[2], 7, 7, O)], [porta(5, 12, 42, 0), porta(5, 2, CAB, 5)], [])
    ev[EV[CAB_GIN]] = R1.ficheiro([placa(6, 13, 51), placa(6, 19, 51)], [pessoa(0, 168, 4, 18, 51, S), pessoa(1, 355, 2, 10, 8, S), tr(2, 219, 88, 17, 39, O, 1), tr(3, 219, 89, 19, 30, S, 1), tr(4, 219, 87, 9, 29, L, 5), tr(5, 219, 82, 11, 19, S, 3)], [porta(16, 53, CAB, 4)],
        [R1.gatilho(3, *t, 16649, 0) for t in ((11, 12, 2, 7), (9, 12, 1, 9), (9, 21, 2, 8), (8, 29, 1, 1), (9, 30, 3, 1), (12, 31, 3, 1), (15, 30, 4, 8), (13, 38, 3, 11), (12, 19, 2, 1), (12, 21, 1, 2), (14, 20, 1, 4), (12, 24, 9, 5), (21, 29, 1, 3), (20, 32, 1, 8), (17, 40, 3, 9))])
    return ev
def interiores(evs):
    sai = {}
    for k, velha, nova in ((EV[CAB_CENTRO], 5, 2), (EV[CAB_LOJA], 6, 3)): e = evs[k]; a = struct.pack('<2H', CAB, velha); assert e.count(a) == 1, k; sai[k] = e.replace(a, struct.pack('<2H', CAB, nova))
    sai[EV[CAB_CENTRO]] = GU.sem_gente(sai[EV[CAB_CENTRO]], [4]); return sai      # sem o Bill (a cena dele era de outra historia)
REGRESSO = (7, CAB_CENTRO, CAB, (32 * CX + 6, 32 * CY + 40))
def cabecalhos(arm9, matrizes):
    h = lambda k: 0xF6BE0 + 24 * k; pp = lambda k, o, v: struct.pack_into('<H', arm9, h(k) + o, v); sec = arm9[h(CAB) + 18]
    arm9[h(CAB) + 1] = AREA; pp(CAB, 6, GUI); pp(CAB, 8, 471); pp(CAB, 10, TXT); pp(CAB_CENTRO, 8, 643); casa = bytes(arm9[h(160):h(160) + 24]); pas = bytes(arm9[h(134):h(134) + 24])
    for c in list(CASAS.values()) + [CAB_PASS]: arm9[h(c):h(c) + 24] = pas if c == CAB_PASS else casa; pp(c, 6, GUI); pp(c, 8, 471); pp(c, 10, TXT); pp(c, 16, EV[c]); arm9[h(c) + 18] = sec
    for c in CASAS.values(): pp(c, 4, 96)
