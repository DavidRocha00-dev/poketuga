"""Entre-os-Rios no jogo, em DOIS blocos lado a lado (opcao B aprovada): 64x32 mosaicos, celulas (21,12) e (22,12) da matriz 0.
Gera os ficheiros de mapa 0 (bloco oeste) e 11 (bloco leste), os eventos 57 e muda a matriz para o bloco leste pertencer a vila (cabecalho 60).
Escreve em base/root; os originais ficam em portugal/mapa/orig/.   uso: entre_jogo.py [--so-ver]"""
import struct, sys, os, shutil
sys.path.insert(0, '/home/claude/hg/calcada'); sys.path.insert(0, '/home/claude/hg/portugal/mapa')
import genmapa as G
from genmapa import chao, arvores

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
ret('calcada', 33, 22, 40, 23)                                          # terraco do laboratorio sobre o rio: a cena a saida do laboratorio leva o jogador dois passos para sul
ret('calcada', 0, 11, 63, 12); ret('ponte', 43, 11, 48, 12)             # rua principal e ponte do Tamega
ret('calcada', 28, 2, 29, 10); ret('calcada', 24, 2, 29, 3); ret('calcada', 24, 0, 25, 1)   # rua do norte, corredor e saida para a Rota 1                                           # rua do norte
ret('calcada', 24, 9, 31, 13)                                           # praca
ret('calcada', 20, 13, 21, 20); ret('ponte', 20, 21, 21, 26)            # rua do sul e ponte do Douro
ret('alta', 24, 17, 29, 20); ret('alta', 50, 15, 57, 20)                # canteiro do professor e erva alta da margem leste
ret('vinha', 4, 4, 11, 7); ret('vinha', 50, 4, 57, 9); ret('vinha', 24, 4, 27, 7)   # a vinha pequena fecha o desvio pela erva                  # vinhas em filas
for x0 in (0, 62): ret('erva', x0, 9, x0 + 1, 14)                        # estradas do Porto (oeste) e da Regua (leste): acabam na mata, com guarda e placa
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
          (0, 10, 0, 14), (62, 10, 62, 14),                                        # fecha as estradas do Porto e da Regua
          (0, 26, 16, 30), (30, 26, 62, 30)]: mata(*r)                             # margem sul do Douro

# ---------- colisoes ----------
V = {'erva': 0x0000, 'calcada': 0x0000, 'ponte': 0x0000, 'alta': 0x0002, 'agua': 0x0015, 'arvore': 0x8000, 'vinha': 0x8000}
perm = [[V[T[y][x]] for x in range(W)] for y in range(32)]
ocupado = set()
for nome, g in GRUPOS.items():
    x0, y0, x1, y1 = g['col']; dx, dy = g['d']
    for y in range(y0, y1 + 1):
        for x in range(x0, x1 + 1):
            v = po(x, y)
            if v & 0x8000 or (v & 0xFF) in (0x69, 0x6d, 0x65):
                nx, ny = x + dx, y + dy
                assert T[ny][nx] == 'erva' or (nome == 'placa' and T[ny][nx] == 'calcada'), ('predio em cima de', T[ny][nx], nome, nx, ny)
                perm[ny][nx] = 0x8000 if g.get('sem_porta') else v; ocupado.add((nx, ny))

# O telhado do laboratorio tapa pouco mais de tres linhas a norte dele: a rua passa mais acima e as tres linhas atras do predio (x 35 a 42) ficam fechadas, para ninguem andar escondido.
for y in (14, 15, 16):
    for x in range(35, 43): perm[y][x] = 0x8000
# ---------- chao, por bloco ----------
cel = lambda t: [(x, y) for y in range(32) for x in range(W) if T[y][x] == t]
agua = cel('agua') + cel('ponte'); rua = cel('calcada') + cel('ponte')
molde = mapas[28]
mp0 = 16 + (4 + struct.unpack_from('<H', molde, 18)[0] if struct.unpack_from('<H', molde, 16)[0] == 0x1234 else 0)
a_, b_, c_, _ = struct.unpack_from('<4I', molde, 0); molde_mdl = molde[mp0 + a_ + b_: mp0 + a_ + b_ + c_]
novos = []; infos = []; sem_peca = []
def franja_da_terra(xo):
    """remate da terra batida: uma franja por cima da erva vizinha, 1 texel dentro da terra (igual a Guimaraes)."""
    q = []; UVF = {(0, -1): 'NW NE SE SW', (1, 0): 'NE SE SW NW', (0, 1): 'SE SW NW NE', (-1, 0): 'SW NW NE SE'}; D16 = 1 / 16
    for y in range(32):
        for x in range(xo, xo + 32):
            if T[y][x] not in ('erva', 'alta'): continue
            k = 0
            for (dx, dy), ordem in UVF.items():
                nx, ny = x + dx, y + dy
                if not (0 <= nx < W and 0 <= ny < 32) or T[ny][nx] != 'calcada': continue
                ax, ay = x - xo + dx * D16, y + dy * D16
                cant = {'NW': (ax, ay), 'NE': (ax + 1, ay), 'SE': (ax + 1, ay + 1), 'SW': (ax, ay + 1)}; uvs = [(0, 0), (256, 0), (256, 244), (0, 244)]
                vs = [(int(G.mx(cant[c][0])), 1024 + 18 + 6 * k, int(G.mx(cant[c][1])), u, w) for c, (u, w) in zip(ordem.split(), uvs)]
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
        'bridge_c': chao(loc(cel('ponte')), y=1088), 'bridge_b': guardas,
        'egrass': chao(loc(cel('alta')), y=1152),
        'slope': [(G.N_CIMA, [(G.mx(x), 1024, G.mx(y + 1), (x % 2) * 256, (y % 2) * 256 + 256), (G.mx(x + 1), 1024, G.mx(y + 1), (x % 2) * 256 + 256, (y % 2) * 256 + 256),
                              (G.mx(x + 1), 1024, G.mx(y), (x % 2) * 256 + 256, (y % 2) * 256), (G.mx(x), 1024, G.mx(y), (x % 2) * 256, (y % 2) * 256)]) for x, y in loc(cel('vinha'))],   # um quad por mosaico: nao depende de a textura repetir
        'sea_un': chao(loc(agua), y=448), 'sea_on': chao(loc(agua), y=512),
        'pond_line': G.margens(agua, W=W, x_off=xo),
        'tree01_re': copas, 'tree01_un': chao_arv,
    }
    modelo, info = G.novo_modelo(molde_mdl, mat); infos.append(info)
    perm_b = b''.join(struct.pack('<H', perm[y][x]) for y in range(32) for x in range(xo, xo + 32))
    pred = b''
    for nome, g in GRUPOS.items():
        if g['bloco'] != b: continue
        for k in g['regs']: pred += G.predio_bytes(pred_o[48 * k:48 * k + 48], g['d'][0] - xo, g['d'][1])
    novos.append(G.ficheiro_mapa(mapas[FICHEIRO[b]], perm_b, pred, modelo, G.alturas_planas(16.0)))

# ---------- blocos a sul da vila: mata nossa ----------
# A floresta de enchimento do jogo comeca logo na primeira linha e as copas tapavam as duas ultimas linhas da vila (a porta da casa do Vasco).
# Nos blocos novos a mata so comeca duas linhas abaixo onde a vila tem chao aberto. Ninguem la entra: tudo fechado.
sul = []
for b in range(NB):
    xo = 32 * b
    blocos = [(bx, by) for by in range(0, 12, 2) for bx in range(0, 32, 2) if by >= 2 or T[31][xo + bx] == 'arvore']
    copas, chao_arv = arvores(blocos); ocup = set((bx + i, by + j) for bx, by in blocos for i in (0, 1) for j in (0, 1))
    mat = {'grass01': chao([(x, y) for y in range(32) for x in range(32) if (x, y) not in ocup]), 'tree01_re': copas, 'tree01_un': chao_arv}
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
FIXOS = {(13, 24): (28, 28), (11, 15): (27, 10), (31, 0): (62, 29)}   # (31,0): figurante guardado num canto; fica escondido debaixo das copas          # personagens com sitio escolhido a mao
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
n = struct.unpack_from('<I', ev, q)[0]; q += 4; out += struct.pack('<I', n)
for i in range(n):                                # placas
    r = bytearray(ev[q:q + 20]); q += 20; x, y = struct.unpack_from('<ii', r, 4); nx, ny = mover(x, y); struct.pack_into('<ii', r, 4, nx, ny); out += r; rel.append(('placa', x - X0G, y - Y0G, nx - X0G, ny - Y0G))
n = struct.unpack_from('<I', ev, q)[0]; q += 4; out += struct.pack('<I', n + 2)
for i in range(n):                                # personagens
    r = bytearray(ev[q:q + 32]); q += 32; x, y = struct.unpack_from('<HH', r, 24); lx, ly = x - X0G, y - Y0G
    na_porta = (po(lx, ly) & 0xFF) in (0x69, 0x6d) or bool(po(lx, ly) & 0x8000) or (lx, ly) in FIXOS
    nx, ny = mover(x, y, precisa_livre=not na_porta, grupo='casa' if (lx, ly) in CENA_CASA else None)
    struct.pack_into('<HH', r, 24, nx, ny); out += r; rel.append(('pessoa', lx, ly, nx - X0G, ny - Y0G))
N_GENTE = n
for k, (x, y, guiao, vira) in enumerate(((2, 11, 19, 3), (61, 11, 20, 2))):      # guardas das duas estradas fechadas (SPRITE_POLICEMAN = 34)
    out += struct.pack('<14HI', 100 + k, 34, 14 + vira, 0, 0, guiao, vira, 0, 0, 0, 0, 0, X0G + x, Y0G + y, 0); rel.append(('pessoa', x, y, x, y))
n = struct.unpack_from('<I', ev, q)[0]; q += 4; out += struct.pack('<I', n)
for i in range(n):                                # portas
    r = bytearray(ev[q:q + 12]); q += 12; x, y = struct.unpack_from('<HH', r, 0); nx, ny = mover(x, y); struct.pack_into('<HH', r, 0, nx, ny); out += r; rel.append(('porta', x - X0G, y - Y0G, nx - X0G, ny - Y0G))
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
