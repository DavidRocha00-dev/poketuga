"""Gerador de mapas para o HeartGold: escreve o chao (modelo 3D), as colisoes, as alturas e a lista de predios de um bloco de 32x32 mosaicos.
O modelo novo usa como molde um mapa original do mesmo pacote de texturas: ficam os materiais (e as ligacoes as texturas) e trocam-se as malhas.
Unidades do modelo: 1 mosaico = 1024; o bloco vai de -16384 a 16384; o chao esta em y = 1024. Texturas: s = x/4, t = z/4."""
import os, struct, sys
sys.path.insert(0, '/home/claude/hg/calcada')
from nsbmd import Modelo, pares_sbc, dic
from nitro import narc_files

M_ = 1024            # um mosaico
Y0 = 1024            # altura do chao
N_CIMA = (0, 511, 0)
N_ARV = (0, 326, 395)

# ---------- listas de desenho ----------
def _empacotar(cmds):
    out = bytearray()
    for i in range(0, len(cmds), 4):
        g = cmds[i:i + 4]
        out += bytes([c for c, _ in g] + [0] * (4 - len(g)))
        for _, pr in g:
            for v in pr: out += struct.pack('<I', v & 0xFFFFFFFF)
    return bytes(out)

def tiras(quads):
    """junta quads vizinhos em tiras (GX QUAD_STRIP): os vertices partilhados escrevem-se uma vez. devolve (tiras, soltos), com vertices (x, y, z, s, t, normal)."""
    Q = [tuple(tuple(v[:5]) + (tuple(v[5]) if len(v) > 5 else tuple(n),) for v in vs) for n, vs in quads]; por = {}
    for i, q in enumerate(Q):
        for j in range(4):
            if q[j][:3] != q[(j + 1) % 4][:3]: por.setdefault((q[j], q[(j + 1) % 4]), []).append((i, j))
    livre = [True] * len(Q); out, soltos = [], []
    def segue(i, j):
        usados = {i}; q = Q[i]; tira = [q[j], q[(j + 1) % 4], q[(j + 3) % 4], q[(j + 2) % 4]]
        while True:
            a, b = tira[-2], tira[-1]; prox = next(((m, l) for m, l in por.get((a, b), ()) if livre[m] and m not in usados), None) if a[:3] != b[:3] else None
            if prox is None: return tira, usados
            m, l = prox; usados.add(m); r = Q[m]; tira += [r[(l + 3) % 4], r[(l + 2) % 4]]
    for i in range(len(Q)):
        if not livre[i]: continue
        tira, us = max((segue(i, j) for j in range(4)), key=lambda t: len(t[0]))
        for m in us: livre[m] = False
        if len(us) > 1: out.append(tira)
        else: soltos.append(Q[i])
    return out, soltos
def lista_quads(quads):
    """quads: [(normal, [(x, y, z, s, t) x4])] -> bytes da lista de desenho."""
    if not quads: return bytes(4)
    cmds = []; nrm = ant = None
    if (os.environ.get('BORDAS', '1') != '0'): fitas, soltos = tiras(quads)
    else: fitas, soltos = [], [tuple(tuple(v[:5]) + (tuple(v[5]) if len(v) > 5 else tuple(n),) for v in vs) for n, vs in quads]
    curto = bool(fitas) or bool((os.environ.get('BORDAS', '1') != '0'))
    for tipo, grupos in ((1, [[v for q in soltos for v in q]] if soltos else []), (3, fitas)):
        for g in grupos:
            cmds.append((0x40, [tipo]))
            for x, y, z, s, t, n in g:
                if n != nrm: cmds.append((0x21, [(n[0] & 1023) | ((n[1] & 1023) << 10) | ((n[2] & 1023) << 20)])); nrm = n
                cmds.append((0x22, [((t & 0xFFFF) << 16) | (s & 0xFFFF)]))
                X_, Y_, Z_ = ant or (None, None, None)
                if y == Y_: cmds.append((0x26, [((z & 0xFFFF) << 16) | (x & 0xFFFF)]))
                elif curto and ant and z == Z_: cmds.append((0x25, [((y & 0xFFFF) << 16) | (x & 0xFFFF)]))
                elif curto and ant and x == X_: cmds.append((0x27, [((z & 0xFFFF) << 16) | (y & 0xFFFF)]))
                elif curto and ant and max(abs(x - X_), abs(y - Y_), abs(z - Z_)) < 512: cmds.append((0x28, [((x - X_) & 1023) | (((y - Y_) & 1023) << 10) | (((z - Z_) & 1023) << 20)]))
                else: cmds.append((0x23, [((y & 0xFFFF) << 16) | (x & 0xFFFF), z & 0xFFFF]))
                ant = (x, y, z)
            cmds.append((0x41, []))
    return _empacotar(cmds)

# ---------- geometria ----------
def mx(tx): return (tx - 16) * M_
def retangulos(cels):
    """junta mosaicos (conjunto de (x, y)) em retangulos grandes: [(x0, y0, x1, y1)] com x1, y1 exclusivos."""
    cels = set(cels); out = []
    for y in range(32):
        x = 0
        while x < 32:
            if (x, y) in cels:
                x1 = x
                while (x1, y) in cels: x1 += 1
                y1 = y + 1
                while all((k, y1) in cels for k in range(x, x1)): y1 += 1
                for yy in range(y, y1):
                    for k in range(x, x1): cels.discard((k, yy))
                out.append((x, y, x1, y1)); x = x1
            else: x += 1
    return out
def chao(cels, y=Y0, partir=8):
    """quads planos; 'partir' limita o tamanho de cada quad (em mosaicos) para as texturas nao sairem dos limites."""
    q = []
    for x0, y0, x1, y1 in retangulos(cels):
        for ya in range(y0, y1, partir):
            for xa in range(x0, x1, partir):
                xb, yb = min(xa + partir, x1), min(ya + partir, y1)
                X0, X1, Z0, Z1 = mx(xa), mx(xb), mx(ya), mx(yb)
                s0, t0 = (X0 // 4) % 512, (Z0 // 4) % 512            # texturas de 32 pixeis repetem a cada 2 mosaicos
                s1, t1 = s0 + (X1 - X0) // 4, t0 + (Z1 - Z0) // 4
                q.append((N_CIMA, [(X0, y, Z1, s0, t1), (X1, y, Z1, s1, t1), (X1, y, Z0, s1, t0), (X0, y, Z0, s0, t0)]))
    return q
def arvores(blocos):
    """blocos: [(x, y)] canto noroeste de cada arvore (2x2 mosaicos, coordenadas pares). devolve (quads das copas, quads do chao)."""
    copas = []
    for bx, by in sorted(blocos, key=lambda b: (b[1], b[0])):
        X0, X1, zb = mx(bx), mx(bx + 2), mx(by + 2) - 448
        s0 = 0 if (bx // 2 + by // 2) % 2 == 0 else 512
        copas.append((N_ARV, [(X0, Y0, zb, s0, 1024), (X1, Y0, zb, s0 + 512, 1024), (X1, 4182, zb - 2609, s0 + 512, 0), (X0, 4182, zb - 2609, s0, 0)]))
    cels = set((bx + i, by + j) for bx, by in blocos for i in (0, 1) for j in (0, 1))
    return copas, chao(cels, partir=6)

# ---------- modelo ----------
def novo_modelo(molde, por_material):
    """molde: bytes de um modelo de mapa original; por_material: {nome do material: [quads]}. devolve bytes do modelo novo."""
    M = Modelo(molde); d = molde; m = M.m
    falta = [k for k in por_material if k not in M.mat_nomes]
    assert not falta, ('materiais que o molde nao tem', falta, M.mat_nomes)
    malha_de = {}
    for mat, shp in pares_sbc(M.sbc): malha_de.setdefault(shp, []).append(M.mat_nomes[mat])
    so = m + M.o_shp
    dls = []; nv = nq = 0
    for i in range(M.n_shp):
        quads = [q for nome in malha_de.get(i, []) for q in por_material.get(nome, [])]
        dls.append(lista_quads(quads)); nq += len(quads); nv += 4 * len(quads)
    cab = bytearray(d[so: so + M.shp_dic_tam])                       # dicionario das malhas (nomes iguais, deslocamentos novos)
    ent = M.shp_dic_dados - so; reg0 = M.shp_dic_tam; dl0 = reg0 + 16 * M.n_shp
    regs = bytearray(); corpo = bytearray(); p = dl0
    for i, dl in enumerate(dls):
        struct.pack_into('<I', cab, ent + 4 * i, reg0 + 16 * i)
        velho = d[M.shp[i]['off']: M.shp[i]['off'] + 8]               # etiqueta, tamanho e marcas do registo original
        regs += velho + struct.pack('<II', p - (reg0 + 16 * i), len(dl)); corpo += dl; p += len(dl)
    sec = bytes(cab) + bytes(regs) + bytes(corpo)
    novo = bytearray(d[:so] + sec)
    tam = M.o_shp + len(sec)
    struct.pack_into('<I', novo, m, tam); struct.pack_into('<I', novo, m + 0x10, tam)
    struct.pack_into('<4H', novo, m + 0x24, min(nv, 65535), nq, 0, nq)
    struct.pack_into('<I', novo, M.mdl0 + 4, (m - M.mdl0) + tam); struct.pack_into('<I', novo, 8, len(novo))
    return bytes(novo), dict(quads=nq, vertices=nv, bytes=len(novo))

# ---------- materiais livres do molde religados a texturas nossas (nomes de textura e de paleta trocados dentro do modelo) ----------
RELIGAR = {'sea_rock': ('beach_sub', 'beach_sub_pl'), 'sea_line02': ('r_climb', 'r_climb_pl'), 'bridge_b': ('pond_edge', 'pond_edge'), 'bridge_c': ('pond_un', 'beach_sub_pl')}      # telha, folhagem/inscricao, porta, janela (paleta da telha)
def religar(molde):
    """devolve o molde com os materiais de RELIGAR ligados as texturas novas, com as marcas de uma textura de 16x16."""
    from nsbmd import dic
    M = Modelo(molde); d = bytearray(molde); mo = M.m + M.o_mat; o_tex, o_pal = struct.unpack_from('<HH', d, mo)
    for k, o in enumerate((o_tex, o_pal)):
        nomes, dados, tam, pd = dic(molde, mo + o); esz = struct.unpack_from('<H', molde, pd - 4)[0]; ini = pd + esz * len(nomes)
        for mat, novo in RELIGAR.items():
            i = M.mat_nomes.index(mat); velho = (M.tex if k == 0 else M.pal)[i]; j = nomes.index(velho); d[ini + 16 * j: ini + 16 * (j + 1)] = novo[k].encode().ljust(16, b'\0')
    base = M.mat_off[M.mat_nomes.index('egrass')]
    for mat in RELIGAR: o = M.mat_off[M.mat_nomes.index(mat)]; d[o + 4: o + 44] = molde[base + 4: base + 44]
    N = Modelo(bytes(d))
    for mat, (t, p) in RELIGAR.items(): i = N.mat_nomes.index(mat); assert N.tex[i] == t and N.pal[i] == p, (mat, N.tex[i], N.pal[i])
    return bytes(d)

def erva_alta(alta, evitar=lambda x, y: False):
    """erva alta como no HeartGold: miolo nos mosaicos e, a volta, uma orla de meio mosaico (lados, cantos de fora e cantos de dentro) com contorno e sombra.
    alta: conjunto de mosaicos em coordenadas do bloco (pode ter mosaicos fora de 0..31, dos blocos vizinhos)."""
    DZ = .12; q = {'egrass': [], 'egrass_u': [], 'egrass_v': [], 'egrass_ro': [], 'egrass_ri': []}
    def quad(mat, x0, z0, x1, z1, s0, t0, s1, t1):
        X0, X1, Z0, Z1 = int(mx(x0)), int(mx(x1)), int(mx(z0 + DZ)), int(mx(z1 + DZ))
        q[mat].append((N_CIMA, [(X0, 1152, Z1, s0, t1), (X1, 1152, Z1, s1, t1), (X1, 1152, Z0, s1, t0), (X0, 1152, Z0, s0, t0)]))
    for (x0, y0, x1, y1) in retangulos([c for c in alta if 0 <= c[0] < 32 and 0 <= c[1] < 32]):
        for ya in range(y0, y1, 6):
            for xa in range(x0, x1, 6): xb, yb = min(xa + 6, x1), min(ya + 6, y1); fx, fy = (1 / 16 if xb == 32 and (32, ya) in alta else 0), (1 / 16 if yb == 32 and (xa, 32) in alta else 0); quad('egrass', xa, ya, xb + fx, yb + fy, 0, 0, int((xb + fx - xa) * 256), int((yb + fy - ya) * 256))      # 1 texel por cima da costura entre blocos
        # forro 1 texel maior, 64 unidades abaixo: tapa a frincha de um pixel entre o miolo e a orla
        F = 1 / 16; X0, X1, Z0, Z1 = int(mx(x0 - F)), int(mx(x1 + F)), int(mx(y0 + DZ - F)), int(mx(y1 + DZ + F)); L, A = (x1 - x0) * 256 + 16, (y1 - y0) * 256 + 16
        X0, X1 = max(X0, -16384), min(X1, 16384)
        if L < 2000 and A < 2000: q['egrass'].append((N_CIMA, [(X0, 1088, Z1, -16, A), (X1, 1088, Z1, L, A), (X1, 1088, Z0, L, -16), (X0, 1088, Z0, -16, -16)]))
    em = lambda hx, hy: (hx // 2, hy // 2) in alta                      # meio mosaico
    for hy in range(64):
        for hx in range(64):
            if em(hx, hy) or evitar(hx // 2, hy // 2): continue
            e, d_, c, b = em(hx - 1, hy), em(hx + 1, hy), em(hx, hy - 1), em(hx, hy + 1); x, y = hx / 2, hy / 2
            lado = (e or d_); cima = (c or b); sq = lambda m, s, t: quad(m, x, y, x + .5, y + .5, s, t, s + 128, t + 128)
            ss = 128 if e else 0; tt = 128 if c else 0
            if lado and cima: sq('egrass_ri', 0 if e else 128, 0 if c else 128)
            elif lado: sq('egrass_v', ss, 128 * (hy % 2))
            elif cima: sq('egrass_u', 128 * (hx % 2), tt)
            else:
                diag = [(dx, dy) for dx in (-1, 1) for dy in (-1, 1) if em(hx + dx, hy + dy)]
                if diag: sq('egrass_ro', 128 if diag[0][0] == -1 else 0, 128 if diag[0][1] == -1 else 0)
    return {k: v for k, v in q.items() if v}

FUNDO = 864                                       # altura do forro: bem abaixo do chao (o Delta/melonDS nao separa camadas a menos de ~16 unidades)

# ---------- alturas, colisoes, predios ----------
def alturas_planas(y=16.0):
    f = lambda v: int(round(v * 4096))
    return (b'BDHC' + struct.pack('<6H', 2, 1, 1, 1, 1, 1) + struct.pack('<4i', f(-256), f(-256), f(256), f(256)) + struct.pack('<3i', 0, 4096, 0)
            + struct.pack('<i', f(-y)) + struct.pack('<4H', 0, 1, 0, 0) + struct.pack('<iHH', f(256), 1, 0) + struct.pack('<H', 0))
def predio_bytes(reg_original, dx, dz, novo_id=None):
    """desloca um registo de predio (48 bytes) em mosaicos."""
    r = bytearray(reg_original)
    x, y, z = struct.unpack_from('<3i', r, 4)
    struct.pack_into('<3i', r, 4, x + dx * 16 * 4096, y, z + dz * 16 * 4096)
    if novo_id is not None: struct.pack_into('<I', r, 0, novo_id)
    return bytes(r)
def ficheiro_mapa(original, perm, predios, modelo, bdhc):
    """original: bytes do ficheiro de mapa original (para copiar a seccao de sons)."""
    assert len(perm) == 2048
    sons = b''
    if struct.unpack_from('<H', original, 16)[0] == 0x1234: sons = original[16: 20 + struct.unpack_from('<H', original, 18)[0]]
    return struct.pack('<4I', len(perm), len(predios), len(modelo), len(bdhc)) + sons + perm + predios + modelo + bdhc

# ---------- NARC ----------
def narc_ler(d):
    return [d[s:e] for s, e in narc_files(d)]
def narc_escrever(original, ficheiros):
    """reconstroi um NARC com os mesmos nomes (BTNF) e ficheiros novos."""
    assert original[:4] == b'NARC'
    o = 16; assert original[o:o + 4] == b'BTAF'; tb = struct.unpack_from('<I', original, o + 4)[0]
    o2 = o + tb; assert original[o2:o2 + 4] == b'BTNF'; tn = struct.unpack_from('<I', original, o2 + 4)[0]
    btnf = original[o2:o2 + tn]
    dados = bytearray(); ents = []
    for f in ficheiros:
        ini = len(dados); dados += f; ents.append((ini, len(dados)))
        while len(dados) % 4: dados += b'\xff'
    btaf = b'BTAF' + struct.pack('<IHH', 12 + 8 * len(ents), len(ents), 0) + b''.join(struct.pack('<II', a, b) for a, b in ents)
    gmif = b'GMIF' + struct.pack('<I', 8 + len(dados)) + bytes(dados)
    corpo = btaf + btnf + gmif
    return original[:8] + struct.pack('<I', 16 + len(corpo)) + original[12:16] + corpo

# ---------- acabamentos: rebordos das ruas, margens dos rios, guardas da ponte ----------
def orientar(vs, normal):
    """devolve os 4 vertices na ordem que deixa a face virada para 'normal'."""
    a, b, c = vs[0], vs[1], vs[2]
    u = (b[0] - a[0], b[1] - a[1], b[2] - a[2]); v = (c[0] - a[0], c[1] - a[1], c[2] - a[2])
    n = (u[1] * v[2] - u[2] * v[1], u[2] * v[0] - u[0] * v[2], u[0] * v[1] - u[1] * v[0])
    return vs if n[0] * normal[0] + n[1] * normal[1] + n[2] * normal[2] >= 0 else [vs[0], vs[3], vs[2], vs[1]]
# pecas da textura de rebordo (aprendidas no mapa original): uv por canto, em mosaicos de textura
_RETA = {'E': dict(NO=(.02, 0), NE=(.98, 0), SO=(.02, 1), SE=(.98, 1)), 'O': dict(NO=(.98, 1), NE=(.02, 1), SO=(.98, 0), SE=(.02, 0)),
         'S': dict(NO=(.02, 1), NE=(.02, 0), SO=(.98, 1), SE=(.98, 0)), 'N': dict(NO=(.98, 0), NE=(.98, 1), SO=(.02, 0), SE=(.02, 1))}
_FORA = {'ne': dict(NO=(1.01, 1.98), NE=(1.01, 1.01), SO=(1.97, 1.98), SE=(1.97, 1.01)), 'no': dict(NO=(1.01, 1.01), NE=(1.97, 1.01), SO=(1.01, 1.98), SE=(1.97, 1.98)),
         'se': dict(NO=(1.97, 1.98), NE=(1.01, 1.98), SO=(1.97, 1.01), SE=(1.01, 1.01)), 'so': dict(NO=(1.97, 1.01), NE=(1.97, 1.98), SO=(1.01, 1.01), SE=(1.01, 1.98))}
_DENTRO = {'NE': dict(NO=(1.02, .98), NE=(1.02, .02), SO=(1.97, .98), SE=(1.97, .02)), 'NO': dict(NO=(1.02, .02), NE=(1.97, .02), SO=(1.02, .98), SE=(1.97, .98)),
           'SE': dict(NO=(1.97, .98), NE=(1.02, .98), SO=(1.97, .02), SE=(1.02, .02)), 'SO': dict(NO=(1.97, .02), NE=(1.97, .98), SO=(1.02, .02), SE=(1.02, .98))}
def rebordos(rua, livres, x_off=0):
    """rua: mosaicos de rua; livres: mosaicos de erva onde pode ir um rebordo (coordenadas da vila inteira).
    devolve (quads do bloco que comeca em x_off, mosaicos usados, mosaicos sem peca)."""
    rua = set(rua); quads = []; usados = set(); sem = []
    for (x, y) in sorted(set(livres) - rua):
        if not (x_off <= x < x_off + 32): continue
        o = ''.join(k for k, (dx, dy) in (('N', (0, -1)), ('S', (0, 1)), ('O', (-1, 0)), ('E', (1, 0))) if (x + dx, y + dy) in rua)
        dg = [k for k, (dx, dy) in (('no', (-1, -1)), ('ne', (1, -1)), ('so', (-1, 1)), ('se', (1, 1))) if (x + dx, y + dy) in rua]
        if len(o) == 1: uv = _RETA[o]
        elif o in _DENTRO: uv = _DENTRO[o]
        elif not o and len(dg) == 1: uv = _FORA[dg[0]]
        elif not o and not dg: continue
        else: sem.append((x, y, o, dg)); continue
        X0, X1, Z0, Z1 = mx(x - x_off), mx(x + 1 - x_off), mx(y), mx(y + 1); f = lambda c: (int(round(uv[c][0] * 256)), int(round(uv[c][1] * 256)))
        quads.append((N_CIMA, [(X0, Y0, Z1) + f('SO'), (X1, Y0, Z1) + f('SE'), (X1, Y0, Z0) + f('NE'), (X0, Y0, Z0) + f('NO')])); usados.add((x, y))
    return quads, usados, sem

# perfil da margem do HeartGold: (distancia a agua em mosaicos: + para terra, - para dentro de agua; altura; v da textura)
_PERFIL = [(.22, 1154, .02), (.02, 1134, .21), (-.11, 987, .35), (-.16, 620, .76), (-.29, 536, .98)]
SEM_RUA = set()                                   # mosaicos de rua tapados por lajes: o chao de cima nao se desenha (as duas camadas lutavam)
SEM_MARGEM = set()                                # mosaicos de terra sem margem natural (cais de granito)
def margens(agua, W=32, x_off=0):
    """agua: mosaicos de agua da vila inteira (pontes incluidas), W: largura total. devolve os quads de margem do bloco que comeca em x_off."""
    agua = set(agua); quads = []
    def dentro(x, y): return 0 <= x < W and 0 <= y < 32
    def fronteira(eixo, lado, linha, k):
        a = (k, linha - 1) if eixo == 'h' else (linha - 1, k); b = (k, linha) if eixo == 'h' else (linha, k)
        terra, ag = (a, b) if lado == -1 else (b, a)
        return dentro(*terra) and dentro(*ag) and terra not in agua and ag in agua and terra not in SEM_MARGEM
    def tiras(eixo, lado, linha, ini, fim):
        """ini, fim: ao longo da margem, em mosaicos da vila inteira (podem ter casas decimais)."""
        dx = x_off * 1024 + 16384
        for (d0, y0, v0), (d1, y1, v1) in zip(_PERFIL, _PERFIL[1:]):
            q0 = linha + lado * d0; q1 = linha + lado * d1
            a = int(round(ini * 1024))
            while a < int(round(fim * 1024)):
                b = min(a + 6144, int(round(fim * 1024))); u0, u1 = a // 4, b // 4
                V0, V1 = int(round(v0 * 256)), int(round(v1 * 256))
                if eixo == 'h':
                    Q0, Q1 = int(round(q0 * 1024)) - 16384, int(round(q1 * 1024)) - 16384
                    vs = [(a - dx, y0, Q0, u0, V0), (b - dx, y0, Q0, u1, V0), (b - dx, y1, Q1, u1, V1), (a - dx, y1, Q1, u0, V1)]
                else:
                    Q0, Q1 = int(round(q0 * 1024)) - dx, int(round(q1 * 1024)) - dx
                    vs = [(Q0, y0, a - 16384, u0, V0), (Q0, y0, b - 16384, u1, V0), (Q1, y1, b - 16384, u1, V1), (Q1, y1, a - 16384, u0, V1)]
                fora = (0, 1, -lado) if eixo == 'h' else (-lado, 1, 0)        # virada para cima e para a agua
                quads.append((N_CIMA, orientar(vs, fora))); a = b
    for lado in (-1, 1):                              # -1: terra antes (norte/oeste); +1: terra depois (sul/leste)
        for linha in range(0, 33):                    # margens ao longo de x (fronteira entre as linhas linha-1 e linha)
            k = x_off
            while k < x_off + 32:
                if fronteira('h', lado, linha, k):
                    k1 = k
                    while k1 < x_off + 32 and fronteira('h', lado, linha, k1): k1 += 1
                    ini = k - (.3 if not fronteira('h', lado, linha, k - 1) and k > 0 else 0)       # esticar nas esquinas, para nao ficar buraco
                    fim = k1 + (.3 if not fronteira('h', lado, linha, k1) and k1 < W else 0)
                    tiras('h', lado, linha, ini, fim); k = k1
                else: k += 1
        for linha in range(x_off, x_off + 32):        # margens ao longo de y (fronteira entre as colunas linha-1 e linha)
            k = 0
            while k < 32:
                if fronteira('v', lado, linha, k):
                    k1 = k
                    while k1 < 32 and fronteira('v', lado, linha, k1): k1 += 1
                    tiras('v', lado, linha, k, k1); k = k1
                else: k += 1
    return quads

def guardas(x0, x1, y0, y1, ao_longo='y', base=1088, alt=300, larg=.16):
    """muretes de pedra nos dois lados de uma ponte que ocupa os mosaicos x0..x1-1, y0..y1-1."""
    q = []; topo = base + alt
    if ao_longo == 'y':
        Z0, Z1 = mx(y0), mx(y1); L = (Z1 - Z0) // 4
        for xe in (x0, x1):
            a = int(round((xe - larg / 2) * 1024)) - 16384; b = int(round((xe + larg / 2) * 1024)) - 16384
            q.append((N_CIMA, orientar([(a, topo, Z1, 0, 0), (b, topo, Z1, 0, 40), (b, topo, Z0, L, 40), (a, topo, Z0, L, 0)], (0, 1, 0))))
            q.append(((-511, 0, 0), orientar([(a, base, Z1, 0, 128), (a, topo, Z1, 0, 48), (a, topo, Z0, L, 48), (a, base, Z0, L, 128)], (-1, 0, 0))))
            q.append(((511, 0, 0), orientar([(b, base, Z1, 0, 128), (b, topo, Z1, 0, 48), (b, topo, Z0, L, 48), (b, base, Z0, L, 128)], (1, 0, 0))))
            q.append(((0, 0, 511), orientar([(a, base, Z1, 0, 128), (b, base, Z1, 40, 128), (b, topo, Z1, 40, 48), (a, topo, Z1, 0, 48)], (0, 0, 1))))
    else:
        X0, X1 = mx(x0), mx(x1); L = (X1 - X0) // 4
        for ze in (y0, y1):
            a = int(round((ze - larg / 2) * 1024)) - 16384; b = int(round((ze + larg / 2) * 1024)) - 16384
            q.append((N_CIMA, orientar([(X0, topo, b, 0, 40), (X1, topo, b, L, 40), (X1, topo, a, L, 0), (X0, topo, a, 0, 0)], (0, 1, 0))))
            q.append(((0, 0, 511), orientar([(X0, base, b, 0, 128), (X1, base, b, L, 128), (X1, topo, b, L, 48), (X0, topo, b, 0, 48)], (0, 0, 1))))
            q.append(((0, 0, -511), orientar([(X0, base, a, 0, 128), (X1, base, a, L, 128), (X1, topo, a, L, 48), (X0, topo, a, 0, 48)], (0, 0, -1))))
    return q

# ---------- formas em volume feitas no terreno (muros, torres) ----------
def faces(x0, z0, x1, z1, h, base=0, sul=True, leste=True, oeste=True, norte=False):
    """faces laterais de uma caixa que ocupa os mosaicos x0..x1-1, z0..z1-1, com h mosaicos de altura a partir de 'base'."""
    q = []; yb = Y0 + int(base * M_); yt = Y0 + int((base + h) * M_); V = int(h * 256)
    def em_x(z, normal, fora):
        for xa in range(x0, x1, 8):
            xb = min(xa + 8, x1); u0 = (xa % 2) * 256; u1 = u0 + (xb - xa) * 256
            q.append((normal, orientar([(mx(xa), yt, mx(z), u0, 0), (mx(xb), yt, mx(z), u1, 0), (mx(xb), yb, mx(z), u1, V), (mx(xa), yb, mx(z), u0, V)], fora)))
    def em_z(x, normal, fora):
        for za in range(z0, z1, 8):
            zb = min(za + 8, z1); u0 = (za % 2) * 256; u1 = u0 + (zb - za) * 256
            q.append((normal, orientar([(mx(x), yt, mx(za), 40, 40), (mx(x), yt, mx(zb), 44, 40), (mx(x), yb, mx(zb), 44, 44), (mx(x), yb, mx(za), 40, 44)], fora)))      # faces leste/oeste: cor de pedra lisa (vistas de raspao, as fiadas davam ruido)
    if sul: em_x(z1, (0, 0, 511), (0, 0, 1))
    if norte: em_x(z0, (0, 0, -511), (0, 0, -1))
    if leste: em_z(x1, (511, 0, 0), (1, 0, 0))
    if oeste: em_z(x0, (-511, 0, 0), (-1, 0, 0))
    return q
def tampo(x0, z0, x1, z1, h, base=0):
    return chao([(x, z) for z in range(z0, z1) for x in range(x0, x1)], y=Y0 + int((base + h) * M_))
