"""Entre-os-Rios no jogo, em DOIS blocos lado a lado (opcao B aprovada): 64x32 mosaicos, celulas (21,12) e (22,12) da matriz 0.
Gera os ficheiros de mapa 0 (bloco oeste) e 11 (bloco leste), os eventos 57 e muda a matriz para o bloco leste pertencer a vila (cabecalho 60).
Escreve em base/root; os originais ficam em portugal/mapa/orig/.   uso: entre_jogo.py [--so-ver]"""
import struct, sys, os, shutil
sys.path.insert(0, '/home/claude/hg/calcada'); sys.path.insert(0, '/home/claude/hg/portugal/mapa')
import genmapa as G
from genmapa import chao, arvores
import formas
import volume, math
from formas import Forma, PORTA, JANELA, TELHA, G as GRANITO, D as TOPO

RAIZ = '/home/claude/hg/hg-engine/base/root/a/'
ORIG = '/home/claude/hg/portugal/mapa/orig/'
os.makedirs(ORIG, exist_ok=True)
for p in ('0/6/5', '0/3/2', '0/4/1'):
    if not os.path.exists(ORIG + p.replace('/', '')): shutil.copy(RAIZ + p, ORIG + p.replace('/', ''))
MAPAS = open(ORIG + '065', 'rb').read(); EVENTOS = open(ORIG + '032', 'rb').read(); MATRIZES = open(ORIG + '041', 'rb').read()
mapas = G.narc_ler(MAPAS); eventos = G.narc_ler(EVENTOS); matrizes = G.narc_ler(MATRIZES)
X0G, Y0G = 21 * 32, 12 * 32                      # canto do bloco oeste na matriz 0
W, NB = 64, 2
FICHEIRO = [0, 11]                               # ficheiro de mapa de cada bloco

# ---------- planta (coordenadas da vila inteira) ----------
T = [['erva'] * W for _ in range(32)]
def ret(t, x0, y0, x1, y1):
    for y in range(y0, y1 + 1):
        for x in range(x0, x1 + 1): T[y][x] = t
ret('agua', 44, 0, 47, 21); ret('agua', 0, 22, 63, 25)                  # Tamega e Douro
ret('calcada', 34, 22, 39, 22)                                          # terraco do laboratorio sobre o rio: a cena a saida do laboratorio leva o jogador dois passos para sul
ret('calcada', 0, 11, 63, 12); ret('ponte', 43, 11, 48, 12)             # rua principal e ponte do Tamega
ret('calcada', 28, 2, 29, 10); ret('calcada', 24, 2, 29, 3); ret('calcada', 24, 0, 25, 1)   # rua do norte, corredor e saida para a Rota 1                                           # rua do norte
ret('calcada', 24, 9, 31, 13)                                           # praca
ret('calcada', 20, 13, 21, 20); ret('ponte', 20, 21, 21, 26)            # rua do sul e ponte do Douro
ret('alta', 24, 17, 29, 20); ret('alta', 50, 15, 57, 20)                # canteiro do professor e erva alta da margem leste
ret('vinha', 4, 4, 11, 7); ret('vinha', 50, 4, 57, 9); ret('vinha', 24, 4, 27, 7)   # a vinha pequena fecha o desvio pela erva                  # vinhas em filas
for x0 in (0, 62): ret('erva', x0, 9, x0 + 1, 10); ret('erva', x0, 13, x0 + 1, 14)      # estradas do Porto (oeste, Rota 8) e da Regua (leste, casa de passagem da Rota 7): abertas, com guardas ate se chegar da Regua
PONTES = [dict(x0=20, x1=22, y0=21, y1=27, ao_longo='y'), dict(x0=43, x1=49, y0=11, y1=13, ao_longo='x')]

# ---------- predios: grupos do mapa original deslocados (dx, dy em mosaicos da vila inteira) ----------
GRUPOS = {
    'casa':   dict(regs=[7, 8, 14],  col=(21, 8, 26, 12),  d=(-8, -4)),    # casa do jogador, porta, placa/correio
    'albano': dict(regs=[11, 12],    col=(6, 17, 9, 21),   d=(14, -13)),   # casa pequena -> Casa do Ti Albano
    'margem': dict(regs=[11, 12],    col=(6, 17, 9, 21),   d=(31, -13), sem_porta=True),   # mesma casa pequena -> Casa da margem (porta fechada por agora)
    'lab':    dict(regs=[0, 1, 15],  col=(8, 6, 18, 9),    d=(24, 11)),    # laboratorio com a cerca, porta, placa
    'vasco':  dict(regs=[9, 10, 16], col=(16, 19, 20, 23), d=(7, 7)),      # casa pequena -> Casa do Vasco
    'placa':  dict(regs=[13],        col=(13, 16, 13, 16), d=(12, -6)),    # placa da vila, na praca
}
orig = mapas[0]
tp, tb, tm, th = struct.unpack_from('<4I', orig, 0); p0 = 16
if struct.unpack_from('<H', orig, 16)[0] == 0x1234: p0 = 20 + struct.unpack_from('<H', orig, 18)[0]
perm_o = orig[p0:p0 + tp]; pred_o = orig[p0 + tp:p0 + tp + tb]
po = lambda x, y: struct.unpack_from('<H', perm_o, 2 * (y * 32 + x))[0]
def grupo_de(x, y):
    for nome, g in GRUPOS.items():
        if g.get('sem_porta'): continue
        x0, y0, x1, y1 = g['col']
        if x0 - 1 <= x <= x1 + 1 and y0 - 1 <= y <= y1 + 1: return nome
    return None
reservado = set()
for nome, g in GRUPOS.items():
    x0, y0, x1, y1 = g['col']; dx, dy = g['d']
    assert (x0 + dx) // 32 == (x1 + dx) // 32, ('predio a cavalo nos dois blocos', nome)
    g['bloco'] = (x0 + dx) // 32
    for y in range(y0, y1 + 1):
        for x in range(x0, x1 + 1): reservado.add((x + dx, y + dy))

# ---------- marcos da planta aprovada: capela, chafariz da praca, cais com o barco rabelo ----------
PORTOES = [(0, 2, 2), (61, 63, 61)]                                        # estradas do Porto e da Regua: x0, x1 e coluna do guarda
CAPELA = (31, 4); CHAFARIZ = (30, 9); CAIS = (23, 21, 31)                 # canto da pegada 5x5 (largura impar: a porta fica centrada num mosaico, o 33); canto 2x2; x0, linha da margem, x1
ret('calcada', 32, 9, 34, 10)                                             # caminho da capela para a rua principal
for x in range(31, 36):
    for y in range(4, 9): reservado.add((x, y))
def rabelo(F, w0, wz, b):
    """barco rabelo com casco curvo de tabuas, pipas redondas, mastro, vela colhida e espadela."""
    V = volume; n = 10; L = 6.4; cz = wz + .5; tab = lambda i, k: [(60 + 20 * (i % 3), 76 + 30 * k), (130 + 20 * (i % 3), 76 + 30 * k), (130 + 20 * (i % 3), 106 + 30 * k), (60 + 20 * (i % 3), 106 + 30 * k)]
    lar = lambda t: .56 * (1 - abs(2 * t - 1) ** 3.2) + .04; bor = lambda t: b + .42 + .75 * abs(2 * t - 1) ** 3.5; fun = lambda t: b + .02 + .5 * abs(2 * t - 1) ** 4
    for i in range(n):
        t, s = i / n, (i + 1) / n; xa, xb = w0 + L * t, w0 + L * s
        for k in range(3):                                             # tres fiadas de tabuas no lado sul, do fundo para a borda
            r0, r1 = k / 3, (k + 1) / 3; P = lambda q, r: (w0 + L * q, fun(q) + (bor(q) - fun(q)) * r, cz + lar(q) * (.72 + .28 * r)); V.f(F, PORTA, [P(t, r1), P(s, r1), P(s, r0), P(t, r0)], tab(i, k), [(0, .3 + .3 * r1, .9)] * 2 + [(0, .1 + .3 * r0, .9)] * 2, (0, 0, 1))
        for d in (1, -1):                                              # borda clara
            V.f(F, PORTA, [(xa, bor(t) + .03, cz + d * lar(t) - .05), (xb, bor(s) + .03, cz + d * lar(s) - .05), (xb, bor(s) + .03, cz + d * lar(s) + .05), (xa, bor(t) + .03, cz + d * lar(t) + .05)], [(60, 90), (180, 90), (180, 104), (60, 104)], (0, 1, 0), (0, 1, 0))
        h = lambda q: fun(q) + .16; V.f(F, PORTA, [(xa, h(t), cz - lar(t)), (xb, h(s), cz - lar(s)), (xb, h(s), cz + lar(s)), (xa, h(t), cz + lar(t))], tab(i, 0), (0, .6, 0), (0, 1, 0))
        V.f(F, PORTA, [(xa, bor(t), cz - lar(t)), (xb, bor(s), cz - lar(s)), (xb, h(s), cz - lar(s)), (xa, h(t), cz - lar(t))], tab(i, 1), (0, .2, .8), (0, 0, 1))
    for i in range(5):                                                 # pipas deitadas, com arcos
        x = w0 + 1.7 + i * .62 + (.3 if i > 2 else 0); r = .3; m = 8
        for zz, za, ra, rb in ((0, cz - .36, .24, .3), (1, cz - .12, .3, .3), (2, cz + .12, .3, .24)):
            for j in range(m // 2 + 1):
                p, q = math.radians(200 - 45 * j), math.radians(155 - 45 * j); y = b + .5; f_ = lambda k, rr, zc: (x + rr * math.cos(k), y + rr * math.sin(k), zc)
                V.f(F, V.TER if zz != 1 else PORTA, [f_(p, ra, za), f_(q, ra, za), f_(q, rb, za + .24), f_(p, rb, za + .24)], [(70, 80), (120, 80), (120, 140), (70, 140)], [(math.cos(k), math.sin(k), .25) for k in (p, q, q, p)], (math.cos((p + q) / 2), math.sin((p + q) / 2), 0))
        for j in range(m): p, q = 2 * math.pi * j / m, 2 * math.pi * (j + 1) / m; V.f(F, V.TER, [(x, b + .5, cz + .36), (x, b + .5, cz + .36), (x + .24 * math.cos(q), b + .5 + .24 * math.sin(q), cz + .36), (x + .24 * math.cos(p), b + .5 + .24 * math.sin(p), cz + .36)], [(100, 90), (100, 90), (130, 120), (80, 120)], (0, .4, .9), (0, 0, 1))
    MAD = [(60, 80), (100, 80), (100, 200), (60, 200)]; mx_ = w0 + 3.72
    V.torno(F, mx_, cz, [(.11, b + .2), (.1, 1.9), (.07, 2.35)], V.TER, 6, [(60, 80), (100, 80), (100, 120), (60, 120)])
    for i in range(6):                                                 # vela colhida na verga: rolo de pano
        x = mx_ - 1.5 + i * .5
        for j in range(4): p, q = math.radians(180 - 60 * j), math.radians(120 - 60 * j); r = .15 + .04 * (i % 2); g = lambda k, x_: (x_, 1.5 + .1 * (x_ - mx_) + r * math.sin(k), cz + .12 - r * math.cos(k)); V.f(F, V.PAR, [g(p, x), g(p, x + .5), g(q, x + .5), g(q, x)], [(20, 20), (90, 20), (90, 50), (20, 50)], [(0, math.sin(k) + .2, -math.cos(k)) for k in (p, p, q, q)], (0, math.sin((p + q) / 2), -math.cos((p + q) / 2)))
    F.caixa_de(PORTA, F.MADEIRA, w0 + .45, cz - .42, w0 + 1.35, cz + .42, .1, base=b + 1.0)                                       # apegada
    for x in (w0 + .55, w0 + 1.2): F.caixa_de(PORTA, F.MADEIRA, x, cz + .3, x + .09, cz + .39, .7, base=b + .35)
    F.caixa_de(PORTA, F.MADEIRA, w0 - 1.2, cz - .05, w0 + 1.1, cz + .07, .1, base=b + 1.22); F.caixa_de(PORTA, F.MADEIRA, w0 - 1.7, cz - .1, w0 - 1.1, cz + .12, .14, base=b + 1.1)      # espadela
def marcos(xo):
    """formas proprias do bloco que comeca na coluna xo."""
    class F2(Forma):
        def X(s, x): return Forma.X(s, x - xo)      # sem escala aqui: xo da classe fica a zero
    F = F2(0)
    if xo <= CAPELA[0] < xo + 32:
        with volume.Solto(F, 'capela rio', CAPELA[0] + 2.5, CAPELA[1] + 3) as F:
         x, y = CAPELA; z = y + 5                                          # capela caiada de granito, empena virada a sul, sineira e cruz
         F.caixa(x, y + 2, x + 5, z, 2.3, topo=False); F.telhado_ns(x, y + 2, x + 5, z, 2.3, 3.2); F.painel(PORTA, x + 1.8, x + 3.2, z, 0, 1.95); F.painel(JANELA, x + 2.22, x + 2.78, z, 2.12, 2.64); x += .5      # sineira ao centro
         if getattr(F, 'solto', False): volume.sombra(F, x - .5, y + 2, x + 4.5, z + .1); [volume.bloco3(F, 3, x - .5 + a, x - .5 + a + .22, z, z + .1, 0, 1.95) for a in (.02, 4.76)]; volume.bloco3(F, 3, x + 1.25, x + 2.75, z, z + .45, 0, .1)
         for a in (1.45, 2.27): F.caixa(x + a, z - .3, x + a + .28, z - .02, .75, base=2.95)      # sineira de dois pilares por cima da empena, com o sino e a cruz
         F.caixa(x + 1.38, z - .34, x + 2.62, z + .02, .2, base=3.7); F.caixa_de(PORTA, F.MADEIRA, x + 1.86, z - .24, x + 2.14, z - .06, .34, base=3.3)
         F.caixa(x + 1.93, z - .22, x + 2.07, z - .08, .55, base=3.9); F.caixa(x + 1.76, z - .22, x + 2.24, z - .08, .12, base=4.16)
         F.tampo(GRANITO, x - .5, z, x + 4.5, z + .22, .07, uv=(0, 256, 0, 52))
    for a, b, m in PORTOES:                                                # muros de granito que so deixam passar no mosaico do guarda
        if xo <= a < xo + 32:
            with volume.Solto(F, 'portao', (a + b + 1) / 2, 12, 'portao %d' % (a > 30)) as F_:
                for z in (10, 13): volume.bloco3(F_, 3, a + .05, b + .95, z + .3, z + .72, 0, .6); volume.sombra(F_, a + .05, z + .3, b + .95, z + .72, .1, .2)
                F_.caixa(m + .28, 12.05, m + .72, 13.35, .6)
                for z in (10.5, 11.98, 13.5): F_.caixa(m + .2, z - .28, m + .8, z + .28, .95); F_.piramide(m + .2, z - .28, m + .8, z + .28, .95, 1.25)
    if xo <= CHAFARIZ[0] < xo + 32:
        with volume.Solto(F, 'chafariz', CHAFARIZ[0] + 1, CHAFARIZ[1] + 1, 'chafariz'):
            F.chafariz(*CHAFARIZ)
            if getattr(F, 'solto', False): volume.sombra(F, CHAFARIZ[0] + .06, CHAFARIZ[1] + .06, CHAFARIZ[0] + 1.94, CHAFARIZ[1] + 1.94, .1, .22)
    if xo <= CAIS[0] < xo + 32:
        x0, yb, x1 = CAIS; MAD = F.MADEIRA
        F.caixa(x0, yb + .55, x1 + 1, yb + 1.25, .5, base=-.42); 
        for a in (x0 + .4, (x0 + x1 + 1) / 2, x1 + .4): F.caixa(a, yb + .95, a + .22, yb + 1.17, .42, base=.08)                       # cabecos de amarracao
        w0, wz = x0 + 1.6, yb + 2.15; b = -.5
        if volume.LIGA:
            with volume.Solto(F, 'rabelo', w0 + 3, wz + .5): rabelo(F, w0, wz, b)
        else:
            # barco rabelo: fundo chato, proa e popa levantadas, espadela comprida a re, mastro com a vela colhida e pipas de vinho
            w0, wz = x0 + 1.6, yb + 2.15; b = -.5
            F.caixa_de(PORTA, MAD, w0 + .8, wz, w0 + 5.6, wz + 1.0, .34, base=b); F.caixa_de(PORTA, MAD, w0 + .3, wz + .12, w0 + .8, wz + .88, .34, base=b + .16); F.caixa_de(PORTA, MAD, w0, wz + .26, w0 + .3, wz + .74, .34, base=b + .36)
            F.caixa_de(PORTA, MAD, w0 + 5.6, wz + .12, w0 + 6.1, wz + .88, .34, base=b + .16); F.caixa_de(PORTA, MAD, w0 + 6.1, wz + .26, w0 + 6.4, wz + .74, .34, base=b + .36)
            F.caixa_de(PORTA, MAD, w0 + .7, wz + .1, w0 + 1.5, wz + .9, .5, base=b + .34)                                                 # apegada: estrado do arrais
            F.caixa_de(PORTA, MAD, w0 - .9, wz + .44, w0 + 1.0, wz + .56, .1, base=b + .98)                                              # espadela
            F.caixa_de(PORTA, MAD, w0 + 3.0, wz + .42, w0 + 3.16, wz + .58, 2.2, base=b + .3)                                            # mastro
            F.caixa(w0 + 1.9, wz + .36, w0 + 4.3, wz + .64, .24, base=b + 1.95)                                                          # vela colhida na verga
            for i in range(4):
                a = w0 + 1.75 + i * .92 + (.25 if i > 1 else 0)
                F.caixa_de(PORTA, (56, 120, 72, 216), a, wz + .2, a + .6, wz + .8, .42, base=b + .34); F.caixa(a + .12, wz + .16, a + .2, wz + .84, .44, base=b + .34); F.caixa(a + .4, wz + .16, a + .48, wz + .84, .44, base=b + .34)      # pipas com arcos
    return F.q

# ---------- mata ----------
# As copas tapam cerca de dois mosaicos a norte da arvore: a sul de uma rua, a mata so comeca duas linhas abaixo.
ARV = []
def mata(x0, y0, x1, y1):
    for by in range(y0, y1 + 1, 2):
        for bx in range(x0, x1 + 1, 2):
            if all(T[by + j][bx + i] == 'erva' and (bx + i, by + j) not in reservado for i in (0, 1) for j in (0, 1)):
                ARV.append((bx, by))
                for i in (0, 1):
                    for j in (0, 1): T[by + j][bx + i] = 'arvore'
for r in [(0, 0, 28, 2), (30, 0, 42, 2), (48, 0, 62, 2),                       # mata do norte
          (0, 4, 2, 8), (42, 4, 42, 8), (48, 4, 48, 8), (58, 4, 62, 8),            # a norte da rua
          (0, 16, 16, 20), (48, 16, 48, 20), (58, 16, 62, 20),                     # a sul da rua
          (0, 28, 16, 30), (30, 28, 62, 30)]: mata(*r)                             # margem sul do Douro: duas linhas abaixo da agua, para as copas nao taparem o rio

# ---------- colisoes ----------
V = {'erva': 0x0000, 'calcada': 0x0000, 'ponte': 0x0000, 'alta': 0x0002, 'agua': 0x0015, 'arvore': 0x8000, 'vinha': 0x8000}
perm = [[V[T[y][x]] for x in range(W)] for y in range(32)]
ocupado = set()
for y_ in (11, 12): perm[y_][63] = 0x066c; perm[y_][0] = 0x066d                # portas das casas de passagem da Rota 7 (a leste) e da Rota 8 (a oeste)
for nome, g in GRUPOS.items():
    x0, y0, x1, y1 = g['col']; dx, dy = g['d']
    for y in range(y0, y1 + 1):
        for x in range(x0, x1 + 1):
            v = po(x, y)
            if v & 0x8000 or (v & 0xFF) in (0x69, 0x6d, 0x65):
                nx, ny = x + dx, y + dy
                assert T[ny][nx] == 'erva' or (nome == 'placa' and T[ny][nx] == 'calcada'), ('predio em cima de', T[ny][nx], nome, nx, ny)
                perm[ny][nx] = 0x8000 if g.get('sem_porta') else v; ocupado.add((nx, ny))

for x in range(CAPELA[0], CAPELA[0] + 5):
    for y in range(CAPELA[1], CAPELA[1] + 5): perm[y][x] = 0x8000
for x in (0, 1):
    for y in (0, 1): perm[CHAFARIZ[1] + y][CHAFARIZ[0] + x] = 0x8000
# O telhado do laboratorio tapa pouco mais de tres linhas a norte dele: a rua passa mais acima e as tres linhas atras do predio (x 35 a 42) ficam fechadas, para ninguem andar escondido.
for y in (14, 15, 16):
    for x in range(35, 43): perm[y][x] = 0x8000; T[y][x] = 'vinha'      # quintal com vinha atras do laboratorio: o que esta fechado ve-se fechado
for a_, b_, m_ in PORTOES:
    for x in range(a_, b_ + 1): perm[10][x] = perm[13][x] = 0x8000
    perm[12][m_] = 0x8000
for x, y in [(32, 17), (32, 18), (32, 19), (32, 20), (33, 17)]: perm[y][x] = 0      # relva limpa ao lado do laboratorio (ferramentas/fechados.py)
for x in list(range(0, 17)) + list(range(30, 64)):
    if T[27][x] == 'erva': perm[27][x] = 0x8000                              # debaixo das copas
G.SEM_MARGEM |= set((x, CAIS[1]) for x in range(CAIS[0], CAIS[2] + 1))      # o cais e de granito: sem margem de terra por tras
# ---------- chao, por bloco ----------
cel = lambda t: [(x, y) for y in range(32) for x in range(W) if T[y][x] == t]
agua = cel('agua') + cel('ponte'); rua = cel('calcada') + cel('ponte')
molde = mapas[28]
mp0 = 16 + (4 + struct.unpack_from('<H', molde, 18)[0] if struct.unpack_from('<H', molde, 16)[0] == 0x1234 else 0)
a_, b_, c_, _ = struct.unpack_from('<4I', molde, 0); molde_mdl = G.religar(molde[mp0 + a_ + b_: mp0 + a_ + b_ + c_])
novos = []; infos = []; sem_peca = []
def franja_da_terra(xo):
    """remate da terra batida: uma franja por cima da erva vizinha, 1 texel dentro da terra (igual a Guimaraes)."""
    q = []; UVF = {(0, -1): 'NW NE SE SW', (1, 0): 'NE SE SW NW', (0, 1): 'SE SW NW NE', (-1, 0): 'SW NW NE SE'}; D16 = 1 / 16
    for y in range(32):
        for x in range(xo, xo + 32):
            if T[y][x] not in ('erva', 'alta', 'arvore', 'vinha'): continue
            k = 0
            for (dx, dy), ordem in UVF.items():
                nx, ny = x + dx, y + dy
                if not (0 <= nx < W and 0 <= ny < 32) or T[ny][nx] != 'calcada': continue
                ax, ay = x - xo + dx * D16, y + dy * D16
                cant = {'NW': (ax, ay), 'NE': (ax + 1, ay), 'SE': (ax + 1, ay + 1), 'SW': (ax, ay + 1)}; uvs = [(0, 0), (256, 0), (256, 244), (0, 244)]
                vs = [(int(G.mx(cant[c][0])), 1024 + 56 + 16 * k, int(G.mx(cant[c][1])), u, w) for c, (u, w) in zip(ordem.split(), uvs)]
                q.append((G.N_CIMA, G.orientar(vs, (0, 1, 0)))); k += 1
    return q
for b in range(NB):
    xo = 32 * b; loc = lambda cs: [(x - xo, y) for x, y in cs if xo <= x < xo + 32]
    borda, usados, sem = [], set(), []          # ruas de terra batida (pedido do dono): sem rebordo de calcada; a terra leva franja para a erva
    copas, chao_arv = arvores(loc(ARV))
    erva = [c for c in cel('erva') if c not in usados]
    guardas = []
    for p in PONTES:
        if xo <= p['x0'] < xo + 32: guardas += G.guardas(p['x0'] - xo, p['x1'] - xo, p['y0'], p['y1'], ao_longo=p['ao_longo'])
    mat = {
        'grass01': chao(loc(erva + cel('alta'))),
        'cliff01': chao(loc(cel('calcada'))), 'road01_sub': franja_da_terra(xo),
        'wall01_d': chao(loc(cel('ponte')), y=1088), 'wall01_g': guardas,      # pontes de granito (as texturas de ponte passaram a porta e janela)
        'slope': [(G.N_CIMA, [(G.mx(x), 1024, G.mx(y + 1), (x % 2) * 256, (y % 2) * 256 + 256), (G.mx(x + 1), 1024, G.mx(y + 1), (x % 2) * 256 + 256, (y % 2) * 256 + 256),
                              (G.mx(x + 1), 1024, G.mx(y), (x % 2) * 256 + 256, (y % 2) * 256), (G.mx(x), 1024, G.mx(y), (x % 2) * 256, (y % 2) * 256)]) for x, y in loc(cel('vinha'))],   # um quad por mosaico: nao depende de a textura repetir
        'sea_un': chao(loc(agua), y=448), 'sea_on': chao(loc(agua), y=512),
        'pond_line': G.margens(agua, W=W, x_off=xo),
        'tree01_re': copas, 'tree01_un': chao_arv,
    }
    ext_ = marcos(xo); regs_ = volume.tira_registos(ext_)
    for k, qs in ext_.items(): mat[k] = mat.get(k, []) + qs
    # forro por baixo do chao (frinchas) e chao escuro dentro da mata, como em Guimaraes
    forro = {}
    for y in range(32):
        for x in range(32):
            t = T[y][x + xo]
            if t not in ('agua', 'ponte'): forro.setdefault('cliff01' if t == 'calcada' else 'grass01', []).append((x, y))
    for c, cs in forro.items(): mat[c] = mat.get(c, []) + chao(cs, y=G.FUNDO)
    for k, qs in G.erva_alta(set((x - xo, y) for (x, y) in cel('alta')), lambda x, y: 0 <= x + xo < W and 0 <= y < 32 and T[y][x + xo] in ('agua', 'arvore')).items(): mat[k] = mat.get(k, []) + qs
    escuros = set()
    arv = lambda x, y: not (0 <= x < W) or (y >= 32 and (y >= 34 or T[31][x] == 'arvore')) or (y < 32 and T[y][x] == 'arvore')
    for (bx, by) in ARV:
        if not (xo <= bx < xo + 32) or not (arv(bx, by + 2) or arv(bx + 1, by + 2)): continue
        for y in (by, by + 1):
            cols = [x for x in (bx, bx + 1) if arv(x - 1, y) and arv(x + 1, y)]
            escuros.update((x - xo, y) for x in cols)
            if cols: mat['tree01_re'].append((G.N_CIMA, G.orientar([(G.mx(cols[0] - xo), 1024, G.mx(y), 316, 700), (G.mx(cols[-1] + 1 - xo), 1024, G.mx(y), 356, 700), (G.mx(cols[-1] + 1 - xo), 1024, G.mx(y + 1), 356, 740), (G.mx(cols[0] - xo), 1024, G.mx(y + 1), 316, 740)], (0, 1, 0))))
    mat['tree01_un'] = chao([c for bx, by in loc(ARV) for c in ((bx, by), (bx + 1, by), (bx, by + 1), (bx + 1, by + 1)) if c not in escuros], partir=6)
    modelo, info = G.novo_modelo(molde_mdl, mat); infos.append(info)
    perm_b = b''.join(struct.pack('<H', perm[y][x]) for y in range(32) for x in range(xo, xo + 32))
    pred = b''
    for nome, g in GRUPOS.items():
        if g['bloco'] != b: continue
        for k in g['regs']: pred += G.predio_bytes(pred_o[48 * k:48 * k + 48], g['d'][0] - xo, g['d'][1])
    pred += regs_
    novos.append(G.ficheiro_mapa(mapas[FICHEIRO[b]], perm_b, pred, modelo, G.alturas_planas(16.0)))

# ---------- blocos a sul da vila: mata nossa ----------
# A floresta de enchimento do jogo comeca logo na primeira linha e as copas tapavam as duas ultimas linhas da vila (a porta da casa do Vasco).
# Nos blocos novos a mata so comeca duas linhas abaixo onde a vila tem chao aberto. Ninguem la entra: tudo fechado.
sul = []
for b in range(NB):
    xo = 32 * b
    blocos = [(bx, by) for by in range(0, 12, 2) for bx in range(0, 32, 2) if by >= 2 or T[31][xo + bx] == 'arvore']
    copas, chao_arv = arvores(blocos); ocup = set((bx + i, by + j) for bx, by in blocos for i in (0, 1) for j in (0, 1))
    escuro = [(G.N_CIMA, G.orientar([(G.mx(bx), 1024, G.mx(by), 316, 700), (G.mx(bx + 2), 1024, G.mx(by), 356, 700), (G.mx(bx + 2), 1024, G.mx(by + 2), 356, 740), (G.mx(bx), 1024, G.mx(by + 2), 316, 740)], (0, 1, 0))) for (bx, by) in blocos if (bx, by + 2) in blocos and (bx in (0, 30) or ((bx - 2, by) in blocos and (bx + 2, by) in blocos))]
    esc = set((bx + i, by + j) for (bx, by) in blocos if (bx, by + 2) in blocos and (bx in (0, 30) or ((bx - 2, by) in blocos and (bx + 2, by) in blocos)) for i in (0, 1) for j in (0, 1))
    mat = {'grass01': chao([(x, y) for y in range(32) for x in range(32) if (x, y) not in ocup]), 'tree01_re': copas + escuro, 'tree01_un': chao([c for c in ocup if c not in esc], partir=6)}
    modelo, info = G.novo_modelo(molde_mdl, mat); infos.append(info)
    sul.append(G.ficheiro_mapa(mapas[FICHEIRO[b]], struct.pack('<H', 0x8000) * 1024, b'', modelo, G.alturas_planas(16.0)))
N_SUL = len(mapas)                                # os ficheiros novos entram no fim do arquivo de mapas: 676 e 677

# ---------- matriz: o bloco leste passa a pertencer a vila ----------
m0 = bytearray(matrizes[0]); mw, mh, nl = m0[0], m0[1], m0[4]
pc = 5 + nl + 2 * (12 * mw + 22); assert struct.unpack_from('<H', m0, pc)[0] == 31
struct.pack_into('<H', m0, pc, 60)
p_alt = 5 + nl + 2 * mw * mh; p_map = p_alt + mw * mh
def celula(cx, cy, mapa, alt):
    m0[p_alt + cy * mw + cx] = alt; struct.pack_into('<H', m0, p_map + 2 * (cy * mw + cx), mapa)
assert struct.unpack_from('<H', m0, p_map + 2 * (13 * mw + 21))[0] == 208 and struct.unpack_from('<H', m0, p_map + 2 * (11 * mw + 22))[0] == 210
celula(21, 13, N_SUL, 0); celula(22, 13, N_SUL + 1, 0)      # mata nossa a sul
celula(22, 11, 208, 2)                                      # a norte do bloco leste: floresta, como a norte do bloco oeste (era penhasco)

# ---------- eventos ----------
ev = eventos[57]; q = 0
FIXOS = {(13, 24): (28, 28), (11, 15): (27, 10), (31, 0): (62, 29), (23, 22): (25, 11)}   # (31,0): figurante guardado num canto; fica escondido debaixo das copas          # personagens com sitio escolhido a mao
CENA_CASA = ((22, 16), (21, 16), (23, 19), (23, 22))        # personagens da cena a saida de casa
def livre(x, y): return 0 <= x < W and 0 <= y < 32 and not (perm[y][x] & 0x8000) and T[y][x] != 'agua'
def perto(x, y):
    for r in range(0, 20):
        for dy in range(-r, r + 1):
            for dx in range(-r, r + 1):
                if max(abs(dx), abs(dy)) == r and livre(x + dx, y + dy): return x + dx, y + dy
def mover(gx, gy, precisa_livre=False, grupo=None):
    x, y = gx - X0G, gy - Y0G; g = grupo or grupo_de(x, y)
    if (x, y) in FIXOS: x, y = FIXOS[(x, y)]
    elif g: x, y = x + GRUPOS[g]['d'][0], y + GRUPOS[g]['d'][1]
    if precisa_livre and not livre(x, y): x, y = perto(x, y)
    return x + X0G, y + Y0G
out = bytearray(); rel = []
LER = [(33, 8, 21), (30, 10, 22), (31, 10, 22), (30, 9, 22), (31, 9, 22)] + [(x, 22, 23) for x in range(CAIS[0], CAIS[2] + 1)]
n = struct.unpack_from('<I', ev, q)[0]; q += 4; out += struct.pack('<I', n + len(LER))
for i in range(n):                                # placas
    r = bytearray(ev[q:q + 20]); q += 20; x, y = struct.unpack_from('<ii', r, 4); nx, ny = mover(x, y); struct.pack_into('<ii', r, 4, nx, ny); out += r; rel.append(('placa', x - X0G, y - Y0G, nx - X0G, ny - Y0G))
for (x, y, guiao) in LER: out += struct.pack('<HHiiiHH', guiao, 0, X0G + x, Y0G + y, 0, 4, 0)
n = struct.unpack_from('<I', ev, q)[0]; q += 4; out += struct.pack('<I', n + 2)
for i in range(n):                                # personagens
    r = bytearray(ev[q:q + 32]); q += 32; x, y = struct.unpack_from('<HH', r, 24); lx, ly = x - X0G, y - Y0G
    na_porta = (po(lx, ly) & 0xFF) in (0x69, 0x6d) or bool(po(lx, ly) & 0x8000) or (lx, ly) in FIXOS
    nx, ny = mover(x, y, precisa_livre=not na_porta, grupo='casa' if (lx, ly) in CENA_CASA else None)
    struct.pack_into('<HH', r, 24, nx, ny); out += r; rel.append(('pessoa', lx, ly, nx - X0G, ny - Y0G))
N_GENTE = n
for k, (x, y, guiao, vira) in enumerate(((2, 11, 19, 3), (61, 11, 20, 2))):      # um por portao, na unica passagem aberta (ver PORTOES). guardas das duas estradas fechadas (SPRITE_POLICEMAN = 34)
    out += struct.pack('<14HI', 100 + k, 34, 14 + vira, 0, 165, guiao, vira, 0, 0, 0, 0, 0, X0G + x, Y0G + y, 0); rel.append(('pessoa', x, y, x, y))
n = struct.unpack_from('<I', ev, q)[0]; q += 4; out += struct.pack('<I', n + 4); N_PORTAS = n
for i in range(n):                                # portas
    r = bytearray(ev[q:q + 12]); q += 12; x, y = struct.unpack_from('<HH', r, 0); nx, ny = mover(x, y); struct.pack_into('<HH', r, 0, nx, ny); out += r; rel.append(('porta', x - X0G, y - Y0G, nx - X0G, ny - Y0G))
for y in (11, 12): out += struct.pack('<4HI', X0G + 63, Y0G + y, 392, 0, 0); rel.append(('porta', 63, y, 63, y))      # casa de passagem da Rota 7
for y in (11, 12): out += struct.pack('<4HI', X0G, Y0G + y, 378, 1, 0); rel.append(('porta', 0, y, 0, y))      # casa de passagem da Rota 8
n = struct.unpack_from('<I', ev, q)[0]; q += 4; out += struct.pack('<I', n + 1)
for i in range(n):                                # gatilhos: saida oeste na coluna 1; os do mar antigo vao para um canto fechado
    r = bytearray(ev[q:q + 16]); q += 16; x, y, w, h = struct.unpack_from('<4H', r, 2); lx, ly = x - X0G, y - Y0G
    if (lx, ly) == (4, 12): nx, ny, w, h = X0G + 1, Y0G + 9, 1, 6
    if (lx, ly) == (4, 12): guarda = bytes(r)       # o mesmo guarda vai tambem para a saida norte
    elif (lx, ly) == (28, 14): nx, ny, w, h = X0G + 62, Y0G + 0, 1, 1
    else: nx, ny = mover(x, y)
    if (lx, ly) == (4, 12): nx, ny, w, h = X0G + 0, Y0G + 0, 1, 1      # a saida oeste esta fechada: o guarda antigo fica desligado
    struct.pack_into('<4H', r, 2, nx, ny, w, h); out += r; rel.append(('gatilho', lx, ly, nx - X0G, ny - Y0G))
guarda = bytearray(guarda); struct.pack_into('<4H', guarda, 2, X0G + 26, Y0G + 2, 1, 2); out += guarda; rel.append(('gatilho novo', 26, 2, 26, 2))
assert q == len(ev)

if __name__ == '__main__':
    L = {'erva': '.', 'calcada': '#', 'ponte': '=', 'alta': '"', 'agua': '~', 'arvore': 'T', 'vinha': 'v'}
    lin = [[L[T[y][x]] for x in range(W)] for y in range(32)]
    for (x, y) in ocupado: lin[y][x] = 'D' if (perm[y][x] & 0xFF) in (0x69, 0x6d) else 'P'
    for k, x0, y0, x1, y1 in rel:
        if k == 'pessoa' and 0 <= x1 < W and 0 <= y1 < 32 and lin[y1][x1] not in 'DP': lin[y1][x1] = 'n'
    print('\n'.join(''.join(r[:32]) + '|' + ''.join(r[32:]) for r in lin))
    print('blocos:', infos, '| ficheiros', [len(f) for f in novos], '| arvores', len(ARV), '| rebordos sem peca', sem_peca)
    for r in rel: print(' ', r)
    if '--so-ver' not in sys.argv:
        mapas2 = list(mapas) + sul; eventos2 = list(eventos); matrizes2 = list(matrizes)
        for b in range(NB): mapas2[FICHEIRO[b]] = novos[b]
        eventos2[57] = bytes(out); matrizes2[0] = bytes(m0)
        open(RAIZ + '0/6/5', 'wb').write(G.narc_escrever(MAPAS, mapas2)); open(RAIZ + '0/3/2', 'wb').write(G.narc_escrever(EVENTOS, eventos2)); open(RAIZ + '0/4/1', 'wb').write(G.narc_escrever(MATRIZES, matrizes2))
        print('escrito em base/root (originais guardados em', ORIG + ')')
