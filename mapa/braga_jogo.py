"""Braga no jogo: 3 x 3 blocos nas celulas (18..20, 3..5), por cima da Rota 2. A planta vem de plantas/braga.py. Usado por guim_jogo.py.
Cabecalho 73 (antiga Violet), eventos 70, guioes 857, textos 556. Ginasio: cabecalho 135, eventos 131, guioes 859, textos 558. Casas: guioes 862, textos 560.
Centro 158 (eventos 153) e loja 157 (eventos 152) sao os de Violet. Texturas proprias: braga_tex.py (area 3).
Relevo: o Bom Jesus sobe 7,5 mosaicos em tres lancos; as alturas em que se anda (BDHC) tem rampas a serio."""
import struct, sys, os, math
sys.path.insert(0, '/home/claude/plantas')
import braga as PB, genmapa as G, formas
import rota1_jogo as R1, volume as V
from rota2_jogo import ler
from genmapa import mx, orientar, N_CIMA
from formas import PORTA, JANELA, TELHA, TIJOLO, G as GRANITO, D as TOPO
BW, BH = PB.W, PB.H; CX, CY = 18, 3; GX, GY = CX * 32, CY * 32
CAB, CAB_GIN, CAB_LOJA, CAB_CENTRO, CAB_PASS = 73, 135, 157, 158, 103
CASAS = [159, 160, 162, 161, 376, 377]                                # cabecalhos dos interiores das seis casas (os tres ultimos eram de mapas a que ja nao se chega)
EV_CASAS = [154, 155, 156, 144, 333, 334]
PAREDES, AZUL, VIDRO, FLORES, CARRIL, VA, VB = 'slope', 'egrass_u', 'egrass', 'cliff01', 'egrass_v', 'egrass_ri', 'egrass_ro'
CAL, SALMAO, CREME, SILHAR = 0, 1, 2, 3
JN, SINO, ROSA, ARCO = (VA, 0, 0, 24), (VA, 32, 0, 32), (VA, 0, 32, 32), (VA, 32, 32, 24); PVERM, PVERDE, PMAD, RELOGIO, JCASA = (VB, 0, 0, 32), (VB, 32, 0, 32), (VB, 0, 32, 32), (VB, 32, 32, 16), (VB, 48, 32, 16)      # folha, canto e lado em pixeis
P = {q['n'] or 100 + k: q for k, q in enumerate(PB.PREDIOS)}
porta_tile = lambda q: (q['portas'][0][0], q['portas'][0][1] - 1)
LCASAS = [q for q in PB.PREDIOS if q['tipo'] in ('casa', 'azul')]
PORTAS_R3 = [(95, 52), (95, 53)]; CAB_PASS_R3 = 98                    # casa de passagem da Rota 3: a porta oeste e a ultima coluna de Braga
PASS_PORTAS = [(74, 95), (75, 95)]                                   # porta norte da casa de passagem: ja fica em Braga
# ---------- relevo ----------
H3, H2, H1 = 7.5, 5.0, 2.5
XR, MUROS_Z = 66, (20, 26, 32)                                       # a encosta comeca nesta coluna; muros de suporte nestas linhas (pares: nao cortam arvores)
def nivel(x, y): return 0 if x < XR or y >= 32 else H3 if y < 20 else H2 if y < 26 else H1
LANCOS = [(20, 25, H2, H3), (26, 31, H1, H2), (32, 37, 0, H1)]        # (z de cima, z de baixo, altura em baixo, altura em cima)
TRILHO = (20, 40)                                                    # elevador: rampa entre estas linhas, do chao ao terreiro
alt_trilho = lambda z: H3 * (TRILHO[1] - z) / (TRILHO[1] - TRILHO[0])
CORTES_X, CORTES_Z = (XR,), MUROS_Z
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
    if c != 2 or r > 1: return G.alturas_planas(16.0)
    fx = lambda v: int(round(v * 4096)); xo, yo = 32 * c, 32 * r; pl = []
    plana = lambda x0, z0, x1, z1, h: pl.append((x0, z0, x1, z1, (0, 4096, 0), 16 + 16 * h, z0))
    def rampa(x0, z0, x1, z1, hb, hc):
        d = (hc - hb) / (z1 - z0); m = (1 + d * d) ** .5; pl.append((x0, z0, x1, z1, (0, int(round(4096 / m)), int(round(4096 * d / m))), 16 + 16 * hb, z1))      # (hb em z1)
    if r == 0:
        plana(64, 0, XR, 32, 0)
        for x0, x1 in ((XR, 80), (87, 96)):
            for z0, z1, h in ((0, 20, H3), (20, 26, H2), (26, 32, H1)): plana(x0, z0, x1, z1, h)
        plana(80, 0, 87, 20, H3); plana(80, 25, 87, 26, H2); plana(80, 31, 87, 32, H1)
    else: plana(64, 32, 80, 64, 0); plana(87, 32, 96, 64, 0); plana(80, 37, 87, 64, 0)
    for zc, zb, hb, hc in LANCOS:
        if yo <= zc < yo + 32: rampa(80, zc, 87, zb, hb, hc)
    pts, nrs, cts, placas = [], [], [], []
    idx = lambda l, v: l.index(v) if v in l else (l.append(v), len(l) - 1)[1]
    U = lambda t, o: fx((t - o - 16) * 16)
    for x0, z0, x1, z1, n, h, zref in pl:
        k = -(n[1] * h + n[2] * (zref - yo - 16) * 16)
        placas.append((idx(pts, (U(x0, xo), U(z0, yo))), idx(pts, (U(x1, xo), U(z1, yo))), idx(nrs, n), idx(cts, int(round(k)))))
    zs = sorted(set(q[3] for q in pl) | set(q[1] for q in pl if q[1] > yo)); faixas, ix = [], []; ant = yo
    for z in zs:
        l = [i for i, q in enumerate(pl) if q[1] < z and q[3] > ant]; faixas.append((U(z, yo), len(l), len(ix))); ix += l; ant = z
    return (b'BDHC' + struct.pack('<6H', len(pts), len(nrs), len(cts), len(placas), len(faixas), len(ix)) + b''.join(struct.pack('<2i', *q) for q in pts) + b''.join(struct.pack('<3i', *q) for q in nrs)
            + struct.pack('<%di' % len(cts), *cts) + b''.join(struct.pack('<4H', *q) for q in placas) + b''.join(struct.pack('<iHH', *q) for q in faixas) + struct.pack('<%dH' % len(ix), *ix))

# ---------- chao e colisoes ----------
TABULETAS = {1: (72, 91), 2: (38, 33), 3: (92, 54), 4: (3, 75), 5: (87, 38), 6: (19, 54)}            # guiao: mosaico da tabuleta de madeira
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
            for x in range(r[0], r[2] + 1): T[y][x] = 'calcada'; reserva[(x, y)] = 0x8000 if x in (80, 86) else 0      # pedra por baixo: nas juntas nao se ve relva
    for y in MUROS_Z:                                                  # ao pe de cada muro
        for x in (77, 78, 79, 87, 88, 89, 90): reserva[(x, y)] = 0x8000
    for y in range(20, 32):                                            # patamares calcetados de muro a muro
        for x in range(77, 91):
            if not 80 <= x <= 86 or y in (25, 31): T[y][x] = 'calcada'
    for y in (16, 17, 18):
        for x in range(77, 91): T[y][x] = 'calcada'
    jardins = set((x, y) for r in PB.JARDINS for y in range(r[1], r[3] + 1) for x in range(r[0], r[2] + 1))
    for r in PB.JARDINS: fecha(*r)
    for (x, y) in CHAFARIZ: fecha(x, y, x + 1, y + 1)
    ENCOSTA = [(x, y) for y in range(8, 32) for x in (76, 93)] + [(x, y) for y in range(8, 18) for x in range(76, 94)]      # ao lado do escadorio e por tras da igreja: para la da guarda
    for r in PB.PEDRA: fecha(*r)
    for r in PB.FUNICULAR: fecha(*r)
    for y in range(BH):
        for x in range(BW):
            if T[y][x] in ('jardim', 'carril'): T[y][x] = 'erva'
    for (sx, sy) in TABULETAS.values(): fecha(sx, sy, sx, sy); predio(reg(0), sx - 10, sy - 12, sx, sy)
    fecha(0, 76, 1, 77); # barreira da estrada de Viana
    pontes = set((x, y) for r in PB.PONTE for y in range(r[1], r[3] + 1) for x in range(r[0], r[2] + 1))
    for (x, y) in pontes: T[y][x] = 'agua'
    ARV = []; feito = set(); rua = lambda x, y: 0 <= x < BW and 0 <= y < BH and T[y][x] == 'calcada'
    for by in range(0, BH, 2):
        for bx in range(0, BW, 2):
            c = [(bx + i, by + j) for i in (0, 1) for j in (0, 1)]
            if any(T[y][x] != 'arvore' or (x, y) in reserva for x, y in c): continue
            if any(rua(x + dx, y + dy) for x, y in c for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1), (0, -2))): continue      # nada de copas em cima da calcada
            if by in MUROS_Z and bx >= XR: continue      # ao pe de um muro a copa ficava cortada pelo patamar de cima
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
    for (x, y) in PORTAS_R3: perm[y][x] = 0x066c
    return T, perm, ARV, pred
SEM_BORDA = set((x, y) for y in range(14, 33) for x in range(75, 94))      # a calcada dos patamares acaba num muro ou num lancil, nao na relva

# chao claro (sem folhagem escura) nas arvores que ficam a beira de um muro
CLARO = set((x, z - k) for x in range(XR, BW) for z in MUROS_Z for k in (1, 2))
def beira(T, col, y0):
    """linhas (do bloco vizinho) em que a orla de Braga nao tem arvore."""
    return [y for y in range(32) if T[y0 + y][col] != 'arvore' or T[min(BH - 1, y0 + y + 1)][col] != 'arvore' or T[max(0, y0 + y - 1)][col] != 'arvore']

# ---------- pecas ----------
class FB(R1.F2):
    h0 = 0
    def junta(self, mat, n, vs, fora):
        if mat in (PAREDES, AZUL, VIDRO, VA, VB) and n == (0, 0, 511): n = N_CIMA      # fachadas claras: com a luz de frente a cal ficava cinzenta
        elif mat in (PAREDES, AZUL) and n[1] == 0 and n[2] == 0: n = (256 if n[0] > 0 else -256, 443, 0)      # lados: um pouco de luz de cima, senao a cal ficava esverdeada
        if self.esc != 1 and mat == AZUL: vs = [tuple(v[:3]) + (int(v[3] * self.esc), int(v[4] * self.esc)) + tuple(v[5:]) for v in vs]
        super().junta(mat, n, vs, fora)
    def Y(self, h): return super().Y(h + self.h0 / self.esc)
    def parede(self, faixa, x0, x1, z, h0, h1):
        """face virada a sul numa das quatro faixas da textura de paredes (cada faixa tem um mosaico de altura)."""
        h = h1; e = self.esc
        while h > h0 + .01:
            b = max(h0, h - 1 / e); u = int(x0 * 256) % 512; self.sul(PAREDES, x0, x1, z, b, h, uv=(u, u + int((x1 - x0) * e * 256), faixa * 256 + 6, faixa * 256 + int((h - b) * e * 244) + 6)); h = b
    def vao(self, d, x0, x1, z, h0, h1, f=.06):
        m, i, j, l = d; self.sul(m, x0, x1, z + f / self.esc, h0, h1, uv=(i * 16 + 2, (i + l) * 16 - 2, j * 16 + 2, (j + l) * 16 - 2))
    def lado(self, mat, x, z0, z1, h0, h1, leste=True, uv=None):
        """lados com a textura da parede (e nao de cor lisa) quando sao grandes o bastante para se verem."""
        if uv is None and mat == GRANITO and (h1 - h0) * self.esc > 1.2 and (z1 - z0) * self.esc > 1: uv = (0, int((z1 - z0) * 256), 0, int((h1 - h0) * 256))
        super().lado(mat, x, z0, z1, h0, h1, leste, uv)
    def parede_lado(self, faixa, x, z0, z1, h0, h1, leste):
        h = h1; e = self.esc
        while h > h0 + .01:
            b = max(h0, h - 1 / e); self.lado(PAREDES, x, z0, z1, b, h, leste, uv=(0, int((z1 - z0) * e * 256), faixa * 256 + 6, faixa * 256 + int((h - b) * e * 244) + 6)); h = b
    def acaba_lado(self, x, z0, z1, h0, h1, leste, cornija=True):
        """cunhal de granito a frente e atras, soco e cornija num lado de um predio."""
        d = .05 if leste else -.05
        for a in (z0, z1 - .3): self.parede_lado(SILHAR, x + d, a, a + .3, h0, h1, leste)
        self.parede_lado(SILHAR, x + d * .8, z0, z1, h0, h0 + .22, leste)
        if cornija: self.parede_lado(SILHAR, x + d * 1.2, z0, z1, h1 - .22, h1, leste)
    def bloco(self, faixa, x0, z0, x1, z1, h, base=0, topo=True, acaba=False):
        self.parede(faixa, x0, x1, z1, base, base + h)
        for x, l in ((x1, True), (x0, False)):
            if h * self.esc > 1 and (z1 - z0) * self.esc > 1: self.parede_lado(faixa, x, z0, z1, base, base + h, l)
            else: self.lado(PAREDES, x, z0, z1, base, base + h, l, uv=(40, 60, faixa * 256 + 60, faixa * 256 + 80))
            if acaba: self.acaba_lado(x, z0, z1, base, base + h, l)
        if topo: self.tampo(TOPO, x0, z0, x1, z1, base + h)
    def soco(self, x0, x1, z): self.tampo(GRANITO, x0, z, x1, z + .22, .07, uv=(0, int((x1 - x0) * 256) % 2048, 0, 52))
    def urna(self, x, z, b=0):
        self.caixa(x - .17, z - .17, x + .17, z + .17, .34, base=b, topo=False); h = b + .34; k = self.Y(b + .95), self.Z(z)
        for (a, c), (d, e), n in (((-.17, .17), (.17, .17), (0, 256, 443)), ((.17, .17), (.17, -.17), (443, 256, 0)), ((-.17, -.17), (-.17, .17), (-443, 256, 0))):
            self.junta(GRANITO, n, [(self.X(x + a), self.Y(h), self.Z(z + c), 0, 60), (self.X(x + d), self.Y(h), self.Z(z + e), 60, 60), (self.X(x), k[0], k[1], 30, 0), (self.X(x), k[0], k[1], 30, 0)], (n[0], n[1], n[2]))
if (os.environ.get('BORDAS', '1') != '0'):
    import redondo; redondo.aplica_braga(FB, SILHAR, PAREDES, (PAREDES, AZUL), JN)
if V.LIGA: V.aplica_braga(FB)
def casa(F, q, k):
    """casas de Braga (mesmo volume das de Guimaraes): granito, azulejo ou cal com cunhais de granito."""
    x, y = q['x'], q['y']; t = 'azul' if q['tipo'] == 'azul' else ('cal' if k % 2 else 'pedra')
    jan = lambda x0, x1, z, h0, h1: F.vao(JCASA, x0, x1, z, h0, h1)
    def fachada(a, b, z, h):
        if t == 'azul': F.sul(AZUL, a, b, z, 0, h)
        else: F.parede(CAL, a, b, z, 0, h)
        for u in (a - .03, b - .27): F.parede(SILHAR, u, u + .3, z + .06, 0, h if os.environ.get('BORDAS', '1') == '0' else 1.78)
        F.parede(SILHAR, a + .27, b - .27, z + .05, 0, .24)
    F.casa(x, y, 'ew', None if t == 'pedra' else fachada, jan, chamine=3.9 if k % 2 else 1.1)
    if (os.environ.get('BORDAS', '1') != '0') and t != 'pedra':
        for X_, l_ in ((x + 4.95, True), (x + .05, False)): F.acaba_lado(X_, y + 1.0, y + 4.18, 0, 1.78, l_, cornija=False)      # os cunhais param por baixo do beiral
def escalado(f, w0, h0):
    """desenha com as medidas antigas (w0 x h0 mosaicos) e aumenta ate a pegada da planta nova."""
    def g(F, q):
        s = q['w'] / w0; b = q['y'] + q['h']; F.escala(s, q['x'], b); f(F, dict(q, y=b - h0)); F.escala()
    return g
def torre_se(F, x, zf):
    """uma das duas torres da Se (sao iguais: partilham o modelo)."""
    F.caixa(x, zf - 3, x + 3, zf, 4.6); F.caixa(x - .08, zf - 3.08, x + 3.08, zf + .08, .16, base=2.9); F.vao(SINO, x + .8, x + 2.2, zf, 3.1, 4.5); F.vao(JN, x + 1, x + 2, zf, 1.4, 2.5)
    F.caixa(x - .08, zf - 3.08, x + 3.08, zf + .08, .18, base=4.6); F.piramide(x + .6, zf - 2.4, x + 2.4, zf - .6, 4.78, 6.3)
    for u in (.28, 2.72):
        for w in (.28, 2.72): F.piramide(x + u - .24, zf - 3 + w - .24, x + u + .24, zf - 3 + w + .24, 4.78, 5.6)
    for h_ in (1.22, 2.62): V.moldura(F, x + .3, x + 2.7, zf - .02, h_, h_ + .16, .09)
def torre_bj(F, x, zf):
    """uma das duas torres do Bom Jesus."""
    F.bloco(CAL, x, zf - 2.1, x + 2.1, zf, 4.3, acaba=True)
    for u in (0, 1.8): F.parede(SILHAR, x + u, x + u + .3, zf + .06, 0, 4.3)
    F.vao(JN, x + .55, x + 1.55, zf, .6, 1.6); F.vao(RELOGIO, x + .6, x + 1.5, zf, 2.0, 2.85); V.moldura(F, x - .04, x + 2.14, zf + .02, 2.9, 3.1, .12); F.vao(SINO, x + .5, x + 1.6, zf, 3.14, 4.26)
    F.caixa(x - .1, zf - 2.2, x + 2.2, zf + .1, .2, base=4.3); F.caixa(x + .3, zf - 1.8, x + 1.8, zf - .3, .5, base=4.5); F.piramide(x + .3, zf - 1.8, x + 1.8, zf - .3, 5.0, 6.1)
    for u in (.15, 1.95): F.urna(x + u, zf - .15, 4.5)
    V.moldura(F, x + .1, x + 2.0, zf + .02, 1.74, 1.9, .1); V.moldura(F, x - .05, x + 2.15, zf + .04, 4.12, 4.34, .15)
def se(F, q):
    """Se de Braga: fachada de granito com galile de tres arcos, rosacea e duas torres sineiras com coruchel."""
    x, y = q['x'], q['y']; zf = y + 9
    F.caixa(x + 2.8, y + 3.4, x + 8.2, zf - .5, 3.5, topo=False); F.telhado_ns(x + 2.8, y + 3.4, x + 8.2, zf - .5, 3.5, 4.7)
    for a in (0, 8) if not getattr(F, 'solto', False) else ():
        F.caixa(x + a, zf - 3, x + a + 3, zf, 4.6); F.caixa(x + a - .08, zf - 3.08, x + a + 3.08, zf + .08, .16, base=2.9); F.vao(SINO, x + a + .8, x + a + 2.2, zf, 3.1, 4.5); F.vao(JN, x + a + 1, x + a + 2, zf, 1.4, 2.5)
        F.caixa(x + a - .08, zf - 3.08, x + a + 3.08, zf + .08, .18, base=4.6); F.piramide(x + a + .6, zf - 2.4, x + a + 2.4, zf - .6, 4.78, 6.3)
        for u in (.28, 2.72):
            for w in (.28, 2.72): F.piramide(x + a + u - .24, zf - 3 + w - .24, x + a + u + .24, zf - 3 + w + .24, 4.78, 5.6)
    F.vao(ROSA, x + 4.6, x + 6.4, zf - .5, 2.0, 3.8)
    if getattr(F, 'solto', False):                                       # cordoes de pedra nas torres, cornija e pinaculos da galile
        for u in (3.06, 4.6, 6.4, 7.94): V.bloco3(F, 3, x + u - .08, x + u + .08, zf - .1, zf + .06, 0, 1.75); F.piramide(x + u - .13, zf - .2, x + u + .13, zf + .06, 1.9, 2.4)
        V.moldura(F, x + 3, x + 8, zf - .04, 1.72, 1.92, .1); V.sombra(F, x, y + 5, x + 11, zf + .1, .25, .9)
    F.caixa(x + 3, zf - .5, x + 8, zf - .04, 1.9); F.vao(ARCO, x + 3.15, x + 4.45, zf - .04, .02, 1.45); F.vao(ARCO, x + 6.55, x + 7.85, zf - .04, .02, 1.45); F.vao(PVERM, x + 4.72, x + 6.28, zf - .04, 0, 1.7)
    F.soco(x, x + 11, zf); F.caixa(x + 5.42, zf - .62, x + 5.58, zf - .48, .8, base=4.7); F.caixa(x + 5.2, zf - .62, x + 5.8, zf - .48, .14, base=5.15)
def arcada(F, q):
    x, y = q['x'], q['y']; zf = y + 4.8
    F.bloco(CREME, x, y + 2, x + 11, zf, 2.6, topo=False, acaba=True); F.telhado_ew(x - .1, y + 1.9, x + 11.1, zf + .12, 2.6, 3.6)
    F.parede(SILHAR, x, x + 11, zf + .05, 1.42, 1.62)
    for k in range(11): F.vao(ARCO, x + k + .02, x + k + .98, zf, .02, 1.42); 
    for k in range(11):
        if not 4 <= k <= 6: F.vao(JN, x + k + .1, x + k + .9, zf, 1.66, 2.56)
    c = .14 if os.environ.get('BORDAS', '1') == '0' else .32                                   # o corpo do meio passa a frente do beiral, que ficou mais grosso
    F.bloco(CREME, x + 4, zf - .4, x + 7, zf + c, 1.5, base=1.62, topo=False); F.empena_sul(x + 3.85, x + 7.15, zf + c + .02, 3.12, 3.8)
    for k in (4.1, 5.05, 6.0): F.vao(JN, x + k, x + k + .9, zf + c, 1.9, 2.95)
    F.tampo(TOPO, x + 3.9, zf - .6, x + 7.1, zf + c, 3.12); F.soco(x, x + 11, zf)
def arcada_v(F, x, y):
    """Arcada com galeria a serio: arcos recortados, portico de colunas, varanda e janelas encastradas."""
    zf = y + 4.8; W = 11; p = .5; SP, R, TOP = .86, .355, 1.42; e = F.esc; pano, PAR = V.pano, V.PAR
    for k in range(W): V.f(F, PAR, [(x + k, .07, zf - p), (x + k + 1, .07, zf - p), (x + k + 1, .07, zf + .28), (x + k, .07, zf + .28)], [(8, 776), (8 + e * 256, 776), (8 + e * 256, 986), (8, 986)], (0, 1, 0), (0, 1, 0))
    V.f(F, PAR, [(x, .07, zf + .28), (x + W, .07, zf + .28), (x + W, 0, zf + .28), (x, 0, zf + .28)], [(0, 800), (W * e * 256, 800), (W * e * 256, 830), (0, 830)], V.MEIA, (0, 0, 1))
    pano(F, CREME, x, x + W, zf - p, .07, 1.4, V.LUZ); V.dentro(F, x + .1, x + W - .1, zf - p + .1, zf - .04, .11, 1.4)
    for k in range(W):
        u, v = ((0, 32) if k % 2 else (32, 0)) if k != 5 else (0, 0); V.f(F, V.VB, [(x + k + .2, 1.2, zf - p + .04), (x + k + .8, 1.2, zf - p + .04), (x + k + .8, .07, zf - p + .04), (x + k + .2, .07, zf - p + .04)], [(16 * u + 2, 16 * v + 2), (16 * u + 510, 16 * v + 2), (16 * u + 510, 16 * v + 510), (16 * u + 2, 16 * v + 510)], V.LUZ, (0, 0, 1))
    A = [math.pi - math.pi * i / 6 for i in range(7)]
    for k in range(W + 1):
        a, b = max(x, x + k - .145), min(x + W, x + k + .145); V.pano1(F, SILHAR, a, b, zf, 0, SP)
        if k < W: V.lado1(F, SILHAR, b, zf - .3, zf, 0, SP + .2, True)
        if k: V.lado1(F, SILHAR, a, zf - .3, zf, 0, SP + .2, False)
        V.bloco3(F, SILHAR, a - .02, b + .02, zf - .02, zf + .07, 0, .14, lados=False); V.bloco3(F, SILHAR, a - .03, b + .03, zf - .02, zf + .07, SP - .07, SP + .03, lados=False)
    for k in range(W):
        m = x + k + .5; pt = lambda r, t: (m + r * math.cos(t), SP + r * math.sin(t))
        for a, b in ((x + k, m - R), (m + R, x + k + 1)): pano(F, CREME, a, b, zf, SP, TOP)
        for i in range(6):
            (xa, ha), (xb, hb) = pt(R, A[i]), pt(R, A[i + 1]); u0 = xa * e * 256 % 512; V.f(F, PAR, [(xa, TOP, zf), (xb, TOP, zf), (xb, hb, zf), (xa, ha, zf)], [(u0, 520), (u0 + (xb - xa) * e * 256, 520), (u0 + (xb - xa) * e * 256, 520 + (TOP - hb) * e * 244), (u0, 520 + (TOP - ha) * e * 244)], V.LUZ, (0, 0, 1))
        V.anel(F, m, SP, R, R, .1, zf, .06); V.bloco3(F, SILHAR, m - .06, m + .06, zf, zf + .11, SP + R - .03, SP + R + .15)
    V.moldura(F, x - .05, x + W + .05, zf, 1.42, 1.62, .13); pano(F, CREME, x, x + 3.95, zf, 1.6, 2.66, V.LUZ, (0, -.2, .7)); pano(F, CREME, x + 7.05, x + W, zf, 1.6, 2.66, V.LUZ, (0, -.2, .7))
    for k in range(W):
        if not 4 <= k <= 6: V.vidraca(F, V.VA, (4, 8, 20, 20), x + k + .22, x + k + .78, zf, 1.84, 2.5)
    for X_, l in ((x + W, True), (x, False)): V.faixa_lado(F, CREME, X_, y + 2, zf, 0, 2.62, l); V.faixa_lado(F, SILHAR, X_ + (.05 if l else -.05), zf - .3, zf + .02, 0, 2.6, l); V.faixa_lado(F, SILHAR, X_ + (.05 if l else -.05), y + 2, zf, 1.42, 1.62, l)
    for a, b in ((x - .05, x + .18), (x + W - .18, x + W + .05)): pano(F, SILHAR, a, b, zf + .05, 1.62, 2.6)
    F.telhado_ew(x - .1, y + 1.9, x + W + .1, zf + .12, 2.68, 3.65)
    for c in (2.2, 8.8): F.chamine(x + c, y + 2.9, 3.0, 4.1, l=.42)
    zc = zf + .42; pano(F, CREME, x + 3.9, x + 7.1, zc, 1.5, 3.12)
    for m in (4.54, 5.5, 6.46): V.vidraca(F, V.VA, (4, 8, 20, 20), x + m - .24, x + m + .24, zc, 1.86, 2.6, 'frontao')
    for X_, l in ((x + 7.1, True), (x + 3.9, False)): V.faixa_lado(F, CREME, X_, zf - .9, zc, 1.5, 3.12, l)
    for c in (3.98, 5.0, 6.0, 7.02): V.coluna(F, x + c, zc - .04, .1, .07, 1.46)
    for a, b in ((x + 3.86, x + 4.08), (x + 6.92, x + 7.14)): pano(F, SILHAR, a, b, zc + .05, 1.62, 3.1)
    V.moldura(F, x + 3.84, x + 7.16, zc, 1.42, 1.62, .1); V.varanda(F, x + 4.0, x + 7.0, zc, 1.7, .36)
    V.moldura(F, x + 3.82, x + 7.18, zc, 3.0, 3.18, .14); F.empena_sul(x + 3.85, x + 7.15, zc + .02, 3.16, 3.86); F.vao(RELOGIO, x + 5.24, x + 5.76, zc + .02, 3.2, 3.72)
    F.telhado_ns(x + 3.85, y + 2.9, x + 7.15, zc - .1, 3.12, 3.86, empena=False); V.sombra(F, x, y + 2, x + W, zf + .28, .3, .9)
def torre(F, q):
    x, y = q['x'], q['y']; zf = y + 5.9
    F.caixa(x + .4, zf - 4.2, x + 4.6, zf, 5.4); F.ameias(x + .4, zf - 4.2, x + 4.6, zf, 5.4, n=4, l=.55); F.vao(PMAD, x + 1.8, x + 3.2, zf, 0, 1.5)
    F.vao(JN, x + 2, x + 3, zf, 2.1, 3.2); F.vao(SINO, x + 2, x + 3, zf, 3.8, 5.0); F.caixa(x + .32, zf - 4.28, x + 4.68, zf + .08, .16, base=3.4); F.soco(x + .3, x + 4.7, zf)
    if getattr(F, 'solto', False):                                       # matacaes por baixo das ameias, seteiras e varanda
        V.moldura(F, x + .7, x + 4.3, zf, 5.12, 5.4, .16); [V.bloco3(F, 3, x + u - .1, x + u + .1, zf, zf + .16, 4.92, 5.14) for u in (1.0, 1.6, 2.2, 2.8, 3.4, 4.0)]
        for u in (1.15, 3.85): V.seteira(F, x + u, zf, 1.0); V.seteira(F, x + u, zf, 2.3)
        V.varanda(F, x + 1.95, x + 3.05, zf, 2.12); V.sombra(F, x + .4, zf - 4.2, x + 4.6, zf + .1, .25, .9)
def estufa(F, q):
    """ginasio: grande estufa de ferro e vidro (17 mosaicos), com a nave a meio mais alta e uma entrada de cal."""
    x, y = q['x'], q['y']; zf = y + q['h'] - .82
    def vidro(x0, x1, z0, z1, h, cum):
        w = int((x1 - x0) * 256); zm = (z0 + z1) / 2; F.caixa(x0, z0, x1, z1, .3); F.sul(VIDRO, x0, x1, z1, .3, 1.3, uv=(0, w, 262, 506)); a = 1.3
        while a < h - .01: b = min(h, a + 1); F.sul(VIDRO, x0, x1, z1, a, b, uv=(0, w, 6, int(6 + (b - a) * 244))); a = b
        F.bloco(CAL, x0 - .03, z1 - .05, x1 + .03, z1 + .05, .16, base=h - .1)
        for l, X_ in ((True, x1), (False, x0)): F.lado(VIDRO, X_, z0, z1, .3, h, l, uv=(20, 60, 20, 60)); F.junta(VIDRO, (511 if l else -511, 0, 0), [(F.X(X_), F.Y(h), F.Z(z0), 20, 60), (F.X(X_), F.Y(h), F.Z(z1), 60, 60), (F.X(X_), F.Y(cum), F.Z(zm), 40, 20), (F.X(X_), F.Y(cum), F.Z(zm), 40, 20)], (1 if l else -1, 0, 0))
        if (os.environ.get('BORDAS', '1') != '0'):                                            # abobada de vidro em vez de duas aguas a direito
            m = 5; T = [math.pi / 2 * i / m for i in range(m + 1)]; pz = lambda t, s_: zm + s_ * (z1 - zm) * math.cos(t); ph = lambda t: h + (cum - h) * math.sin(t); nr = lambda t, s_: (0, math.sin(t) + .15, s_ * math.cos(t))
            for s_ in (1, -1):
                for t0, t1 in zip(T, T[1:]):
                    redondo.face(F, VIDRO, [(x0, ph(t0), pz(t0, s_)), (x1, ph(t0), pz(t0, s_)), (x1, ph(t1), pz(t1, s_)), (x0, ph(t1), pz(t1, s_))], [(0, 250 - 244 * t0 / T[-1]), (w, 250 - 244 * t0 / T[-1]), (w, 250 - 244 * t1 / T[-1]), (0, 250 - 244 * t1 / T[-1])], [nr(t0, s_)] * 2 + [nr(t1, s_)] * 2, (0, 1, s_ * .3))
                for t0, t1 in zip(T, T[1:]):
                    for X_, l_ in ((x1, 1), (x0, -1)): F.junta(VIDRO, (511 * l_, 0, 0), [(F.X(X_), F.Y(h), F.Z(zm), 40, 60), (F.X(X_), F.Y(ph(t0)), F.Z(pz(t0, s_)), 60, 60), (F.X(X_), F.Y(ph(t1)), F.Z(pz(t1, s_)), 60, 40), (F.X(X_), F.Y(ph(t1)), F.Z(pz(t1, s_)), 60, 40)], (l_, 0, 0))
        else:
            for k in range(2):
                ha, hb = h + (cum - h) * k / 2, h + (cum - h) * (k + 1) / 2; za, zb = z1 + (zm - z1) * k / 2, z1 + (zm - z1) * (k + 1) / 2
                F.junta(VIDRO, (0, 443, 256), [(F.X(x0), F.Y(ha), F.Z(za), 0, 250), (F.X(x1), F.Y(ha), F.Z(za), w, 250), (F.X(x1), F.Y(hb), F.Z(zb), w, 6), (F.X(x0), F.Y(hb), F.Z(zb), 0, 6)], (0, 1, 1))
            F.junta(VIDRO, (0, 443, -256), [(F.X(x0), F.Y(h), F.Z(z0), 0, 250), (F.X(x1), F.Y(h), F.Z(z0), w, 250), (F.X(x1), F.Y(cum), F.Z(zm), w, 6), (F.X(x0), F.Y(cum), F.Z(zm), 0, 6)], (0, 1, -1))
        F.bloco(CAL, x0 - .06, zm - .1, x1 + .06, zm + .1, .2, base=cum - .06)
    vidro(x + .1, x + 5.4, zf - 4.3, zf - .25, 2.7, 4.1); vidro(x + 11.6, x + 16.9, zf - 4.3, zf - .25, 2.7, 4.1); vidro(x + 5.4, x + 11.6, zf - 5.0, zf - .12, 4.0, 5.7)
    F.bloco(CAL, x + 6.6, zf - 1.0, x + 10.4, zf, 2.3); F.empena_sul(x + 6.5, x + 10.5, zf + .1, 2.5, 3.2)
    for a in (6.6, 7.35, 9.35, 10.1): F.parede(SILHAR, x + a, x + a + .3, zf + .06, 0, 2.3)
    F.parede(SILHAR, x + 6.5, x + 10.5, zf + .1, 2.2, 2.5); F.vao(RELOGIO, x + 8.17, x + 8.83, zf + (.34 if getattr(F, "solto", False) else .1), 2.58, 3.1)
    F.soco(x, x + 17, zf)
    if getattr(F, 'solto', False): nervuras(F, x, zf)
def nervuras(F, x, zf):
    """ferros brancos salientes, canteiros ao pe do vidro, colunas na entrada e sombra."""
    for x0, x1, z0, z1, h, cum in ((x + .1, x + 5.4, zf - 4.3, zf - .25, 2.7, 4.1), (x + 11.6, x + 16.9, zf - 4.3, zf - .25, 2.7, 4.1), (x + 5.4, x + 11.6, zf - 5.0, zf - .12, 4.0, 5.7)):
        zm = (z0 + z1) / 2; m = 4; n = int(round((x1 - x0) / 1.05)); r = .05; T_ = [math.pi / 2 * i / m for i in range(m + 1)]
        for i in range(n + 1):
            u = x0 + (x1 - x0) * i / n
            if 6.7 < u - x < 10.3 and cum < 5: continue
            V.pano1(F, CAL, u - r, u + r, z1 + .07, .3 if not 6.6 < u - x < 10.4 else 2.5, h); V.lado1(F, CAL, u + r, z1, z1 + .07, .3, h, True); V.lado1(F, CAL, u - r, z1, z1 + .07, .3, h, False)
            for t, s in zip(T_, T_[1:]):
                P = lambda k: (zm + (z1 - zm) * math.cos(k) + .05 * math.cos(k), h + (cum - h) * math.sin(k) + .07 * math.sin(k)); (za, ha), (zb, hb) = P(t), P(s); N = lambda k: (0, math.sin(k) + .4, math.cos(k))
                V.f(F, V.PAR, [(u - r, hb, zb), (u + r, hb, zb), (u + r, ha, za), (u - r, ha, za)], [(20, 20), (46, 20), (46, 60), (20, 60)], [N(s), N(s), N(t), N(t)], (0, 1, 1))
        for h_ in (1.3, h - .06): V.bloco3(F, CAL, x0, x1, z1, z1 + .09, h_ - .05, h_ + .05, lados=False)
    for a, b in ((.2, 6.3), (10.7, 16.8)):                              # floreiras corridas ao pe do vidro
        V.bloco3(F, SILHAR, x + a, x + b, zf - .12, zf + .3, 0, .26); V.filas(F, x + a + .05, x + b - .05, zf - .1, zf + .26, .22, .44, .36)
    V.bloco3(F, CAL, x + 6.4, x + 10.6, zf - .1, zf + .42, 0, .06); V.porta_casa(F, x + 8.5, zf + .02)
    for a in (6.75, 7.5, 9.5, 10.25): V.coluna(F, x + a, zf + .16, .13, .07, 2.22)
    V.moldura(F, x + 6.45, x + 10.55, zf + .2, 2.2, 2.5, .12); V.sombra(F, x, zf - 4.3, x + 17, zf + .28, .25, .9)
def teatro(F, q):
    x, y = q['x'], q['y']; zf = y + 3.85
    F.bloco(SALMAO, x, y + 1.3, x + 7, zf, 2.9, acaba=True); F.telhado_ew(x + .2, y + 1.4, x + 6.8, zf - .65, 2.9, 3.5); F.parede(SILHAR, x, x + 7, zf + .05, 1.55, 1.72); F.parede(SILHAR, x - .08, x + 7.08, zf + .1, 2.72, 2.95)
    for a in (0, 2.05, 4.65, 6.7): F.parede(SILHAR, x + a, x + a + .3, zf + .07, 0, 2.72)
    for a in (.75, 5.25): F.vao(JN, x + a, x + a + 1, zf, .35, 1.45)
    for a in (.75, 2.42, 3.07, 3.72, 5.25): F.vao(JN, x + a + (.0 if a in (.75, 5.25) else 0), x + a + (1 if a in (.75, 5.25) else .86), zf, 1.74, 2.7)
    F.vao(PVERM, x + 2.9, x + 4.1, zf, 0, 1.42); 
    for a in (.15, 2.2, 4.8, 6.85): F.urna(x + a, zf - .15, 2.9)
    F.parede(SALMAO, x + 2.2, x + 4.8, zf - .02, 2.9, 3.4); F.empena_sul(x + 2.1, x + 4.9, zf, 3.4, 4.0); F.tampo(TOPO, x + 2.2, zf - .6, x + 4.8, zf, 3.4); F.soco(x, x + 7, zf)
    if getattr(F, 'solto', False):                                       # cornija grossa, varanda corrida e alpendre de colunas
        V.moldura(F, x - .1, x + 7.1, zf + .06, 2.72, 2.98, .16); V.varanda(F, x + 2.36, x + 4.64, zf + .02, 1.7, .42); [V.coluna(F, x + a, zf + .3, .09, 0, 1.6) for a in (2.55, 4.45)]
        for a in (.75, 5.25): V.varanda(F, x + a + .06, x + a + .94, zf + .02, 1.76, .26)
        V.sombra(F, x, y + 1.3, x + 7, zf + .3, .2, .7)
def palacio(F, q):
    x, y = q['x'], q['y']; zf = y + 3.85
    F.telhado_ew(x + .2, y + 1.5, x + 6.8, zf - .35, 2.9, 3.45); F.sul(AZUL, x, x + 7, zf, 0, 2.9); [(F.lado(AZUL, X_, y + 1.4, zf, 0, 2.9, l_), F.acaba_lado(X_, y + 1.4, zf, 0, 2.9, l_)) for X_, l_ in ((x + 7, True), (x, False))]; F.tampo(TOPO, x, y + 1.4, x + 7, zf, 2.9)
    F.parede(SILHAR, x - .08, x + 7.08, zf + .1, 2.7, 2.98); F.parede(SILHAR, x, x + 7, zf + .05, 0, .22)
    for a in (0, 2.3, 4.4, 6.7): F.parede(SILHAR, x + a, x + a + .3, zf + .07, 0, 2.7)
    for a in (.32, 1.3, 4.72, 5.7):
        for h in (.3, 1.55): F.vao(JN, x + a, x + a + .98, zf, h, h + 1.1)
    F.vao(PVERDE, x + 2.85, x + 4.15, zf, 0, 1.45); F.vao(JN, x + 2.95, x + 4.05, zf, 1.5, 2.65)
    for a in (.15, 1.6, 5.4, 6.85): F.urna(x + a, zf - .15, 2.9)
    F.empena_sul(x + 2.2, x + 4.8, zf + .02, 2.9, 3.7); F.soco(x, x + 7, zf)
    if getattr(F, 'solto', False):
        V.moldura(F, x - .1, x + 7.1, zf + .06, 2.7, 2.98, .16); V.varanda(F, x + 2.72, x + 4.28, zf + .02, 1.52, .4); [V.bloco3(F, 3, x + a - .07, x + a + .07, zf, zf + .26, 1.24, 1.44) for a in (2.85, 4.15)]
        V.bloco3(F, 3, x + 2.7, x + 4.3, zf, zf + .4, 0, .08); V.sombra(F, x, y + 1.4, x + 7, zf + .1, .25, .7)
def arco(F, q):
    """Arco da Porta Nova: passa-se por baixo; a peca de cima e baixa e estreita, para nunca esconder quem passa."""
    x, z1 = q['x'], q['y'] + 1.86; z0 = z1 - .3
    for a, b in ((0, 1.95), (4.05, 6)): F.caixa(x + a, z0, x + b, z1, 2.75)
    for a in (.1, 1.5, 4.1, 5.5): F.parede(SILHAR, x + a, x + a + .4, z1 + .08, 0, 2.75)
    for a in (.62, 4.62): F.vao(JN, x + a, x + a + .8, z1, 1.2, 2.1)
    F.caixa(x + 1.95, z0, x + 4.05, z1, .12, base=2.6)
    for s_ in (1, -1): a, b = (1.95, 2.4) if s_ == 1 else (3.6, 4.05); F.junta(GRANITO, (0, 0, 511), [(F.X(x + (a if s_ == 1 else b)), F.Y(2.6), F.Z(z1), 0, 0), (F.X(x + (b if s_ == 1 else a)), F.Y(2.6), F.Z(z1), 120, 0), (F.X(x + (a if s_ == 1 else b)), F.Y(2.1), F.Z(z1), 0, 120), (F.X(x + (a if s_ == 1 else b)), F.Y(2.1), F.Z(z1), 0, 120)], (0, 0, 1))
    for a, b in ((-.1, 2.0), (4.0, 6.1)): F.caixa(x + a, z0 - .05, x + b, z1 + .1, .1, base=2.75)
    F.caixa(x + 2.94, z1 - .12, x + 3.06, z1, .45, base=2.7); F.caixa(x + 2.82, z1 - .1, x + 3.18, z1 - .02, .1, base=2.93)
    for a in (.25, 1.7, 4.3, 5.75): F.urna(x + a, z1 - .15, 2.85)
def bomjesus(F, q):
    x, y = q['x'], q['y']; zf = y + 5.9; F.h0 = H3; F.leve = not getattr(F, 'solto', False); so_ = not F.leve
    F.bloco(CAL, x + 1.9, y + 1.6, x + 7.1, zf - .3, 3.0, topo=False); F.telhado_ns(x + 1.9, y + 1.6, x + 7.1, zf - .3, 3.0, 4.0, empena=False)
    F.empena_sul(x + 1.7, x + 7.3, zf - .28, 3.1, 4.2); F.parede(SILHAR, x + 1.9, x + 7.1, zf - .22, 2.9, 3.12)
    for a in (2.2, 3.35, 5.3, 6.45): F.parede(SILHAR, x + a, x + a + .3, zf - .23, 0, 2.9)
    F.vao(PMAD, x + 3.8, x + 5.2, zf - .3, 0, 1.6); F.vao(ROSA, x + 3.95, x + 5.05, zf - .3, 1.7, 2.8)
    for a in (2.52, 5.62): F.vao(JN, x + a, x + a + .84, zf - .3, .5, 1.5); F.vao(JN, x + a, x + a + .84, zf - .3, 1.8, 2.75)
    for a in (0, 6.9) if not so_ else ():
        F.bloco(CAL, x + a, zf - 2.1, x + a + 2.1, zf, 4.3, acaba=True); 
        for u in (0, 1.8): F.parede(SILHAR, x + a + u, x + a + u + .3, zf + .06, 0, 4.3)
        F.vao(JN, x + a + .55, x + a + 1.55, zf, .6, 1.6); F.vao(RELOGIO, x + a + .6, x + a + 1.5, zf, 2.0, 2.85); F.parede(SILHAR, x + a - .06, x + a + 2.16, zf + .1, 2.92, 3.1); F.vao(SINO, x + a + .5, x + a + 1.6, zf, 3.14, 4.26)
        F.caixa(x + a - .1, zf - 2.2, x + a + 2.2, zf + .1, .2, base=4.3); F.caixa(x + a + .3, zf - 1.8, x + a + 1.8, zf - .3, .5, base=4.5); F.piramide(x + a + .3, zf - 1.8, x + a + 1.8, zf - .3, 5.0, 6.1)
        for u in (.15, 1.95): F.urna(x + a + u, zf - .15, 4.5)
    F.caixa(x + 4.42, zf - .5, x + 4.58, zf - .34, .9, base=4.1); F.caixa(x + 4.15, zf - .5, x + 4.85, zf - .34, .16, base=4.6)
    if getattr(F, 'solto', False):
        V.moldura(F, x + 1.9, x + 7.1, zf - .28, 2.86, 3.12, .14); V.moldura(F, x + 1.95, x + 7.05, zf - .28, 1.6, 1.74, .08); V.varanda(F, x + 3.72, x + 5.28, zf - .28, 1.74, .26)
    F.h0 = 0; F.leve = False
def escadorio(F, y0):
    """tres lancos de escada com balaustradas de cal e granito, muros de suporte caiados e urnas."""
    for zc, zb, hb, hc in LANCOS:
        if not y0 <= zc < y0 + 32: continue
        n = 2 * (zb - zc); d = (hc - hb) / n; xa, xb = 80.5, 86.5
        for k in range(n):
            z = zb - .5 * k; h = hb + d * k + .06
            F.sul(GRANITO, xa, xb, z, h - (d if k else .1), h, uv=(0, 1536, 14, 44)); F.tampo(TOPO, xa, z - .5, xb, z, h, uv=(0, 1536, 0, 128))
        F.sul(GRANITO, xa, xb, zc, hc - d + .06, hc + .02, uv=(0, 1536, 14, 44)); F.tampo(TOPO, xa, zc - .2, xb, zc, hc + .07, uv=(0, 1536, 0, 52)); F.sul(GRANITO, xa, xb, zc, hc, hc + .07, uv=(0, 1536, 14, 30))
        for x in (80, 86):
            g, ga = .5, .62; xa_, xb_ = x + .12, x + .88; n_ = zb - zc                       # corrimao inclinado: cal dos lados, capeamento de granito
            F.parede(CAL, xa_, xb_, zb, hb, hb + ga); F.sul(GRANITO, xa_ - .05, xb_ + .05, zb + .03, hb + ga - .1, hb + ga + .02, uv=(0, 220, 14, 44))
            F.junta(TOPO, (0, 457, 228), [(F.X(xa_ - .05), F.Y(hc + ga), F.Z(zc), 0, 0), (F.X(xb_ + .05), F.Y(hc + ga), F.Z(zc), 256, 0), (F.X(xb_ + .05), F.Y(hb + ga), F.Z(zb), 256, 256 * n_), (F.X(xa_ - .05), F.Y(hb + ga), F.Z(zb), 0, 256 * n_)], (0, 1, .5))
            for xx, l in ((xa_, False), (xb_, True)): F.junta(GRANITO, (256 if l else -256, 443, 0), [(F.X(xx), F.Y(hc + ga), F.Z(zc), 80, 80), (F.X(xx), F.Y(hb + ga), F.Z(zb), 100, 80), (F.X(xx), F.Y(hb), F.Z(zb), 100, 100), (F.X(xx), F.Y(hb), F.Z(zc), 80, 100)], (1 if l else -1, 0, 0))
            F.caixa(x + .1, zb - .5, x + .9, zb + .06, ga + .3, base=hb); F.urna(x + .5, zb - .2, hb + ga + .3)
def muros_de_suporte(F, c, r):
    """faces verticais onde o terreno muda de nivel: cal com capeamento de granito no escadorio, granito aos lados."""
    if (c, r) != (2, 0): return
    for z in MUROS_Z:
        b, a = nivel(80, z), nivel(80, z - 1)
        for x0, x1 in ((XR, 77), (93, 96)): F.sul(GRANITO, x0, x1, z, b, a); F.tampo(TOPO, x0, z - .2, x1, z + .04, a + .07, uv=(0, int((x1 - x0) * 256), 0, 60)); F.sul(GRANITO, x0, x1, z + .04, a - .1, a + .07, uv=(0, int((x1 - x0) * 256), 14, 44))
        for u0, u1 in ((77, 80.3), (86.7, 91)):
            F.parede(CAL, u0, u1, z, b, a); F.parede(SILHAR, u0, u1, z + .06, b, b + .42); F.sul(GRANITO, u0, u1, z + .05, a - .24, a, uv=(0, 768, 14, 60)); F.caixa(u0, z - .28, u1, z + .06, .34, base=a)
            for u in (u0, u1 - .3): F.parede(SILHAR, u, u + .3, z + .08, b, a)
    for z0, z1, h in ((0, 20, H3), (20, 26, H2), (26, 32, H1)): F.lado(GRANITO, XR, z0, z1, 0, h, False)
def mata_leste():
    """o bloco de mata a leste sobe com a encosta (muros de granito nas mesmas linhas)."""
    F = FB(3, 0)
    for z in MUROS_Z:
        b, a = nivel(80, z), nivel(80, z - 1)
        for x in (96, 104): F.sul(GRANITO, x, x + 8, z, b, a); F.tampo(TOPO, x, z - .2, x + 8, z + .04, a + .07, uv=(0, 2048, 0, 60)); F.sul(GRANITO, x, x + 8, z + .04, a - .1, a + .07, uv=(0, 2048, 14, 44))
    return F.q
def elevador(F, y0):
    """elevador do Bom Jesus: carris numa rampa de alvenaria e duas cabinas de madeira, uma em cima e outra em baixo."""
    x0, x1 = 90.94, 93.04; zc, zb = TRILHO
    for z in range(zc, zb, 4):                                          # quatro tramos: um so quad de vinte mosaicos deformava a textura
        if not y0 <= z < y0 + 32: continue
        a, b = alt_trilho(z) + .08, alt_trilho(z + 4) + .08
        F.junta(CARRIL, (0, 480, 160), [(F.X(x0), F.Y(a), F.Z(z), 0, 0), (F.X(x1), F.Y(a), F.Z(z), 256, 0), (F.X(x1), F.Y(b), F.Z(z + 4), 256, 1024), (F.X(x0), F.Y(b), F.Z(z + 4), 0, 1024)], (0, 1, .3))
        for x, l in ((x0, False), (x1, True)): F.junta(GRANITO, (511 if l else -511, 0, 0), [(F.X(x), F.Y(a), F.Z(z), 0, 0), (F.X(x), F.Y(b), F.Z(z + 4), 1024, int((a - b) * 256)), (F.X(x), F.Y(0), F.Z(z + 4), 1024, int(a * 256)), (F.X(x), F.Y(0), F.Z(z), 0, int(a * 256))], (1 if l else -1, 0, 0))
    def cabina(z, h):
        F.h0 = h; F.caixa_de(PORTA, F.MADEIRA, 91.2, z - 1.7, 92.8, z, 1.5, base=.25, norte=True); F.caixa(91.1, z - 1.8, 92.9, z + .1, .18, base=.08); F.bloco(CREME, 91.05, z - 1.85, 92.95, z + .12, .16, base=1.75)
        for a in (91.32, 92.04): F.vao(JCASA, a, a + .64, z, .75, 1.6)
        F.h0 = 0
    if y0 == 0: F.tampo(CARRIL, x0, 17, x1, 20, H3 + .08, uv=(0, 256, 0, 768)); cabina(19.8, H3)
    else: cabina(39.7, .1)
def canteiro(F, a, b, a1, b1):
    """canteiro de flores com rebordo de granito e sebe baixa nos cantos."""
    x0, z0, x1, z1 = a + .08, b + .1, a1 + .92, b1 + .94
    F.caixa(x0, z0, x1, z1, .2, topo=False); F.tampo(TOPO, x0, z0, x1, z1, .2)
    F.tampo(FLORES, x0 + .16, z0 + .16, x1 - .16, z1 - .16, .34); F.sul(FLORES, x0 + .16, x1 - .16, z1 - .16, .2, .34, uv=(0, int((x1 - x0 - .32) * 256), 0, 40))
def idolo(F, a, b):
    """Fonte do Idolo: fraga de granito lavrada, com uma figura num nicho e a agua a correr para o tanque."""
    F.caixa(a + .04, b + .1, a + 1.96, b + .9, 1.5); F.caixa(a + .2, b + .2, a + 1.3, b + .8, .3, base=1.5); F.vao(ARCO, a + 1.05, a + 1.75, b + .9, .35, 1.3)
    F.caixa(a + .4, b + .9, a + .66, b + 1.0, .75, base=.45); F.caixa(a + .44, b + .92, a + .62, b + 1.02, .2, base=1.22); F.bacia(a + .1, b + .95, a + 1.9, b + 1.9, .36, b=.16)
FEITIO = {'se': escalado(se, 11, 9), 'arcada': escalado(arcada, 11, 5), 'torre': escalado(torre, 5, 6), 'estufa': estufa, 'teatro': escalado(teatro, 7, 4), 'palacio': escalado(palacio, 7, 4), 'arco': escalado(arco, 6, 2), 'bomjesus': escalado(bomjesus, 9, 6)}
def formas_do_bloco(c, r):
    F = FB(c, r); x0, y0 = 32 * c, 32 * r; aqui = lambda x, y: x0 <= x < x0 + 32 and y0 <= y < y0 + 32
    for q in PB.PREDIOS:
        if not aqui(q['x'], q['y']): continue
        k_ = LCASAS.index(q) if q in LCASAS else 0
        with V.Solto(F, q['tipo'], q['x'] + q['w'] / 2, q['y'] + q['h'] / 2, 'casa %s %d' % (q['tipo'], k_ % 2) if q in LCASAS else None, V.BRAGA):
            if q['tipo'] == 'arcada' and V.LIGA: escalado(lambda F, q: arcada_v(F, q['x'], q['y']), 11, 5)(F, q)
            elif q['tipo'] in FEITIO: FEITIO[q['tipo']](F, q)
            elif q['tipo'] in ('casa', 'azul'): casa(F, q, k_)
        if V.LIGA and q['tipo'] in ('se', 'bomjesus'):
            w0, l_, dz, fn, h_ = (11, 3, 0, torre_se, 0) if q['tipo'] == 'se' else (9, 2.1, .1, torre_bj, H3); s_ = q['w'] / w0; b_ = q['y'] + q['h']
            for a in (0, w0 - l_):
                with V.Solto(F, 'torre ' + q['tipo'], q['x'] + (a + l_ / 2) * s_, b_ - (dz + l_ / 2) * s_, 'torre ' + q['tipo'], V.BRAGA, h_): F.escala(s_, q['x'], b_); F.h0 = h_; fn(F, q['x'] + a, b_ - dz); F.h0 = 0; F.escala()
    for k, (x, y) in enumerate(CHAFARIZ):
        if aqui(x, y):
            with V.Solto(F, 'chafariz', x + 1, y + 1, 'chafariz', V.BRAGA, nivel(x, y)):
                F.h0 = nivel(x, y); F.chafariz(x, y)
                if getattr(F, 'solto', False): V.sombra(F, x + .06, y + .06, x + 1.94, y + 1.94, .1, .22)
                F.h0 = 0
    with V.Solto(F, 'canteiros', x0 + 16, y0 + 16, None, V.BRAGA):
        for j in PB.JARDINS:
            if aqui(j[0], j[1]): (V.canteiro if V.LIGA else canteiro)(F, *j)
        for q in PB.PEDRA:
            if aqui(q[0], q[1]): idolo(F, q[0], q[1])
    F.plano = True                                                       # escadorio, elevador e muros ficam como estavam (o bloco nao aguenta mais faces)
    if c == 2 and r < 2: escadorio(F, y0); elevador(F, y0)
    if (c, r) == (2, 1): F.caixa(95.62, 54.02, 96, 54.98, .12)                # remate do rebordo encostado a casa de passagem da Rota 3
    if (c, r) == (0, 2): F.cancela(1.4, 76, 78)
    muros_de_suporte(F, c, r)
    if (c, r) == (2, 0):                                               # guarda dos patamares contra a mata e lancil contra o elevador
        for z0, z1, h in ((20, 26, H2), (26, 32, H1)): F.caixa(76.84, z0, 77.04, z1, .4, base=h); F.tampo(GRANITO, 90.86, z0, 91.06, z1, h + .08, uv=(0, 52, 0, 256 * (z1 - z0)))
        F.caixa(76.84, 16, 77.04, 20, .4, base=H3); F.tampo(GRANITO, 90.86, 16, 91.06, 20, H3 + .08, uv=(0, 52, 0, 1024))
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
    pl += [placa(15, *g((x, 61))) for x in (11, 12, 13, 17, 18, 19)]
    pl += [placa(17, *g((x + i, y + j))) for (x, y) in CHAFARIZ[:1] for i in (0, 1) for j in (0, 1)] + [placa(35, *g((x + i, y + j))) for (x, y) in CHAFARIZ[1:2] for i in (0, 1) for j in (0, 1)] + [placa(18, *g((x + i, y + j))) for (x, y) in CHAFARIZ[2:] for i in (0, 1) for j in (0, 1)]
    pl += [placa(19, *g((x, 77))) for x in (91, 92)]
    pe = [pessoa(0, 34, 20, *g((93, 51)), S), pessoa(1, 34, 21, *g((2, 76)), L),                       # agentes das saidas
          pessoa(2, 328, 22, *g((63, 57)), L), pessoa(3, 332, 23, *g((27, 71)), S), pessoa(4, 325, 24, *g((77, 60)), O), pessoa(5, 317, 25, *g((68, 71)), S, mov=3, rx=2, rz=0),
          pessoa(6, 341, 26, *g((23, 53)), S), pessoa(7, 319, 27, *g((33, 36)), L), pessoa(8, 346, 28, *g((77, 25)), S), pessoa(9, 331, 29, *g((77, 19)), S),
          pessoa(10, 347, 30, *g((66, 84)), S), pessoa(11, 334, 31, *g((93, 40)), O), pessoa(12, 334, 32, *g((90, 18)), S), pessoa(13, 324, 36, *g((54, 63)), O)]
    q_ = {q['tipo']: q for q in PB.PREDIOS}
    po = [porta(*g(PASS_PORTAS[0]), CAB_PASS, 1), porta(*g(PASS_PORTAS[1]), CAB_PASS, 1), porta(*g(porta_tile(q_['centro'])), CAB_CENTRO, 0), porta(*g(porta_tile(q_['loja'])), CAB_LOJA, 0), porta(*g(porta_tile(q_['estufa'])), CAB_GIN, 0)]
    po += [porta(*g(porta_tile(q)), CASAS[k], 0) for k, q in enumerate(LCASAS)]
    po += [porta(*g(q), CAB_PASS_R3, 0) for q in PORTAS_R3]                          # no fim da lista: os numeros das outras portas nao mudam
    ev = {70: R1.ficheiro(pl, pe, po, [] if os.environ.get('SEM_VISTA') else [R1.gatilho(37, *g((94, 48)), 1, 12, 0x40F0, 0)]),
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
