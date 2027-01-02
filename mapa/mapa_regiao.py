"""O mapa da regiao (objeto Mapa e Pokegear): desenho, lugares e textos do Norte de Portugal em vez de Johto e Kanto.
Cada mosaico de 8 x 8 e uma celula do mundo (x da matriz, y da matriz + 2), por isso o boneco cai sempre no sitio certo.
Escreve o pacote a/1/4/4 (desenho), o bloco 'mapa da regiao' do ficheiro bytereplacement (tabelas) e o texto 273.
Novas terras: juntar a CIDADES ou ROTAS e correr. mapa_regiao.py ver FICHEIRO.png mostra o resultado."""
import sys, os, struct, math
import numpy as np
sys.path.insert(0, '/home/claude/hg/portugal/texto'); sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
AQUI = os.path.dirname(os.path.abspath(__file__)); HG = '/home/claude/hg/hg-engine/'
# cabecalho: (nome, x, y, w, h, frase) em celulas do mapa (y ja com o + 2)
CIDADES = {60: ('Entre-os-Rios', 21, 14, 2, 1, 'A vila onde o Tâmega encontra\\no Douro. É aqui que tudo começa.'), 67: ('Guimarães', 21, 8, 1, 2, 'O berço da nação, à sombra\\ndo castelo.'),
           73: ('Braga', 18, 5, 3, 3, 'Cidade de muitas igrejas, com um\\nescadório que nunca mais acaba.'), 74: ('Vila Real', 24, 5, 2, 2, 'Cidade alta, à beira das escarpas\\ndo Corgo e da serra do Alvão.'),
           78: ('Bragança', 28, 3, 2, 2, 'Lá no alto, dentro das muralhas,\\nos Caretos ainda andam à solta.'), 89: ('Miranda do Douro', 29, 9, 2, 2, 'Terra de fronteira, por cima\\ndas arribas do Douro.'),
           87: ('Peso da Régua', 26, 12, 2, 2, 'O cais do vinho, no meio\\ndos socalcos.'), 77: ('Porto', 14, 13, 4, 3, 'A cidade das pontes, da Ribeira\\nàs caves de Gaia.'), 75: ('Aveiro', 14, 18, 2, 1, 'Ruas de água, moliceiros, sal\\ne casas às riscas.'), 76: ('Viseu', 19, 18, 2, 1, 'A cidade de Viriato, com a Sé\\nno alto e a feira em baixo.'),
           88: ('Guarda', 23, 17, 2, 2, 'A cidade mais alta de todas,\\ncom neve à volta da Sé.')}
# cabecalho: (retangulo, percurso, frase)
ROTAS = {33: ((21, 10, 2, 4), [(21.5, 9.5), (21.5, 11.5), (22.5, 11.5), (22.5, 14.5)], 'A primeira caminhada: rio, quinta\\ne muita erva alta.'),
         34: ((19, 8, 2, 2), [(21.5, 9.5), (20.5, 9.5), (20.5, 7.5)], 'Um caminho curto, junto às termas\\ndas Taipas.'),
         35: ((21, 5, 3, 2), [(20.5, 6.5), (22.5, 6.5), (22.5, 5.5), (24.5, 5.5)], 'Sobe a serra do Alvão, ao lado\\nda queda de água.'),
         40: ((24, 3, 4, 2), [(24.5, 5.5), (24.5, 3.5), (27.5, 3.5), (27.5, 4.5), (28.5, 4.5)], 'Planalto frio, com os Caretos\\nde Podence a meio.'),
         42: ((28, 5, 2, 4), [(28.5, 4.5), (28.5, 6.5), (29.5, 6.5), (29.5, 9.5)], 'Pombais, burros de Miranda\\ne caminhos compridos.'),
         43: ((25, 10, 4, 2), [(29.5, 10.5), (27.5, 10.5), (27.5, 11.5), (26.5, 11.5), (26.5, 12.5)], 'Das amendoeiras lá de cima\\naté às vinhas do vale.'),
         44: ((23, 13, 3, 2), [(26.5, 13.5), (24.5, 13.5), (24.5, 14.5), (22.5, 14.5)], 'A estrada do Douro, entre\\na linha do comboio e o rio.'),
         46: ((18, 14, 3, 2), [(21.5, 14.5), (20.5, 14.5), (20.5, 15.5), (18.5, 15.5), (18.5, 14.5), (17.5, 14.5)], 'Barragem, lousa e filigrana.\\nO Porto já está perto.'),
         36: ((15, 16, 1, 2), [(15.5, 15.5), (15.5, 18.5)], 'Sempre à beira do mar, entre\\nbarracas e passadiços.'),
         37: ((16, 18, 3, 1), [(15.5, 18.5), (19.5, 18.5)], 'O vale do Vouga, da lagoa\\nàs termas.'),
         38: ((21, 18, 2, 1), [(20.5, 18.5), (23.5, 18.5)], 'Ovelhas, penedos e um castelo\\nno planalto frio.'),
         39: ((23, 19, 2, 1), [(23.5, 18.5), (23.5, 19.5), (24.5, 19.5)], 'Neve, nevoeiro e uma gruta de gelo\\nantes do vale.')}
CELULAS = {36: [(15, 14), (15, 15)], 75: [(14, 16), (15, 16)], 37: [(16, 16), (17, 16), (18, 16)], 76: [(19, 16), (20, 16)], 38: [(21, 16), (22, 16)], 88: [(23, 15), (24, 15), (23, 16), (24, 16)], 39: [(23, 17), (24, 17)]}            # segundo mapa do jogo: celulas (coluna, linha) do mapa principal por baixo destes desenhos
SITIOS = {132: ('Tresminas', 25, 3, 'Minas de ouro do tempo\\ndos romanos.')}
VOO = {60: 11, 67: 12, 73: 13, 74: 14, 77: 0, 75: 15, 76: 16, 78: 18, 87: 0, 89: 20}
TRANSP, OUT, BR = 0, 16, 10; CX, CY = 64, 64
LARG = 47; ALT = 20
def rect(im, x0, y0, x1, y1, c): im[int(y0):int(y1), int(x0):int(x1)] = c
def caixa(im, x, y, w, h, cor, ox=0, oy=0):
    """cidade: retangulo de cantos cortados com contorno. cor: (cima, baixo, contorno)."""
    X, Y, W, H = x * 8 - ox, y * 8 - oy, w * 8, h * 8; M = np.zeros((H, W), int)
    for j in range(H):
        for i in range(W):
            d = min(i, W - 1 - i) + min(j, H - 1 - j)
            if d < 2: continue
            b = min(i, j, W - 1 - i, H - 1 - j); M[j, i] = 3 if b < 2 and not (b == 1 and False) or d < 4 else 1 if j < H * .55 else 2
    for j in range(H):
        for i in range(W):
            if M[j, i]: im[Y + j, X + i] = cor[2] if M[j, i] == 3 else cor[0] if M[j, i] == 1 else cor[1]
def faixa(p, r, forma):
    """mascara de uma linha partida de meia largura r, em pixeis."""
    m = np.zeros(forma, bool)
    for (x0, y0), (x1, y1) in zip(p, p[1:]): a, b = sorted((x0 * 8, x1 * 8)); c, d = sorted((y0 * 8, y1 * 8)); m[int(c - r):int(d + r), int(a - r):int(b + r)] = True
    return m
def dist_linha(X, Y, p):
    d = np.full(X.shape, 1e9)
    for (x0, y0), (x1, y1) in zip(p, p[1:]):
        dx, dy = x1 - x0, y1 - y0; t = np.clip(((X - x0) * dx + (Y - y0) * dy) / (dx * dx + dy * dy), 0, 1); d = np.minimum(d, np.hypot(X - x0 - t * dx, Y - y0 - t * dy))
    return d
def onda(X, Y, s): return (np.sin(X * .11 + s) + np.sin(Y * .13 + s * 2.1) + .6 * np.sin((X + Y) * .23 + s * .7) + .5 * np.sin((X - Y) * .31 + s)) 
def terreno():
    Y, X = np.mgrid[0:ALT * 8, 0:LARG * 8].astype(float); im = np.full(X.shape, 28)
    # serras: castanhos por andares, como no mapa do HeartGold
    S = np.full(X.shape, -99.)
    for cx, cy, rx, ry in ((21.4, .6, 5.5, 3.0), (36, 4, 6.5, 6.0), (25, .2, 4, 1.4), (23.2, 9.4, 1.5, 1.7), (38, 13, 8, 7), (33, 18.5, 7, 2.6), (22.6, 18.9, 4.2, 1.5)): S = np.maximum(S, (1 - np.hypot((X / 8 - cx) / rx, (Y / 8 - cy) / ry)) * min(rx, ry) * 8)
    S += onda(X, Y, 1.3) * 1.6
    G = onda(X, Y, 4.) * 4; im[(G > 6)] = 29
    for lim, c in ((-7, 29), (0, 26), (4, 25), (9, 24), (24, 23)): im[S > lim] = c
    # mar e Douro
    costa = 13.0 * 8 + 3 * np.sin(Y * .09 + .6) + 2 * np.sin(Y * .21) + np.where(Y < 60, (60 - Y) * .10, 0)
    D = X - costa
    R = [(12, 16.7), (15, 16.6), (18.4, 16.5), (20, 16.8), (22, 16.3), (24.5, 16.2), (26, 15.2), (28.2, 14.7), (29.4, 13.2), (31, 12.3), (31.9, 10.6), (31.8, 8.4), (32.8, 6.2), (34.5, 4.6), (37, 3.6), (48, 2.8)]
    r = dist_linha(X, Y, [(a * 8, b * 8) for a, b in R]) - np.where(X < 150, 3.6, 2.6) - .35 * onda(X, Y, 2.)
    T = [(22.95, 14.9), (23.1, 13.0), (23.6, 11.7), (23.3, 9.6)]
    D = np.minimum(D, r)
    im[(D < 2.2)] = 25; im[D < .2] = 40; im[(D < -2.6)] = 39; im[D < -5] = 38
    im[(D < -30) & (onda(X, Y, 3.1) > 1.2)] = 39; im[(D < -52) & (onda(X, Y, .4) > .2)] = 40; im[(np.abs(D + 9) < .6) & (np.sin(Y * .5 + X * .2) > .55) & (X < 104)] = 37
    return im, D, S
def monte(im, cx, cy, k=1.0):
    """tres picos cinzentos com neve."""
    for dx, h, w in ((-6, 7, 5), (6, 6, 5), (0, 11, 7)):
        h, w = h * k, w * k; bx, by = int(cx * 8 + dx * k), int(cy * 8)
        for j in range(int(h) + 1):
            q = j / h; m = int(round(w * q))
            for i in range(-m, m + 1):
                y = by - int(h) + j; b = abs(i) == m or j == int(h); im[y, bx + i] = 17 if b else 10 if q < .34 + .1 * ((i + j) % 3) else 20 if i < 0 else 18
def arvore(im, cx, cy):
    x, y = int(cx * 8), int(cy * 8)
    for j, (a, c) in enumerate(((1, 30), (2, 30), (3, 30), (3, 31), (2, 31))): im[y + j, x - a:x + a] = c
    im[y + 5, x - 1:x + 1] = 27; im[y + 1, x - 1] = 11
def ponto(im, x, y):
    for j in range(-4, 4):
        for i in range(-4, 4):
            d = (i + .5) ** 2 + (j + .5) ** 2
            if d < 14: im[int(y * 8) + j, int(x * 8) + i] = OUT if d > 6.6 else 11
def base():
    im, D, S = terreno()
    for x, y, k in ((22.2, 2.3, 1.1), (23.2, 9.7, .8), (33.2, 3.6, 1.0), (35.6, 10.4, 1.2), (32.0, 18.7, 1.0), (19.6, 2.4, .8), (38.5, 6.2, .9)): monte(im, x, y, k)
    for x, y in ((15.6, 4.6), (16.4, 5.3), (15.2, 9.6), (16.1, 10.2), (16.9, 9.4), (17.2, 11.3), (19.3, 12.1), (24.3, 8.0), (25.3, 8.4), (22.4, 17.6), (26.6, 17.4), (27.5, 17.7), (26.6, 7.6), (32.3, 1.4), (24.9, 12.1), (20.2, 11.4), (15.2, 6.9), (30.6, 14.6), (16.9, 17.5)):
        if D[int(y * 8), int(x * 8)] > 5: arvore(im, x, y)
    f = im.shape; m = np.zeros(f, bool); n = np.zeros(f, bool)
    for _, p, _ in ROTAS.values(): m |= faixa(p, 4, f); n |= faixa(p, 2, f)
    im[m] = OUT; im[n] = BR
    for _, x, y, _ in SITIOS.values(): ponto(im, x + .5, y + .5)
    return im
def tudo():
    """grelha de 64 x 64 mosaicos: o mapa em cima; em baixo, cidades por visitar e contornos da terra escolhida. Devolve (imagem, onde ficou cada remendo)."""
    G = np.zeros((CY * 8, CX * 8), int); b = base(); claro = b.copy()
    for _, x, y, w, h, _ in CIDADES.values(): caixa(claro, x, y, w, h, (4, 3, OUT)); rect(claro, x * 8 + 2, (y + h) * 8 - 4, (x + w) * 8 - 2, (y + h) * 8 - 2, 2)
    G[:ALT * 8, :LARG * 8] = claro
    G[:ALT * 8, 48 * 8:54 * 8] = claro[:, 22 * 8:28 * 8]; G[:ALT * 8, 54 * 8:57 * 8] = claro[:, 29 * 8:32 * 8]      # o jogo cobre estas colunas enquanto Kanto esta fechado: cobre-as com elas proprias
    for sx, sy in ((48, 27), (41, 20), (41, 27)): G[sy * 8:sy * 8 + 48, sx * 8:sx * 8 + 40] = claro[9 * 8:15 * 8, 8:48]      # idem, para a zona Safari
    onde, x, y, alto = {}, 0, 21, 0
    def poe(chave, q):
        nonlocal x, y, alto
        h, w = q.shape[0] // 8, q.shape[1] // 8
        if x + w > 40: x, y, alto = 0, y + alto, 0
        assert y + h <= 64; G[y * 8:(y + h) * 8, x * 8:(x + w) * 8] = q; onde[chave] = (x, y, w, h); x += w; alto = max(alto, h)
    for k, (_, cx, cy, w, h, _) in CIDADES.items():
        c = b.copy(); caixa(c, cx, cy, w, h, (20, 19, OUT)); rect(c, cx * 8 + 2, (cy + h) * 8 - 4, (cx + w) * 8 - 2, (cy + h) * 8 - 2, 18); poe(('cinza', k), c[cy * 8:(cy + h) * 8, cx * 8:(cx + w) * 8])
        m = 1 if w * h >= 9 else 0; q = np.zeros(((h + 2 * m) * 8, (w + 2 * m) * 8), int); caixa(q, m, m, w, h, (44, 44, 47)); poe(('luz', k), q)
    for k, ((cx, cy, w, h), p, _) in ROTAS.items():
        f = (ALT * 8, LARG * 8); q = np.zeros(f, int); q[faixa(p, 4, f)] = 47; q[faixa(p, 2, f)] = 44; assert w * h < 9; poe(('luz', k), q[cy * 8:(cy + h) * 8, cx * 8:(cx + w) * 8])
    for k in SITIOS: q = np.zeros((8, 8), int); ponto(q, .5, .5); q[q == OUT] = 47; q[q == 11] = 44; poe(('luz', k), q)
    return G, onde
def grafico(G, d10, d11):
    """(RGCN, RCSN) com o mesmo tamanho dos originais."""
    T, M = {bytes(64): 0}, []; dados = bytearray(64)                          # o mosaico 0 tem de ser transparente: o jogo enche com ele a camada de cima
    for ty in range(CY):
        for tx in range(CX):
            q = G[ty * 8:ty * 8 + 8, tx * 8:tx * 8 + 8]; ach = None
            for hf in (0, 1):
                for vf in (0, 1):
                    r = q[:, ::-1] if hf else q; r = r[::-1] if vf else r; k = r.astype(np.uint8).tobytes()
                    if k in T and ach is None: ach = T[k] | hf << 10 | vf << 11
            if ach is None: T[q.astype(np.uint8).tobytes()] = ach = len(T); dados += q.astype(np.uint8).tobytes()
            M.append(ach)
    n = struct.unpack_from('<I', d10, 0x28)[0]; print('mapa da regiao: mosaicos', len(T), 'de', n // 64); assert len(dados) <= n
    return d10[:0x30] + bytes(dados) + bytes(n - len(dados)) + d10[0x30 + n:], d11[:0x24] + struct.pack('<%dH' % len(M), *M) + d11[0x24 + 2 * len(M):]
FRASES = {}
def tabelas(onde):
    """linhas para o bytereplacement: lugares (100 x 16 octetos) e destinos de voo (27 x 14)."""
    L, frase = [], 10
    def lugar(k, x, y, w, h, t):
        nonlocal frase
        a, b, c, d = onde[('luz', k)]; FRASES[frase] = t; L.append(struct.pack('<HBBHBBIBBBB', k, x, y, w | h << 4 | (4 * ((w + 1) // 2 - 1) & 15) << 8 | (4 * ((h + 1) // 2 - 1) & 15) << 12, frase, 0, 0, a, b, c, d)); frase += 1
    for k, (_, x, y, t) in SITIOS.items(): lugar(k, x, y, 1, 1, t)
    for k, (_, x, y, w, h, t) in CIDADES.items(): lugar(k, x, y, w, h, t)
    for k, ((x, y, w, h), _, t) in ROTAS.items(): lugar(k, x, y, w, h, t)
    L += [struct.pack('<HBBHBBIBBBB', 0, 255, 255, 0, 10, 0, 0, 0, 0, 0, 0)] * (100 - len(L)); return b''.join(L)
def voos(velha, onde):
    v = [bytearray(velha[14 * i:14 * i + 14]) for i in range(27)]
    for q in v:
        k = struct.unpack_from('<H', q, 0)[0]
        if k in CIDADES: _, x, y, w, h, _ = CIDADES[k]; a, b, c, d = onde[('cinza', k)]; q[5] = 0; q[6:14] = bytes([x, y - 2, a, b, w | h << 4, c | d << 4, 0, 0])
        else: q[5] = 255; q[6:8] = bytes([200, 200])
    falta = set(CIDADES) - {struct.unpack_from('<H', q, 0)[0] for q in v}; assert not falta, falta
    return b''.join(v)
def linhas(ov, a, b): return ['%s %08X %s' % (ov, a + i, b[i:i + 16].hex(' ').upper()) for i in range(0, len(b), 16)]
def aplica():
    import genmapa as GM, ndspy.rom
    orig = open(AQUI + '/orig/144', 'rb').read(); f = GM.narc_ler(orig); G, onde = tudo(); f = list(f); a, b = grafico(G, bytes(f[10]), bytes(f[11])); novo = bytearray(orig)
    for k, d in ((10, a), (11, b)): i = orig.find(bytes(f[k])); assert i > 0 and len(d) == len(f[k]); novo[i:i + len(d)] = d
    open(HG + 'base/root/a/1/4/4', 'wb').write(novo)
    ov = ndspy.rom.NintendoDSRom.fromFile(HG + 'rom.nds').loadArm9Overlays([100, 101]); o, base_ = ov[101].data, ov[101].ramAddress
    v = o[0x21F79B4 - base_:0x21F79B4 - base_ + 378]; assert struct.unpack_from('<H', v, 11 * 14)[0] == 60
    R = linhas('0101', 0x21F7372, tabelas(onde)) + linhas('0101', 0x21F79B4, voos(v, onde)); p = struct.pack('<3H', 26, 29, 45); i = o.find(p); assert i > 0
    while i > 0: R += linhas('0101', base_ + i, struct.pack('<3H', 33, 33, 33)); i = o.find(p, i + 1)
    R += CODIGO
    s = open(HG + 'bytereplacement').read(); m = '\n# >>> mapa da regiao (feito por mapa/mapa_regiao.py)\n'; s = s.split(m)[0].rstrip('\n') + '\n'; open(HG + 'bytereplacement', 'w').write(s + m + '\n'.join(R) + '\n')
    t = open('/home/claude/hg/portugal/texto/orig_273.txt', encoding='utf-8', newline='').read().split('\r\n')
    for k, x in {0: 'Mapa', 1: 'Mapa', 4: 'Para onde queres ir?', 5: 'Voar até {STRVAR_1 4, 0, 0}?', 6: 'Fechar', 7: 'Voar', 8: 'Sair', **FRASES}.items(): t[k] = x
    open(HG + 'data/text/custom/273.txt', 'w', encoding='utf-8', newline='').write('\r\n'.join(t))
CODIGO = ['0100 021E5C50 FF',       # todas as celulas sao da mesma regiao (Kanto comecava na coluna 22)
          '0101 021EA7BC FF']       # e nenhuma terra fica escondida por Kanto estar fechado
if __name__ == '__main__':
    if sys.argv[1:2] == ['ver']:
        from PIL import Image
        sys.path.insert(0, '/tmp'); import genmapa as GM
        f = GM.narc_ler(open(AQUI + '/orig/144', 'rb').read()); d = f[20]; q = d[0x28:0x28 + 512]; P = [((c & 31) * 8, (c >> 5 & 31) * 8, (c >> 10 & 31) * 8) for c in struct.unpack('<%dH' % (len(q) // 2), q)]
        G, onde = tudo(); A = np.array([P[i] if i < len(P) else (0, 0, 0) for i in range(256)], np.uint8); Image.fromarray(A[G]).save(sys.argv[2]); grafico(G, bytes(f[10]), bytes(f[11]))
    else: aplica()
