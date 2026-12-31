"""Rota 3 no jogo (Braga -> Vila Real, pela serra do Alvao): 3 x 2 blocos nas celulas (21..23, 3..4). A planta vem de plantas/rota3.py. Usado por guim_jogo.py.
Cabecalho 35 (antiga Route 31), eventos 32, guioes 230, textos 378. Casas de passagem viradas a leste e oeste: 98 (Braga) e 100 (Vila Real). Casa do Penedo 163, abrigo 164, gruta 298.
Tres alturas a leste do rio (relevo.py). Pacote de texturas proprio (rota3_tex.py), num numero de area novo. O canto noroeste sobe com o monte do Bom Jesus, que se ve de Braga."""
import struct, sys, math, os
sys.path.insert(0, '/home/claude/plantas')
import rota3 as P3, genmapa as G, formas
import rota1_jogo as R1, relevo, volume as V
from rota2_jogo import ler
from formas import PORTA, JANELA, TELHA, G as GRANITO, D as TOPO
RW, RH = P3.W, P3.H; CX, CY = 21, 3; GX, GY = CX * 32, CY * 32
CAB, CAB_OESTE, CAB_LESTE, CAB_PENEDO, CAB_ABRIGO, CAB_GRUTA = 35, 98, 100, 163, 164, 298
AREA = 106                                                             # area nova: predios do conjunto 0, texturas do pacote 106
ROCHA, METAL = 'slope', 'road01_r'                                    # (sea_line02 nao serve: o jogo faz-lhe deslizar a textura)
OY = 32; EW, EH = 128, 96                                               # grelha alargada: mais um bloco para norte e outro para leste (so para se ver)
BLOCOS = [(c, r) for r in (0, 1) for c in (0, 1, 2)]; VIZ = [(1, -1), (2, -1), (3, -1), (3, 0), (3, 1)]
H2, H1 = 5.0, 2.5; Z2, Z1 = 16, 32                                      # linhas onde comecam os penhascos (3 linhas cada um)
MONTE = 8; NIV_MONTE = ((20, 7.5), (26, 5.0), (32, 2.5))                # colunas 0..7: o monte do Bom Jesus continua (as alturas de braga_jogo.nivel)
def nivel(x, y):
    if x < MONTE: return next((h for z, h in NIV_MONTE if y < z), 0)
    if x < 44: return 0
    if 47 <= x <= 50 and y in (Z2, Z1): return H2 if y == Z2 else H1    # a agua chega a borda antes de cair
    return H2 if y < Z2 else H1 if y < Z1 else 0
CORTES_X, CORTES_Z = (MONTE, 44, 47, 51), (16, 17, 20, 26, 32, 33)
def alturas(c, r):
    if (c, r) not in BLOCOS or c == 0: return G.alturas_planas(16.0)
    xo, yo = 32 * c, 32 * r; xs = sorted(set([xo, xo + 32] + [x for x in (44, 54, 56, 70, 72, 82, 84) if xo < x < xo + 32])); pl, ra = [], []
    zt = Z2 if r == 0 else Z1; hc, hb = (H2, H1) if r == 0 else (H1, 0)
    for x0, x1 in zip(xs, xs[1:]):
        if x1 <= 44: pl.append((x0, yo, x1, yo + 32, 0)); continue
        esc = any(q[0] == x0 and q[1] == zt for q in P3.ESCADA)
        if esc: ra.append((x0, zt, x1, zt + 3, hb, hc)); a, b = zt, zt + 3
        else: a = b = zt + 1
        if a > yo: pl.append((x0, yo, x1, a, hc))
        pl.append((x0, b, x1, yo + 32, hb))
    return relevo.bdhc(pl, ra, xo, yo)

# ---------- chao e colisoes ----------
PORTAS_O = [(6, 52), (6, 53)]; PORTAS_L = [(89, 44), (89, 45)]           # lado de fora das duas casas de passagem que da para a rota
_pq = {p['n']: p for p in P3.PREDIOS}; PENEDO, ABRIGO = _pq[4], _pq[12]
porta_tile = lambda p: (p['portas'][0][0], p['portas'][0][1] - 1)
PLACAS = {1: (9, 51), 2: (87, 43), 3: (17, 28), 4: (34, 43), 5: (57, 43), 6: (57, 12), 7: (30, 43)}; PLACA_7B = (80, 28)         # guiao: mosaico da tabuleta
def tipo(x, y):
    """tipo do mosaico fora da planta: a mata, os rios e os penhascos continuam."""
    if y < 0 and (36 <= x <= 41 or 47 <= x <= 50): return 'agua'
    if x >= RW and (Z2 <= y < Z2 + 3 or Z1 <= y < Z1 + 3): return 'penhasco'
    if y < 0 and x in (42, 43): return 'penhasco'
    return 'arvore'
def preparar(mapas):
    g = P3.grelha(); T = [[g[y][x] if 0 <= y < RH and x < RW else tipo(x, y) for x in range(EW)] for y in range(-OY, RH)]; reserva = {}; pred = {}
    t = lambda x, y: T[y + OY][x]
    def poe(x, y, v): T[y + OY][x] = v
    def fecha(x0, y0, x1, y1, v=0x8000):
        for y in range(y0, y1 + 1):
            for x in range(x0, x1 + 1): reserva[(x, y)] = v
    def predio(reg, dx, dy, x, y, h=0, novo=None):
        b = (x // 32, y // 32); r = bytearray(G.predio_bytes(reg, dx - 32 * b[0], dy - 32 * b[1], novo)); struct.pack_into('<i', r, 8, struct.unpack_from('<i', r, 8)[0] + int(h * 16 * 4096)); pred[b] = pred.get(b, b'') + bytes(r)
    p5, r5 = ler(mapas[5]); p9, r9 = ler(mapas[9])
    for q in P3.PREDIOS:
        for y in range(q['y'], q['y'] + q['h']):
            for x in range(q['x'], q['x'] + q['w']): poe(x, y, 'erva'); reserva[(x, y)] = 0x8000
    assert struct.unpack_from('<I', r9, 0)[0] == 36                    # portaria virada a leste e oeste: no mapa 9, porta leste em (6, 13)
    for px, py in ((6, 52), (96, 44)): predio(r9[:48], px - 6, py - 13, px - 6, py)
    for (x, y) in PORTAS_O: reserva[(x, y)] = 0x066d
    for (x, y) in PORTAS_L: reserva[(x, y)] = 0x066c
    for q in (PENEDO, ABRIGO): px, py = porta_tile(q); reserva[(px, py)] = struct.unpack_from('<H', p5, 2 * (15 * 32 + 3))[0]; predio(r5[48 * 7:48 * 8], px - 3, py - 15, px, py, nivel(px, py))
    for (sx, sy) in list(PLACAS.values()) + [PLACA_7B]: fecha(sx, sy, sx, sy); predio(r5[:48], sx - 10, sy - 12, sx, sy, nivel(sx, sy))
    for (x0, y0, _, _), hb in zip(P3.QUEDA, (H1, 0)):                       # queda de agua animada do HeartGold (10 x 4 mosaicos), encolhida para 4 x 2,5
        r = bytearray(48); b = (x0 // 32, y0 // 32); s = .61; f = lambda v: int(round(v * 4096))
        struct.pack_into('<I3i3i3i', r, 0, 319, f((x0 + 2 - 32 * b[0] - 16) * 16), f((1 + hb - .17) * 16), f((y0 - 32 * b[1] - 16 + .02) * 16), 0, 0, 0, f(.412), f(s), f(1)); pred[b] = pred.get(b, b'') + bytes(r)
    for r in P3.PENHASCO: 
        for y in range(r[1], r[3] + 1):
            for x in range(r[0], r[2] + 1):
                if t(x, y) in ('penhasco', 'queda'): reserva[(x, y)] = 0x8000
    for r in P3.QUEDA: fecha(*r)
    for r in P3.ESCADA:
        for y in range(r[1], r[3] + 1):
            for x in range(r[0], r[2] + 1): poe(x, y, 'terra'); reserva[(x, y)] = 0
    for r in P3.MUROS: fecha(*r)
    for r in P3.RESSALTO_OESTE: fecha(*r, v=0x8039)
    for (x, y) in P3.EOLICAS: fecha(x, y, x + 1, y + 1)
    for (x, y) in P3.ESPIGUEIROS: fecha(x, y, x + 4, y + 1)
    x, y = P3.GRUTA; 
    for k in (44, 45, 46): poe(k, y, 'erva'); reserva[(k, y)] = 0
    reserva[(x, y - 1)] = 0x066e
    for x in range(6, 10):                                              # os primeiros mosaicos veem-se de Braga, onde a textura da terra e a dos canteiros: calcada
        for y in (52, 53): poe(x, y, 'calcada')
    pontes = set((x, y) for r in P3.PONTE for y in range(r[1], r[3] + 1) for x in range(r[0], r[2] + 1))
    for (x, y) in pontes: poe(x, y, 'agua')
    ARV = []; feito = set(); L = lambda x, y: t(x, y) if 0 <= x < EW and -OY <= y < RH else None
    for by in range(-OY, RH, 2):
        for bx in range(0, EW, 2):
            c = [(bx + i, by + j) for i in (0, 1) for j in (0, 1)]
            if any(t(*q) != 'arvore' or q in reserva for q in c): continue
            if any(L(x, by - k) == 'terra' for k in (1, 2) for x in (bx, bx + 1)): continue
            if bx < MONTE and by in (20, 26, 32): continue                       # ao pe dos muros do monte a copa ficava cortada pelo patamar
            ARV.append((bx, by)); feito.update(c)
    for y in range(-OY, RH):
        for x in range(EW):
            if t(x, y) == 'arvore' and (x, y) not in feito: poe(x, y, 'erva')
    perm = [[{'alta': 2, 'agua': 0x15, 'penhasco': 0x8000, 'queda': 0x8000}.get(v, 0) for v in l] for l in T]
    for (x, y), v in reserva.items(): perm[y + OY][x] = v
    for (x, y) in pontes: perm[y + OY][x] = 0
    for (x, y) in feito: perm[y + OY][x] = 0x8000
    for (bx, by) in ARV:
        for x in (bx, bx + 1):
            for k in (1, 2):
                if by - k >= -OY and t(x, by - k) in ('erva', 'alta') and perm[by - k + OY][x] in (0, 2): perm[by - k + OY][x] = 0x8000
    for y in range(-OY, 32):
        for x in range(MONTE): perm[y + OY][x] = 0x8000
    if os.environ.get('SEM_VISTA'):                                     # copia de teste: passadico invisivel ate a gruta
        for y in range(36, 42): perm[y + OY][45] = 0
    return T, perm, ARV, pred

# ---------- pecas ----------
def _h(a, b, s=0): v = (int(a) * 73856093) ^ (int(b) * 19349663) ^ (s * 83492791); return (((v ^ (v >> 13)) * 1274126177) & 0xFFFF) / 65535
PERFIL = ((0, 1), (.22, .97), (.92, .55), (1.72, .46), (2.55, .05), (2.95, -.02))              # penhasco: face, prateleira e outra face (linhas, fracao da altura)
def _perf(p):
    if p <= 0: return 1
    for (a, u), (b, v) in zip(PERFIL, PERFIL[1:]):
        if p <= b: return u + (v - u) * (p - a) / (b - a)
    return -.02
def alt_sul(z): return H1 + (H2 - H1) * _perf(z - Z2) if z < Z2 + 3 else H1 * _perf(z - Z1)      # altura do terreno a leste do rio, ao longo de z
def alt_rocha(x, z): return alt_sul(z) * (_perf((44 - x) * 1.5) if x < 44 else 1)
def normal(vs):
    a, b, c = vs[0], vs[1], vs[2]; u = [b[i] - a[i] for i in (0, 1, 2)]; v = [c[i] - a[i] for i in (0, 1, 2)]
    n = (u[1] * v[2] - u[2] * v[1], u[2] * v[0] - u[0] * v[2], u[0] * v[1] - u[1] * v[0])
    if n[1] < 0: n = tuple(-k for k in n)
    m = (n[0] ** 2 + n[1] ** 2 + n[2] ** 2) ** .5 or 1; return tuple(k / m for k in n)
def face(F, mat, pts, uv, luz=.55):
    """quad (ou triangulo com o ultimo ponto repetido) com a normal certa, puxada para cima para nao escurecer demais. pts: (x, h, z)."""
    nx, ny, nz = normal([(p[0], p[1], p[2]) for p in (pts if pts[0] != pts[1] else pts[1:] + pts[:1])]); ny += luz; m = (nx * nx + ny * ny + nz * nz) ** .5; n = (nx / m, ny / m, nz / m)
    F.junta(mat, tuple(int(511 * k) for k in n), [(F.X(x), F.Y(h), F.Z(z)) + (int(u), int(v)) for (x, h, z), (u, v) in zip(pts, uv)], (nx, ny, nz))
def malha(F, xs, zs, h, treme=True):
    """encosta de rocha: grelha de pontos com as linhas de dentro a tremer um pouco."""
    def pt(i, j):
        x, z = xs[i], zs[j]; y = h(x, z)
        if treme and 0 < j < len(zs) - 1 and 0 < i < len(xs) - 1: k = _h(x * 4, z * 8, 3) - .5; j_ = _h(x * 4, z * 8, 7) - .5; return (x, y + k * .16, z + j_ * .22)
        return (x, y, z)
    for i in range(len(xs) - 1):
        v0 = 0
        for j in range(len(zs) - 1):
            a, b, c, d = pt(i, j), pt(i + 1, j), pt(i + 1, j + 1), pt(i, j + 1); l = ((zs[j + 1] - zs[j]) ** 2 + (h(xs[i], zs[j]) - h(xs[i], zs[j + 1])) ** 2) ** .5
            u0, u1 = xs[i] * 256 % 512, xs[i] * 256 % 512 + (xs[i + 1] - xs[i]) * 256; v1 = v0 + l * 256; face(F, ROCHA, [a, b, c, d], [(u0, v0), (u1, v0), (u1, v1), (u0, v1)]); v0 = v1 % 512
def penhascos(F, c, r):
    x0, x1 = 32 * c, 32 * c + 32
    if r >= 0 and x1 > 44:
        zt = Z2 if r == 0 else Z1; furos = [(q[0], q[2] + 1) for q in P3.ESCADA if q[1] == zt] + [(47, 51)]; xs = [x for x in range(max(44, x0), x1 + 1)]
        tramo = []
        for x in xs:
            if any(a < x < b for a, b in furos): continue
            if tramo and any(a <= tramo[-1] and x <= b for a, b in furos): malha(F, tramo, [zt + p for p, _ in PERFIL], lambda x, z: alt_sul(z)) if len(tramo) > 1 else None; tramo = [x]; continue
            tramo.append(x)
        if len(tramo) > 1: malha(F, tramo, [zt + p for p, _ in PERFIL], lambda x, z: alt_sul(z))
        if x0 <= 47 < x1:                                                # paredes de rocha dos dois lados da queda
            hb = H1 if r == 0 else 0
            F.sul(ROCHA, 47, 51, zt + 1.05, hb - .3, hb + 1.85, uv=(0, 1024, 0, 550))
            F.agua(47, zt + 1.05, 51, zt + 2.02, hb - .5)                        # agua por baixo da espuma: nas frestas via-se o vazio
            for x, l in ((47, True), (51, False), (47, False), (51, True)):      # (as duas faces: de lado via-se o vazio por tras da agua)
                for (a, _), (b, _) in zip(PERFIL, PERFIL[1:]):
                    a, b = max(a, .0), b; vs = [(x, alt_sul(zt + a), zt + a), (x, alt_sul(zt + b), zt + b), (x, hb - .5, zt + b), (x, hb - .5, zt + a)]
                    F.junta(ROCHA, (300 if l else -300, 400, 0), [(F.X(p), F.Y(q), F.Z(s), int(s * 256) % 512 if k in (0, 3) else int(s * 256) % 512 + 1, int((6 - q) * 256)) for k, (p, q, s) in enumerate(vs)], (1 if l else -1, 0, 0))
    if c == 1:                                                           # encosta virada ao Tamega
        L = [(44 - p / 1.5) for p, _ in PERFIL][::-1]; z0, z1 = 32 * r, min(32 * r + 32, Z1 + 3)
        zs = sorted(set([z0, z1] + [z for z in range(z0, z1 + 1) if not any(t < z < t + 3 for t in (Z2, Z1))] + [t + p for t in (Z2, Z1) for p, _ in PERFIL if z0 <= t + p <= z1]))
        def pt(i, z):
            x = L[i]; h = alt_rocha(x, z)
            if 0 < i < len(L) - 1 and z not in (z0, z1): x += (_h(i, z * 8, 5) - .5) * .16; h += (_h(i, z * 8, 6) - .5) * .2
            return (x, h, z)
        for a, b in zip(zs, zs[1:]):
            if b - a < .01: continue
            v0 = 0
            for i in range(len(L) - 1):
                q = [pt(i, a), pt(i + 1, a), pt(i + 1, b), pt(i, b)]; l = ((L[i + 1] - L[i]) ** 2 + (alt_rocha(L[i + 1], a) - alt_rocha(L[i], a)) ** 2) ** .5
                u0 = a * 256 % 512; u1 = u0 + (b - a) * 256; v1 = v0 + l * 256
                if any(t <= a and b <= t + 3 for t in (Z2, Z1)): uv = [(x * 256 - 10752, (8 - y) * 200 + (z % 32) * 100) for x, y, z in q]; m = min(w for _, w in uv) // 512 * 512; uv = [(u, w - m) for u, w in uv]      # esquina virada a sul: textura pelo x e pela altura
                else: uv = [(u0, v0), (u0, v1), (u1, v1), (u1, v0)]
                face(F, ROCHA, q, uv); v0 = v1 % 512
def escada(F, x0, x1, zc, zb, hb, hc):
    """lanco de degraus de granito, com guardas inclinadas dos dois lados."""
    n = 2 * (zb - zc); d = (hc - hb) / n
    for k in range(n): z = zb - .5 * k; h = hb + d * k + .06; F.sul(GRANITO, x0, x1, z, h - (d if k else .1), h, uv=(0, int((x1 - x0) * 256), 14, 44)); F.tampo(TOPO, x0, z - .5, x1, z, h, uv=(0, int((x1 - x0) * 256), 0, 128))
    F.sul(GRANITO, x0, x1, zc, hc - d + .06, hc + .04, uv=(0, 512, 14, 44)); F.tampo(TOPO, x0, zc - .25, x1, zc, hc + .07, uv=(0, 512, 0, 60))
    g = .5
    for a, b in ((x0 - .34, x0), (x1, x1 + .34)):
        F.sul(GRANITO, a, b, zb, hb, hb + g); F.junta(TOPO, (0, 457, 228), [(F.X(a), F.Y(hc + g), F.Z(zc), 0, 0), (F.X(b), F.Y(hc + g), F.Z(zc), 90, 0), (F.X(b), F.Y(hb + g), F.Z(zb), 90, 768), (F.X(a), F.Y(hb + g), F.Z(zb), 0, 768)], (0, 1, .5))
        for x, l in ((a, False), (b, True)): F.junta(GRANITO, (256 if l else -256, 443, 0), [(F.X(x), F.Y(hc + g), F.Z(zc), 0, 0), (F.X(x), F.Y(hb + g), F.Z(zb), 768, int(hc * 256 - hb * 256)), (F.X(x), F.Y(hb - .3), F.Z(zb), 768, int((hc + g - hb) * 256)), (F.X(x), F.Y(hb - .3), F.Z(zc), 0, int((hc + g - hb) * 256))], (1 if l else -1, 0, 0))
        F.caixa(a - .04, zc - .3, b + .04, zc + .06, g + .16, base=hc); F.caixa(a - .04, zb - .32, b + .04, zb + .04, g + .16, base=hb)
def fraga(F, cx, cz, rx, rz, h, k, base=0, n=9):
    """penedo grande e arredondado, em aneis irregulares de rocha."""
    aneis = ((1, 0), (1.04, .3), (.93, .62), (.66, .88), (.3, .99)); lado = lambda i, a: .9 + .2 * _h(i % n, a, 11 + k)
    def P(i, a): r, y = aneis[a]; t = 2 * math.pi * (i + .15 * a) / n + k; l = lado(i, a); return (cx + rx * r * l * math.cos(t), base + h * y, cz + rz * r * l * math.sin(t))
    for a in range(len(aneis) - 1):
        for i in range(n):
            q = [P(i, a + 1), P(i + 1, a + 1), P(i + 1, a), P(i, a)]; m = 2 * math.pi * (i + .5) / n + k
            if math.sin(m) < -.55 and a < 2: continue                         # costas que nunca se veem
            nx, nz = math.cos(m), math.sin(m); ny = (.35, .45, .8, 1.6)[a]; s = (nx * nx + ny * ny + nz * nz) ** .5; w = int(2 * math.pi * max(rx, rz) / n * 256); v = [int(b * h * 256) for _, b in aneis]
            F.junta(ROCHA, (int(500 * nx / s), int(500 * ny / s), int(500 * nz / s)), [(F.X(q[0][0]), F.Y(q[0][1]), F.Z(q[0][2]), i * w % 512, v[-1] - v[a + 1]), (F.X(q[1][0]), F.Y(q[1][1]), F.Z(q[1][2]), i * w % 512 + w, v[-1] - v[a + 1]),
                                                                                       (F.X(q[2][0]), F.Y(q[2][1]), F.Z(q[2][2]), i * w % 512 + w, v[-1] - v[a]), (F.X(q[3][0]), F.Y(q[3][1]), F.Z(q[3][2]), i * w % 512, v[-1] - v[a])], (nx, ny, nz))
    for i in range(0, n, 2):                                                    # tampa a partir do centro: a partir de um vertice deixava um buraco nos penedos mais tortos
        q = [(cx, base + h * 1.0, cz), P(i, 4), P(i + 1, 4), P(min(i + 2, n), 4)]; F.junta(ROCHA, (0, 511, 0), [(F.X(x), F.Y(y), F.Z(z), int((x - cx + 2) * 200), int((z - cz + 2) * 200)) for x, y, z in q], (0, 1, 0))
def casa_penedo(F, p):
    """casa entalada entre rochedos: dois penedos a segurar as paredes e outro por cima do telhado. Desenho original."""
    x, y = p['x'], p['y']; zf = porta_tile(p)[1] + .18; a, b = x + 2.35, x + 6.65; zn = zf - 3.3
    fraga(F, x + 1.35, zf - 1.75, 1.5, 1.75, 3.9, 1); fraga(F, x + 7.65, zf - 1.7, 1.5, 1.85, 4.4, 4); fraga(F, x + 4.7, zn - .2, 2.7, 1.3, 4.9, 2)
    F.caixa(a, zn, b, zf, 2.9, topo=False); F.telhado_ns(a - .12, zn, b + .12, zf + .12, 2.9, 4.0)
    for u in (.35, 2.95): F.painel(JANELA, a + u, a + u + 1, zf, .55, 1.6); F.caixa(a + u - .06, zf, a + u + 1.06, zf + .14, .12, base=.42)
    for u in (1.5, 2.25, 3.0): pass
    F.painel(JANELA, a + .75, a + 1.6, zf, 1.95, 2.75); F.painel(JANELA, b - 1.6, b - .75, zf, 1.95, 2.75)
    px = porta_tile(p)[0]
    if getattr(F, 'solto', False): V.porta_casa(F, px + .5, zf); u_ = ()
    else: u_ = (-.4, 1.2); F.caixa(px - .5, zf, px + 1.5, zf + .16, .2, base=1.72)
    for u in u_: F.caixa(px + u, zf, px + u + .2, zf + .12, 1.72, topo=False)
    F.chamine(b - .7, zn + .9, 3.2, 4.7, l=.5); fraga(F, x + 3.7, zn + .75, 1.25, .95, 1.5, 6, base=3.45, n=8)
    fraga(F, x + .55, zf - .2, .55, .5, .8, 3, n=7); fraga(F, x + 8.35, zf - .25, .6, .5, .95, 5, n=7)
def eolica(F, x, z, k):
    """aerogerador: torre branca afilada, cabina e tres pas com a ponta vermelha."""
    cx, cz = x + 1, z + 1; uvb = (8, 120, 8, 120); uvs = (90, 120, 8, 120); cin = (136, 250, 8, 100)
    F.caixa(cx - .6, cz - .5, cx + .6, cz + .5, .16)
    A, B, H_ = .3, .17, 3.5
    F.junta(METAL, (0, 443, 256), [(F.X(cx - B), F.Y(H_), F.Z(cz + B), 8, 8), (F.X(cx + B), F.Y(H_), F.Z(cz + B), 124, 8), (F.X(cx + A), F.Y(.16), F.Z(cz + A), 124, 120), (F.X(cx - A), F.Y(.16), F.Z(cz + A), 8, 120)], (0, 0, 1))
    for s in (1, -1): F.junta(METAL, (300 * s, 414, 0), [(F.X(cx + B * s), F.Y(H_), F.Z(cz + B), 96, 8), (F.X(cx + B * s), F.Y(H_), F.Z(cz - B), 124, 8), (F.X(cx + A * s), F.Y(.16), F.Z(cz - A), 124, 120), (F.X(cx + A * s), F.Y(.16), F.Z(cz + A), 96, 120)], (s, 0, 0))
    F.caixa_de(METAL, cin, cx - .26, cz - .6, cx + .26, cz + .36, .46, base=H_ - .05); F.caixa_de(METAL, uvb, cx - .17, cz + .36, cx + .17, cz + .52, .34, base=H_ + .01)
    hy, zp = H_ + .18, cz + .5
    for i in range(3):
        t = math.radians((25, 50, 5)[k % 3] + 120 * i); d = (math.sin(t), math.cos(t)); e = (math.cos(t), -math.sin(t))
        def q(r0, w0, r1, w1, uv, dz): F.junta(METAL, (0, 443, 256), [(F.X(cx + d[0] * r + e[0] * w), F.Y(hy + d[1] * r + e[1] * w), F.Z(zp + dz), u, v) for (r, w), (u, v) in zip(((r0, -w0 * .3), (r0, w0), (r1, w1), (r1, -w1 * .3)), uv)], (0, 0, 1))
        q(.1, .17, .55, .3, ((8, 8), (120, 8), (120, 120), (8, 120)), .02); q(.55, .3, 1.5, .14, ((8, 8), (120, 8), (120, 120), (8, 120)), .02); q(1.5, .14, 1.85, .06, ((8, 136), (120, 136), (120, 250), (8, 250)), .02)
def ressalto_oeste(F, x, z0, z1):
    """a erva sobe de leste para oeste e acaba num murete; salta-se para oeste."""
    h = .6; a, b, c = x + .06, x + .42, x + .62                          # pe da face, cimo da face, fim do capeamento
    for z in range(z0, z1):
        F.junta('grass01', (0, 511, 0), [(F.X(x + 1), F.Y(.02), F.Z(z), 0, 0), (F.X(x + 1), F.Y(.02), F.Z(z + 1), 256, 0), (F.X(c), F.Y(h), F.Z(z + 1), 256, 146), (F.X(c), F.Y(h), F.Z(z), 0, 146)], (0, 1, 0))
        F.tampo(TOPO, b, z, c, z + 1, h + .02, uv=(0, 60, 0, 256))
        F.junta(GRANITO, (-300, 330, 200), [(F.X(b), F.Y(h + .02), F.Z(z), 256 * (z % 2), 0), (F.X(b), F.Y(h + .02), F.Z(z + 1), 256 * (z % 2) + 256, 0), (F.X(a), F.Y(0), F.Z(z + 1), 256 * (z % 2) + 256, 190), (F.X(a), F.Y(0), F.Z(z), 256 * (z % 2), 190)], (-1, 1, 0))
def monte(F, c, r):
    """o monte do Bom Jesus continua para leste (muros de granito nas linhas de Braga) e acaba numa fraga virada a rota."""
    if (c, r) != (0, 0): return
    ant = 0
    for (z, h), hb in zip(NIV_MONTE, (5.0, 2.5, 0)):
        F.sul(GRANITO, 0, MONTE, z, hb, h); F.tampo(TOPO, 0, z - .2, MONTE, z + .04, h + .07, uv=(0, 2048, 0, 60)); F.sul(GRANITO, 0, MONTE, z + .04, h - .1, h + .07, uv=(0, 2048, 14, 44))
        for a in range(ant, z, 2): b = min(a + 2, z); F.lado(GRANITO, MONTE, a, b, 0, h, True, uv=(0, (b - a) * 256, 0, int(h * 256)))
        ant = z
def boca_da_gruta(F):
    x, y = P3.GRUTA; z = y - .28
    fraga(F, x - .55, z - .35, .62, .62, 1.75, 2, n=7); fraga(F, x + 1.5, z - .4, .6, .6, 1.55, 5, n=7)
    F.sul(ROCHA, x - .3, x + 1.3, z, 0, 2.05); F.tampo(ROCHA, x - .3, z - 1.4, x + 1.3, z, 2.05); F.lado(ROCHA, x - .3, z - 1.4, z, 0, 2.05, False); F.lado(ROCHA, x + 1.3, z - 1.4, z, 0, 2.05, True)
    pts = [(x + .5 + .48 * math.cos(math.pi * i / 6), .95 + .5 * math.sin(math.pi * i / 6)) for i in range(7)]
    F.sul(METAL, x + .02, x + .98, z + .05, 0, .97, uv=(160, 240, 170, 240))
    for i in (0, 2, 4): q = [(x + .5, .95), pts[i], pts[i + 1], pts[i + 2]]; F.junta(METAL, (0, 0, 511), [(F.X(a), F.Y(b), F.Z(z + .05), 200, 200) for a, b in q], (0, 0, 1))
def formas_do_bloco(c, r):
    F = R1.F2(c, r); x0, y0 = 32 * c, 32 * r; aqui = lambda x, y: x0 <= x < x0 + 32 and y0 <= y < y0 + 32
    class Alto:                                                           # o mesmo desenhador, com o chao a altura do sitio
        def __init__(s, h): s.h = h
        def __enter__(s): F.Y = lambda v: R1.F2.Y(F, v + s.h / F.esc)
        def __exit__(s, *a): del F.Y
    penhascos(F, c, r); monte(F, c, r)
    for q in P3.ESCADA:
        if aqui(q[0], q[1]): hc, hb = (H2, H1) if q[1] == Z2 else (H1, 0); escada(F, q[0], q[2] + 1, q[1], q[3] + 1, hb, hc)
    for k, q in enumerate(P3.EOLICAS):
        if aqui(*q):
            with Alto(nivel(*q)), V.Solto(F, 'eolica', q[0] + 1, q[1] + 1, None, V.ROTA3, nivel(*q)): eolica(F, *q, k); V.LIGA and V.sombra(F, q[0] + .4, q[1] + .5, q[0] + 1.6, q[1] + 1.5, .1, .6)
    for q in P3.ESPIGUEIROS:
        if aqui(*q):
            with Alto(nivel(*q)), V.Solto(F, 'espigueiro', q[0] + 2.5, q[1] + 1, 'espigueiro 3', V.ROTA3, nivel(*q)): R1.espigueiro(F, *q)
    for (a, b, a1, b1) in P3.MUROS:
        for y in range(b, b1 + 1):
            for x in range(a, a1 + 1):
                if aqui(x, y):
                    with Alto(nivel(x, y)): R1.muro(F, x, y, x + 1, y + 1) if b1 == b else F.caixa(x + .29, y, x + .71, y + 1, (.42, .5, .46)[y % 3])
    for (a, b, a1, b1) in P3.RESSALTO_OESTE:
        if aqui(a, b):
            with Alto(nivel(a, b)): ressalto_oeste(F, a, b, b1 + 1)
    if aqui(PENEDO['x'], PENEDO['y']):
        with V.Solto(F, 'casa penedo', PENEDO['x'] + 4.5, PENEDO['y'] + 3, None, V.ROTA3):
            casa_penedo(F, PENEDO)
            if V.LIGA: px, py = porta_tile(PENEDO); V.bloco3(F, 3, px - .4, px + 1.4, py + .18, py + .5, 0, .1); V.sombra(F, PENEDO['x'] + .2, PENEDO['y'] + 1.5, PENEDO['x'] + 8.8, py + .2, .2, .7)
    if aqui(ABRIGO['x'], ABRIGO['y']):
        with Alto(nivel(ABRIGO['x'], ABRIGO['y'])), V.Solto(F, 'abrigo', ABRIGO['x'] + 2.5, ABRIGO['y'] + 2.5, None, V.ROTA3, nivel(ABRIGO['x'], ABRIGO['y'])): F.casa(ABRIGO['x'], ABRIGO['y'], 'ew', chamine=1.1)
    if (c, r) == (0, 1):                                                  # lancil da calcada a saida da casa de passagem
        for z in (51.86, 54): F.tampo(GRANITO, 6, z, 10, z + .16, .07, uv=(0, 1024, 0, 44)); F.sul(GRANITO, 6, 10, z + .16, 0, .07, uv=(0, 1024, 14, 30))
    if aqui(*P3.GRUTA):
        with V.Solto(F, 'gruta', P3.GRUTA[0] + .5, P3.GRUTA[1] - 1, None, V.ROTA3): boca_da_gruta(F)
    for (a, b, a1, b1) in P3.PONTE:
        if aqui(a, b):
            F.q.setdefault(TOPO, []).extend(G.chao([(x - x0, y - y0) for x in range(a, a1 + 1) for y in range(b, b1 + 1)], y=1088)); F.q.setdefault(GRANITO, []).extend(G.guardas(a - x0, a1 + 1 - x0, b - y0, b1 + 1 - y0, ao_longo='x', alt=470, larg=.22))
            for u0, u1 in ((a - .3, a + .1), (a1 + .9, a1 + 1.3)): F.tampo(TOPO, u0, b, u1, b1 + 1, .15, uv=(0, 100, 0, 512))
            for x in (a, a1 + 1):
                for z in (b, b1 + 1): F.caixa(x - .2, z - .2, x + .2, z + .2, .75)
    return F.q

# ---------- eventos ----------
N, S, O, L = 0, 1, 2, 3
def eventos():
    g = lambda q: (GX + q[0], GY + q[1]); pessoa, porta, placa = R1.pessoa, R1.porta, R1.placa
    pl = [placa(k, *g(q)) for k, q in PLACAS.items()] + [placa(7, *g(PLACA_7B))] + [placa(8, *g((x + i, y + 1))) for (x, y) in P3.ESPIGUEIROS for i in range(5)] + [placa(9, *g((x + i, y + 1))) for (x, y) in P3.EOLICAS for i in (0, 1)] + [placa(10, *g((91, y))) for y in (9, 12)]
    tr = lambda i, fig, n, q, v, vista: pessoa(i, fig, 3000 + n - 1, *g(q), v, treinador=1, vista=vista)
    pe = [tr(0, 346, 71, (14, 51), S, 2), tr(1, 317, 48, (20, 33), O, 2), tr(2, 347, 28, (50, 46), N, 2), tr(3, 345, 74, (66, 28), N, 2), tr(4, 333, 62, (81, 23), L, 2),
          pessoa(5, 87, 7041, *g(P3.ITENS[0]), N, bandeira=1075, mov=0), pessoa(6, 87, 7034, *g(P3.ITENS[1]), N, bandeira=1068, mov=0), pessoa(7, 87, 7029, *g(P3.ITENS[2]), N, bandeira=1065, mov=0), pessoa(8, 87, 7020, *g(P3.ITENS[3]), N, bandeira=1135, mov=0),
          pessoa(9, 41, 11, *g((51, 25)), O), pessoa(10, 331, 12, *g((64, 9)), S)]
    tele = [int(v) for v in os.environ.get('TELE', f'{CAB_OESTE}:1').split(':')]        # so nas copias de teste: a porta oeste leva a qualquer sitio
    po = [porta(*g(q), *tele) for q in PORTAS_O] + [porta(*g(q), CAB_LESTE, 0) for q in PORTAS_L] + [porta(*g(porta_tile(PENEDO)), CAB_PENEDO, 0), porta(*g(porta_tile(ABRIGO)), CAB_ABRIGO, 0), porta(*g((P3.GRUTA[0], P3.GRUTA[1] - 1)), CAB_GRUTA, 0)]
    fig = lambda i, f, sc, x, y, v, **k: pessoa(i, f, sc, x, y, v, **k)
    return {32: R1.ficheiro(pl, pe, po, []),
            95: R1.ficheiro([], [fig(0, 0x149, 13, 6, 4, S), fig(1, 319, 14, 3, 6, L)], [porta(1, 7, 73, 11), porta(10, 7, CAB, 0)], []),
            97: R1.ficheiro([], [fig(0, 0x149, 15, 6, 4, S), fig(1, 34, 16, 9, 7, O)], [porta(1, 7, CAB, 2), porta(10, 7, CAB, 2)], []),
            157: R1.ficheiro([], [fig(0, 331, 17, 5, 5, S)], [porta(4, 8, CAB, 4)], []),
            158: R1.ficheiro([], [fig(0, 341, 18, 5, 5, S)], [porta(4, 8, CAB, 5)], []),
            269: R1.ficheiro([], [fig(0, 87, 7074, 4, 6, N, bandeira=1152, mov=0), fig(1, 87, 7224, 8, 6, N, bandeira=1252, mov=0)], [porta(6, 10, CAB, 6)], [])}
def cabecalhos(arm9):
    h = lambda k: 0xF6BE0 + 24 * k; pp = lambda k, o, v: struct.pack_into('<H', arm9, h(k) + o, v); sec = arm9[h(CAB) + 18]
    arm9[h(CAB) + 1] = AREA; pp(CAB, 8, 471)
    casa = bytes(arm9[h(160):h(160) + 24])
    for k, ev in ((CAB_PENEDO, 157), (CAB_ABRIGO, 158)): arm9[h(k):h(k) + 24] = casa; pp(k, 4, 96); pp(k, 16, ev)
    for k in (CAB_OESTE, CAB_LESTE, CAB_PENEDO, CAB_ABRIGO, CAB_GRUTA): pp(k, 6, 230); pp(k, 8, 471); pp(k, 10, 378); arm9[h(k) + 18] = sec
