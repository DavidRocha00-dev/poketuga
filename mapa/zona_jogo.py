"""Motor comum das zonas do Ato 1 a seguir a Vila Real: le a planta (plantas/*.py) e faz chao, alturas, escarpas, escadas, pontes, mata, colisoes e casas de passagem.
Cada zona tem um ficheiro proprio (rota4_jogo.py, braganca_jogo.py...) com os edificios, a gente e os numeros do jogo."""
import struct, sys, os, math
sys.path.insert(0, '/home/claude/plantas')
import edificios as ED, genmapa as G, formas, rota1_jogo as R1, rota3_jogo as R3, braga_jogo as BR, relevo, volume as V, vreal_jogo as VR
from rota2_jogo import ler
from formas import G as GRANITO, D as TOPO
from braga_jogo import FB, SILHAR
ROCHA, SLOT1, SLOT2, SLOT3 = 'slope', 'sea_rock', 'bridge_b', 'bridge_c'      # rocha e tres texturas a escolha de cada zona
B = 2.5; M = 32                                                          # altura de cada patamar; margem (um bloco a volta)
N, S, O, L = 0, 1, 2, 3
VIRADA = {'N': 0x066e, 'S': 0x006f, 'O': 0x066d, 'L': 0x066c}           # portas das casas de passagem: de que lado do mosaico fica a casa
CHAO_IGUAL = {'areia': 'terra', 'carril': 'terra', 'escada': 'terra', 'passadico': 'erva', 'jardim': 'erva', 'vinha': 'erva', 'sebe': 'erva', 'ruina': 'erva'}
class Solto(V.Solto):
    """edificio solto assente no patamar h: desenha-se com alturas a contar do chao."""
    def __enter__(s): s.h_ant = s.F.h0; s.F.h0 = s.h; return super().__enter__()
    def __exit__(s, *a): super().__exit__(*a); s.F.h0 = s.h_ant
class Zona:
    def __init__(s, nome, PV, cx, cy, cab, area, texturas, desenhos=None, entram=(), placas=None, passagens=(), fechados=(), chao=None, mais=None, texto_mapa=None):
        s.nome, s.PV, s.CX, s.CY, s.CAB, s.AREA, s.texturas = nome, PV, cx, cy, cab, area, texturas; s.W, s.H = PV.W, PV.H; s.GX, s.GY = 32 * cx, 32 * (cy % 100)      # linhas 100 em diante: segundo mapa do jogo (o Centro), ver guim_jogo.py
        s.EW, s.EH = s.W + 2 * M, s.H + 2 * M; s.BLOCOS = [(c, r) for r in range(s.H // 32) for c in range(s.W // 32)]
        s.VIZ = [(c, r) for r in range(-1, s.H // 32 + 1) for c in range(-1, s.W // 32 + 1) if (c, r) not in s.BLOCOS and (c, r) not in getattr(PV, 'SEM_VIZ', [])]
        s.desenhos, s.ENTRAM, s.PLACAS, s.passagens, s.fechados, s.chao, s.mais = desenhos or {}, list(entram), placas or {}, list(passagens), list(fechados), chao or {}, mais
        s.g = PV.grelha(); s._niveis()
    # ---------- alturas ----------
    def tipo(s, x, y):
        """mosaico da planta; fora dela continuam os rios e as escarpas, o resto e mata."""
        if 0 <= x < s.W and 0 <= y < s.H: return s.g[y][x]
        k = s.g[min(max(y, 0), s.H - 1)][min(max(x, 0), s.W - 1)]; return 'penhasco' if k == 'queda' else k if k in ('agua', 'penhasco') else 'arvore'
    def _niveis(s):
        alt = getattr(s.PV, 'altura', None); lev = {}
        for y in range(-M, s.H + M):
            for x in range(-M, s.W + M):
                if s.tipo(x, y) in ('penhasco', 'escada'): continue
                v = alt(min(max(x, 0), s.W - 1), min(max(y, 0), s.H - 1)) if alt else 0
                if v is not None: lev[(x, y)] = v
        fila = list(lev)                                                 # mosaicos sem altura na planta (mata): a do vizinho mais proximo do mesmo lado das escarpas
        while fila:
            nova = []
            for (x, y) in fila:
                for q in ((x + 1, y), (x - 1, y), (x, y + 1), (x, y - 1)):
                    if -M <= q[0] < s.W + M and -M <= q[1] < s.H + M and q not in lev and s.tipo(*q) not in ('penhasco', 'escada'): lev[q] = lev[(x, y)]; nova.append(q)
            fila = nova
        falta = [(x, y) for y in range(-M, s.H + M) for x in range(-M, s.W + M) if (x, y) not in lev and s.tipo(x, y) not in ('penhasco', 'escada')]
        for q in falta: lev[q] = 0
        s.lev = lev; s.perto = {}; s.baixo = {}; s.FUNDO = getattr(s.PV, 'FUNDO', 3); J_ = 5 if s.FUNDO == 3 else s.FUNDO + 2      # FUNDO: largura maxima das escarpas da zona
        for y in range(-M, s.H + M):
            for x in range(-M, s.W + M):
                if (x, y) in lev: continue
                l = {}
                for dy in range(-J_, J_ + 1):
                    for dx in range(-J_, J_ + 1):
                        v = lev.get((x + dx, y + dy))
                        if v is not None: l.setdefault(v, []).append((x + dx, y + dy))
                s.perto[(x, y)] = l; m = {v: min(abs(a - x) + abs(b - y) for a, b in q) for v, q in l.items()}; p = sorted(m, key=lambda v: m[v])[:2]; s.baixo[(x, y)] = min(l) if l else 0
        ys = range(-M, s.H + M); xs = range(-M, s.W + M); nv = s.nivel
        s.CORTES_X = [x for x in xs if any(nv(x, y) != nv(x - 1, y) for y in ys)]; s.CORTES_Z = [y for y in ys if any(nv(x, y) != nv(x, y - 1) for x in xs)]
    def nivel(s, x, y):
        x, y = min(max(x, -M), s.W + M - 1), min(max(y, -M), s.H + M - 1); v = s.lev.get((x, y)); return B * (s.baixo[(x, y)] if v is None else v)
    def nivel_agua(s, x, y):
        """altura da agua: debaixo de uma ponte alta e a do rio, nao a do tabuleiro."""
        q = getattr(s, 'pontes', {}).get((x, y))
        if q:
            a, b, a1, b1 = q[0]
            for v in ((a - 1, y), (a1 + 1, y), (x, b - 1), (x, b1 + 1)):
                if s.tipo(*v) == 'agua': return s.nivel(*v)
        return s.nivel(x, y)
    def alt(s, x, z, cel):
        """altura da rocha num ponto, a partir da distancia ao patamar de cima e ao de baixo."""
        d = {}
        for v, qs in s.perto[cel].items(): d[v] = min((max(a - x, 0, x - a - 1) ** 2 + max(b - z, 0, z - b - 1) ** 2) for a, b in qs) ** .5
        if not d: return 0
        h = min(d)                                                       # um degrau de cada vez: assim tres patamares juntos dao uma rocha sem rasgoes
        for k in range(min(d), max(d)):
            c, b = min(v for q, v in d.items() if q > k), min(v for q, v in d.items() if q <= k); h += 1 - (1 - R3._perf(min(1, c / (c + b) * (1 + max(0, c - s.FUNDO))) * 2.95)) * max(0, min(1, (s.FUNDO + .5 - b) * 2)) if c + b else 0      # a mais de 3 mosaicos do patamar de baixo ja nao se desce
        return B * h
    def bdhc(s, c, r):
        """chapas planas por patamar (retangulos) e uma rampa por escada."""
        xo, yo = 32 * c, 32 * r; pl = []
        cel = {}
        for y in range(yo, yo + 32):
            for x in range(xo, xo + 32):
                if s.tipo(x, y) != 'escada': cel.setdefault(s.nivel(x, y), []).append((x - xo, y - yo))
        for h, cs in cel.items(): pl += [(a + xo, b + yo, a1 + xo, b1 + yo, h) for a, b, a1, b1 in G.retangulos(cs)]
        ra = []
        for q in getattr(s.PV, 'ESCADA', []):
            if q[0] < xo + 32 and q[2] >= xo and q[1] < yo + 32 and q[3] >= yo:
                hc, hb = s.nivel(q[0], q[1] - 1), s.nivel(q[0], q[3] + 1); z0, z1 = max(q[1], yo), min(q[3] + 1, yo + 32); hz = lambda z: hc + (hb - hc) * (z - q[1]) / (q[3] + 1 - q[1]); ra.append((max(q[0], xo), z0, min(q[2] + 1, xo + 32), z1, hz(z1), hz(z0)))      # a cavalo em dois blocos: cada um leva a sua parte
        if len(pl) == 1 and not ra and pl[0][4] == 0: return G.alturas_planas(16.0)
        return relevo.bdhc(pl, ra, xo, yo)
    # ---------- chao e colisoes ----------
    def preparar(s, mapas):
        PV = s.PV; W, H = s.W, s.H; T = [[s.tipo(x, y) for x in range(-M, W + M)] for y in range(-M, H + M)]; res = {}; s.pred = {}; s.extra = {}
        t = lambda x, y: T[y + M][x + M]; dentro = lambda x, y: -M <= x < W + M and -M <= y < H + M
        def poe(x, y, v):
            if dentro(x, y): T[y + M][x + M] = v
        def fecha(x0, y0, x1, y1, v=0x8000):
            for y in range(y0, y1 + 1):
                for x in range(x0, x1 + 1): res[(x, y)] = v
        def predio(reg, dx, dy, x, y, h=0):
            b = (x // 32, y // 32); q = bytearray(G.predio_bytes(reg, dx - 32 * b[0], dy - 32 * b[1])); struct.pack_into('<i', q, 8, struct.unpack_from('<i', q, 8)[0] + int(h * 16 * 4096)); s.pred[b] = s.pred.get(b, b'') + bytes(q)
        _, r2 = ler(mapas[2]); _, r9 = ler(mapas[9]); p5, r5 = ler(mapas[5]); po5 = lambda x, y: struct.unpack_from('<H', p5, 2 * (y * 32 + x))[0]; reg = lambda k: r5[48 * k:48 * k + 48]
        for y in range(-M, H + M):
            for x in range(-M, W + M):
                k = t(x, y)
                if k in CHAO_IGUAL or k in s.chao:
                    s.extra.setdefault(k, set()).add((x, y)); poe(x, y, s.chao.get(k) or CHAO_IGUAL[k])
                    if k in ('jardim', 'vinha', 'sebe', 'ruina', 'carril'): res[(x, y)] = 0x8000
                elif k == 'queda': s.extra.setdefault(k, set()).add((x, y)); poe(x, y, 'agua'); res[(x, y)] = 0x8000
                elif k == 'penhasco': res[(x, y)] = 0x8000
                elif k == 'calcada' and s.chao.get('calcada'): pass
        for q in PV.PREDIOS:
            if q['tipo'] == 'passagem': s._passagem(q, predio, r2, r9, fecha, poe, res); continue
            for y in range(q['y'], q['y'] + q['h']):
                for x in range(q['x'], q['x'] + q['w']):
                    if q.get('passa') and x in q['passa']: continue
                    poe(x, y, (PV.CHAO_PREDIO(x, y) if hasattr(PV, 'CHAO_PREDIO') else 'erva') if s.lev.get((x, y)) is not None else t(x, y)); res[(x, y)] = 0x8000
            px, py = VR.porta_tile(q); h = s.nivel(px, py)
            if q['tipo'] in ('centro', 'loja'):
                ox, oy, ks = (20, 7, (4, 5)) if q['tipo'] == 'centro' else (11, 7, (2, 3)); res[(px, py)] = po5(ox, oy)
                for k in ks: predio(reg(k), px - ox, py - oy, px, py, h)
            elif q['nome'] in s.ENTRAM: res[(px, py)] = po5(3, 15); predio(reg(7), px - 3, py - 15, px, py, h)
            elif q['nome'] in getattr(PV, 'PORTA_FALSA', ()): predio(reg(7), px - 3, py - 15, px, py, h)      # mesma porta, mas fechada
        for (x, y, lado) in s.passagens: res[(x, y)] = VIRADA[lado]
        for q in getattr(PV, 'ESCADA', []):
            for y in range(q[1], q[3] + 1):
                for x in range(q[0], q[2] + 1): res[(x, y)] = 0
        for q in getattr(PV, 'MUROS', []): fecha(*q)
        for q in s.fechados: fecha(*q)
        for q in getattr(PV, 'JARDINS', []): fecha(*q)
        for q in getattr(PV, 'RESSALTO_OESTE', []): fecha(*q, v=0x8039)
        for q in getattr(PV, 'RESSALTOS', []): fecha(*q[:4], v=0x803b)
        for k, (x, y) in s.PLACAS.items(): fecha(x, y, x, y); predio(reg(0), x - 10, y - 12, x, y, s.nivel(x, y))
        s.pontes = {}
        for q in getattr(PV, 'PONTE', []):
            ew = q[2] - q[0] >= q[3] - q[1]
            for y in range(q[1], q[3] + 1):
                for x in range(q[0], q[2] + 1): s.pontes[(x, y)] = (q, ew)
        for (x, y), (q, ew) in s.pontes.items():
            viz = [t(x, q[1] - 1), t(x, q[3] + 1)] if ew else [t(q[0] - 1, y), t(q[2] + 1, y)]; poe(x, y, 'agua' if 'agua' in viz else 'penhasco' if 'penhasco' in viz else 'erva')
        if s.mais: s.mais(s, t, poe, fecha, predio, res)
        for (x, y) in [(x, y) for y in range(-M, H + M) for x in range(-M + 1, W + M - 1) if t(x, y) == 'calcada' and 'arvore' in (t(x + 1, y), t(x - 1, y))]: poe(x, y, 'erva')      # a rua acaba com rebordo antes da mata
        ARV = []; feito = set(); Lt = lambda x, y: t(x, y) if dentro(x, y) else None; nv = s.extra.get('neve', ()); dura = lambda x, y: Lt(x, y) in ('calcada', 'terra') and (x, y) not in nv or (x, y) in s.extra.get('jardim', ())
        for by in range(-M, H + M, 2):
            for bx in range(-M, W + M, 2):
                c = [(bx + i, by + j) for i in (0, 1) for j in (0, 1)]
                if any(t(*q) != 'arvore' or q in res for q in c) or any(dura(x, by - k) for k in (1, 2) for x in (bx, bx + 1)): continue
                if len(set(s.nivel(*q) for q in c)) > 1 or any((x, by - k) in s.perto for k in (1,) for x in (bx, bx + 1)): continue
                ARV.append((bx, by)); feito.update(c)
        for y in range(-M, H + M):
            for x in range(-M, W + M):
                if t(x, y) == 'arvore' and (x, y) not in feito: poe(x, y, 'terra' if hasattr(PV, 'NEVA') and 'neve' in s.chao and PV.NEVA(x, y) else 'erva')
        if getattr(PV, 'ENCHE_RUA', False):                                   # nesgas de erva sem rebordo possivel (apertadas entre ruas) passam a rua
            muda = True; V4 = (('N', 0, -1), ('S', 0, 1), ('O', -1, 0), ('E', 1, 0))
            while muda:
                muda = False
                for y in range(-M + 1, H + M - 1):
                    for x in range(-M + 1, W + M - 1):
                        if t(x, y) != 'erva': continue
                        o = ''.join(k for k, a, b in V4 if t(x + a, y + b) == 'calcada'); dg = sum(t(x + a, y + b) == 'calcada' for a in (-1, 1) for b in (-1, 1))
                        if len(o) > 2 or o in ('NS', 'OE') or not o and dg > 1: poe(x, y, 'calcada'); muda = True
        perm = [[{'alta': 2, 'agua': 0x15, 'penhasco': 0x8000}.get(v, 0) for v in l] for l in T]
        for (x, y), v in res.items():
            if dentro(x, y): perm[y + M][x + M] = v
        for (x, y) in s.pontes: perm[y + M][x + M] = 0x8000 if (x, y) in getattr(PV, 'PONTE_FECHADA', ()) else 0
        for (x, y) in feito: perm[y + M][x + M] = 0x8000
        for (bx, by) in ARV:
            for x in (bx, bx + 1):
                for k in (1, 2):
                    if by - k >= -M and (t(x, by - k) in ('erva', 'alta') or (x, by - k) in nv) and perm[by - k + M][x + M] in (0, 2): perm[by - k + M][x + M] = 0x8000
        for y in range(-M, H + M):
            for x in range(-M, W + M):
                if not (0 <= x < W and 0 <= y < H) and perm[y + M][x + M] != 0x15: perm[y + M][x + M] = 0x8000
        for (bx, by) in ARV:
            for i in (0, 1):
                for j in (0, 1): poe(bx + i, by + j, 'arvore')
        s.T, s.perm, s.ARV = T, perm, ARV
        cais = set((x, y) for (a, b, a1, b1) in getattr(PV, 'CAIS', []) + getattr(PV, 'SEM_MARGEM', []) for y in range(b, b1 + 1) for x in range(a, a1 + 1))
        s.sem_margem = cais | set((x, y) for y in range(-M, H + M) for x in range(-M, W + M) if (x, y) in s.perto or (x, y) in s.pontes) | set((x, y) for (x, y) in s.lev if any(s.lev.get(q, s.lev[(x, y)]) != s.lev[(x, y)] for q in ((x + 1, y), (x - 1, y), (x, y + 1), (x, y - 1))))
    def _passagem(s, q, predio, r2, r9, fecha, poe, res):
        for y in range(q['y'], q['y'] + q['h']):
            for x in range(q['x'], q['x'] + q['w']):
                if s.tipo(x, y) != 'carril': poe(x, y, 'erva')
                res[(x, y)] = 0x8000
        (xa, ya), (xb, yb) = sorted(q['portas']); h = s.nivel(q['x'], q['y'] + q['h'] // 2)
        if xa == xb:
            ya, yb = min(ya, yb), max(ya, yb); predio(r2[0:48], xa - 18, yb - 5, xa, yb - 3, h)
            for i in (0, 1): res[(xa + i, yb)] = VIRADA['N']; res[(xa + i, ya)] = VIRADA['S']; [poe(xa + i, y, getattr(s.PV, 'CHAO_PASSAGEM', 'terra')) for y in range(q['y'], q['y'] + 3)]      # a estrada segue ate debaixo do telhado
        else:
            predio(r9[:48], xb - 6, yb - 13, xb - 3, yb, h)
            for i in (0, 1): res[(xa, ya + i)] = VIRADA['L']; res[(xb, yb + i)] = VIRADA['O']
            for y in range(q['y'] + q['h'], q['y'] + q['h'] + 2):                 # sem mata logo a sul: a sombra da casa caia em cima das copas
                for x in range(q['x'], q['x'] + q['w']):
                    if s.tipo(x, y) == 'arvore': poe(x, y, 'erva'); res[(x, y)] = 0x8000
    # ---------- formas ----------
    def escarpas(s, F, c, r):
        x0, y0 = 32 * c, 32 * r; J = R3._h; cel = [q for q in s.perto if x0 <= q[0] < x0 + 32 and y0 <= q[1] < y0 + 32 and s.tipo(*q) == 'penhasco' and q not in s.pontes]
        def ponto(x, z, q):
            if x != int(x) and z == int(z) and s.classe.get(q) != 'x' and s.classe.get(q) != 'xz': a, b = ponto(int(x), z, q), ponto(int(x) + 1, z, q); return tuple((u + v) / 2 for u, v in zip(a, b))
            h = s.alt(x, z, q); lo = B * s.baixo[q]; hi = B * max(s.perto[q], default=0); e = .06; gx, gz = s.alt(x + e, z, q) - s.alt(x - e, z, q), s.alt(x, z + e, q) - s.alt(x, z - e, q)
            if min(abs(h - B * v) for v in s.perto[q]) > .12 and x % 32 and z % 32 and len(toca(x, z)) == 1:
                k = J(x * 8, z * 8, 5) - .5; 
                if abs(gz) >= abs(gx): z += k * .2; h += (J(x * 7, z * 9, 6) - .5) * .18      # as faces de lado veem-se quase de perfil: sem tremor
            return (x, h, z)
        def toca(x, z):
            X = (int(x),) if x != int(x) else (int(x) - 1, int(x)); Z_ = (int(z),) if z != int(z) else (int(z) - 1, int(z)); return set(s.classe.get((a, b), '-') for a in X for b in Z_)
        s.classe = {}
        for q in cel:
            x, y = q; hs = {(i, j): s.alt(x + i / 2, y + j / 2, q) for i in (0, 1, 2) for j in (0, 1, 2)}; dx = max(abs(hs[(i, j)] - hs[(0, j)]) for i in (1, 2) for j in (0, 1, 2)); dz = max(abs(hs[(i, j)] - hs[(i, 0)]) for i in (0, 1, 2) for j in (1, 2))
            s.classe[q] = 'xz' if dx > .03 and dz > .03 else 'x' if dx > .03 else 'z' if dz > .03 else ''
        orig = dict(s.classe)
        for (x, y), k in orig.items():
            if any(orig.get(v, k) != k for v in ((x + 1, y), (x - 1, y), (x, y + 1), (x, y - 1))): s.classe[(x, y)] = 'xz'
        for q in cel:
            x, y = q; k = s.classe[q]; xs = (x, x + .5, x + 1) if 'x' in k else (x, x + 1); zs = (y, y + .5, y + 1) if 'z' in k else (y, y + 1)
            for i in range(len(xs) - 1):
                for j in range(len(zs) - 1):
                    P = [ponto(a, b, q) for a, b in ((xs[i], zs[j]), (xs[i + 1], zs[j]), (xs[i + 1], zs[j + 1]), (xs[i], zs[j + 1]))]; ex = abs(P[1][1] - P[0][1]) + abs(P[2][1] - P[3][1]); sx = 1 if P[0][1] >= P[1][1] else -1; ez = abs(P[3][1] - P[0][1]) + abs(P[2][1] - P[1][1])
                    uv = [((p[2] * 256, (10 - p[1]) * 220 + sx * p[0] * 90) if ex > ez and k != 'z' else (p[0] * 256, (10 - p[1]) * 220 + p[2] * 90)) for p in P]; mu, mv = min(u for u, _ in uv) // 512 * 512, min(v for _, v in uv) // 512 * 512
                    if len(set(P)) > 2:
                        R3.face(F, ROCHA, P, [(u - mu, v - mv) for u, v in uv])
                        if k != 'z' and (abs(P[0][1] - P[2][1]) > .05 or abs(P[1][1] - P[3][1]) > .05): F.junta(ROCHA, (0, 443, 256), [(F.X(p[0]), F.Y(p[1]), F.Z(p[2]), int(u - mu), int(v - mv)) for p, (u, v) in zip(P, uv)], (0, -1, 0))      # tambem por tras: nos cantos a face pode virar costas a camara
        # rocha ate ao fundo da agua, onde a escarpa cai no rio
        agua = lambda x, y: s.T[y + M][x + M] == 'agua' if -M <= x < s.W + M and -M <= y < s.H + M else False
        for (x, y) in list(cel) + [q for q in s.pontes if x0 <= q[0] < x0 + 32 and y0 <= q[1] < y0 + 32 and not agua(*q)]:
            for dx, dy in ((0, 1), (1, 0), (-1, 0)):
                if not agua(x + dx, y + dy): continue
                hn = s.nivel(x + dx, y + dy); a = -.8 + hn; b = hn + .04
                if dy: F.sul(ROCHA, x, x + 1, y + 1.06, a, b, uv=(x % 2 * 256, x % 2 * 256 + 256, 0, 190))
                else:
                    X = x + 1.06 if dx > 0 else x - .06; v = [(X, b, y), (X, b, y + 1), (X, a, y + 1), (X, a, y)]; v = v if dx > 0 else v[::-1]
                    F.junta(ROCHA, (300 * dx, 400, 0), [(F.X(p), F.Y(h), F.Z(w), int((w - y) * 256) + y % 2 * 256, int((b - h) * 230)) for p, h, w in v], (dx, 0, 0))
    def ponte(s, F, q, c, r):
        """ponte de granito a medida, com guardas e pilares; so a parte deste bloco."""
        x0, y0 = 32 * c, 32 * r; a, b, a1, b1 = q[0], q[1], q[2] + 1, q[3] + 1; ew = q[2] - q[0] >= q[3] - q[1]; d = s.nivel(a, b)
        f = B * min([s.lev[k] for k in ((a, b - 1), (a1 - 1, b1), (a - 1, b), ((a + a1) // 2, b - 1), ((a + a1) // 2, b1), (a - 1, (b + b1) // 2)) if k in s.lev] or [0]) - .6
        u0, u1, w0, w1 = max(a, x0), min(a1, x0 + 32), max(b, y0), min(b1, y0 + 32)
        if u0 >= u1 or w0 >= w1: return
        for x in range(u0, u1, 2):
            for z in range(w0, w1, 2): F.tampo(TOPO, x, z, min(x + 2, u1), min(z + 2, w1), d + .07, uv=(0, (min(x + 2, u1) - x) * 256, 0, (min(z + 2, w1) - z) * 256))
        if ew:
            if y0 < b1 <= y0 + 32: F.sul(GRANITO, u0, u1, b1, d - .55, d + .07, uv=(0, (u1 - u0) * 256, 0, 158))
            for z, e in ((b, -.02), (b1, .02)):
                if not y0 <= z <= y0 + 32: continue
                for x in range(u0, u1, 4): F.caixa(x + .1, z - .11 + e, min(x + 4, u1) - .1, z + .11 + e, .42, base=d + .07)
                for x in sorted(set(range(u0, u1, 4)) | {u1}): F.caixa(x - .2, z - .2 + e, x + .2, z + .2 + e, .72, base=d + .07)
            n = max(1, (a1 - a) // 4)
            for k in range(1, n + 1):
                x = a + (a1 - a) * k / (n + 1)
                if d - f > 1.2 and u0 <= x < u1 and y0 < b1 <= y0 + 32: F.caixa(x - .45, b + .1, x + .45, b1 + .16, d - .5 - f, base=f, topo=False); F.piramide(x - .45, b1 - .1, x + .45, b1 + .45, d - 1.0, d - .5)
        else:
            for x, e in ((a, -.02), (a1, .02)):
                for z in range(w0, w1, 4): F.caixa(x - .11 + e, z + .1, x + .11 + e, min(z + 4, w1) - .1, .42, base=d + .07)
                for z in sorted(set(range(w0, w1, 4)) | {w1}): F.caixa(x - .2 + e, z - .2, x + .2 + e, z + .2, .72, base=d + .07)
            for x, l in ((a, False), (a1, True)): F.lado(GRANITO, x, w0, w1, d - .55, d + .07, leste=l, uv=(0, (w1 - w0) * 256, 0, 158))
            if w1 == b1: F.sul(GRANITO, a, a1, b1, d - .55, d + .07, uv=(0, (a1 - a) * 256, 0, 158))
    def formas(s, c, r):
        F = FB(c, r); x0, y0 = 32 * c, 32 * r; aqui = lambda x, y: x0 <= x < x0 + 32 and y0 <= y < y0 + 32; PV = s.PV; s.escarpas(F, c, r); F.h0 = 0
        if (c, r) not in s.BLOCOS: return F.q
        for q in getattr(PV, 'PONTE', []):
            if s.desenhos.get('ponte'): s.desenhos['ponte'](s, F, q, c, r)
            else: s.ponte(F, q, c, r)
        for q in getattr(PV, 'ESCADA', []):
            if aqui(q[0], q[1]): (R3.escada if s.nivel(q[0], q[3] + 1) < s.nivel(q[0], q[1] - 1) else escada_sul)(F, q[0], q[2] + 1, q[1], q[3] + 1, s.nivel(q[0], q[3] + 1), s.nivel(q[0], q[1] - 1))
        for (a, b, a1, b1) in getattr(PV, 'CAIS', []):                         # muro de cais em granito, com capeado, virado ao rio (a sul)
            for x in range(max(a, x0), min(a1 + 1, x0 + 32), 4):
                if y0 <= b1 < y0 + 32: u = min(x + 4, a1 + 1, x0 + 32); F.sul(GRANITO, x, u, b1 + 1.02, -.9, .05, uv=(0, (u - x) * 256, 0, 243)); F.caixa(x + .02, b1 + .72, u - .02, b1 + 1.12, .16)
        # rebordo claro na margem sul dos rios: a agua acabava a direito na erva
        ag = lambda x, y: -M <= x < s.W + M and -M <= y < s.H + M and s.T[y + M][x + M] == 'agua'
        for z in range(y0, y0 + 32):
            x = x0
            while x < x0 + 32:
                n = 0
                while x + n < x0 + 32 and ag(x + n, z - 1) and not ag(x + n, z) and (x + n, z) not in s.sem_margem and s.T[z + M][x + n + M] in ('erva', 'alta', 'terra', 'arvore'): n += 1
                if n:
                    h = s.nivel(x, z)
                    for u in range(x, x + n, 8): v = min(u + 8, x + n); F.tampo(TOPO if 'neve' in s.chao and not PV.NEVA(u, z) else 'cliff01', u, z - .06, v, z + .2, h + .035, uv=(0, (v - u) * 256, 0, 66)); F.tampo(TOPO, u, z - .12, v, z - .04, h + .03, uv=(0, (v - u) * 256, 0, 20))
                x += n or 1
        def solto(nome, cx, cz, chave=None): return Solto(F, nome, cx, cz, chave, V.BRAGA, h=s.nivel(int(cx), int(cz)))
        s.solto = solto
        for q in PV.PREDIOS:
            if not aqui(q['x'], q['y']) or q['tipo'] in ('centro', 'loja', 'passagem'): continue
            f = s.desenhos.get(q['nome']) or s.desenhos.get(q['tipo']); cx, cz = q['x'] + q['w'] / 2, q['y'] + q['h'] - 1.5; F.h0 = 0
            if f:
                with Solto(F, f.__name__[:12], cx, cz, getattr(f, 'chave', None) and f.chave(q), V.BRAGA, h=s.nivel(int(cx), q['y'] + q['h'] - 1)): f(F, q)
            elif q['tipo'] in ('casa', 'azul'):
                k = q.get('k', sum(map(ord, q['nome'])) % 2)
                with Solto(F, 'casa', cx, cz, 'casa z %s %d' % (q['tipo'], k), V.BRAGA, h=s.nivel(int(cx), q['y'] + q['h'] - 1)): BR.casa(F, q, k)
            else: raise KeyError((s.nome, q['tipo'], q['nome']))
        for (a, b, a1, b1) in getattr(PV, 'JARDINS', []):
            if aqui(a, b):
                for x in range(a, a1 + 1, 10):
                    for z in range(b, b1 + 1, 6):
                        x1, z1 = min(x + 9, a1), min(z + 5, b1)
                        with solto('canteiro', (x + x1 + 1) / 2, (z + z1 + 1) / 2, 'canteiro %d %d' % (x1 - x, z1 - z)): V.canteiro(F, x, z, x1, z1)
        for (a, b, a1, b1) in getattr(PV, 'VINHA', []):
            for z in range(b, b1 + 1, 2):
                for x in range(a, a1 + 1, 8):
                    if aqui(x, z):
                        n = min(8, a1 + 1 - x)
                        with solto('vinha', x + n / 2, z + .5, 'vinha z %d' % n): vinha(F, x, z, n)
        for (nome, x, y) in getattr(PV, 'FIGURAS', []):
            if aqui(x, y) and nome in FIGURAS:
                with solto(nome, x + .5, y + .5, 'fig ' + nome): FIGURAS[nome](F, x, y)
        for (x, y) in getattr(PV, 'CASTANHEIROS', []):
            if aqui(x, y):
                with solto('castanheiro', x + 1.0, y + 1.0, 'castanheiro'): castanheiro(F, x, y)
        for (x, y) in getattr(PV, 'AMENDOEIRAS', []):
            if aqui(x, y):
                with solto('amendoeira', x + 1.0, y + 1.0, 'amendoeira'): ED.amendoeira(F, x, y)
        for (a, b, a1, b1) in getattr(PV, 'CARRIL', []):                       # linha de comboio: tambem por cima das passagens de nivel
            for x in range(max(a, x0), min(a1 + 1, x0 + 32), 4):
                if aqui(x, b): u = min(x + 4, a1 + 1, x0 + 32); F.tampo(SLOT3, x, b, u, b1 + 1, s.nivel(x, b) + .05, uv=(0, (u - x) * 256, 0, (b1 + 1 - b) * 256))
        for (a, b, a1, b1) in getattr(PV, 'MUROS', []):
            if aqui(a, b):
                with solto('muro', (a + a1 + 1) / 2, (b + b1 + 1) / 2, 'muro %d %d' % (a1 - a, b1 - b)): (s.desenhos.get('muro') or muro)(F, a, b, a1, b1)
        for q in getattr(PV, 'RESSALTO_OESTE', []):
            for z in range(max(q[1], y0), min(q[3] + 1, y0 + 32)):
                if x0 <= q[0] < x0 + 32: F.caixa(q[0] + .25, z, q[0] + .75, z + 1, .3, base=s.nivel(q[0], z))
        if s.desenhos.get('extra'): s.desenhos['extra'](s, F, c, r, aqui)
        return F.q
    # ---------- blocos ----------
    def troca(s, mat, c, r):
        """PV.TROCA: {material: material novo}; PV.NEVA(x, y) diz em que mosaicos da planta se troca (relva e arvores com neve)."""
        if not hasattr(s.PV, 'TROCA'): return mat
        out = {}
        for m, qs in mat.items():
            for n, vs in qs:
                novo = s.PV.TROCA.get(m)
                if novo: x, z = sum(v[0] for v in vs) / 4, max(v[2] for v in vs) if max(v[1] for v in vs) - min(v[1] for v in vs) > 600 else sum(v[2] for v in vs) / 4; novo = novo if s.PV.NEVA(32 * c + 16 + x / 1024, 32 * r + 16 + z / 1024) else None
                if m[:6] == 'egrass' and getattr(s.PV, 'ERVA_NEVE', None):
                    x, z = sum(v[0] for v in vs) / 4, sum(v[2] for v in vs) / 4
                    if s.PV.NEVA(32 * c + 16 + x / 1024, 32 * r + 16 + z / 1024): out.setdefault(getattr(s.PV, 'ERVA_MAT', 'pond_line'), []).extend(s.PV.ERVA_NEVE(m, n, vs)); continue
                out.setdefault(novo or m, []).append((n, vs))
        return out
    def blocos(s, gerar, molde, so=None):
        out = {}; molde = s.PV.MOLDE(molde) if hasattr(s.PV, 'MOLDE') else molde
        for (c, r) in s.BLOCOS + s.VIZ:
            if so and not so(s.CX + c, s.CY + r, (c, r) in s.BLOCOS): continue
            i0, j0 = 32 * c + M, 32 * r + M; fx = lambda l: l[i0:i0 + 32]; G.SEM_RUA.clear(); G.SEM_RUA.update((x - 32 * c, y - 32 * r) for x, y in getattr(s.PV, 'LAJEADO', ()) if 32 * c <= x < 32 * c + 32 and 32 * r <= y < 32 * r + 32); G.SEM_MARGEM.clear(); G.SEM_MARGEM.update((x - 32 * c, y - 32 * r) for x, y in s.sem_margem)
            tt = lambda x, y: s.T[y][x] if 0 <= x < s.EW and 0 <= y < s.EH else None
            canto = set((x - i0, y - j0) for y in range(j0, j0 + 32) for x in range(i0, i0 + 32) if tt(x, y) == 'erva' and not any(tt(*q) == 'calcada' for q in ((x + 1, y), (x - 1, y), (x, y + 1), (x, y - 1)))
                and any(tt(x + a, y + b) == 'calcada' for a in (-1, 1) for b in (-1, 1)) and all(tt(x + a, y) == 'terra' == tt(x, y + b) for a in (-1, 1) for b in (-1, 1) if tt(x + a, y + b) == 'calcada'))      # so toca na rua em diagonal, com terra dos dois lados: sem rebordo
            out[(c, r)], inf = gerar([fx(q) for q in s.T], [fx(q) for q in s.perm], [(x - 32 * c, y + M) for x, y in s.ARV if 32 * c <= x < 32 * c + 32], [], j0, s.pred.get((c, r), b''), extra=s.formas(c, r),
                relevo=lambda m: s.troca(relevo.relevar(m, 32 * c, 32 * r, s.nivel, s.CORTES_X, s.CORTES_Z, s.nivel_agua), c, r), alturas=s.bdhc(c, r), molde=molde, sem_borda=canto, forro_rua=True, fora=lambda x, y: s.T[y][x + i0] if 0 <= x + i0 < s.EW else None,
                alta=set((x - i0, y) for y in range(s.EH) for x in range(i0 - 1, i0 + 33) if 0 <= x < s.EW and s.T[y][x] == 'alta'))
            if inf['bytes'] >= 61440: import formas as FM; FM.PERFIL = {}; print('POR MATERIAL', c, r, {k: len(v) for k, v in s.formas(c, r).items()}); [print('  PF', n, k) for k, n in sorted(FM.PERFIL.items(), key=lambda t: -t[1])[:25]]
            print(s.nome, (c, r), inf); assert inf['bytes'] < 61440, ('modelo grande demais para o jogo', s.nome, c, r)
        G.SEM_MARGEM.clear(); G.SEM_RUA.clear(); return out
    def g_(s, q): return (s.GX + q[0], s.GY + q[1])
# ---------- pecas comuns ----------
def escada_sul(F, x0, x1, zc, zb, hs, hn):
    """escada que sobe para sul (vista de cima e de tras): so os cobertores, com guardas inclinadas."""
    n = 2 * (zb - zc); d = (hs - hn) / n;
    for k in range(n): F.tampo(TOPO, x0, zc + .5 * k + .08, x1, zc + .5 * k + .5, hn + d * (k + 1) + .05, uv=(20, 230, 40, 110)); F.tampo(GRANITO, x0, zc + .5 * k - .02, x1, zc + .5 * k + .08, hn + d * (k + 1) + .05, uv=(0, int((x1 - x0) * 256), 116, 126)); F.sul(GRANITO, x0, x1, zc + .5 * k + .5, hn + d * (k + 1) - .3, hn + d * (k + 1) + .05, uv=(0, int((x1 - x0) * 256), 116, 127))
    for a, b in ((x0 - .34, x0), (x1, x1 + .34)):
        F.junta(TOPO, (0, 457, -228), [(F.X(a), F.Y(hn + .5), F.Z(zc), 0, 0), (F.X(b), F.Y(hn + .5), F.Z(zc), 90, 0), (F.X(b), F.Y(hs + .5), F.Z(zb), 90, 768), (F.X(a), F.Y(hs + .5), F.Z(zb), 0, 768)], (0, 1, -.5))
        for x, l in ((a, False), (b, True)): F.junta(GRANITO, (256 if l else -256, 443, 0), [(F.X(x), F.Y(hn + .5), F.Z(zc), 0, 0), (F.X(x), F.Y(hs + .5), F.Z(zb), 768, 0), (F.X(x), F.Y(hs - .4), F.Z(zb), 768, 200), (F.X(x), F.Y(hn - .1), F.Z(zc), 0, 200)], (1 if l else -1, 0, 0))
        F.caixa(a - .04, zc - .3, b + .04, zc + .06, .66, base=hn); F.caixa(a - .04, zb - .32, b + .04, zb + .04, .66, base=hs)
def vinha(F, x, z, n):
    """fila de vinha com esteios de granito."""
    for k in range(0, n + 1, 4): a = x + min(k, n - .14); V.bloco3(F, SILHAR, a, a + .12, z + .5, z + .62, 0, 1.12)
    F.caixa_de(V.POR, (60, 180, 80, 210), x, z + .5, x + n, z + .56, .06, base=1.0); UVA = [(52, 868), (60, 868), (60, 878), (52, 878)]
    i = 0                                                                   # folhagem as ondas e cachos pendurados (poucos poligonos: ha muitas filas a vista ao mesmo tempo)
    while i < n:
        m = min(2, n - i); cx = x + i + m / 2; j = R3._h(x + i, z, 3); V.moita(F, cx, z + .52, m / 2 + .06, .3, .62 + .14 * j, .36, n=6, aneis=((.92, 0), (1, .5)))
        for d in range(m):
            for e, h in ((.28, .5), (.74, .58 - .08 * j)): u = x + i + d + e; V.f(F, V.FLO, [(u, h + .1, z + .86), (u + .13, h - .02, z + .87), (u, h - .26, z + .87), (u - .13, h - .02, z + .87)], UVA, (0, .5, .85), (0, 0, 1))
        i += m
    V.sombra(F, x, z + .3, x + n, z + .8, .1, .15)
def muro(F, a, b, a1, b1):
    """muro baixo de pedra solta."""
    if a1 - a >= b1 - b: V.bloco3(F, SILHAR, a, a1 + 1, b + .3, b + .75, 0, .55); V.sombra(F, a, b + .3, a1 + 1, b + .75, .1, .2)
    else:
        for z in range(b, b1 + 1): F.caixa(a + .28, z + .02, a + .76, z + .98, .42 + .16 * R3._h(a, z, 4))
        V.sombra(F, a + .3, b, a + .75, b1 + 1, .1, .2)
def castanheiro(F, x, y):
    """castanheiro velho: tronco grosso e copa larga em almofadas."""
    cx, cz = x + 1, y + 1.45; cas = [(60, 80), (180, 80), (180, 210), (60, 210)]
    V.torno(F, cx, cz, [(.5, 0), (.34, .4), (.3, 1.3), (.4, 1.9)], V.POR, 7, cas)
    for a, b, r, s, h, y0 in ((-.72, -.1, .78, .62, .95, 1.5), (.74, -.12, .78, .62, .9, 1.55), (0, -.5, .95, .66, 1.1, 1.9), (.05, .12, .8, .5, .85, 1.6), (0, -.35, .66, .5, .8, 2.5)): V.moita(F, cx + a, cz + b, r, s, h, y0, mat=V.OUT, n=9)
    V.disco(F, cx, cz - .2, 1.2, 2.0, V.OUT, 8); V.sombra(F, cx - .5, cz - .4, cx + .6, cz + .3, .1, .3, .05)
def cruzeiro(F, x, y):
    cx, cz = x + .5, y + .5
    for r, h in ((.5, .14), (.36, .28)): F.caixa(cx - r, cz - r, cx + r, cz + r, .14, base=h - .14)
    V.torno(F, cx, cz, [(.13, .28), (.1, .5), (.1, 1.7), (.18, 1.78), (.18, 1.9)], V.PED, 8); F.caixa(cx - .06, cz - .06, cx + .06, cz + .06, .8, base=1.9); F.caixa(cx - .28, cz - .06, cx + .28, cz + .06, .13, base=2.28); V.sombra(F, x + .1, y + .1, x + .9, y + .9, .1, .3)
def animal(F, x, y, k=1.0, chifre=False):
    """porca/berrao de granito: corpo roliço num pedestal."""
    cx, cz = x + .5, y + .6; F.caixa(cx - .62, cz - .3, cx + .62, cz + .3, .5)
    V.moita(F, cx, cz, .56, .27, .62, .62, mat=V.PED, n=10, aneis=((.8, 0), (1, .35), (.9, .75), (.4, 1)))
    V.moita(F, cx - .52, cz + .02, .22, .2, .42, .78, mat=V.PED, n=8, aneis=((.7, 0), (1, .4), (.5, 1)))
    for a in (-.34, .34): F.caixa(cx + a - .09, cz - .18, cx + a + .09, cz + .2, .2, base=.48)
    V.sombra(F, cx - .62, cz - .3, cx + .62, cz + .3, .12, .3)
def careto(F, x, y):
    """careto de Podence em tamanho de estatua: franjas de cor, chocalhos a cintura e mascara vermelha de nariz comprido."""
    cx, cz = x + .5, y + .6; F.caixa(cx - .5, cz - .4, cx + .5, cz + .4, .3)
    for a, (r0, h0, r1, h1) in enumerate(((.42, .3, .34, .85), (.4, .8, .3, 1.3), (.36, 1.25, .2, 1.75))): V.torno(F, cx, cz, [(r0, h0), (r1, h1)], V.FLO, 8, [(0 + 20 * a, 20), (128 + 20 * a, 20), (128 + 20 * a, 130), (0 + 20 * a, 130)])
    F.caixa_de(V.TEL, (0, 100, 0, 100), cx - .19, cz - .17, cx + .19, cz + .17, .4, base=1.7); F.caixa_de(V.TEL, (0, 40, 0, 40), cx - .04, cz + .15, cx + .04, cz + .36, .1, base=1.86); F.piramide(cx - .22, cz - .2, cx + .22, cz + .2, 2.1, 2.55, V.TEL)
    V.sombra(F, cx - .5, cz - .4, cx + .5, cz + .4, .1, .4)
def para_choques(F, x, y, leste=True):
    """fim da linha: batente de madeira com dois discos e um monte de brita atras. Ocupa a ponta de uma linha com 2 mosaicos de largura."""
    X = x + (.62 if leste else .12); MD = (60, 180, 80, 210)
    for z in (y + .35, y + 1.45): F.caixa_de(V.POR, MD, X, z, X + .22, z + .22, .75)
    F.caixa_de(V.MET, (20, 100, 150, 220), X - .03, y + .2, X + .25, y + 1.8, .3, base=.62); V.sombra(F, X, y + .2, X + .25, y + 1.8, .1, .3)
def cruz_andre(F, x, y):
    """cruz de Santo Andre das passagens de nivel sem guarda."""
    cx, cz = x + .5, y + .55; F.caixa_de(V.MET, (60, 60, 60, 60) if False else (180, 220, 190, 230), cx - .05, cz - .05, cx + .05, cz + .05, 1.5)
    for s in (-1, 1):
        a, b = (cx - .5, 1.25), (cx + .5, 1.85); a, b = (a, b) if s > 0 else ((cx - .5, 1.85), (cx + .5, 1.25)); w = .11
        for m, (t0, t1), mat in ((0, (0, 1), [(8, 8), (60, 8), (60, 60), (8, 60)]), (1, (0, .24), VERM_), (2, (.76, 1), VERM_)):
            P = lambda t: (a[0] + (b[0] - a[0]) * t, a[1] + (b[1] - a[1]) * t); p, r = P(t0), P(t1); V.f(F, V.MET, [(p[0], p[1] + w, cz + .07 + .004 * m), (r[0], r[1] + w, cz + .07 + .004 * m), (r[0], r[1] - w, cz + .07 + .004 * m), (p[0], p[1] - w, cz + .07 + .004 * m)], mat, V.LUZ, (0, 0, 1))
    V.sombra(F, cx - .1, cz - .1, cx + .1, cz + .1, .08, .25)
VERM_ = [(20, 150), (100, 150), (100, 220), (20, 220)]
def pranchas(F, a, y, b):
    """estrado de madeira entre os carris, para passar a linha a pe."""
    for z, d in ((y + .02, .4), (y + .74, .56), (y + 1.56, .42)):
        x = a
        while x < b: F.caixa_de(V.POR, (60, 180, 80, 210), x + .02, z, x + .48, z + d, .07); x += .5
def moita_mata(F, x, y):
    """arbusto escuro que fecha a fresta entre a rocha e a mata. 1 x 2 mosaicos."""
    for b in (.45, 1.35): V.moita(F, x + .3, y + b, .62, .6, .8, 0, n=7)
def paus(F, x, y):
    """dois paus dos pauliteiros, cruzados no chao, com uma fita."""
    for s in (-1, 1): V.f(F, V.POR, [(x + .5 - .42 * s, .07 + .01 * s, y + .22), (x + .5 - .32 * s, .07 + .01 * s, y + .14), (x + .5 + .42 * s, .07 + .01 * s, y + .82), (x + .5 + .32 * s, .07 + .01 * s, y + .9)], [(60, 80), (180, 80), (180, 210), (60, 210)], (0, 1, 0), (0, 1, 0))
    V.f(F, V.TEL, [(x + .42, .09, y + .44), (x + .58, .09, y + .44), (x + .58, .09, y + .6), (x + .42, .09, y + .6)], [(0, 0), (40, 0), (40, 40), (0, 40)], (0, 1, 0), (0, 1, 0))
FIGURAS = {'para_choques': para_choques, 'cruz_andre': cruz_andre, 'paus': paus, 'moita_mata': moita_mata, 'careto': careto, 'cruzeiro': cruzeiro, 'berrao': animal, 'porca': animal, 'pombal': ED.pombal, 'burro': ED.burro, 'rabelo': ED.rabelo, 'pipas': ED.pipas, 'meda': ED.meda, 'candeeiro': ED.candeeiro, 'banco': ED.banco, 'poco': ED.poco, 'gravura': ED.gravura, 'cavalo': lambda F, x, y: ED.gravura(F, x, y, 1), 'anta': ED.anta, 'lousa': ED.lousa}
TAMANHO = {'pombal': (2, 2), 'meda': (2, 2), 'poco': (2, 2), 'banco': (2, 1), 'anta': (3, 2), 'para_choques': (1, 2)}                      # as outras figuras ocupam um mosaico
def fecha_figuras(P, fecha):
    """fecha os mosaicos das figuras e das arvores soltas."""
    for (n, x, y) in getattr(P, 'FIGURAS', []): w, h = TAMANHO.get(n, (1, 1)); fecha(x, y, x + w - 1, y + h - 1)
    for (x, y) in list(getattr(P, 'CASTANHEIROS', [])) + list(getattr(P, 'AMENDOEIRAS', [])): fecha(x, y, x + 1, y + 1)
def planta(M, **muda):
    """copia de uma planta aprovada, com acertos."""
    class _P: pass
    P = _P(); P.__dict__.update({k: getattr(M, k) for k in dir(M) if not k.startswith('__')}); P.__dict__.update(muda); return P
def cabecalho_zona(arm9, cab, area, gui, txt, ev, casas=(), passagens=(), centro=None):
    """cabecalhos da zona, das casas (molde 160) e das casas de passagem (cab, 'NS' ou 'EO')."""
    h = lambda k: 0xF6BE0 + 24 * k; pp = lambda k, o, v: struct.pack_into('<H', arm9, h(k) + o, v); sec = arm9[h(cab) + 18]
    arm9[h(cab) + 1] = area; pp(cab, 6, gui); pp(cab, 8, 471); pp(cab, 10, txt); M_ = {'casa': bytes(arm9[h(160):h(160) + 24]), 'NS': bytes(arm9[h(134):h(134) + 24]), 'EO': bytes(arm9[h(98):h(98) + 24])}
    for c, t in [(c, 'casa') for c in casas] + list(passagens):
        arm9[h(c):h(c) + 24] = M_[t]; pp(c, 6, gui); pp(c, 8, 471); pp(c, 10, txt); pp(c, 16, ev[c]); arm9[h(c) + 18] = sec
        if t == 'casa': pp(c, 4, 96)
