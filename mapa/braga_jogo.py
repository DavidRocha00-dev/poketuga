"""Braga no jogo: 2 x 2 blocos nas celulas (19..20, 4..5), por cima da Rota 2. A planta vem de plantas/braga.py. Usado por guim_jogo.py.
Cabecalho 73 (antiga Violet), eventos 70, guioes 857, textos 556. Ginasio: cabecalho 135, eventos 131, guioes 859, textos 558. Casas: guioes 862, textos 560.
Centro 158 (eventos 153) e loja 157 (eventos 152) sao os de Violet. Texturas proprias: braga_tex.py (area 3).
Relevo: o Bom Jesus sobe 6,5 mosaicos em tres lancos; as alturas em que se anda (BDHC) tem rampas a serio."""
import struct, sys, os, math
sys.path.insert(0, '/home/claude/plantas')
import braga as PB, genmapa as G, formas
import rota1_jogo as R1
from rota2_jogo import ler
from genmapa import mx, orientar, N_CIMA
from formas import PORTA, JANELA, TELHA, TIJOLO, G as GRANITO, D as TOPO
BW, BH = PB.W, PB.H; CX, CY = 19, 4; GX, GY = CX * 32, CY * 32
CAB, CAB_GIN, CAB_LOJA, CAB_CENTRO, CAB_PASS = 73, 135, 157, 158, 103
CASAS = [159, 160, 162, 161, 376, 377]                                # cabecalhos dos interiores das seis casas (os tres ultimos eram de mapas a que ja nao se chega)
EV_CASAS = [154, 155, 156, 144, 333, 334]
PAREDES, AZUL, VIDRO, FLORES, CARRIL, VA, VB = 'slope', 'egrass_u', 'egrass', 'cliff01', 'egrass_v', 'egrass_ri', 'egrass_ro'
CAL, SALMAO, CREME, SILHAR = 0, 1, 2, 3
JN, SINO, ROSA, ARCO = (VA, 0, 0), (VA, 1, 0), (VA, 0, 1), (VA, 1, 1); PVERM, PVERDE, PMAD, RELOGIO = (VB, 0, 0), (VB, 1, 0), (VB, 0, 1), (VB, 1, 1)
P = {q['n'] or 100 + k: q for k, q in enumerate(PB.PREDIOS)}
porta_tile = lambda q: (q['portas'][0][0], q['portas'][0][1] - 1)
LCASAS = [q for q in PB.PREDIOS if q['tipo'] in ('casa', 'azul')]
PASS_PORTAS = [(42, 63), (43, 63)]                                   # porta norte da casa de passagem: ja fica em Braga
# ---------- relevo ----------
H3, H2, H1 = 6.5, 4.5, 2.5
def nivel(x, y):
    if x < 36 or y >= 24: return 0
    if x < 46: return H3 if y < 8 else H2 if y < 14 else H1 if y < 18 else 0      # a mata por tras da Arcada tambem sobe, senao via-se o corte nas copas
    a, b, c = (9, 14, 19) if 50 <= x <= 59 else (8, 14, 20)          # aos lados, os muros caem em linhas pares para nao cortarem as arvores
    return H3 if y < a else H2 if y < b else H1 if y < c else 0
LANCOS = [(9, 13, H2, H3), (14, 18, H1, H2), (19, 24, 0, H1)]        # (z de cima, z de baixo, altura em baixo, altura em cima)
TRILHO = (8, 28)                                                     # elevador: rampa entre estas linhas, do chao ao terreiro
alt_trilho = lambda z: H3 * (TRILHO[1] - z) / (TRILHO[1] - TRILHO[0])
CORTES_X, CORTES_Z = (36, 46, 50, 60), (8, 9, 14, 18, 19, 20)
def relevar(mat, xo, yo):
    """sobe para o seu nivel tudo o que o gerador fez plano: as lajes horizontais partem-se nos muros, o resto (copas) sobe inteiro."""
    tx, tz = (lambda X: X / 1024 + 16 + xo), (lambda Z: Z / 1024 + 16 + yo); sai = {}
    for m, qs in mat.items():
        out = sai[m] = []
        for n, vs in qs:
            xs, ys, zs = [v[0] for v in vs], [v[1] for v in vs], [v[2] for v in vs]
            if max(ys) - min(ys) > 2:
                h = nivel(int(sum(xs) / 4 / 1024 + 16 + xo), int(tz(max(zs)) - .3)); out.append((n, [(v[0], v[1] + int(h * 1024)) + tuple(v[2:]) for v in vs])); continue
            X0, X1, Z0, Z1 = min(xs), max(xs), min(zs), max(zs)
            cx = [X0] + [int(mx(c - xo)) for c in CORTES_X if X0 < int(mx(c - xo)) < X1] + [X1]; cz = [Z0] + [int(mx(c - yo)) for c in CORTES_Z if Z0 < int(mx(c - yo)) < Z1] + [Z1]
            niv = {(i, j): nivel(int(tx((cx[i] + cx[i + 1]) / 2)), int(tz((cz[j] + cz[j + 1]) / 2))) for i in range(len(cx) - 1) for j in range(len(cz) - 1)}
            if len(set(niv.values())) == 1: h = int(next(iter(niv.values())) * 1024); out.append((n, [(v[0], v[1] + h) + tuple(v[2:]) for v in vs])); continue
            q = {(v[0], v[2]): v for v in vs}; a, b, c = q[(X0, Z0)], q[(X1, Z0)], q[(X0, Z1)]
            for (i, j), h in niv.items():
                def pt(X, Z): u, w = (X - X0) / (X1 - X0), (Z - Z0) / (Z1 - Z0); return (X, vs[0][1] + int(h * 1024), Z, int(round(a[3] + (b[3] - a[3]) * u + (c[3] - a[3]) * w)), int(round(a[4] + (b[4] - a[4]) * u + (c[4] - a[4]) * w)))
                out.append((n, orientar([pt(cx[i], cz[j + 1]), pt(cx[i + 1], cz[j + 1]), pt(cx[i + 1], cz[j]), pt(cx[i], cz[j])], (0, 1, 0))))
    return sai
def alturas(c, r):
    """BDHC do bloco: placas planas por nivel e tres rampas. unidades do jogo: 16 por mosaico, chao a 16."""
    if (c, r) != (1, 0): return G.alturas_planas(16.0)
    fx = lambda v: int(round(v * 4096)); xo, yo = 32 * c, 32 * r; pl = []
    plana = lambda x0, z0, x1, z1, h: pl.append((x0, z0, x1, z1, (0, 4096, 0), 16 + 16 * h, z0))
    def rampa(x0, z0, x1, z1, hb, hc):
        d = (hc - hb) / (z1 - z0); m = (1 + d * d) ** .5; pl.append((x0, z0, x1, z1, (0, int(round(4096 / m)), int(round(4096 * d / m))), 16 + 16 * hb, z1))      # (hb em z1)
    plana(32, 0, 46, 24, 0); plana(32, 24, 64, 32, 0)
    for (x0, x1, a, b, d) in ((46, 50, 8, 14, 20), (60, 64, 8, 14, 20)):
        for z0, z1, h in ((0, a, H3), (a, b, H2), (b, d, H1), (d, 24, 0)): plana(x0, z0, x1, z1, h)
    for x0, x1 in ((50, 52), (57, 60)):
        for z0, z1, h in ((0, 9, H3), (9, 14, H2), (14, 19, H1), (19, 24, 0)): plana(x0, z0, x1, z1, h)
    plana(52, 0, 57, 9, H3); plana(52, 13, 57, 14, H2); plana(52, 18, 57, 19, H1)
    for zc, zb, hb, hc in LANCOS: rampa(52, zc, 57, zb, hb, hc)
    pts, nrs, cts, placas = [], [], [], []
    idx = lambda l, v: l.index(v) if v in l else (l.append(v), len(l) - 1)[1]
    U = lambda t, o: fx((t - o - 16) * 16)
    for x0, z0, x1, z1, n, h, zref in pl:
        k = -(n[1] * h + n[2] * (zref - yo - 16) * 16)
        placas.append((idx(pts, (U(x0, xo), U(z0, yo))), idx(pts, (U(x1, xo), U(z1, yo))), idx(nrs, n), idx(cts, int(round(k)))))
    zs = sorted(set(q[3] for q in pl) | set(q[1] for q in pl if q[1] > 0)); faixas, ix = [], []; ant = 0
    for z in zs:
        l = [i for i, q in enumerate(pl) if q[1] < z and q[3] > ant]; faixas.append((U(z, yo), len(l), len(ix))); ix += l; ant = z
    return (b'BDHC' + struct.pack('<6H', len(pts), len(nrs), len(cts), len(placas), len(faixas), len(ix)) + b''.join(struct.pack('<2i', *q) for q in pts) + b''.join(struct.pack('<3i', *q) for q in nrs)
            + struct.pack('<%di' % len(cts), *cts) + b''.join(struct.pack('<4H', *q) for q in placas) + b''.join(struct.pack('<iHH', *q) for q in faixas) + struct.pack('<%dH' % len(ix), *ix))

# ---------- chao e colisoes ----------
TABULETAS = {1: (40, 60), 2: (22, 21), 3: (59, 32), 4: (3, 45), 5: (58, 24), 6: (13, 32)}            # guiao: mosaico da tabuleta de madeira
CHAFARIZ = PB.CHAFARIZ
def preparar(mapas):
    T = PB.grelha(); reserva = {}; pred = {}
    def fecha(x0, y0, x1, y1, v=0x8000):
        for y in range(y0, y1 + 1):
            for x in range(x0, x1 + 1): reserva[(x, y)] = v
    def predio(reg, dx, dy, x, y): b = (x // 32, y // 32); pred[b] = pred.get(b, b'') + G.predio_bytes(reg, dx - 32 * b[0], dy - 32 * b[1])
    p5, r5 = ler(mapas[5]); po5 = lambda x, y: struct.unpack_from('<H', p5, 2 * (y * 32 + x))[0]; reg = lambda k: r5[48 * k:48 * k + 48]
    for q in PB.PREDIOS:
        for y in range(q['y'], q['y'] + q['h']):
            for x in range(q['x'], q['x'] + q['w']):
                if x in q.get('passa', []): continue
                T[y][x] = 'erva'; reserva[(x, y)] = 0x8000
        px, py = porta_tile(q)
        if q['tipo'] in ('centro', 'loja'):
            ox, oy, ks = (20, 7, (4, 5)) if q['tipo'] == 'centro' else (11, 7, (2, 3)); reserva[(px, py)] = po5(ox, oy)
            for k in ks: predio(reg(k), px - ox, py - oy, px, py)
        elif q['tipo'] in ('casa', 'azul', 'estufa'): reserva[(px, py)] = po5(3, 15); predio(reg(7), px - 3, py - 15, px, py)
    for r in PB.ESCADA: 
        for y in range(r[1], r[3] + 1):
            for x in range(r[0], r[2] + 1): T[y][x] = 'calcada'; reserva[(x, y)] = 0x8000 if x in (52, 56) else 0      # pedra por baixo: nas juntas nao se ve relva
    for y in (9, 14, 19):                                              # ao pe de cada muro
        for x in (50, 51, 57, 58, 59): reserva[(x, y)] = 0x8000
    for y in range(9, 19):                                             # patamares calcetados de muro a muro
        for x in range(50, 60):
            if not 52 <= x <= 56 or y in (13, 18): T[y][x] = 'calcada'
    jardins = set((x, y) for r in PB.JARDINS for y in range(r[1], r[3] + 1) for x in range(r[0], r[2] + 1))
    for r in PB.JARDINS: fecha(*r)
    for (x, y) in CHAFARIZ: fecha(x, y, x + 1, y + 1)
    ENCOSTA = [(x, y) for y in range(8, 24) for x in range(46, 50)]   # encosta ao lado do escadorio: para la da guarda e da mata
    for r in PB.PEDRA: fecha(*r)
    for r in PB.FUNICULAR: fecha(*r)
    for y in range(BH):
        for x in range(BW):
            if T[y][x] in ('jardim', 'carril'): T[y][x] = 'erva'
    for (sx, sy) in TABULETAS.values(): fecha(sx, sy, sx, sy); predio(reg(0), sx - 10, sy - 12, sx, sy)
    fecha(0, 46, 1, 47); fecha(62, 30, 63, 31)                         # barreiras das estradas de Viana e de Vila Real
    pontes = set((x, y) for r in PB.PONTE for y in range(r[1], r[3] + 1) for x in range(r[0], r[2] + 1))
    for (x, y) in pontes: T[y][x] = 'agua'
    ARV = []; feito = set(); rua = lambda x, y: 0 <= x < BW and 0 <= y < BH and T[y][x] == 'calcada'
    for by in range(0, BH, 2):
        for bx in range(0, BW, 2):
            c = [(bx + i, by + j) for i in (0, 1) for j in (0, 1)]
            if any(T[y][x] != 'arvore' or (x, y) in reserva for x, y in c): continue
            if not (46 <= bx <= 49 and by < 24) and any(rua(x + dx, y + dy) for x, y in c for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1), (0, -2))): continue      # nada de copas em cima da calcada
            if by in ((8, 14, 18) if 36 <= bx < 46 else (8, 14, 20) if bx >= 46 else ()) and nivel(bx, by - 1) > nivel(bx, by): continue      # ao pe de um muro a copa ficava cortada pelo patamar de cima
            if any((x, by - k) in jardins for x in (bx, bx + 1) for k in (1, 2)): continue
            ARV.append((bx, by)); feito.update(c)
    for y in range(BH):
        for x in range(BW):
            if T[y][x] == 'arvore' and (x, y) not in feito: T[y][x] = 'erva'
    for (x, y) in ENCOSTA: reserva[(x, y)] = 0x8000
    perm = [[0x0015 if T[y][x] == 'agua' else 0 for x in range(BW)] for y in range(BH)]
    for (x, y), v in reserva.items(): perm[y][x] = v
    for (x, y) in pontes: perm[y][x] = 0
    for (x, y) in feito: perm[y][x] = 0x8000
    for (bx, by) in ARV:
        for x in (bx, bx + 1):
            for k in (1, 2):
                if by >= k and T[by - k][x] == 'erva' and perm[by - k][x] == 0: perm[by - k][x] = 0x8000
    for (x, y) in PASS_PORTAS: perm[y][x] = 0x006f
    return T, perm, ARV, pred
SEM_BORDA = set((x, y) for y in range(8, 20) for x in range(49, 61))      # a calcada dos patamares acaba num muro ou num lancil, nao na relva

# chao claro (sem folhagem escura) nas arvores que ficam a beira de um muro
CLARO = set((x, y) for x in range(36, 64) for y in ((6, 7, 12, 13, 16, 17) if x < 46 else (6, 7, 12, 13, 18, 19)))
def beira(T, col, y0):
    """linhas (do bloco vizinho) em que a orla de Braga nao tem arvore."""
    return [y for y in range(32) if T[y0 + y][col] != 'arvore' or T[min(BH - 1, y0 + y + 1)][col] != 'arvore' or T[max(0, y0 + y - 1)][col] != 'arvore']

# ---------- pecas ----------
class FB(R1.F2):
    h0 = 0
    def junta(self, mat, n, vs, fora):
        if mat in (PAREDES, AZUL, VIDRO, VA, VB) and n == (0, 0, 511): n = N_CIMA      # fachadas claras: com a luz de frente a cal ficava cinzenta
        super().junta(mat, n, vs, fora)
    def Y(self, h): return super().Y(h + self.h0)
    def parede(self, faixa, x0, x1, z, h0, h1):
        """face virada a sul numa das quatro faixas da textura de paredes (cada faixa tem um mosaico de altura)."""
        h = h1
        while h > h0 + .01:
            b = max(h0, h - 1); self.sul(PAREDES, x0, x1, z, b, h, uv=(int(x0 * 256) % 512, int(x0 * 256) % 512 + int((x1 - x0) * 256), faixa * 256 + 6, faixa * 256 + int((h - b) * 244) + 6)); h = b
    def vao(self, d, x0, x1, z, h0, h1, f=.06):
        m, i, j = d; self.sul(m, x0, x1, z + f, h0, h1, uv=(i * 256 + 2, i * 256 + 254, j * 256 + 2, j * 256 + 254))
    def bloco(self, faixa, x0, z0, x1, z1, h, base=0, topo=True):
        self.parede(faixa, x0, x1, z1, base, base + h); uv = (40, 60, faixa * 256 + 60, faixa * 256 + 80); self.lado(PAREDES, x1, z0, z1, base, base + h, True, uv=uv); self.lado(PAREDES, x0, z0, z1, base, base + h, False, uv=uv)
        if topo: self.tampo(TOPO, x0, z0, x1, z1, base + h)
    def soco(self, x0, x1, z): self.tampo(GRANITO, x0, z, x1, z + .22, .07, uv=(0, int((x1 - x0) * 256) % 2048, 0, 52))
    def urna(self, x, z, b=0):
        self.caixa(x - .17, z - .17, x + .17, z + .17, .34, base=b, topo=False); h = b + .34; k = self.Y(b + .95), self.Z(z)
        for (a, c), (d, e), n in (((-.17, .17), (.17, .17), (0, 256, 443)), ((.17, .17), (.17, -.17), (443, 256, 0)), ((-.17, -.17), (-.17, .17), (-443, 256, 0))):
            self.junta(GRANITO, n, [(self.X(x + a), self.Y(h), self.Z(z + c), 0, 60), (self.X(x + d), self.Y(h), self.Z(z + e), 60, 60), (self.X(x), k[0], k[1], 30, 0), (self.X(x), k[0], k[1], 30, 0)], (n[0], n[1], n[2]))
def casa(F, q, k):
    """casas de Braga: granito, azulejo ou cal com cunhais de granito; telha por cima."""
    x, y = q['x'], q['y']; zf = y + 4.18; t = 'azul' if q['tipo'] == 'azul' else ('cal' if k % 2 else 'pedra')
    if t == 'pedra': F.caixa(x + .05, y + 1.7, x + 3.95, zf, 1.5, topo=False)
    else:
        if t == 'azul': F.sul(AZUL, x + .05, x + 3.95, zf, 0, 1.5); F.lado(PAREDES, x + 3.95, y + 1.7, zf, 0, 1.5, True, uv=(40, 60, 830, 850)); F.lado(PAREDES, x + .05, y + 1.7, zf, 0, 1.5, False, uv=(40, 60, 830, 850))
        else: F.bloco(CAL, x + .05, y + 1.7, x + 3.95, zf, 1.5, topo=False)
        for a in (.02, 3.68): F.parede(SILHAR, x + a, x + a + .3, zf + .06, 0, 1.5)
        F.parede(SILHAR, x + .32, x + 3.68, zf + .05, 0, .2)
    F.telhado_ew(x - .05, y + 1.6, x + 4.05, zf + .1, 1.5, 2.4); F.chamine(x + (3.2 if k % 2 else .8), y + 2.6, 1.9, 2.9, l=.42)
    F.vao(JN, x + 2.4, x + 3.4, zf, .35, 1.4); F.soco(x, x + 4, zf)
def se(F, q):
    """Se de Braga: fachada de granito com galile de tres arcos, rosacea e duas torres sineiras com coruchel."""
    x, y = q['x'], q['y']; zf = y + 9
    F.caixa(x + 2.8, y + 3.4, x + 8.2, zf - .5, 3.5, topo=False); F.telhado_ns(x + 2.8, y + 3.4, x + 8.2, zf - .5, 3.5, 4.7)
    for a in (0, 8): 
        F.caixa(x + a, zf - 3, x + a + 3, zf, 4.6); F.caixa(x + a - .08, zf - 3.08, x + a + 3.08, zf + .08, .16, base=2.9); F.vao(SINO, x + a + .8, x + a + 2.2, zf, 3.1, 4.5); F.vao(JN, x + a + 1, x + a + 2, zf, 1.4, 2.5)
        F.caixa(x + a - .08, zf - 3.08, x + a + 3.08, zf + .08, .18, base=4.6); F.piramide(x + a + .6, zf - 2.4, x + a + 2.4, zf - .6, 4.78, 6.3)
        for u in (.28, 2.72):
            for w in (.28, 2.72): F.piramide(x + a + u - .24, zf - 3 + w - .24, x + a + u + .24, zf - 3 + w + .24, 4.78, 5.6)
    F.vao(ROSA, x + 4.6, x + 6.4, zf - .5, 2.0, 3.8)
    F.caixa(x + 3, zf - .5, x + 8, zf - .04, 1.9); F.vao(ARCO, x + 3.15, x + 4.45, zf - .04, .02, 1.45); F.vao(ARCO, x + 6.55, x + 7.85, zf - .04, .02, 1.45); F.vao(PVERM, x + 4.72, x + 6.28, zf - .04, 0, 1.7)
    F.soco(x, x + 11, zf); F.caixa(x + 5.42, zf - .62, x + 5.58, zf - .48, .8, base=4.7); F.caixa(x + 5.2, zf - .62, x + 5.8, zf - .48, .14, base=5.15)
def arcada(F, q):
    x, y = q['x'], q['y']; zf = y + 4.8
    F.bloco(CREME, x, y + 2, x + 11, zf, 2.6, topo=False); F.telhado_ew(x - .1, y + 1.9, x + 11.1, zf + .12, 2.6, 3.6)
    F.parede(SILHAR, x, x + 11, zf + .05, 1.42, 1.62)
    for k in range(11): F.vao(ARCO, x + k + .02, x + k + .98, zf, .02, 1.42); 
    for k in range(11):
        if not 4 <= k <= 6: F.vao(JN, x + k + .1, x + k + .9, zf, 1.66, 2.56)
    F.bloco(CREME, x + 4, zf - .4, x + 7, zf + .14, 1.5, base=1.62, topo=False); F.empena_sul(x + 3.85, x + 7.15, zf + .16, 3.12, 3.8)
    for k in (4.1, 5.05, 6.0): F.vao(JN, x + k, x + k + .9, zf + .14, 1.9, 2.95)
    F.tampo(TOPO, x + 3.9, zf - .6, x + 7.1, zf + .14, 3.12); F.soco(x, x + 11, zf)
def torre(F, q):
    x, y = q['x'], q['y']; zf = y + 5.9
    F.caixa(x + .4, zf - 4.2, x + 4.6, zf, 5.4); F.ameias(x + .4, zf - 4.2, x + 4.6, zf, 5.4, n=4, l=.55); F.vao(PMAD, x + 1.8, x + 3.2, zf, 0, 1.5)
    F.vao(JN, x + 2, x + 3, zf, 2.1, 3.2); F.vao(SINO, x + 2, x + 3, zf, 3.8, 5.0); F.caixa(x + .32, zf - 4.28, x + 4.68, zf + .08, .16, base=3.4); F.soco(x + .3, x + 4.7, zf)
def estufa(F, q):
    """ginasio: grande estufa de ferro e vidro, com a nave a meio mais alta e uma entrada de cal."""
    x, y = q['x'], q['y']; zf = y + 5.18
    def vidro(x0, x1, z0, z1, h, cum):
        F.caixa(x0, z0, x1, z1, .3); 
        F.sul(VIDRO, x0, x1, z1, .3, 1.3, uv=(0, int((x1 - x0) * 256), 262, 506))
        if h > 1.3: F.sul(VIDRO, x0, x1, z1, 1.3, h, uv=(0, int((x1 - x0) * 256), 6, int(6 + (h - 1.3) * 244)))
        F.lado(VIDRO, x1, z0, z1, .3, h, True, uv=(20, 60, 20, 60)); F.lado(VIDRO, x0, z0, z1, .3, h, False, uv=(20, 60, 20, 60))
        zm = (z0 + z1) / 2; w = int((x1 - x0) * 256)
        for a, b, c, d, n, f in ((h, z1, cum, zm, (0, 443, 256), (0, 1, 1)),): 
            F.junta(VIDRO, n, [(F.X(x0), F.Y(a), F.Z(b), 0, 250), (F.X(x1), F.Y(a), F.Z(b), w, 250), (F.X(x1), F.Y(c), F.Z(d), w, 6), (F.X(x0), F.Y(c), F.Z(d), 0, 6)], f)
        F.junta(VIDRO, (0, 443, -256), [(F.X(x0), F.Y(h), F.Z(z0), 0, 250), (F.X(x1), F.Y(h), F.Z(z0), w, 250), (F.X(x1), F.Y(cum), F.Z(zm), w, 6), (F.X(x0), F.Y(cum), F.Z(zm), 0, 6)], (0, 1, -1))
        for xx, l in ((x0, False), (x1, True)):
            F.junta(VIDRO, (511 if l else -511, 0, 0), [(F.X(xx), F.Y(h), F.Z(z0), 20, 60), (F.X(xx), F.Y(h), F.Z(z1), 60, 60), (F.X(xx), F.Y(cum), F.Z(zm), 40, 20), (F.X(xx), F.Y(cum), F.Z(zm), 40, 20)], (1 if l else -1, 0, 0))
        F.bloco(CAL, x0 - .04, zm - .07, x1 + .04, zm + .07, .14, base=cum - .04)
    vidro(x + .1, x + 3.6, y + 2.2, zf - .2, 1.7, 2.7); vidro(x + 7.4, x + 10.9, y + 2.2, zf - .2, 1.7, 2.7); vidro(x + 3.6, x + 7.4, y + 1.7, zf - .1, 2.6, 3.7)
    F.bloco(CAL, x + 4.3, zf - .7, x + 6.7, zf, 1.75); F.parede(SILHAR, x + 4.3, x + 4.55, zf + .05, 0, 1.75); F.parede(SILHAR, x + 6.45, x + 6.7, zf + .05, 0, 1.75); F.parede(SILHAR, x + 4.2, x + 6.8, zf + .08, 1.62, 1.86)
    F.soco(x, x + 11, zf)
def teatro(F, q):
    x, y = q['x'], q['y']; zf = y + 3.85
    F.bloco(SALMAO, x, y + 1.3, x + 7, zf, 2.9); F.telhado_ew(x + .2, y + 1.4, x + 6.8, zf - .65, 2.9, 3.5); F.parede(SILHAR, x, x + 7, zf + .05, 1.55, 1.72); F.parede(SILHAR, x - .08, x + 7.08, zf + .1, 2.72, 2.95)
    for a in (0, 2.05, 4.65, 6.7): F.parede(SILHAR, x + a, x + a + .3, zf + .07, 0, 2.72)
    for a in (.75, 5.25): F.vao(JN, x + a, x + a + 1, zf, .35, 1.45)
    for a in (.75, 2.42, 3.07, 3.72, 5.25): F.vao(JN, x + a + (.0 if a in (.75, 5.25) else 0), x + a + (1 if a in (.75, 5.25) else .86), zf, 1.74, 2.7)
    F.vao(PVERM, x + 2.9, x + 4.1, zf, 0, 1.42); 
    for a in (.15, 2.2, 4.8, 6.85): F.urna(x + a, zf - .15, 2.9)
    F.parede(SALMAO, x + 2.2, x + 4.8, zf - .02, 2.9, 3.4); F.empena_sul(x + 2.1, x + 4.9, zf, 3.4, 4.0); F.tampo(TOPO, x + 2.2, zf - .6, x + 4.8, zf, 3.4); F.soco(x, x + 7, zf)
def palacio(F, q):
    x, y = q['x'], q['y']; zf = y + 3.85
    F.telhado_ew(x + .2, y + 1.5, x + 6.8, zf - .35, 2.9, 3.45); F.sul(AZUL, x, x + 7, zf, 0, 2.9); F.lado(PAREDES, x + 7, y + 1.4, zf, 0, 2.9, True, uv=(40, 60, 830, 850)); F.lado(PAREDES, x, y + 1.4, zf, 0, 2.9, False, uv=(40, 60, 830, 850)); F.tampo(TOPO, x, y + 1.4, x + 7, zf, 2.9)
    F.parede(SILHAR, x - .08, x + 7.08, zf + .1, 2.7, 2.98); F.parede(SILHAR, x, x + 7, zf + .05, 0, .22)
    for a in (0, 2.3, 4.4, 6.7): F.parede(SILHAR, x + a, x + a + .3, zf + .07, 0, 2.7)
    for a in (.32, 1.3, 4.72, 5.7):
        for h in (.3, 1.55): F.vao(JN, x + a, x + a + .98, zf, h, h + 1.1)
    F.vao(PVERDE, x + 2.85, x + 4.15, zf, 0, 1.45); F.vao(JN, x + 2.95, x + 4.05, zf, 1.5, 2.65)
    for a in (.15, 1.6, 5.4, 6.85): F.urna(x + a, zf - .15, 2.9)
    F.empena_sul(x + 2.2, x + 4.8, zf + .02, 2.9, 3.7); F.soco(x, x + 7, zf)
def arco(F, q):
    """Arco da Porta Nova: passa-se por baixo; a peca de cima e baixa e estreita, para nunca esconder quem passa."""
    x, z1 = q['x'], q['y'] + 1.86; z0 = z1 - .5
    for a, b in ((0, 1.95), (4.05, 6)): F.caixa(x + a, z0, x + b, z1, 2.9)
    for a in (.1, 1.5, 4.1, 5.5): F.parede(SILHAR, x + a, x + a + .4, z1 + .08, 0, 2.9)
    for a in (.62, 4.62): F.vao(JN, x + a, x + a + .8, z1, 1.2, 2.1)
    F.caixa(x + 1.95, z0, x + 4.05, z1, .3, base=2.6)
    for s in (1, -1): a, b = (1.95, 2.4) if s == 1 else (3.6, 4.05); F.junta(GRANITO, (0, 0, 511), [(F.X(x + (a if s == 1 else b)), F.Y(2.6), F.Z(z1), 0, 0), (F.X(x + (b if s == 1 else a)), F.Y(2.6), F.Z(z1), 120, 0), (F.X(x + (a if s == 1 else b)), F.Y(2.1), F.Z(z1), 0, 120), (F.X(x + (a if s == 1 else b)), F.Y(2.1), F.Z(z1), 0, 120)], (0, 0, 1))
    F.caixa(x - .1, z0 - .05, x + 6.1, z1 + .1, .14, base=2.9); F.empena_sul(x + 1.9, x + 4.1, z1 + .06, 3.04, 3.5)
    F.caixa(x + 2.92, z1 - .16, x + 3.08, z1, .55, base=3.4); F.caixa(x + 2.76, z1 - .14, x + 3.24, z1 - .02, .13, base=3.68)
    for a in (.25, 1.7, 4.3, 5.75): F.urna(x + a, z1 - .25, 3.04)
def bomjesus(F, q):
    x, y = q['x'], q['y']; zf = y + 5.9; F.h0 = H3
    F.bloco(CAL, x + 1.9, y + 1.6, x + 7.1, zf - .3, 3.0, topo=False); F.telhado_ns(x + 1.9, y + 1.6, x + 7.1, zf - .3, 3.0, 4.0, empena=False)
    F.empena_sul(x + 1.7, x + 7.3, zf - .28, 3.1, 4.2); F.parede(SILHAR, x + 1.9, x + 7.1, zf - .22, 2.9, 3.12)
    for a in (2.2, 3.35, 5.3, 6.45): F.parede(SILHAR, x + a, x + a + .3, zf - .23, 0, 2.9)
    F.vao(PMAD, x + 3.8, x + 5.2, zf - .3, 0, 1.6); F.vao(ROSA, x + 3.95, x + 5.05, zf - .3, 1.7, 2.8)
    for a in (2.52, 5.62): F.vao(JN, x + a, x + a + .84, zf - .3, .5, 1.5); F.vao(JN, x + a, x + a + .84, zf - .3, 1.8, 2.75)
    for a in (0, 6.9):
        F.bloco(CAL, x + a, zf - 2.1, x + a + 2.1, zf, 4.3); 
        for u in (0, 1.8): F.parede(SILHAR, x + a + u, x + a + u + .3, zf + .06, 0, 4.3)
        F.vao(JN, x + a + .55, x + a + 1.55, zf, .6, 1.6); F.vao(RELOGIO, x + a + .6, x + a + 1.5, zf, 2.0, 2.85); F.parede(SILHAR, x + a - .06, x + a + 2.16, zf + .1, 2.92, 3.1); F.vao(SINO, x + a + .5, x + a + 1.6, zf, 3.14, 4.26)
        F.caixa(x + a - .1, zf - 2.2, x + a + 2.2, zf + .1, .2, base=4.3); F.caixa(x + a + .3, zf - 1.8, x + a + 1.8, zf - .3, .5, base=4.5); F.piramide(x + a + .3, zf - 1.8, x + a + 1.8, zf - .3, 5.0, 6.1)
        for u in (.15, 1.95): F.urna(x + a + u, zf - .15, 4.5)
    F.caixa(x + 4.42, zf - .5, x + 4.58, zf - .34, .9, base=4.1); F.caixa(x + 4.15, zf - .5, x + 4.85, zf - .34, .16, base=4.6)
    F.soco(x, x + 9, zf); F.h0 = 0
def escadorio(F):
    """tres lancos de escada com balaustradas de cal e granito, muros de suporte caiados e urnas."""
    for zc, zb, hb, hc in LANCOS:
        n = 2 * (zb - zc); d = (hc - hb) / n; za, xa, xb = zb, 52.5, 56.5
        for k in range(n):
            z = zb - .5 * k; h = hb + d * k + .06
            F.sul(GRANITO, xa, xb, z, h - (d if k else .1), h, uv=(0, 1024, 14, 44)); F.tampo(TOPO, xa, z - .5, xb, z, h, uv=(0, 1024, 0, 128))
        F.sul(GRANITO, xa, xb, zc, hc - d + .06, hc + .02, uv=(0, 1024, 14, 44)); F.tampo(TOPO, xa, zc - .2, xb, zc, hc + .07, uv=(0, 1024, 0, 52)); F.sul(GRANITO, xa, xb, zc, hc, hc + .07, uv=(0, 1024, 14, 30))
        for x in (52, 56):
            g, ga = .5, .62; xa_, xb_ = x + .12, x + .88; n_ = zb - zc                       # corrimao inclinado: cal dos lados, capeamento de granito
            F.parede(CAL, xa_, xb_, zb, hb, hb + ga); F.sul(GRANITO, xa_ - .05, xb_ + .05, zb + .03, hb + ga - .1, hb + ga + .02, uv=(0, 220, 14, 44))
            F.junta(TOPO, (0, 457, 228), [(F.X(xa_ - .05), F.Y(hc + ga), F.Z(zc), 0, 0), (F.X(xb_ + .05), F.Y(hc + ga), F.Z(zc), 256, 0), (F.X(xb_ + .05), F.Y(hb + ga), F.Z(zb), 256, 256 * n_), (F.X(xa_ - .05), F.Y(hb + ga), F.Z(zb), 0, 256 * n_)], (0, 1, .5))
            for xx, l in ((xa_, False), (xb_, True)): F.junta(PAREDES, (511 if l else -511, 0, 0), [(F.X(xx), F.Y(hc + ga), F.Z(zc), 40, 60), (F.X(xx), F.Y(hb + ga), F.Z(zb), 60, 60), (F.X(xx), F.Y(hb), F.Z(zb), 60, 90), (F.X(xx), F.Y(hb), F.Z(zc), 40, 90)], (1 if l else -1, 0, 0))
            F.caixa(x + .1, zb - .5, x + .9, zb + .06, ga + .3, base=hb); F.urna(x + .5, zb - .2, hb + ga + .3)
def muros_de_suporte(F, c, r):
    """faces verticais onde o terreno muda de nivel: cal com capeamento de granito no escadorio, granito aos lados."""
    if (c, r) != (1, 0): return
    for y in range(0, 24):
        x = 36
        while x < 64:
            a, b = nivel(x, y), nivel(x, y + 1); x1 = x
            while x1 < 64 and (nivel(x1, y), nivel(x1, y + 1)) == (a, b) and (50 <= x1 < 60) == (50 <= x < 60): x1 += 1
            if a > b:
                if 50 <= x < 60:
                    for u0, u1 in ((50, 52.12), (56.88, 60)):
                        F.parede(CAL, u0, u1, y + 1, b, a); F.parede(SILHAR, u0, u1, y + 1.06, b, b + .42); F.sul(GRANITO, u0, u1, y + 1.05, a - .24, a, uv=(0, 512, 14, 60))
                        for u in (u0, u1 - .3): F.parede(SILHAR, u, u + .3, y + 1.08, b, a)
                        F.caixa(u0, y + .72, u1, y + 1.06, .34, base=a)                                  # guarda
                else: F.sul(GRANITO, x, x1, y + 1, b, a); F.tampo(TOPO, x, y + .8, x1, y + 1.04, a + .07, uv=(0, (x1 - x) * 256, 0, 60)); F.sul(GRANITO, x, x1, y + 1.04, a - .1, a + .07, uv=(0, (x1 - x) * 256, 14, 44))
            x = x1
    for x in range(35, 63):
        y = 0
        while y < 24:
            a, b = nivel(x, y), nivel(x + 1, y); y1 = y
            while y1 < 24 and (nivel(x, y1), nivel(x + 1, y1)) == (a, b): y1 += 1
            if a != b: F.lado(GRANITO, x + 1, y, y1, min(a, b), max(a, b), a > b)
            y = y1
def mata_leste():
    """o bloco de mata a leste sobe com a encosta (muros de granito nas mesmas linhas)."""
    F = FB(2, 0)
    for z, b, a in ((8, H2, H3), (14, H1, H2), (20, 0, H1)):
        for x in range(64, 80, 8): F.sul(GRANITO, x, x + 8, z, b, a); F.tampo(TOPO, x, z - .2, x + 8, z + .04, a + .07, uv=(0, 2048, 0, 60)); F.sul(GRANITO, x, x + 8, z + .04, a - .1, a + .07, uv=(0, 2048, 14, 44))
    return F.q
def elevador(F):
    """elevador do Bom Jesus: carris numa rampa de alvenaria e duas cabinas de madeira, uma em cima e outra em baixo."""
    x0, x1 = 59.94, 62.04; zc, zb = TRILHO
    for z in range(zc, zb, 5):                                          # quatro tramos: um so quad de vinte mosaicos deformava a textura
        a, b = alt_trilho(z) + .08, alt_trilho(z + 5) + .08
        F.junta(CARRIL, (0, 480, 160), [(F.X(x0), F.Y(a), F.Z(z), 0, 0), (F.X(x1), F.Y(a), F.Z(z), 256, 0), (F.X(x1), F.Y(b), F.Z(z + 5), 256, 1280), (F.X(x0), F.Y(b), F.Z(z + 5), 0, 1280)], (0, 1, .3))
        for x, l in ((x0, False), (x1, True)): F.junta(GRANITO, (511 if l else -511, 0, 0), [(F.X(x), F.Y(a), F.Z(z), 40, 40), (F.X(x), F.Y(b), F.Z(z + 5), 44, 40), (F.X(x), F.Y(0), F.Z(z + 5), 44, 44), (F.X(x), F.Y(0), F.Z(z), 40, 44)], (1 if l else -1, 0, 0))
    F.junta(CARRIL, (0, 511, 0), [(F.X(x0), F.Y(H3 + .08), F.Z(6), 0, 0), (F.X(x1), F.Y(H3 + .08), F.Z(6), 256, 0), (F.X(x1), F.Y(H3 + .08), F.Z(8), 256, 512), (F.X(x0), F.Y(H3 + .08), F.Z(8), 0, 512)], (0, 1, 0))
    def cabina(z, h): 
        F.h0 = h; F.caixa_de(PORTA, F.MADEIRA, 60.3, z - 1.5, 61.7, z, 1.15, base=.25, norte=True); F.caixa(60.2, z - 1.6, 61.8, z + .1, .18, base=.08); F.bloco(CREME, 60.2, z - 1.6, 61.8, z + .1, .14, base=1.4)
        for a in (60.38, 61.02): F.vao(JN, a, a + .6, z, .6, 1.3)
        F.h0 = 0
    cabina(27.6, .1); cabina(7.8, H3)
def canteiro(F, a, b, a1, b1):
    """canteiro de flores com rebordo de granito e sebe baixa nos cantos."""
    x0, z0, x1, z1 = a + .08, b + .1, a1 + .92, b1 + .94
    F.caixa(x0, z0, x1, z1, .2, topo=False); F.tampo(TOPO, x0, z0, x1, z1, .2)
    F.tampo(FLORES, x0 + .16, z0 + .16, x1 - .16, z1 - .16, .34); F.sul(FLORES, x0 + .16, x1 - .16, z1 - .16, .2, .34, uv=(0, int((x1 - x0 - .32) * 256), 0, 40))
def idolo(F, a, b):
    """Fonte do Idolo: fraga de granito lavrada, com uma figura num nicho e a agua a correr para o tanque."""
    F.caixa(a + .04, b + .1, a + 1.96, b + .9, 1.5); F.caixa(a + .2, b + .2, a + 1.3, b + .8, .3, base=1.5); F.vao(ARCO, a + 1.05, a + 1.75, b + .9, .35, 1.3)
    F.caixa(a + .4, b + .9, a + .66, b + 1.0, .75, base=.45); F.caixa(a + .44, b + .92, a + .62, b + 1.02, .2, base=1.22); F.bacia(a + .1, b + .95, a + 1.9, b + 1.9, .36, b=.16)
FEITIO = {'se': se, 'arcada': arcada, 'torre': torre, 'estufa': estufa, 'teatro': teatro, 'palacio': palacio, 'arco': arco, 'bomjesus': bomjesus}
def formas_do_bloco(c, r):
    F = FB(c, r); x0, y0 = 32 * c, 32 * r; aqui = lambda x, y: x0 <= x < x0 + 32 and y0 <= y < y0 + 32
    for q in PB.PREDIOS:
        if not aqui(q['x'], q['y']): continue
        if q['tipo'] in FEITIO: FEITIO[q['tipo']](F, q)
        elif q['tipo'] in ('casa', 'azul'): casa(F, q, LCASAS.index(q))
    for k, (x, y) in enumerate(CHAFARIZ):
        if aqui(x, y): F.h0 = nivel(x, y); F.chafariz(x, y); F.h0 = 0
    for j in PB.JARDINS:
        if aqui(j[0], j[1]): canteiro(F, *j)
    for q in PB.PEDRA:
        if aqui(q[0], q[1]): idolo(F, q[0], q[1])
    if (c, r) == (1, 0): escadorio(F); elevador(F); F.cancela(62.6, 30, 32)
    if (c, r) == (0, 1): F.cancela(1.4, 46, 48)
    muros_de_suporte(F, c, r)
    if (c, r) == (1, 0):                                               # lancil dos patamares contra a mata e contra o elevador
        for z0, z1, h in ((9, 14, H2), (14, 19, H1)):
            F.caixa(49.84, z0, 50.04, z1, .4, base=h); F.tampo(GRANITO, 59.86, z0, 60.06, z1, h + .08, uv=(0, 52, 0, 256 * (z1 - z0)))
    for (a, b, a1, b1) in PB.PONTE:
        if aqui(a, b):
            F.q.setdefault(TOPO, []).extend(G.chao([(x - x0, y - y0) for x in range(a, a1 + 1) for y in range(b, b1 + 1)], y=1088)); F.q.setdefault(GRANITO, []).extend(G.guardas(a - x0, a1 + 1 - x0, b - y0, b1 + 1 - y0, ao_longo='y', alt=470, larg=.22))
            for z0, z1 in ((b - .3, b + .1), (b1 + .9, b1 + 1.3)): F.tampo(TOPO, a, z0, a1 + 1, z1, .15, uv=(0, 1024, 0, 100)); F.sul(GRANITO, a, a1 + 1, z1, 0, .15, uv=(0, 1024, 14, 50))      # soleira por cima da margem do rio
            for x in (a, a1 + 1):
                for z in (b, b1 + 1): F.caixa(x - .2, z - .2, x + .2, z + .2, .75)
    return F.q

# ---------- eventos ----------
N, S, O, L = 0, 1, 2, 3
def eventos():
    g = lambda q: (GX + q[0], GY + q[1]); pessoa, porta, placa = R1.pessoa, R1.porta, R1.placa
    pl = [placa(k, *g(q)) for k, q in TABULETAS.items()]
    letr = {10: 'palacio', 11: 'teatro', 12: 'arcada', 13: 'torre', 14: 'se', 16: 'bomjesus'}
    for k, t in letr.items(): q = next(q for q in PB.PREDIOS if q['tipo'] == t); pl.append(placa(k, *g(porta_tile(q))))
    pl += [placa(15, *g((x, 37))) for x in (7, 8, 11, 12)]
    pl += [placa(17, *g((x + i, y + j))) for (x, y) in CHAFARIZ[:1] for i in (0, 1) for j in (0, 1)] + [placa(18, *g((x + i, y + j))) for (x, y) in CHAFARIZ[1:] for i in (0, 1) for j in (0, 1)]
    pl += [placa(19, *g((x, 48))) for x in (54, 55)]
    pe = [pessoa(0, 34, 20, *g((61, 30)), O), pessoa(1, 34, 21, *g((2, 46)), L),                       # agentes das saidas
          pessoa(2, 328, 22, *g((39, 29)), L), pessoa(3, 332, 23, *g((17, 43)), S), pessoa(4, 325, 24, *g((47, 32)), O), pessoa(5, 317, 25, *g((36, 44)), S, mov=3, rx=2, rz=0),
          pessoa(6, 341, 26, *g((15, 30)), S), pessoa(7, 319, 27, *g((18, 23)), S), pessoa(8, 346, 28, *g((51, 18)), S), pessoa(9, 331, 29, *g((51, 8)), S),
          pessoa(10, 324, 30, *g((46, 57)), O) if False else pessoa(10, 347, 30, *g((36, 54)), S), pessoa(11, 334, 31, *g((59, 29)), L) if False else pessoa(11, 334, 31, *g((62, 28)), O), pessoa(12, 334, 32, *g((59, 7)), L)]
    q_ = {q['tipo']: q for q in PB.PREDIOS}
    po = [porta(*g(PASS_PORTAS[0]), CAB_PASS, 1), porta(*g(PASS_PORTAS[1]), CAB_PASS, 1), porta(*g(porta_tile(q_['centro'])), CAB_CENTRO, 0), porta(*g(porta_tile(q_['loja'])), CAB_LOJA, 0), porta(*g(porta_tile(q_['estufa'])), CAB_GIN, 0)]
    po += [porta(*g(porta_tile(q)), CASAS[k], 0) for k, q in enumerate(LCASAS)]
    ev = {70: R1.ficheiro(pl, pe, po, []),
          131: R1.ficheiro([placa(2, 5, 44), placa(2, 9, 44)], [pessoa(0, 371, 1, 7, 3, S), pessoa(1, 319, 3000 + 50 - 1, 10, 17, L, treinador=1, vista=2), pessoa(2, 346, 3000 + 29 - 1, 13, 34, S, treinador=1, vista=3), pessoa(3, 0x149, 3, 9, 43, O)], [porta(7, 46, CAB, 4)], [])}
    GENTE = [(332, 1), (328, 2), (319, 3), (325, 4), (331, 5), (341, 6)]
    for k in range(6): ev[EV_CASAS[k]] = R1.ficheiro([], [pessoa(0, GENTE[k][0], GENTE[k][1], 5, 5, S)], [porta(4, 8, CAB, 5 + k)], [])
    return ev
def interiores(evs):
    """Centro e loja de Violet: so muda para onde dao as portas."""
    sai = {}
    for k, velha, nova in ((153, 7, 2), (152, 10, 3)):
        e = evs[k]; a = struct.pack('<2H', 73, velha); assert e.count(a) == 1; sai[k] = e.replace(a, struct.pack('<2H', 73, nova))
    return sai
def cabecalhos(arm9):
    h = lambda k: 0xF6BE0 + 24 * k; pp = lambda k, o, v: struct.pack_into('<H', arm9, h(k) + o, v); cauda = arm9[h(CAB) + 18]
    pp(CAB, 8, 471)
    celadon, viol = bytes(arm9[h(395):h(395) + 24]), bytes(arm9[h(CAB_GIN):h(CAB_GIN) + 24])      # interior do ginasio: jardim com sebes (o de Celadon), com os guioes e a gente de Braga
    if viol[4:6] != celadon[4:6]: arm9[h(CAB_GIN):h(CAB_GIN) + 6] = celadon[:6]
    pp(CAB_GIN, 8, 471)
    molde = bytes(arm9[h(160):h(160) + 24])
    for k, cab in enumerate(CASAS):
        arm9[h(cab):h(cab) + 24] = molde; pp(cab, 4, 96); pp(cab, 6, 862); pp(cab, 8, 471); pp(cab, 10, 560); pp(cab, 16, EV_CASAS[k]); arm9[h(cab) + 18] = cauda
