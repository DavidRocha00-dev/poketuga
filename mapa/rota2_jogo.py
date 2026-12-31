"""Rota 2 no jogo (Guimaraes -> Braga): 2 x 2 blocos nas celulas (19..20, 6..7). A planta vem de plantas/rota2.py. Usado por guim_jogo.py.
Cabecalho 34 (antiga Route 30). Eventos: 31 (rota), 94 e 100 (casas de passagem), 139 (termas).
Guioes: 227 rota, 231 casas de passagem, 229 termas. Textos: 375, 379, 377 (texto/rota2_texto.py)."""
import struct, sys, math
sys.path.insert(0, '/home/claude/plantas')
import rota2 as P2, genmapa as G, formas
import rota1_jogo as R1
from formas import PORTA, JANELA, TELHA, G as GRANITO, D as TOPO
RW, RH = P2.W, P2.H
CX, CY = 19, 6
GX, GY = CX * 32, CY * 32
CAB_ROTA, CAB_PASS_SUL, CAB_PASS_NORTE, CAB_TERMAS = 34, 97, 103, 143
PASS_SUL, TERMAS, PASS_NORTE = P2.PREDIOS
PLACAS = {4: (57, 52), 5: (44, 12), 6: (10, 20), 7: (48, 12)}              # guiao: mosaico da tabuleta
portas_de = lambda p: ((p['portas'][0][0], p['portas'][0][1] - 1), p['portas'][1])                   # (sul, norte), em mosaicos de porta

def ler(o):
    tp, tb = struct.unpack_from('<2I', o, 0); q = 16
    if struct.unpack_from('<H', o, 16)[0] == 0x1234: q = 20 + struct.unpack_from('<H', o, 18)[0]
    return o[q:q + tp], o[q + tp:q + tp + tb]

def preparar(mapas):
    T = P2.grelha(); reserva = {}; pred = {}
    def fecha(x0, y0, x1, y1, v=0x8000):
        for y in range(y0, y1 + 1):
            for x in range(x0, x1 + 1):
                assert T[y][x] in ('erva', 'terra'), ('fechar em cima de', T[y][x], x, y); reserva[(x, y)] = v
    def predio(reg, dx, dy, x, y):
        b = (x // 32, y // 32); pred[b] = pred.get(b, b'') + G.predio_bytes(reg, dx - 32 * b[0], dy - 32 * b[1])
    p2, r2 = ler(mapas[2]); p5, r5 = ler(mapas[5])
    for p in (PASS_SUL, PASS_NORTE):
        (sx, sy), (nx, ny) = portas_de(p); assert sy - ny == 9
        for y in range(p['y'], p['y'] + p['h']):
            for x in range(p['x'], p['x'] + p['w']): T[y][x] = 'erva'
        fecha(p['x'], p['y'], p['x'] + p['w'] - 1, p['y'] + p['h'] - 1)
        for i in (0, 1): reserva[(sx + i, sy)] = 0x066e; reserva[(nx + i, ny)] = 0x006f      # a porta norte da casa de Braga cai ja na cidade (linha -1): ver braga_jogo.py
        predio(r2[0:48], sx - 18, sy - 5, sx, sy)
    # termas: predio nosso, com a porta das casas do HeartGold (registo 7 do mapa 5, original em (3, 15))
    t = TERMAS
    for y in range(t['y'], t['y'] + t['h']):
        for x in range(t['x'], t['x'] + t['w']): T[y][x] = 'erva'
    fecha(t['x'], t['y'], t['x'] + t['w'] - 1, t['y'] + t['h'] - 1); px, py = t['portas'][0][0], t['portas'][0][1] - 1
    reserva[(px, py)] = struct.unpack_from('<H', p5, 2 * (15 * 32 + 3))[0]; predio(r5[48 * 7:48 * 8], px - 3, py - 15, px, py)
    for (x0, y0, x1, y1) in P2.TANQUES:
        for y in range(y0, y1 + 1):
            for x in range(x0, x1 + 1): T[y][x] = 'erva'
        fecha(x0, y0, x1, y1)
    for (sx, sy) in PLACAS.values(): fecha(sx, sy, sx, sy); predio(r5[0:48], sx - 10, sy - 12, sx, sy)
    for r in P2.MUROS: fecha(*r)
    for (x, y) in P2.CASTRO: fecha(x, y, x + 1, y + 1)
    for r in P2.RESSALTOS: fecha(*r, v=0x803b)
    pontes = set()
    for (x0, y0, x1, y1) in P2.PONTE:
        for y in range(y0, y1 + 1):
            for x in range(x0, x1 + 1): T[y][x] = 'agua'; pontes.add((x, y))      # por baixo do tabuleiro passa o rio
    ARV = []; feito = set()
    for by in range(0, RH, 2):
        for bx in range(0, RW, 2):
            c = [(bx + i, by + j) for i in (0, 1) for j in (0, 1)]
            if any(T[y][x] != 'arvore' for x, y in c): continue
            if any(by >= k and T[by - k][x] == 'terra' for k in (1, 2) for x in (bx, bx + 1)): continue      # as copas tapam duas linhas para norte
            ARV.append((bx, by)); feito.update(c)
    for y in range(RH):
        for x in range(RW):
            if T[y][x] == 'arvore' and (x, y) not in feito: T[y][x] = 'erva'
    perm = [[{'alta': 0x0002, 'agua': 0x0015}.get(T[y][x], 0) for x in range(RW)] for y in range(RH)]
    for (x, y), v in reserva.items():
        if y >= 0: perm[y][x] = v
    for (x, y) in pontes: perm[y][x] = 0
    for (x, y) in feito: perm[y][x] = 0x8000
    for (bx, by) in ARV:                                              # as duas linhas a norte de cada arvore ficam debaixo da copa: fecha-se, para ninguem andar escondido
        for x in (bx, bx + 1):
            for k in (1, 2):
                if by >= k and T[by - k][x] in ('erva', 'alta') and perm[by - k][x] in (0, 2): perm[by - k][x] = 0x8000
    return T, perm, ARV, pred

# ---------- formas ----------
def casa_redonda(F, x, z, k):
    """casa da Citania em ruina: anel de pedra solta com a entrada a sul e chao de terra batida."""
    cx, cz, R, r, n = x + 1, z + 1, .94, .66, 12
    ang = lambda i: math.pi / 2 + math.pi / n + 2 * math.pi * i / n                       # comeca logo a seguir a entrada (sul)
    for i in range(n - 1):
        a, b = ang(i), ang(i + 1); m = (a + b) / 2; h = (.62, .5, .74, .58, .42)[(i + k * 2) % 5]; nx, nz = math.cos(m), math.sin(m)
        P = lambda t, q: (cx + q * math.cos(t), cz + q * math.sin(t))
        (xa, za), (xb, zb), (xc, zc), (xd, zd) = P(a, R), P(b, R), P(b, r), P(a, r); v = int(h * 256)
        if nz > -.35: F.junta(GRANITO, (int(511 * nx), 0, int(511 * nz)), [(F.X(xa), F.Y(h), F.Z(za), 0, 0), (F.X(xb), F.Y(h), F.Z(zb), 128, 0), (F.X(xb), F.Y(0), F.Z(zb), 128, v), (F.X(xa), F.Y(0), F.Z(za), 0, v)], (nx, 0, nz))
        if nz < .35: F.junta(GRANITO, (int(-511 * nx), 0, int(-511 * nz)), [(F.X(xd), F.Y(h), F.Z(zd), 0, 0), (F.X(xc), F.Y(h), F.Z(zc), 90, 0), (F.X(xc), F.Y(0), F.Z(zc), 90, v), (F.X(xd), F.Y(0), F.Z(zd), 0, v)], (-nx, 0, -nz))
        F.junta(TOPO, (0, 511, 0), [(F.X(xa), F.Y(h), F.Z(za), 0, 0), (F.X(xb), F.Y(h), F.Z(zb), 120, 0), (F.X(xc), F.Y(h), F.Z(zc), 120, 60), (F.X(xd), F.Y(h), F.Z(zd), 0, 60)], (0, 1, 0))
        if i in (0, n - 2):                                                                  # topos do muro na entrada
            (p, q, s) = ((xa, za), (xd, zd), -1) if i == 0 else ((xb, zb), (xc, zc), 1)
            F.junta(GRANITO, (0, 0, 511), [(F.X(p[0]), F.Y(h), F.Z(p[1]), 0, 0), (F.X(q[0]), F.Y(h), F.Z(q[1]), 60, 0), (F.X(q[0]), F.Y(0), F.Z(q[1]), 60, v), (F.X(p[0]), F.Y(0), F.Z(p[1]), 0, v)], (0, 0, 1))
    for i in range(0, 6):                                                                    # chao de dentro, em fatias
        a, b, c = ang(2 * i), ang(2 * i + 1), ang(2 * i + 2)
        vs = [(cx, cz)] + [(cx + r * math.cos(t), cz + r * math.sin(t)) for t in (a, b, c)]
        F.junta('cliff01', (0, 511, 0), [(F.X(p), F.Y(.07), F.Z(q), int(p * 256) % 512, int(q * 256) % 512) for p, q in vs], (0, 1, 0))
def termas(F, x, y):
    """balneario das Taipas: corpo baixo e comprido de granito, com portico de colunas e frontao ao meio."""
    y = y + 1; F.escala(9 / 7, x, y + 4.18); zf = y + 4.18            # desenhada em 7x5 e aumentada para 9x6; a porta (2 mosaicos ao meio) mantem-se
    F.caixa(x + .05, y + 1.3, x + 6.95, zf, 1.6, topo=False); F.telhado_ew(x - .05, y + 1.2, x + 7.05, zf + .1, 1.6, 2.6)
    for a in (.45, 1.45, 4.75, 5.75): F.painel(JANELA, x + a, x + a + .8, zf, .5, 1.3)
    for a in (2.45, 4.3): F.caixa(x + a, zf + .02, x + a + .25, zf + .3, 1.6)                                    # colunas
    F.caixa(x + 2.3, zf + .02, x + 4.7, zf + .34, .22, base=1.6); F.empena_sul(x + 2.3, x + 4.7, zf + .34, 1.82, 2.5)
    F.painel(JANELA, x + 3.3, x + 3.7, zf + .34, 1.88, 2.2)
    F.chamine(x + 1.2, y + 2.6, 2.1, 3.2, l=.45); F.chamine(x + 5.8, y + 2.6, 2.1, 3.2, l=.45)
    F.tampo(GRANITO, x, zf, x + 2.3, zf + .2, .07, uv=(0, 256, 0, 52)); F.tampo(GRANITO, x + 4.7, zf, x + 7, zf + .2, .07, uv=(0, 256, 0, 52))
    if getattr(F, 'solto', False):                                       # cornija, colunas redondas, degrau, cunhais e sombra
        V = R1.volume; V.moldura(F, x + 2.25, x + 4.75, zf + .32, 1.58, 1.84, .1); [V.coluna(F, x + a, zf + .32, .13, 0, 1.58) for a in (2.58, 4.42)]; V.bloco3(F, 3, x + 2.3, x + 4.7, zf, zf + .5, 0, .08); V.porta_casa(F, x + 3.5, zf)
        for a in (.03, 6.75): V.bloco3(F, 3, x + a, x + a + .22, zf, zf + .1, 0, 1.4)
        for a in (.3, 6.7): V.moita(F, x + a, zf + .3, .24, .17, .32, n=6)
        V.sombra(F, x + .05, y + 1.3, x + 6.95, zf + .1, .22, .7)
    F.escala()
T_ = P2.grelha()
def formas_do_bloco(c, r):
    F = R1.F2(c, r); x0, y0 = 32 * c, 32 * r; aqui = lambda x, y: x0 <= x < x0 + 32 and y0 <= y < y0 + 32
    for (a, b, a1, b1) in P2.MUROS:
        for x in range(a, a1 + 1):
            if aqui(x, b): R1.muro(F, x, b, x + 1, b + 1)
    for (a, b, a1, b1) in P2.RESSALTOS:
        a, a1 = max(a, x0), min(a1, x0 + 31)
        if y0 <= b < y0 + 32 and a <= a1: R1.socalco(F, a, a1 + 1, b)
    for k, q in enumerate(P2.CASTRO):
        if aqui(*q):
            with R1.volume.Solto(F, 'castro', q[0] + 1, q[1] + 1, 'castro %d' % (k % 2)): casa_redonda(F, *q, k % 2 if R1.volume.LIGA else k); R1.volume.LIGA and R1.volume.sombra(F, q[0] + .15, q[1] + .3, q[0] + 1.8, q[1] + 1.8, .08, .3)
    if aqui(TERMAS['x'], TERMAS['y']): 
        with R1.volume.Solto(F, 'termas', TERMAS['x'] + 4.5, TERMAS['y'] + 3): termas(F, TERMAS['x'], TERMAS['y'])
    for (a, b, a1, b1) in P2.TANQUES:
        if aqui(a, b): F.bacia(a + .06, b + .1, a1 + .94, b1 + .9, .4, b=.22)
    for xb, leste in ((0, True), (RW, False)):                                                # o rio acaba na mata vizinha: parede escura entre a relva e a agua (via-se o vazio)
        if (c == 0) != leste: continue
        for y in range(y0, y0 + 32):
            if T_[y][0 if leste else RW - 1] != 'agua': continue
            x = xb + (.03 if leste else -.03); vs = [(F.X(x), F.Y(.02), F.Z(y), 316, 700), (F.X(x), F.Y(.02), F.Z(y + 1), 356, 700), (F.X(x), F.Y(-.6), F.Z(y + 1), 356, 740), (F.X(x), F.Y(-.6), F.Z(y), 316, 740)]
            F.junta('tree01_re', (511 if leste else -511, 0, 0), vs, (1 if leste else -1, 0, 0))
    for (a, b, a1, b1) in P2.PONTE:
        if aqui(a, b):
            F.q.setdefault(TOPO, []).extend(G.chao([(x - x0, y - y0) for x in range(a, a1 + 1) for y in range(b, b1 + 1)], y=1088))
            F.q.setdefault(GRANITO, []).extend(G.guardas(a - x0, a1 + 1 - x0, b - y0, b1 + 1 - y0, ao_longo='y'))
    return F.q

# ---------- eventos ----------
N, S, O, L = 0, 1, 2, 3
def eventos():
    g = lambda q: (GX + q[0], GY + q[1]); pessoa, porta, placa = R1.pessoa, R1.porta, R1.placa
    pl = [placa(k, *g(q)) for k, q in PLACAS.items()] + [placa(8, *g((x + i, y + 1))) for (x, y) in P2.CASTRO for i in (0, 1)]
    pl += [placa(9, *g((x, y))) for (x0, y0, x1, y1) in P2.TANQUES for y in range(y0, y1 + 1) for x in range(x0, x1 + 1) if x in (x0, x1) or y in (y0, y1)]
    pe = [pessoa(0, 345, 3000 + 26 - 1, *g((45, 33)), S, treinador=1, vista=2),       # campista, a seguir a primeira casa de passagem
          pessoa(1, 347, 3000 + 60 - 1, *g((17, 19)), S, treinador=1, vista=2),       # pescador, junto as termas
          pessoa(2, 333, 3000 + 25 - 1, *g((28, 12)), S, treinador=1, vista=2),       # montanhista, na subida da Falperra
          pessoa(3, 87, 7001, *g((32, 7)), N, bandeira=1056, mov=0),
          pessoa(4, 87, 7002, *g((44, 50)), N, bandeira=1088, mov=0),
          pessoa(5, 87, 7003, *g((60, 13)), N, bandeira=1057, mov=0),
          pessoa(6, 41, 3, *g((41, 31)), N)]                                          # mulher a olhar para o rio, junto a ponte
    po = []
    for p, cab in ((PASS_SUL, CAB_PASS_SUL), (PASS_NORTE, CAB_PASS_NORTE)):
        for k, (x, y) in enumerate(portas_de(p)):
            if y < 0: continue                                       # essa porta pertence aos eventos de Braga
            for i in (0, 1): po.append(porta(*g((x + i, y)), cab, k))
    po.append(porta(*g((TERMAS['portas'][0][0], TERMAS['portas'][0][1] - 1)), CAB_TERMAS, 0))
    balcao = pessoa(0, 0x18a, 1, 1, 8, L, mov=17)
    return {31: R1.ficheiro(pl, pe, po, []),
            94: R1.ficheiro([], [balcao, pessoa(1, 346, 2, 7, 6, N, mov=3, rx=1, rz=1)], [porta(5, 12, CAB_ROTA, 0), porta(5, 2, CAB_ROTA, 2)], []),
            100: R1.ficheiro([], [balcao, pessoa(1, 319, 3, 7, 6, N, mov=3, rx=1, rz=1)], [porta(5, 12, CAB_ROTA, 4), porta(5, 2, 73, 0)], []),      # a norte sai-se ja em Braga
            139: R1.ficheiro([], [pessoa(0, 168, 1, 5, 5, S)], [porta(5, 9, CAB_ROTA, 6)], [])}
def cabecalhos(arm9):
    h = lambda k: 0xF6BE0 + 24 * k; pp = lambda k, o, v: struct.pack_into('<H', arm9, h(k) + o, v)
    molde_pass, molde_termas, sec = bytes(arm9[h(134):h(134) + 24]), bytes(arm9[h(233):h(233) + 24]), arm9[h(CAB_ROTA) + 18]
    pp(CAB_ROTA, 8, 471)                                                            # sem cenas automaticas da rota antiga
    for k, molde, scr, msg, ev in ((CAB_PASS_SUL, molde_pass, 231, 379, 94), (CAB_PASS_NORTE, molde_pass, 231, 379, 100), (CAB_TERMAS, molde_termas, 229, 377, 139)):
        arm9[h(k):h(k) + 24] = molde; pp(k, 6, scr); pp(k, 8, 471); pp(k, 10, msg); pp(k, 16, ev); arm9[h(k) + 18] = sec
