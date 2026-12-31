"""Vila Real no jogo: 2 x 2 blocos nas celulas (24..25, 3..4), a leste da Rota 3. A planta vem de plantas/vreal.py. Usado por guim_jogo.py.
Cabecalho 74 (antiga Azalea), eventos 71, guioes 866, textos 564. Centro 166 (eventos 160), loja 165 (eventos 159). Casas: guioes 873, textos 570. Mateus: cabecalho 435 (eventos 390).
Duas alturas: a cidade e Mateus a 0, a margem do Corgo e do Cabril a -2,5. Conjunto de predios e pacote de texturas proprios (vreal_tex.py, area 107)."""
import struct, sys, math, os
sys.path.insert(0, '/home/claude/plantas')
import vreal as PV, genmapa as G, formas
import rota1_jogo as R1, rota3_jogo as R3, braga_jogo as BR, relevo, volume as V
from rota2_jogo import ler
from formas import G as GRANITO, D as TOPO
from braga_jogo import FB, CAL, SALMAO, CREME, SILHAR, JN, SINO, ROSA, ARCO, PVERM, PVERDE, PMAD, RELOGIO, JCASA, AZUL
VW, VH = PV.W, PV.H; CX, CY = 24, 3; GX, GY = CX * 32, CY * 32; AREA = 107
CAB, CAB_CENTRO, CAB_LOJA, CAB_NORTE, CAB_MATEUS, CAB_R3 = 74, 166, 165, 142, 435, 100
CASAS = [203, 204, 205, 228, 229, 230, 234]                            # interiores das casas em que se entra
ROCHA, TABUAS, ASFALTO, META = 'slope', 'sea_rock', 'bridge_b', 'bridge_c'
OY, EW, EH = 32, 96, 128                                                # grelha alargada: um bloco para norte, um para leste e um para sul (so para se ver)
BLOCOS = [(c, r) for r in (0, 1) for c in (0, 1)]; VIZ = [(0, -1), (1, -1), (2, -1), (2, 0), (2, 1), (0, 2), (1, 2), (2, 2)]
B = 2.5                                                                 # altura das escarpas
porta_tile = lambda q: (q['portas'][0][0], q['portas'][0][1] - 1)
P = {q['n'] or q['nome']: q for q in PV.PREDIOS}
ENTRA = [P[3], P[10], P[12], P['casa'], P['Direita'], P['azul'], P['Ferreiros']]      # pela ordem de CASAS
# ---------- relevo ----------
def alt(x, z):
    """altura do terreno num ponto (com as encostas de rocha)."""
    p = R3._perf; u = max(p((x - 40) * 1.5) * p(z - 33), p((x - 36) * 1.5) * p(z - 56), p((50 - x) * 1.5), p(z - 12)); return -B * (1 - max(0, min(1, u)))
def nivel(x, y):
    """altura (inteira) do chao que o gerador faz: em cima ou em baixo; debaixo das escarpas conta como baixo."""
    if y <= 12 and 42 <= x <= 47: return 0
    if x >= 50 or y < 12: return 0
    if (x < 40 and y < 33) or (x < 36 and y < 56): return 0
    return -B
CORTES_X, CORTES_Z = (36, 40, 42, 48, 50), (12, 13, 33, 56)
def alturas(c, r):
    if (c, r) not in BLOCOS or (c, r) == (0, 0): return G.alturas_planas(16.0)
    xo, yo = 32 * c, 32 * r
    if (c, r) == (1, 0): return relevo.bdhc([(32, 0, 41, 32, 0), (41, 0, 49, 13, 0), (41, 13, 49, 22, -B), (41, 22, 49, 24, 0), (41, 24, 49, 32, -B), (49, 0, 64, 32, 0)], [], xo, yo)
    if (c, r) == (0, 1): return relevo.bdhc([(0, 32, 18, 57, 0), (0, 57, 18, 64, -B), (20, 32, 32, 57, 0), (20, 57, 32, 64, -B), (18, 32, 20, 56, 0), (18, 59, 20, 64, -B)], [(18, 56, 20, 59, -B, 0)], xo, yo)
    return relevo.bdhc([(32, 32, 37, 57, 0), (32, 57, 37, 64, -B), (37, 32, 38, 34, 0), (37, 34, 38, 64, -B), (38, 32, 40, 33, 0), (38, 36, 40, 64, -B), (40, 32, 41, 34, 0), (40, 34, 41, 64, -B), (41, 32, 49, 64, -B), (49, 32, 64, 64, 0)], [(38, 33, 40, 36, -B, 0)], xo, yo)
# ---------- chao e colisoes ----------
PLACAS = {1: (8, 43), 2: (53, 23), 3: (17, 9 + 2), 4: (17, 47), 5: (37, 33 - 3), 6: (33, 24)}
PLACAS[3] = (9, 12); PLACAS[5] = (36, 31)
def tipo(x, y):
    if 42 <= x <= 47: return 'agua'
    if y in (64, 65) and x < 48: return 'agua'
    if y >= 66 and x in (40, 41): return 'erva'
    if x in (0, 1) and y < 0: return 'erva'                              # ao pe da rocha da Rota 3 nao ha arvores
    if y < 0 and 12 <= x <= 15 and y >= -14: return 'erva' if x in (12, 15) else 'terra'
    if y >= 64 and x in (48, 49): return 'penhasco'
    return 'arvore'
def preparar(mapas):
    g = PV.grelha(); T = [[g[y][x] if 0 <= y < VH and x < VW else tipo(x, y) for x in range(EW)] for y in range(-OY, EH - OY)]; reserva = {}; pred = {}; extra = {k: set() for k in ('passadico', 'asfalto', 'jardim', 'sebe', 'vinha')}
    t = lambda x, y: T[y + OY][x]
    def poe(x, y, v): T[y + OY][x] = v
    def fecha(x0, y0, x1, y1, v=0x8000):
        for y in range(y0, y1 + 1):
            for x in range(x0, x1 + 1): reserva[(x, y)] = v
    def predio(reg, dx, dy, x, y, h=0):
        b = (x // 32, y // 32); q = bytearray(G.predio_bytes(reg, dx - 32 * b[0], dy - 32 * b[1])); struct.pack_into('<i', q, 8, struct.unpack_from('<i', q, 8)[0] + int(h * 16 * 4096)); pred[b] = pred.get(b, b'') + bytes(q)
    p2, r2 = ler(mapas[2]); p5, r5 = ler(mapas[5]); po5 = lambda x, y: struct.unpack_from('<H', p5, 2 * (y * 32 + x))[0]; reg = lambda k: r5[48 * k:48 * k + 48]
    for y in range(-OY, EH - OY):
        for x in range(EW):
            k = t(x, y)
            if k == 'alta' and x == 41 or x in (0, 1) and y < 34 and k == 'arvore': poe(x, y, 'erva'); k = 'erva'
            if 12 <= x <= 14 and 11 <= y <= 15: poe(x, y, 'calcada'); reserva[(x, y)] = 0x8000; continue
            if x == 33 and y in (44, 45): poe(x, y, 'erva'); k = 'erva'
            if k in extra: extra[k].add((x, y)); poe(x, y, 'erva')
            if k in ('jardim', 'sebe', 'vinha'): reserva[(x, y)] = 0x8000
            if k == 'penhasco' and y < 12: poe(x, y, 'erva'); reserva[(x, y)] = 0x8000
            elif k == 'queda': poe(x, y, 'agua'); reserva[(x, y)] = 0x8000
            elif k == 'penhasco': reserva[(x, y)] = 0x8000
            if x >= VW and y in (24, 25): extra['asfalto'].add((x, y)); poe(x, y, 'erva')
    for q in PV.PREDIOS:
        for y in range(q['y'], q['y'] + q['h']):
            for x in range(q['x'], q['x'] + q['w']): poe(x, y, 'erva'); reserva[(x, y)] = 0x8000
        px, py = porta_tile(q)
        if q['tipo'] in ('centro', 'loja'):
            ox, oy, ks = (20, 7, (4, 5)) if q['tipo'] == 'centro' else (11, 7, (2, 3)); reserva[(px, py)] = po5(ox, oy)
            for k in ks: predio(reg(k), px - ox, py - oy, px, py)
        elif q in ENTRA or q['tipo'] == 'mateus': reserva[(px, py)] = po5(3, 15); predio(reg(7), px - 3, py - 15, px, py)
    nx, ny = 13, 9; predio(r2[0:48], nx - 18, ny - 5, nx, ny)            # casa de passagem para a Rota 4
    for i in (0, 1): reserva[(nx + i, ny)] = 0x066e
    for y in (44, 45): reserva[(0, y)] = 0x066d                          # porta leste da casa de passagem da Rota 3
    for (x0, y0, x1, y1) in PV.LAGO: fecha(x0, y0, x1, y1); [poe(x, y, 'erva') for y in range(y0, y1 + 1) for x in range(x0, x1 + 1)]
    for (x0, y0, x1, y1) in PV.ESCADA:
        for y in range(y0, y1 + 1):
            for x in range(x0, x1 + 1): poe(x, y, 'terra'); reserva[(x, y)] = 0
    (x0, y0, _, _), = PV.QUEDA; b = (x0 // 32, y0 // 32); r = bytearray(48); f = lambda v: int(round(v * 4096))
    struct.pack_into('<I3i3i3i', r, 0, 319, f((x0 + 3 - 32 * b[0] - 16) * 16), f((1 - B - .17) * 16), f((y0 - 32 * b[1] - 16 + .02) * 16), 0, 0, 0, f(.618), f(.61), f(1)); pred[b] = pred.get(b, b'') + bytes(r)
    for (x, y) in PV.ESTATUA + PV.PELOURINHO: fecha(x, y, x, y)
    for q in PV.MUROS + [(61, 24, 61, 25)]: fecha(*q)
    for k, (x, y) in PLACAS.items(): fecha(x, y, x, y); predio(reg(0), x - 10, y - 12, x, y, nivel(x, y))
    pontes = set((x, y) for q in PV.PONTE for y in range(q[1], q[3] + 1) for x in range(q[0], q[2] + 1))
    for (x, y) in pontes: poe(x, y, 'agua' if 42 <= x <= 47 else 'penhasco')
    ARV = []; feito = set(); L = lambda x, y: t(x, y) if 0 <= x < EW and -OY <= y < EH - OY else None; dura = lambda x, y: L(x, y) in ('calcada', 'terra') or any((x, y) in extra[k] for k in ('asfalto', 'jardim', 'passadico'))
    for by in range(-OY, EH - OY, 2):
        for bx in range(0, EW, 2):
            c = [(bx + i, by + j) for i in (0, 1) for j in (0, 1)]
            if any(t(*q) != 'arvore' or q in reserva for q in c) or any(dura(x, by - k) for k in (1, 2) for x in (bx, bx + 1)): continue
            if len(set(nivel(*q) for q in c)) > 1 or (by == 56 and bx < 40): continue
            ARV.append((bx, by)); feito.update(c)
    for y in range(-OY, EH - OY):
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
    for x in range(41, 49):                                              # a agua do Corgo por cima da queda nao se liga a de baixo
        for y in range(-OY, 12): perm[y + OY][x] = 0x8000 if perm[y + OY][x] == 0x15 else perm[y + OY][x]
    for y in range(-OY, EH - OY):
        for x in range(EW):
            if (y < 0 or y >= VH or x >= VW) and perm[y + OY][x] != 0x15: perm[y + OY][x] = 0x8000
    return T, perm, ARV, pred, extra
# ---------- escarpas, ponte e passadicos ----------
def escarpas(F, T, c, r):
    x0, y0 = 32 * c, 32 * r; tt = lambda x, y: T[y + OY][x] if 0 <= x < EW and -OY <= y < EH - OY else None
    cel = set((x, y) for y in range(max(12, y0), y0 + 32) for x in range(x0, x0 + 32) if tt(x, y) == 'penhasco')
    PF = [p for p, _ in R3.PERFIL]; xs = sorted(set(range(x0, x0 + 33)) | set(a + p / 1.5 for a in (36, 40) for p in PF if x0 <= a + p / 1.5 <= x0 + 32) | set(50 - p / 1.5 for p in PF if x0 <= 50 - p / 1.5 <= x0 + 32))
    zs = sorted(set(range(y0, y0 + 33)) | set(a + p for a in (12, 33, 56) for p in PF if y0 <= a + p <= y0 + 32)); canto = lambda z: any(a - .01 <= z <= a + 3.01 for a in (12, 33, 56))
    junto = lambda v, l: v % 32 == 0 or v in (12, 33, 36, 40, 50, 56) or v != int(v) or not any(0 < abs(v - w) < .17 for w in l); xs = [v for v in xs if junto(v, xs)]; zs = [v for v in zs if junto(v, zs)]      # sem linhas quase coladas (dobravam-se com o tremor)
    def pt(x, z):
        if (abs(x - 48.03) < .05 or abs(x - 41.97) < .05) and alt(x, z) < -B + .1: return (47.9 if x > 45 else 42.1, -B + .02, z)      # o pe da rocha mete-se na agua
        h = alt(x, z); dx, dz = alt(x + .05, z) - alt(x - .05, z), alt(x, z + .05) - alt(x, z - .05)
        if -B + .15 < h < -.12 and z % 32 and x % 32 and min(abs(dx), abs(dz)) < .01: k = R3._h(x * 8, z * 8, 5) - .5; x += k * .16 if abs(dx) > abs(dz) else 0; z += k * .2 if abs(dz) >= abs(dx) else 0; h += (R3._h(x * 7, z * 9, 6) - .5) * .18
        return (x, h, z)
    for i in range(len(xs) - 1):
        j = 0
        while j < len(zs) - 1:
            k = j + 1; xm = (xs[i] + xs[i + 1]) / 2; dentro = lambda m: (int(xm), int((zs[m] + zs[m + 1]) / 2)) in cel
            if not dentro(j): j = k; continue
            if not canto(zs[j]) and k < len(zs) - 1 and dentro(k) and not canto(zs[k + 1]): k += 1
            a, b, c_, d = pt(xs[i], zs[j]), pt(xs[i + 1], zs[j]), pt(xs[i + 1], zs[k]), pt(xs[i], zs[k]); zm = (zs[j] + zs[k]) / 2; ex, ez = abs(alt(xm + .1, zm) - alt(xm - .1, zm)), abs(alt(xm, zm + .1) - alt(xm, zm - .1))
            uv = [((q[2] * 256, (6 - q[1]) * 220 + (q[0] if q[0] < 45 else -q[0]) * 90) if ex > ez else (q[0] * 256, (6 - q[1]) * 220 + q[2] * 90)) for q in (a, b, c_, d)]; mu, mv = min(u for u, _ in uv) // 512 * 512, min(v for _, v in uv) // 512 * 512
            R3.face(F, ROCHA, [a, b, c_, d], [(u - mu, v - mv) for u, v in uv]); j = k
def rodape(F, c, r):
    """a rocha desce ate a agua dos dois lados do Corgo (o rio fica mais fundo do que a margem)."""
    if c != 1 or r not in (0, 1): return
    for x, z0, z1, l in ((47.9, 14 if r == 0 else 32, 32 if r == 0 else 64, 0),) + (((42.1, 14, 32, 1),) if r == 0 else ((42.1, 32, 33, 1),)):
        for z in range(z0, z1, 4):
            e = min(z + 4, z1); q = [(x, -B + .03, z), (x, -B + .03, e), (x, -B - .8, e), (x, -B - .8, z)]; q = q[::-1] if l == 0 else q
            F.junta(ROCHA, (300 if l else -300, 400, 0), [(F.X(p), F.Y(h), F.Z(w), int((w - z) * 256), int((.03 - B - h) * 256)) for p, h, w in q], (1 if l else -1, 0, 0))
def fundos(F, c, r):
    """rocha lisa por tras das escarpas viradas a sul: tapa as frinchas da prateleira."""
    for a, x0, x1 in ((56, 0, 36), (33, 36, 40)):
        u, v = max(x0, 32 * c), min(x1, 32 * c + 32)
        if a // 32 == r and u < v:
            for x in range(u, v, 8): F.sul(ROCHA, x, min(x + 8, v), a + .9, -B - .1, -B * .52, uv=(0, (min(x + 8, v) - x) * 256, 0, 270))
def costura_rota3(F, r):
    """a Rota 3 fica mais alta a oeste: a rocha que segura esse degrau, virada para a cidade."""
    y0 = 32 * r; h = lambda z: R3.H1 * R3._perf(z - R3.Z1) + (R3.H2 - R3.H1) * R3._perf(z - R3.Z2); zs = sorted(set(range(y0, y0 + 33, 4)) | set(a + p for a in (R3.Z1, R3.Z2) for p, _ in R3.PERFIL if y0 <= a + p <= y0 + 32))
    for a, b in zip(zs, zs[1:]):
        if max(h(a), h(b)) < .05: continue
        q = [(0, h(b), b), (0, h(a), a), (0, -.05, a), (0, -.05, b)]; m = int(a // 2 * 512)
        F.junta(ROCHA, (300, 400, 0), [(F.X(p), F.Y(max(q_, -.05)), F.Z(s), int(s * 256) - m, int((6 - q_) * 256)) for p, q_, s in q], (1, 0, 0))
def murete(F, c, r):
    """guarda baixa de granito na beira das escarpas da Vila Velha (miradouro), aberta na escada."""
    if r != 1: return
    for a, b in ((0, 17.6), (20.4, 32), (32, 36)):
        if a // 32 == c:
            for x in range(int(a), int(b) + (b % 1 > 0), 4):
                u, v = max(a, x), min(b, x + 4); F.caixa(u, 56.02, v, 56.24, .36); F.caixa(u - .02, 55.96, u + .26, 56.3, .52)
def queda(F):
    """paredes de rocha e agua por baixo da espuma."""
    x0, x1, z = 42, 48, 12; F.sul(ROCHA, x0, x1, z + 1.05, -B - .3, -B + 1.85, uv=(0, 1536, 0, 550)); pass
def ponte(F):
    """ponte de granito por cima do vale: tabuleiro, guardas, talhamares e arcos fingidos."""
    a, b, z0, z1 = 40, 50, 22, 24
    for x in range(a, b, 2): F.tampo(TOPO, x, z0, x + 2, z1, .07, uv=(0, 512, 0, 512))
    F.sul(GRANITO, a, b, z1, -.55, .07, uv=(0, (b - a) * 256, 0, 158))
    for z, e in ((z0, -.02), (z1, .02)):
        for x in range(a, b, 5): F.caixa(x + .1, z - .11 + e, x + 4.9, z + .11 + e, .42, base=.07)
        for x in (a, a + 5, b): F.caixa(x - .2, z - .2 + e, x + .2, z + .2 + e, .72, base=.07)
    for x in (43.3, 46.7):
        F.caixa(x - .5, z0 + .1, x + .5, z1 + .16, B - .5, base=-B - .05, topo=False); F.piramide(x - .5, z1 - .1, x + .5, z1 + .5, -1.35, -.75)
        F.caixa(x - .5, z1 + .1, x + .5, z1 + .46, B - 1.35, base=-B - .05)
def tabuleiro(F, cel, x0, y0):
    """passadico de madeira: um pouco acima do chao, com frente e corrimao do lado do rio."""
    aqui = set((x, y) for (x, y) in cel if x0 <= x < x0 + 32 and y0 <= y < y0 + 32); h = .1
    for (a, b, a1, b1) in G.retangulos([(x - x0, y - y0) for x, y in aqui]):
        for y in range(b, b1, 4):
            for x in range(a, a1, 4): u, v = min(x + 4, a1), min(y + 4, b1); F.tampo(TABUAS, x + x0, y + y0, u + x0, v + y0, h, uv=(0, (u - x) * 256, 0, (v - y) * 256))
    for (x, y) in aqui:
        if (x, y + 1) not in cel: F.sul(TABUAS, x, x + 1, y + 1, -.1, h, uv=(0, 256, 70, 120))
        leste, sul = (x + 1, y) not in cel, (x, y + 1) not in cel
        if y >= 36 and (leste and x == 40 or sul and y == 60):
            if (x + y) % 2 == 0: F.caixa_de(TABUAS, (0, 60, 0, 60), x + (.86 if leste else .43), y + (.86 if sul else .43), x + (.98 if leste else .57), y + (.98 if sul else .57), .62, base=h)
            if leste: F.caixa_de(TABUAS, (0, 200, 0, 40), x + .88, y, x + .96, y + 1, .08, base=h + .5)
            if sul: F.caixa_de(TABUAS, (0, 200, 0, 40), x, y + .88, x + 1, y + .96, .08, base=h + .5)
# ---------- edificios ----------
def corpo(F, faixa, x0, x1, z0, zf, h, cume=.8, soco=True):
    """corpo de solar: paredes, cunhais, cornija e telhado de duas aguas."""
    F.bloco(faixa, x0, z0, x1, zf, h, topo=False, acaba=True); F.telhado_ew(x0 - .08, z0 - .08, x1 + .08, zf + .1, h, h + cume)
    for a in (x0, x1 - .3): F.parede(SILHAR, a, a + .3, zf + .06, 0, h)
    V.moldura(F, x0 - .04, x1 + .04, zf + .02, h - .22, h, .12)
    if soco: F.parede(SILHAR, x0, x1, zf + .05, 0, .24)
def camara(F, q):
    """Camara Municipal: fachada de cal com dois pisos, corpo central com frontao e a dupla escadaria de granito."""
    x, zf = q['x'], q['y'] + 6.1; w = q['w']; m = x + w / 2
    corpo(F, CAL, x + .15, x + w - .15, zf - 3.6, zf, 3.0)
    for a in (.55, 1.75, 2.95, 9.05, 10.25, 11.45):
        F.vao(JN, x + a, x + a + 1, zf, .3, 1.35); F.vao(JN, x + a, x + a + 1, zf, 1.62, 2.7)
    V.moldura(F, x + .15, x + w - .15, zf + .02, 1.4, 1.55, .08)
    F.bloco(CAL, m - 2.3, zf - 1, m + 2.3, zf + .16, 3.1, topo=False); zc = zf + .16; F.empena_sul(m - 2.5, m + 2.5, zc + .05, 3.1, 4.05); F.telhado_ns(m - 2.5, zf - 2.4, m + 2.5, zc - .05, 3.05, 4.0, empena=False)
    V.moldura(F, m - 2.4, m + 2.4, zc + .02, 2.94, 3.14, .14); F.vao(RELOGIO, m - .36, m + .36, zc + .05, 3.2, 3.9)
    for a in (-2.3, 2.0): F.parede(SILHAR, m + a, m + a + .3, zc + .06, 0, 2.95)
    for a in (-1.7, .74): F.vao(JN, m + a, m + a + .96, zc, 1.7, 2.75)
    F.vao(PMAD, m - .62, m + .62, zc, 1.12, 2.8)                                                     # porta nobre, ao cimo das escadas
    V.bloco3(F, SILHAR, m - 1.0, m + 1.0, zc, zc + .56, 0, 1.12); F.vao(PMAD, m - .55, m + .55, zc + .56, 0, 1.0)      # patamar, com a porta terrea por baixo
    for s in (-1, 1):
        for k in range(5): a, b = m + s * (1.0 + .32 * k), m + s * (1.32 + .32 * k); V.bloco3(F, SILHAR, min(a, b), max(a, b), zc, zc + .56, 0, 1.12 - .2 * (k + .8))
        V.varanda(F, min(m + s * .98, m + s * .5), max(m + s * .98, m + s * .5), zc + .1, 1.14, .5)
    for a in (.35, w - .35): F.urna(x + a, zf - .1, 3.0)
    V.sombra(F, x + .15, zf - 3.6, x + w - .15, zf + .5, .2, .8)
def solar_pedra(F, q):
    """Casa dos Marqueses (Casa do Arco): granito, arco manuelino e janelas geminadas."""
    x, zf = q['x'], q['y'] + 4.15; w = q['w']; F.caixa(x + .2, zf - 3, x + w - .2, zf, 2.75, topo=False); F.telhado_ew(x + .1, zf - 3.1, x + w - .1, zf + .1, 2.75, 3.6); m = x + w / 2
    V.moldura(F, x + .2, x + w - .2, zf, 2.55, 2.75, .12); V.moldura(F, x + .2, x + w - .2, zf, 1.5, 1.64, .07); F.vao(ARCO, m - .95, m + .95, zf, .02, 1.46); F.vao(PMAD, m - .55, m + .55, zf + .02, 0, 1.25)
    for a in (.55, 5.45): F.vao(JN, x + a, x + a + 1, zf, .4, 1.4)
    for a in (.6, 1.95, 4.05, 5.4): F.vao(JCASA, x + a, x + a + 1, zf, 1.68, 2.5)
    F.vao(JCASA, m - .5, m + .5, zf, 1.68, 2.5)
    for a in (.4, w - .4): F.piramide(x + a - .18, zf - .3, x + a + .18, zf + .06, 2.75, 3.5)
    V.sombra(F, x + .2, zf - 3, x + w - .2, zf + .1, .22, .7)
def diogo_cao(F, q):
    """Casa de Diogo Cao: casa medieval de granito, com escada de pedra por fora e alpendre."""
    x, y = q['x'], q['y']; F.casa(x, y, 'ew', chamine=1.1); zf = y + 4.18
    for k in range(4): V.bloco3(F, SILHAR, x + 3.75 + .28 * k, x + 4.03 + .28 * k, zf, zf + .46, 0, 1.0 - .24 * k)
    V.coluna(F, x + .45, zf + .34, .1, 0, 1.55); V.coluna(F, x + 1.5, zf + .34, .1, 0, 1.55); F.caixa(x + .3, zf, x + 1.66, zf + .46, .14, base=1.55)
def se(F, q):
    """Se de Vila Real: igreja gotica de granito, com contrafortes, portal em arco, oculo e uma torre sineira."""
    x, zf = q['x'], q['y'] + 8.15; a, b = x + .3, x + 7.3; m = (a + b) / 2
    F.caixa(a, zf - 6, b, zf, 3.4, topo=False); F.telhado_ns(a - .1, zf - 6.1, b + .1, zf + .06, 3.4, 5.0)
    for u in (a + .1, m - 1.75, m + 1.75, b - .1): V.bloco3(F, SILHAR, u - .24, u + .24, zf, zf + .3, 0, 2.7); F.piramide(u - .24, zf, u + .24, zf + .3, 2.7, 3.2)
    F.vao(PVERM, m - .95, m + .95, zf, 0, 1.95); V.anel(F, m, 1.32, .98, .72, .12, zf, .16); F.vao(ROSA, m - .8, m + .8, zf, 2.35, 3.95)
    for u in (a + .62, b - 1.42): F.vao(JN, u, u + .8, zf, .9, 2.2)
    F.caixa(m - .07, zf - .2, m + .07, zf - .06, .75, base=4.95); F.caixa(m - .26, zf - .2, m + .26, zf - .06, .13, base=5.38)
    t0, t1 = x + 7.4, x + 10.5; F.caixa(t0, zf - 3, t1, zf - .1, 5.2)
    for h_ in (1.8, 3.45): V.moldura(F, t0, t1, zf - .1, h_, h_ + .16, .09)
    F.vao(SINO, t0 + .8, t1 - .8, zf - .1, 3.7, 5.05); F.vao(JCASA, t0 + 1.05, t1 - 1.05, zf - .1, 2.2, 3.0); F.caixa(t0 - .1, zf - 3.1, t1 + .1, zf, .18, base=5.2); F.piramide(t0 + .5, zf - 2.5, t1 - .5, zf - .6, 5.38, 6.7)
    for u in (t0 + .22, t1 - .22): F.piramide(u - .2, zf - .42, u + .2, zf - .02, 5.38, 6.0)
    V.sombra(F, a, zf - 6, t1, zf + .2, .25, .9)
def capela_nova(F, q):
    """Capela Nova: fachada barroca estreita e curva entre duas ruas, com colunas, frontao, relogio e urnas."""
    x, zf = q['x'], q['y'] + 6.2; a, b = x + .35, x + 4.65; m = x + 2.5
    F.bloco(CAL, a, zf - 5, b, zf - .3, 3.4, topo=False); F.telhado_ns(a - .06, zf - 5.05, b + .06, zf - .25, 3.4, 4.5, empena=False)
    F.bloco(CAL, m - 1.2, zf - .5, m + 1.2, zf, 3.6, topo=False)
    for u, r, h_ in ((a + .16, .2, 3.3), (m - 1.12, .22, 3.5), (m + 1.12, .22, 3.5), (b - .16, .2, 3.3)): z_ = zf + (.1 if abs(u - m) < 1.5 else -.18); V.bloco3(F, SILHAR, u - r * 1.2, u + r * 1.2, z_ - .25, z_ + .28, 0, .35); V.coluna(F, u, z_, r, .35, h_, 4)
    V.moldura(F, a - .1, m - 1.1, zf - .28, 3.25, 3.5, .16); V.moldura(F, m + 1.1, b + .1, zf - .28, 3.25, 3.5, .16); V.moldura(F, m - 1.42, m + 1.42, zf + .02, 3.45, 3.72, .2)
    F.empena_sul(m - 1.5, m + 1.5, zf + .04, 3.72, 4.7); F.vao(RELOGIO, m - .34, m + .34, zf + .06, 3.8, 4.45); F.vao(PVERDE, m - .68, m + .68, zf, 0, 1.75); F.vao(JN, m - .6, m + .6, zf, 1.95, 3.2)
    for u in (a + .3, b - 1.05): F.vao(JCASA, u, u + .75, zf - .3, 1.2, 2.0)
    for u in (a + .16, b - .16): F.urna(u, zf - .4, 3.5)
    for u in (m - 1.3, m + 1.3): F.urna(u, zf - .1, 3.72)
    F.caixa(m - .06, zf - .14, m + .06, zf - .02, .7, base=4.65); F.caixa(m - .24, zf - .14, m + .24, zf - .02, .12, base=5.05); V.sombra(F, a, zf - 5, b, zf + .25, .22, .8)
def sao_pedro(F, q):
    """Igreja de Sao Pedro: cal e granito, com duas torres sineiras de cupula e faixa de azulejo."""
    x, zf = q['x'], q['y'] + 6.15; w = q['w']; m = x + w / 2; F.bloco(CAL, x + 1.6, zf - 5, x + 5.4, zf - .12, 3.0, topo=False); F.telhado_ns(x + 1.5, zf - 5.1, x + 5.5, zf - .1, 3.0, 4.1, empena=False); F.empena_sul(x + 1.6, x + 5.4, zf - .08, 3.0, 4.15)
    F.sul(AZUL, x + 1.9, x + 5.1, zf - .08, 1.95, 2.8); V.moldura(F, x + 1.7, x + 5.3, zf - .1, 2.82, 3.02, .14); V.moldura(F, x + 1.7, x + 5.3, zf - .1, 1.76, 1.92, .08); F.vao(PVERM, m - .75, m + .75, zf - .12, 0, 1.7); F.vao(ROSA, m - .5, m + .5, zf - .06, 1.9, 2.84); F.vao(RELOGIO, m - .3, m + .3, zf - .06, 3.12, 3.72)
    for a in (x + .1, x + 5.2):
        F.bloco(CAL, a, zf - 1.7, a + 1.7, zf, 4.0, acaba=True)
        for u in (0, 1.4): F.parede(SILHAR, a + u, a + u + .3, zf + .06, 0, 4.0)
        F.vao(JN, a + .4, a + 1.3, zf, .7, 1.7); F.vao(SINO, a + .36, a + 1.34, zf, 2.75, 3.9); V.moldura(F, a - .05, a + 1.75, zf + .02, 2.3, 2.5, .12); V.moldura(F, a - .08, a + 1.78, zf + .02, 3.96, 4.18, .15)
        V.torno(F, a + .85, zf - .85, [(.8, 4.05), (.76, 4.4), (.55, 4.75), (.25, 4.95), (.1, 5.0), (.08, 5.35)], V.PED, 8); F.tampo(TOPO, a - .05, zf - 1.75, a + 1.75, zf + .05, 4.1)
        for u in (.12, 1.58): F.urna(a + u, zf - .12, 4.12)
    V.sombra(F, x + .1, zf - 5, x + w - .1, zf + .1, .25, .8)
def sao_dinis(F, q):
    """Igreja de Sao Dinis: pequena, romanica, de granito, com campanario ao lado."""
    x, zf = q['x'], q['y'] + 5.15; a, b = x + .3, x + 3.8; m = x + 2.5
    F.caixa(a, zf - 4, x + 4.7, zf, 2.3, topo=False); F.telhado_ns(a - .12, zf - 4.1, x + 4.82, zf + .1, 2.3, 3.5)
    F.vao(PMAD, m - .7, m + .7, zf, 0, 1.6); V.anel(F, m, 1.09, .72, .52, .1, zf, .14); F.vao(ROSA, m - .42, m + .42, zf, 1.85, 2.65)
    for u in (a + .1, x + 4.6): V.bloco3(F, SILHAR, u - .2, u + .2, zf, zf + .24, 0, 1.9)
    V.seteira(F, a + .75, zf, .9); V.seteira(F, x + 3.95, zf, .9); F.caixa(m - .55, zf - .55, m + .55, zf - .1, 1.0, base=3.2); F.vao(SINO, m - .36, m + .36, zf - .1, 3.25, 4.1); F.piramide(m - .6, zf - .6, m + .6, zf - .05, 4.2, 4.75); V.sombra(F, a, zf - 4, x + 4.7, zf + .15, .2, .7)
def museu(F, q):
    """Museu da Vila Velha: cal, dois pisos e uma torre baixa envidracada."""
    x, zf = q['x'], q['y'] + 5.15; w = q['w']; m = x + w / 2; corpo(F, CAL, x + .15, x + w - .15, zf - 3.4, zf, 2.7)
    for a in (.55, 1.65, 4.35, 5.45): F.vao(JN, x + a, x + a + .92, zf, .35, 1.35); F.vao(JN, x + a, x + a + .92, zf, 1.55, 2.5)
    F.vao(PVERDE, m - .65, m + .65, zf, 0, 1.5); F.vao(JN, m - .5, m + .5, zf, 1.6, 2.5); V.varanda(F, m - .8, m + .8, zf, 1.56, .34); V.moldura(F, x + .15, x + w - .15, zf + .02, 1.4, 1.52, .07); V.sombra(F, x + .15, zf - 3.4, x + w - .15, zf + .1, .22, .7)
def mateus(F, q):
    """Palacio de Mateus: corpo central recuado com escadaria dupla e brasao, duas alas com frontoes e uma floresta de pinaculos."""
    x, y = q['x'], q['y']; w = q['w']; m = x + w / 2; zf = y + 7.18; zc = zf - 1.5
    corpo(F, CAL, x + 3.7, x + w - 3.7, zc - 2.8, zc, 3.3, soco=False)
    for a in (-2.3, 1.36): F.vao(JN, m + a, m + a + .94, zc, 1.8, 2.95); F.vao(JCASA, m + a, m + a + .94, zc, .35, 1.2)
    F.bloco(CAL, m - 1.05, zc - .6, m + 1.05, zc + .1, 3.6, topo=False); F.empena_sul(m - 1.25, m + 1.25, zc + .14, 3.6, 4.55); V.moldura(F, m - 1.2, m + 1.2, zc + .12, 3.42, 3.64, .14); F.vao(PMAD, m - .62, m + .62, zc + .1, 1.3, 2.95); V.anel(F, m, 3.98, .16, .2, .1, zc + .16, .1, 0, 360, 8)
    # escadaria dupla: patamar com a porta por baixo e dois lancos
    V.bloco3(F, SILHAR, m - 1.15, m + 1.15, zc, zf, 0, 1.3)
    for s in (-1, 1):
        for k in range(6): a, b = m + s * (1.15 + .27 * k), m + s * (1.42 + .27 * k); V.bloco3(F, SILHAR, min(a, b), max(a, b), zc + .35, zf - .1, 0, 1.3 - .2 * (k + .8))
        V.varanda(F, min(m + s * 1.1, m + s * .3), max(m + s * 1.1, m + s * .3), zf - .26, 1.32, .26)
        F.urna(m + s * 1.0, zf - .16, 1.3)
    V.porta_casa(F, m, zf)
    for a, chave in ((x + .1, 0), (x + w - 3.8, 1)):                                                   # alas
        b = a + 3.7; mm = (a + b) / 2; corpo(F, CAL, a, b, zf - 5.6, zf, 3.0, .7); F.bloco(CAL, mm - 1.1, zf - .5, mm + 1.1, zf + .05, 3.3, topo=False); F.empena_sul(mm - 1.3, mm + 1.3, zf + .1, 3.3, 4.1); V.moldura(F, mm - 1.25, mm + 1.25, zf + .06, 3.12, 3.34, .13)
        for u in (-1.6, .66): F.vao(JN, mm + u, mm + u + .94, zf + (.0 if u < -1.2 else .0), 1.7, 2.8); F.vao(JCASA, mm + u, mm + u + .94, zf, .35, 1.2)
        F.vao(JN, mm - .5, mm + .5, zf + .05, 1.7, 2.9); F.vao(JCASA, mm - .5, mm + .5, zf + .05, .35, 1.2)
        for u in (a + .2, mm - 1.1, mm + 1.1, b - .2): F.piramide(u - .16, zf - .3, u + .16, zf + .04, 3.3 if abs(u - mm) < 1.3 else 3.0, 4.6 if abs(u - mm) < 1.3 else 4.2)
    for u in (-2.6, -1.1, 1.1, 2.6): F.piramide(m + u - .15, zc - .3, m + u + .15, zc + .04, 3.4, 4.7)
    V.sombra(F, x + .1, zf - 5.6, x + w - .1, zf + .1, .25, .3)
def bronze(F, cx, cz):
    """figura de marinheiro em bronze escuro, num pedestal claro com arestas."""
    m = V.POR; esc = [(60, 80), (180, 80), (180, 210), (60, 210)]; cinza = [(80, 90), (120, 90), (120, 120), (80, 120)]
    for r, h0, h1 in ((.62, .34, .5), (.46, .5, 1.45), (.56, 1.45, 1.6)): V.bloco3(F, SILHAR, cx - r, cx + r, cz - r, cz + r, h0, h1); F.tampo(TOPO, cx - r, cz - r, cx + r, cz + r, h1)
    for s in (-.13, .13): V.torno(F, cx + s, cz, [(.13, 1.6), (.11, 2.25)], m, 6, esc)
    V.torno(F, cx, cz, [(.25, 2.2), (.27, 2.5), (.34, 2.95), (.12, 3.08)], m, 8, esc); F.caixa_de(V.TER, (40, 90, 40, 90), cx - .19, cz - .17, cx + .19, cz + .17, .34, base=3.06)
    preto = (176, 220, 184, 232); F.caixa_de(V.MET, preto, cx - .27, cz - .22, cx + .27, cz + .26, .07, base=3.4); F.caixa_de(V.MET, (140, 180, 20, 60), cx - .24, cz - .2, cx + .24, cz + .2, .16, base=3.47)
    for s in (-1, 1): F.caixa_de(m, (60, 180, 80, 210), cx + s * .4 - .09, cz - .1, cx + s * .4 + .09, cz + .12, .75, base=2.15)
    V.sombra(F, cx - .5, cz - .5, cx + .55, cz + .55, .3, .5)
def estatua(F, x, y):
    """Carvalho Araujo: marinheiro de bronze num pedestal alto de granito."""
    F.estatua(x, y)
def pelourinho(F, x, y):
    cx, cz = x + .5, y + .5
    for r, h in ((.5, .14), (.38, .28)): F.caixa(cx - r, cz - r, cx + r, cz + r, .14, base=h - .14)
    V.torno(F, cx, cz, [(.17, .28), (.12, .42), (.12, 1.9), (.2, 2.0), (.2, 2.12), (.28, 2.2), (.28, 2.45), (.12, 2.6), (.05, 2.95)], V.PED, 8); V.sombra(F, x + .1, y + .1, x + .9, y + .9, .1, .3)
def muralha(F, a, b, a1):
    F.caixa(a, b + .2, a1 + 1, b + .85, 1.05); n = max(2, int((a1 + 1 - a) / .8)); e = (a1 + 1 - a) / n
    for k in range(n):
        if R3._h(a + k, b, 9) > .25: V.ameia(F, a + e * k + .1, a + e * (k + 1) - .16, b + .55, b + .85, 1.05, .34)
    V.adarve(F, a, a1 + 1, b + .2, b + .55, 1.05); V.sombra(F, a, b + .2, a1 + 1, b + .85, .15, .3)
def lago(F, r):
    x0, y0, x1, y1 = r[0], r[1], r[2] + 1, r[3] + 1; F.bacia(x0, y0, x1, y1, .3, .3)
def formas_do_bloco(T, extra, c, r):
    F = FB(c, r); x0, y0 = 32 * c, 32 * r; aqui = lambda x, y: x0 <= x < x0 + 32 and y0 <= y < y0 + 32; escarpas(F, T, c, r); fundos(F, c, r); rodape(F, c, r); murete(F, c, r)
    if c == 0 and r <= 1: costura_rota3(F, r)
    solto = lambda nome, q, chave=None: V.Solto(F, nome, q['x'] + q['w'] / 2, q['y'] + q['h'] / 2, chave, V.BRAGA)
    for x in range(x0, x0 + 32, 2):                                       # estrada do circuito
        if (x, 24) in extra['asfalto'] and y0 == 0: F.tampo(ASFALTO, x, 24, x + 2, 26, .03, uv=(0, 512, 0, 512))
    if aqui(61, 24):
        with V.Solto(F, 'cancela', 61.5, 25, None, V.BRAGA): F.cancela(61.5, 24, 26)
    if aqui(57, 24): F.tampo(META, 57, 24.12, 58.5, 25.88, .05, uv=(0, 384, 0, 384 - 8))
    F.h0 = -B if y0 >= 32 else 0; tabuleiro(F, extra['passadico'], x0, y0); F.h0 = 0
    if aqui(42, 12): queda(F)
    if aqui(40, 22): ponte(F)
    for (a, b, a1, b1) in PV.ESCADA:
        if aqui(a, b): R3.escada(F, a, a1 + 1, b, b1 + 1, -B, 0)
    for q in PV.PREDIOS:
        if not aqui(q['x'], q['y']): continue
        f = {'camara': camara, 'se': se, 'capela': capela_nova, 'museu': museu, 'mateus': mateus}.get(q['tipo']) or {3: diogo_cao, 6: solar_pedra, 9: sao_pedro, 16: sao_dinis}.get(q['n'])
        if f:
            with solto(f.__name__, q): f(F, q)
        elif q['tipo'] in ('casa', 'azul'): k = {10: 1, 12: 0, 'casa': 1, 'Ferreiros': 0}.get(q['n'] or q['nome'], 0); ch = 'casa vr %s %d' % (q['tipo'], k)
        else: continue
        if not f:
            with solto('casa', q, ch): BR.casa(F, q, k)
    for (a, b, a1, b1) in [q for q in PV.JARDINS if q != (12, 11, 14, 32)] + [(12, 16, 14, 32)]:      # largo da estatua no meio do canteiro da Avenida
        if aqui(a, b):
            for z in range(b, b1 + 1, 6):                                # canteiros compridos partidos em bocados iguais
                z1 = min(z + 5, b1)
                with V.Solto(F, 'canteiro', (a + a1 + 1) / 2, (z + z1 + 1) / 2, 'canteiro %d %d' % (a1 - a, z1 - z), V.BRAGA): V.canteiro(F, a, z, a1, z1)
    for (a, b, a1, b1) in PV.SEBE:
        b += b == 26
        for z in range(b, b1 + 1, 3):
            if aqui(a, z):
                n = min(3, b1 + 1 - z)
                with V.Solto(F, 'sebe', a + .5, z + n / 2, 'sebe %d' % n, V.BRAGA): V.moita(F, a + .5, z + n / 2, .46, n / 2 + .02, 1.25, p=.35, n=12, aneis=((.95, 0), (1, .5), (.86, .9))); V.sombra(F, a + .05, z, a + .95, z + n, .04, .3)
    for (a, b, a1, b1) in PV.VINHA:
        for x in range(a, a1 + 1, 2):
            if aqui(x, b):
                n = min(2, a1 + 1 - x)
                with V.Solto(F, 'vinha', x + n / 2, b + .5, 'vinha %d' % n, V.BRAGA):
                    V.bloco3(F, SILHAR, x + .06, x + .18, b + .5, b + .62, 0, 1.0); V.moita(F, x + n / 2, b + .55, n / 2 + .03, .3, .55, .35, p=.4, n=10); V.f(F, V.POR, [(x + n / 2 - .06, .5, b + .75), (x + n / 2 + .08, .5, b + .75), (x + n / 2 + .08, 0, b + .75), (x + n / 2 - .06, 0, b + .75)], [(60, 80), (120, 80), (120, 160), (60, 160)], V.LUZ, (0, 0, 1)); V.sombra(F, x, b + .2, x + n, b + .8, .08, .1)
    for (x, y) in PV.ESTATUA:
        if aqui(x, y):
            with V.Solto(F, 'estatua', x + .5, y + .5, 'estatua vr', V.BRAGA):
                V.bloco3(F, SILHAR, 12.15, 14.85, 13.1, 15.9, 0, .16); V.bloco3(F, SILHAR, 12.7, 14.3, 13.7, 15.3, .16, .34); bronze(F, 13.2, 14.75)
    for (x, y) in PV.PELOURINHO:
        if aqui(x, y):
            with V.Solto(F, 'pelourinho', x + .5, y + .5, None, V.BRAGA): pelourinho(F, x, y)
    for k, (a, b, a1, b1) in enumerate(PV.MUROS):
        if aqui(a, b):
            with V.Solto(F, 'muralha', (a + a1 + 1) / 2, b + .5, None, V.BRAGA): muralha(F, a, b, a1)
    for q in PV.LAGO:
        if aqui(q[0], q[1]): lago(F, q)
    return F.q
# ---------- gente, portas e placas ----------
N, S, O, L = 0, 1, 2, 3
def eventos():
    g = lambda q: (GX + q[0], GY + q[1]); pessoa, porta, placa = R1.pessoa, R1.porta, R1.placa
    pl = [placa(k, *g(q)) for k, q in PLACAS.items()] + [placa(k, *g(porta_tile(P[n]))) for k, n in ((10, 2), (11, 5), (12, 8), (13, 9), (14, 6), (15, 16), (16, 17))]
    pl += [placa(20, *g((61, y))) for y in (24, 25)]
    pl += [placa(17, *g((x, y))) for x in (12, 15) for y in (13, 14, 15)] + [placa(18, *g(q)) for q in PV.PELOURINHO] + [placa(19, *g((x, y))) for (x0, y0, x1, y1) in PV.LAGO for x in range(x0, x1 + 1) for y in (y0, y1)]
    tr = lambda i, fig, n, q, v, vista: pessoa(i, fig, 3000 + n - 1, *g(q), v, treinador=1, vista=vista); it = lambda i, n, b, q: pessoa(i, 87, n, *g(q), N, bandeira=b, mov=0)
    pe = [pessoa(0, 330, 21, *g((17, 24)), O), pessoa(1, 319, 22, *g((22, 32)), S, mov=3, rx=2, rz=0), pessoa(2, 341, 23, *g((29, 54)), S), pessoa(3, 332, 24, *g((59, 23)), S), pessoa(4, 347, 25, *g((41, 50)), L),
          pessoa(5, 325, 26, *g((37, 24 + 7)), O), pessoa(6, 326, 27, *g((57, 30)), O), pessoa(7, 317, 28, *g((30, 45)), S, mov=3, rx=2, rz=0), pessoa(8, 328, 29, *g((25, 37)), S),
          tr(9, 333, 72, (38, 44), L, 1), tr(10, 346, 76, (28, 59), S, 1), it(11, 7043, 1077, PV.ITENS[0]), it(12, 7046, 1086, PV.ITENS[1]), it(13, 7011, 1146, PV.ITENS[2]), it(14, 7053, 1091, PV.ITENS[3])]
    po = [porta(*g((0, 44)), CAB_R3, 1), porta(*g((0, 45)), CAB_R3, 1), porta(*g((13, 9)), CAB_NORTE, 0), porta(*g((14, 9)), CAB_NORTE, 0), porta(*g(porta_tile(P[1])), CAB_CENTRO, 0), porta(*g(porta_tile(P[7])), CAB_LOJA, 0), porta(*g(porta_tile(P[20])), CAB_MATEUS, 0)]
    po += [porta(*g(porta_tile(q)), CASAS[k], 0) for k, q in enumerate(ENTRA)]
    ev = {71: R1.ficheiro(pl, pe, po, []),
          138: R1.ficheiro([], [pessoa(0, 0x18a, 30, 1, 8, L, mov=17), pessoa(1, 332, 31, 3, 8, L), pessoa(2, 346, 32, 8, 7, O)], [porta(5, 12, CAB, 2), porta(5, 2, 40, 0)], []),
          97: R1.ficheiro([], [pessoa(0, 0x149, 15, 6, 4, S), pessoa(1, 319, 16, 3, 8, L)], [porta(1, 7, R3.CAB, 2), porta(10, 7, CAB, 0)], []),
          390: R1.ficheiro([], [pessoa(0, 37, 1, 6, 5, S), tr2(1, 341, 37, (3, 9), L, 2), tr2(2, 326, 45, (10, 8), O, 2), tr2(3, 341, 46, (4, 7), L, 2)], [porta(5, 12, CAB, 6)], [])}
    GENTE = [(330, 1), (331, 2), (328, 3), (332, 4), (320, 5), (319, 6), (341, 7)]
    for k, cab in enumerate(CASAS): ev[EV_CASAS[k]] = R1.ficheiro([], [pessoa(0, GENTE[k][0], GENTE[k][1], 5, 5, S)], [porta(4, 8, CAB, 7 + k)], [])
    return ev
def tr2(i, fig, n, q, v, vista): return R1.pessoa(i, fig, 3000 + n - 1, *q, v, treinador=1, vista=vista)
EV_CASAS = [196, 197, 198, 214, 215, 216, 220]
def interiores(evs):
    """Centro e loja da antiga Azalea: so muda para onde dao as portas."""
    sai = {}
    for k, velha, nova in ((160, 3, 4), (159, 5, 5)):
        e = evs[k]; a = struct.pack('<2H', 74, velha); assert e.count(a) == 1, k; sai[k] = e.replace(a, struct.pack('<2H', 74, nova))
    return sai
def cabecalhos(arm9):
    h = lambda k: 0xF6BE0 + 24 * k; pp = lambda k, o, v: struct.pack_into('<H', arm9, h(k) + o, v); sec = arm9[h(CAB) + 18]
    arm9[h(CAB) + 1] = AREA; pp(CAB, 8, 471); arm9[h(CAB)] = arm9[h(37)]                # selvagens da antiga Route 33 (ver Encounters.c)
    pas = bytes(arm9[h(134):h(134) + 24]); arm9[h(CAB_NORTE):h(CAB_NORTE) + 24] = pas; pp(CAB_NORTE, 6, 866); pp(CAB_NORTE, 8, 471); pp(CAB_NORTE, 10, 564); pp(CAB_NORTE, 16, 138); arm9[h(CAB_NORTE) + 18] = sec
    casa = bytes(arm9[h(160):h(160) + 24])
    for k, cab in enumerate(CASAS): arm9[h(cab):h(cab) + 24] = casa; pp(cab, 4, 96); pp(cab, 6, 873); pp(cab, 8, 471); pp(cab, 10, 570); pp(cab, 16, EV_CASAS[k]); arm9[h(cab) + 18] = sec
    pp(CAB_MATEUS, 6, 874); pp(CAB_MATEUS, 8, 471); pp(CAB_MATEUS, 10, 571); arm9[h(CAB_MATEUS) + 18] = sec
