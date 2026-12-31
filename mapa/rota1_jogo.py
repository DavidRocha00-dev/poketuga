"""Rota 1 no jogo: 2 x 4 blocos nas celulas (21..22, 8..11). A planta vem de plantas/rota1.py. Usado por guim_jogo.py.
Eventos: 30 (rota), 130 e 98 (casas de passagem), 124 (casa da quinta). Guiao: data/scr_seq/scr_seq_00225_rota1.s."""
import struct, sys, os, math
sys.path.insert(0, '/home/claude/plantas')
import rota1 as PR, genmapa as G, formas
import volume
from formas import Forma, PORTA, JANELA, TELHA, TIJOLO, G as GRANITO, D as TOPO
RW, RH = PR.W, PR.H
GX, GY = 21 * 32, 8 * 32
CAB_ROTA, CAB_PASS_SUL, CAB_PASS_NORTE, CAB_QUINTA = 33, 134, 101, 127
V = {'alta': 0x0002, 'agua': 0x0015, 'vinha': 0x8000}

def preparar(mapas):
    T = PR.grelha(); fora = lambda x, y: not (0 <= x < RW and 0 <= y < RH)
    reserva = {}                                                      # (x, y) -> colisao
    def fecha(x0, y0, x1, y1, v=0x8000):
        for y in range(y0, y1 + 1):
            for x in range(x0, x1 + 1):
                assert T[y][x] in ('erva', 'terra'), ('fechar em cima de', T[y][x], x, y); reserva[(x, y)] = v
    pred = {}
    def predio(reg, dx, dy, x, y):                                    # dx, dy em mosaicos da rota; (x, y) = porta, para escolher o bloco
        b = (x // 32, y // 32); pred[b] = pred.get(b, b'') + G.predio_bytes(reg, dx - 32 * b[0], dy - 32 * b[1])
    def ler(n):
        o = mapas[n]; tp, tb = struct.unpack_from('<2I', o, 0); q = 16
        if struct.unpack_from('<H', o, 16)[0] == 0x1234: q = 20 + struct.unpack_from('<H', o, 18)[0]
        return o[q:q + tp], o[q + tp:q + tp + tb]
    p2, r2 = ler(2); p5, r5 = ler(5)
    portas = []
    P1, PQ, P9 = PR.PREDIOS
    for p in (P1, P9):                                                # casa de passagem: no mapa 2, porta sul em (18, 5); porta norte 9 linhas acima
        (sx, sy), (nx, ny) = p['porta_sul'], p['porta_norte']; assert sy - ny == 9
        for y in range(p['y'], p['y'] + p['h']):                      # o caminho passa por baixo do predio
            for x in range(p['x'], p['x'] + p['w']): T[y][x] = 'erva'
        fecha(p['x'], p['y'], p['x'] + p['w'] - 1, p['y'] + p['h'] - 1)
        for i in (0, 1): reserva[(sx + i, sy)] = 0x066e; reserva[(nx + i, ny)] = 0x006f; portas.append((p, i))
        predio(r2[0:48], sx - 18, sy - 5, sx, sy)
    # quinta: casa pequena do mapa 5 (registos 6 casa, 7 porta, 12 caixa do correio), porta original em (3, 15)
    qx, qy = PQ['porta_sul']; dx, dy = qx - 3, qy - 15
    for y in range(11, 16):
        for x in range(2, 7):
            v = struct.unpack_from('<H', p5, 2 * (y * 32 + x))[0]
            if v & 0x8000 or (v & 0xFF) in (0x69, 0x6d, 0x65): fecha(x + dx, y + dy, x + dx, y + dy, v)
    for k in (6, 7, 12): predio(r5[48 * k:48 * k + 48], dx, dy, qx, qy)
    PLACAS = {4: (26, 114), 5: (17, 13), 6: (47, 73)}                 # guiao: mosaico da tabuleta
    for (sx, sy) in PLACAS.values(): fecha(sx, sy, sx, sy); predio(r5[0:48], sx - 10, sy - 12, sx, sy)
    for r in PR.MUROS + PR.ESPIGUEIRO: fecha(*r)
    for (x, y) in PR.PENEDOS + PR.ALMINHAS + PR.CRUZEIRO: fecha(x, y, x, y)
    for r in PR.RESSALTOS: fecha(*r, v=0x803b)
    # arvores: blocos inteiros; junto da casa de passagem de Guimaraes os blocos ficam em colunas impares para encostarem as paredes
    ARV = []; feito = set()
    def bloco(bx, by):
        c = [(bx + i, by + j) for i in (0, 1) for j in (0, 1)]
        if any(fora(*q) or T[q[1]][q[0]] != 'arvore' or q in feito for q in c): return
        ARV.append((bx, by)); feito.update(c)
    for by in range(0, 12, 2):
        for bx in range(1, 13, 2):
            if by == 0 and bx >= 5: continue      # em frente a casa de Couros (Guimaraes) a mata comeca uma arvore abaixo, para as copas nao taparem quem sai da porta
            if (bx, by) != (11, 10): bloco(bx, by)      # encostada a casa de passagem, a arvore da ponta ficava cortada pelo chao do predio
        for bx in range(19, 31, 2):
            if (bx, by) != (19, 10): bloco(bx, by)
        for bx in range(32, RW, 2): bloco(bx, by)
    for by in range(12, RH, 2):
        for bx in range(0, RW, 2): bloco(bx, by)
    for y in range(RH):
        for x in range(RW):
            if T[y][x] == 'arvore' and (x, y) not in feito: T[y][x] = 'erva'; reserva[(x, y)] = 0x8000
    perm = [[V.get(T[y][x], 0) for x in range(RW)] for y in range(RH)]
    for (x, y), v in reserva.items(): perm[y][x] = v
    for (bx, by) in ARV:
        for i in (0, 1):
            for j in (0, 1): perm[by + j][bx + i] = 0x8000
    for x, y in [(x, y) for x in (11, 12, 19, 20) for y in (10, 11)]: perm[y][x] = 0
    for (bx, by) in ARV:                          # as duas linhas a norte de cada arvore ficam debaixo da copa
        for x in (bx, bx + 1):
            for k in (1, 2):
                if by >= k and T[by - k][x] in ('erva', 'alta') and perm[by - k][x] in (0, 2): perm[by - k][x] = 0x8000
    for x in range(55, 62): perm[70][x] = 0      # a bordadura da vinha e relva limpa: anda-se
    return T, perm, ARV, pred, PLACAS

class F2(Forma):
    def __init__(self, c, r): super().__init__(32 * r); self.xo = 32 * c
    def X(self, x): return super().X(x - self.xo)      # Forma.X volta a somar xo (precisa da coordenada da planta para a escala)

def muro(F, x0, z0, x1, z1):
    """muro de pedra solta, baixo, com capeamento e pedras de altura desigual."""
    if x1 - x0 >= z1 - z0:
        n = int(x1 - x0)
        for i in range(n): F.caixa(x0 + i, z0 + .3, x0 + i + 1, z0 + .72, (.42, .5, .46)[(i + int(x0)) % 3])
    else:
        for i in range(int(z1 - z0)): F.caixa(x0 + .29, z0 + i, x0 + .71, z0 + i + 1, (.42, .5, .46)[(i + int(z0)) % 3])
def socalco(F, x0, x1, z):
    """ressalto: a erva sobe um pouco de norte para sul e acaba num muro de suporte em granito; salta-se para sul."""
    h = .42
    for x in range(x0, x1):
        vs = [(F.X(x), F.Y(.02), F.Z(z + .05), 0, 0), (F.X(x + 1), F.Y(.02), F.Z(z + .05), 256, 0), (F.X(x + 1), F.Y(h), F.Z(z + .62), 256, 146), (F.X(x), F.Y(h), F.Z(z + .62), 0, 146)]
        F.junta('grass01', (0, 511, 0), vs, (0, 1, 0))
        F.tampo(TOPO, x, z + .6, x + 1, z + .8, h + .02, uv=(0, 256, 0, 52)); F.sul(GRANITO, x, x + 1, z + .8, 0, h + .02)
def espigueiro(F, x0, z0):
    """espigueiro minhoto: celeiro estreito e comprido sobre pes de granito, com ripas de madeira, telhado de telha e cruz."""
    x1, zs, zn = x0 + 5, z0 + 1.85, z0 + .75
    for i in range(4):
        a = x0 + .12 + i * 1.45
        F.caixa(a, zn + .1, a + .3, zs - .1, .55); F.caixa(a - .1, zn - .02, a + .4, zs + .02, .1, base=.55)              # pes e mos (contra os ratos)
    F.caixa(x0, zn, x1, zs, .16, base=.65)
    for i in range(5): F.sul(PORTA, x0 + i, x0 + i + 1, zs, .81, 1.55, uv=(56, 184, 72, 216))
    F.lado(GRANITO, x1, zn, zs, .81, 1.55, True); F.lado(GRANITO, x0, zn, zs, .81, 1.55, False)
    for i in range(6): a = min(x0 + i, x1 - .14); F.caixa(a, zs - .02, a + .14, zs + .05, .74, base=.81, topo=False)        # prumos de granito
    F.telhado_ew(x0 - .12, zn - .12, x1 + .12, zs + .12, 1.55, 2.1)
    if getattr(F, 'solto', False):                                       # ripas salientes, com frestas escuras entre elas, e cruzes nas empenas
        import volume as V; m = [(60, 80), (90, 80), (90, 200), (60, 200)]
        V.f(F, V.DEN, [(x0 + .14, 1.52, zs + .015), (x1 - .14, 1.52, zs + .015), (x1 - .14, .84, zs + .015), (x0 + .14, .84, zs + .015)], [(0, 0), (120, 0), (120, 120), (0, 120)], (0, 1, 0), (0, 0, 1))
        for i in range(5):
            for k in range(5): a = x0 + i + .19 + k * .155; V.f(F, PORTA, [(a, 1.52, zs + .05), (a + .1, 1.52, zs + .05), (a + .1, .84, zs + .05), (a, .84, zs + .05)], m, V.LUZ, (0, 0, 1))
            F.caixa_de(PORTA, F.MADEIRA, x0 + i + .14, zs, x0 + i + 1, zs + .08, .07, base=1.14)
        for a in (x0 + .12, x1 - .12): F.caixa(a - .05, z0 + 1.25, a + .05, z0 + 1.35, .42, base=2.1); F.caixa(a - .15, z0 + 1.25, a + .15, z0 + 1.35, .09, base=2.32)
        V.sombra(F, x0, zn, x1, zs - .14, .24, .5)
def alminhas(F, x, z):
    """alminhas: nicho de granito a beira do caminho, com painel e cruz."""
    F.caixa(x + .1, z + .35, x + .9, z + .95, .3); F.caixa(x + .18, z + .45, x + .82, z + .85, 1.0, base=.3); F.painel(JANELA, x + .3, x + .7, z + .85, .5, 1.1)
    F.empena_sul(x + .12, x + .88, z + .87, 1.3, 1.62); F.caixa(x + .45, z + .6, x + .55, z + .7, .4, base=1.45); F.caixa(x + .32, z + .6, x + .68, z + .7, .1, base=1.65)
def cruzeiro(F, x, z):
    F.caixa(x + .02, z + .05, x + .98, z + .98, .16); F.caixa(x + .18, z + .2, x + .82, z + .82, .16, base=.16); F.caixa(x + .4, z + .42, x + .6, z + .62, 1.5, base=.32); F.caixa(x + .16, z + .44, x + .84, z + .6, .2, base=1.35)
def cruzeiro_v(F, x, z):
    """cruzeiro com degraus redondos, fuste torneado e cruz."""
    V = volume; cx, cz = x + .5, z + .52; V.torno(F, cx, cz, [(.5, 0), (.5, .14), (.36, .14), (.36, .28), (.24, .28), (.22, .42), (.09, .5), (.075, 1.4), (.15, 1.46), (.15, 1.56)], n=8, topo=V.LAJE)
    F.caixa(cx - .07, cz - .06, cx + .07, cz + .06, .84, base=1.5); F.caixa(cx - .3, cz - .06, cx + .3, cz + .06, .15, base=1.96); V.sombra(F, cx - .45, cz - .4, cx + .45, cz + .4, .06, .35)
def penedo(F, x, z, k):
    """penedo de granito: calhau baixo de oito lados, mais largo em baixo, com o topo torto."""
    cx, cz, n = x + .5, z + .56, 8; lado = lambda i: (.94, 1.06, .9, 1.0, 1.08, .92, 1.04, .96)[(i + k * 3) % 8]
    P = lambda i, r: (cx + r * lado(i) * math.cos(2 * math.pi * i / n), cz + r * .8 * lado(i) * math.sin(2 * math.pi * i / n))
    aneis = ((.48, 0), (.43, .2), (.26, .36))
    for (r0, h0), (r1, h1) in zip(aneis, aneis[1:]):
        for i in range(n):
            m = 2 * math.pi * (i + .5) / n; nx, nz = math.cos(m), math.sin(m)
            if nz < -.6 and h0 == 0: continue
            (xa, za), (xb, zb), (xc, zc), (xd, zd) = P(i, r1), P(i + 1, r1), P(i + 1, r0), P(i, r0)
            F.junta(GRANITO if h0 == 0 else TOPO, (int(360 * nx), 360 if h0 else 120, int(360 * nz)), [(F.X(xa), F.Y(h1), F.Z(za), 20 * i, 60), (F.X(xb), F.Y(h1), F.Z(zb), 20 * i + 40, 60), (F.X(xc), F.Y(h0), F.Z(zc), 20 * i + 40, 110), (F.X(xd), F.Y(h0), F.Z(zd), 20 * i, 110)], (nx, .6, nz))
    for a in (0, 2, 4):
        vs = [P(0, .26), P(a + 1, .26), P(a + 2, .26), P(min(a + 3, 8), .26)]
        F.junta(TOPO, (0, 511, 0), [(F.X(p), F.Y(.36), F.Z(q), int((p - x) * 120), int((q - z) * 120)) for p, q in vs], (0, 1, 0))

def formas_do_bloco(c, r):
    F = F2(c, r); x0, y0 = 32 * c, 32 * r; aqui = lambda x, y: x0 <= x < x0 + 32 and y0 <= y < y0 + 32
    for (a, b, a1, b1) in PR.MUROS:
        for y in range(b, b1 + 1):
            for x in range(a, a1 + 1):
                if aqui(x, y): muro(F, x, y, x + 1, y + (1 if b1 == b else 1)) if b1 == b else F.caixa(x + .29, y, x + .71, y + 1, (.42, .5, .46)[y % 3])
    for (a, b, a1, b1) in PR.RESSALTOS:
        if aqui(a, b): socalco(F, a, a1 + 1, b)
    for (a, b, a1, b1) in PR.ESPIGUEIRO:
        if aqui(a, b):
            with volume.Solto(F, 'espigueiro', a + 2.5, b + 1): espigueiro(F, a, b)
    for q in PR.ALMINHAS:
        if aqui(*q):
            with volume.Solto(F, 'alminhas', q[0] + .5, q[1] + .5): alminhas(F, *q); volume.LIGA and volume.sombra(F, q[0] + .1, q[1] + .35, q[0] + .9, q[1] + .95, .08, .25)
    for q in PR.CRUZEIRO:
        if aqui(*q):
            with volume.Solto(F, 'cruzeiro', q[0] + .5, q[1] + .5): (cruzeiro_v if volume.LIGA else cruzeiro)(F, *q)
    for k, q in enumerate(PR.PENEDOS):
        if aqui(*q):
            penedo(F, *q, k)
    return F.q

# ---------- eventos ----------
def placa(guiao, x, y): return struct.pack('<HHiiiHH', guiao, 0, x, y, 0, 4, 0)
def pessoa(ident, figura, guiao, x, y, virado, treinador=0, vista=0, bandeira=0, mov=None, rx=0, rz=0):
    if os.environ.get('SEM_VISTA'): vista = 0      # so para copias de teste: os treinadores nao desafiam ao passar
    return struct.pack('<14HI', ident, figura, 14 + virado if mov is None else mov, treinador, bandeira, guiao, virado, vista, 0, 0, rx, rz, x, y, 0)
def porta(x, y, destino, n): return struct.pack('<4HI', x, y, destino, n, 0)
def gatilho(guiao, x, y, w, h, var, valor): return struct.pack('<8H', guiao, x, y, w, h, 0, valor, var)
def ficheiro(placas, pessoas, portas, gatilhos):
    return b''.join(struct.pack('<I', len(l)) + b''.join(l) for l in (placas, pessoas, portas, gatilhos))
N, S, O, L = 0, 1, 2, 3
def eventos(PLACAS):
    g = lambda q: (GX + q[0], GY + q[1])
    pl = [placa(k, *g(q)) for k, q in PLACAS.items()] + [placa(8, *g(PR.ALMINHAS[0])), placa(9, *g(PR.CRUZEIRO[0])), placa(10, *g((57, 67))), placa(10, *g((58, 67)))]
    pe = [pessoa(0, 102, 0, *g((22, 99)), L, bandeira=420, mov=0), pessoa(1, 1032, 0, *g((21, 99)), L, bandeira=421, mov=0),       # amigo e o Marill dele (aparecem na cena; o sitio de origem e ja o ponto fora do ecra, senao viam-se um instante no meio do caminho)
          pessoa(2, 347, 3, *g((27, 110)), L),                                       # pescador, virado para o rio
          pessoa(3, 317, 3000 + 51 - 1, *g((18, 98)), S, treinador=1, vista=3),        # treinador 1: olha para sul, atravessa o caminho
          pessoa(4, 317, 3000 + 249 - 1, *g((37, 47)), N, treinador=1, vista=3),      # treinador 2: olha para norte
          pessoa(5, 317, 3000 + 47 - 1, *g((19, 30)), O, treinador=1, vista=4),       # treinador 3: olha para oeste
          pessoa(6, 41, 7, *g((53, 74)), O),                                          # lavrador a porta da vinha
          pessoa(7, 87, 7000, *g((5, 93)), N, bandeira=1081, mov=0),                  # pocao
          pessoa(8, 87, 7004, *g((31, 36)), N, bandeira=1058, mov=0),                 # Poke Ball
          pessoa(9, 87, 7030, *g((54, 50)), N, bandeira=1066, mov=0)]                 # Great Ball no ilheu
    P1, PQ, P9 = PR.PREDIOS; po = []
    for p, cab in ((P1, CAB_PASS_SUL), (P9, CAB_PASS_NORTE)):
        for k, (x, y) in enumerate((p['porta_sul'], p['porta_norte'])):
            for i in (0, 1): po.append(porta(*g((x + i, y)), cab, k))
    po.append(porta(*g(PQ['porta_sul']), CAB_QUINTA, 0))
    ga = [gatilho(2, *g((20, 109)), 8, 1, 0x408B, 0)]
    fora = {30: ficheiro(pl, pe, po, ga)}
    balcao = pessoa(0, 0x18a, 2, 1, 8, L, mov=17)
    fora[130] = ficheiro([], [balcao, pessoa(1, 317, 3, 7, 6, N, mov=3, rx=1, rz=1)], [porta(5, 12, CAB_ROTA, 0), porta(5, 2, CAB_ROTA, 2)], [])
    fora[98] = ficheiro([], [balcao, pessoa(1, 0x149, 4, 6, 7, S, mov=15)], [porta(5, 12, CAB_ROTA, 4), porta(5, 2, CAB_ROTA, 6)], [])
    fora[124] = ficheiro([], [pessoa(0, 331, 1, 5, 5, S)], [porta(4, 8, CAB_ROTA, 8)], [])
    return fora
def cabecalhos(arm9):
    """tabela de cabecalhos no programa do jogo (0xF6BE0, 24 bytes): a 2.a casa de passagem usa os guioes e textos da 1.a; as tres casas dizem 'Rota 1'."""
    h = lambda k: 0xF6BE0 + 24 * k
    for k in (CAB_PASS_NORTE, CAB_QUINTA): arm9[h(k) + 18] = arm9[h(CAB_ROTA) + 18]
    for o in (6, 8, 10, 12, 14): arm9[h(CAB_PASS_NORTE) + o:h(CAB_PASS_NORTE) + o + 2] = arm9[h(CAB_PASS_SUL) + o:h(CAB_PASS_SUL) + o + 2]
    struct.pack_into('<H', arm9, h(CAB_QUINTA) + 4, 96)      # interior de casa com soalho (o da casa original tinha tatami)
    struct.pack_into('<H', arm9, h(65) + 4, 96)              # casa do Ti Albano: o mesmo interior com soalho, em vez de tatami
