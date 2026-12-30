"""Verifica as regras do jogo e desenha as plantas da Rota 2 e de Braga (PDF para aprovar). uso: desenho2.py saida.pdf"""
import sys, random
from collections import deque
from PIL import Image, ImageDraw
import rota2, braga
RUA = ('terra', 'calcada', 'ponte', 'escada')
def preparar(P):
    g = P.grelha(); W, H = P.W, P.H; oc = {}
    for p in P.PREDIOS:
        assert p['x'] // 32 == (p['x'] + p['w'] - 1) // 32 and p['y'] // 32 == (p['y'] + p['h'] - 1) // 32, ('predio a cavalo em dois blocos', p['nome'])
        for y in range(p['y'], p['y'] + p['h']):
            for x in range(p['x'], p['x'] + p['w']):
                assert (x, y) not in oc, ('sobrepostos', p['nome'], oc[(x, y)])
                if x in p.get('passa', []): continue
                assert g[y][x] in ('erva', 'arvore') or p['tipo'] in ('passagem', 'arco'), (p['nome'], 'em cima de', g[y][x], x, y)
                oc[(x, y)] = p['nome']; g[y][x] = 'erva'
        for (x, y) in p['portas']: assert y < 0 or not 0 <= x < W or g[y][x] in RUA, ('porta sem rua', p['nome'], x, y, g[y][x])
        if p['tipo'] not in ('passagem', 'centro', 'loja', 'casa', 'azul', 'arco', 'torre'): assert p['w'] % 2 and p['portas'][0][0] == p['x'] + p['w'] // 2, ('porta fora do centro', p['nome'])
    arv = []
    for by in range(0, H, 2):
        for bx in range(0, W, 2):
            cs = [(bx + i, by + j) for i in (0, 1) for j in (0, 1)]
            if all(g[y][x] == 'arvore' for x, y in cs) and not any(by - k >= 0 and (g[by - k][bx + i] in RUA or ((bx + i, by - k) in oc and False)) for i in (0, 1) for k in (1, 2)): arv.append((bx, by))
    s = set((bx + i, by + j) for bx, by in arv for i in (0, 1) for j in (0, 1))
    for y in range(H):
        for x in range(W):
            if g[y][x] == 'arvore' and (x, y) not in s: g[y][x] = 'erva'
    livre = lambda x, y: 0 <= x < W and 0 <= y < H and (x, y) not in oc and g[y][x] in RUA + ('erva', 'alta')
    fech = set()
    for q in getattr(P, 'CASTRO', []): fech |= set((q[0] + i, q[1] + j) for i in (0, 1) for j in (0, 1))
    for q in getattr(P, 'CHAFARIZ', []): fech |= set((q[0] + i, q[1] + j) for i in (0, 1) for j in (0, 1))
    for r in getattr(P, 'MUROS', []) + getattr(P, 'RESSALTOS', []): fech |= set((x, y) for x in range(r[0], r[2] + 1) for y in range(r[1], r[3] + 1))
    for (a, b) in getattr(P, 'EOLICAS', []): fech |= set((a + i, b + j) for i in (0, 1) for j in (0, 1))
    for (a, b) in getattr(P, 'ESPIGUEIROS', []): fech |= set((a + i, b + j) for i in range(5) for j in (0, 1))
    oeste = set((x, y) for r in getattr(P, 'RESSALTO_OESTE', []) for x in range(r[0], r[2] + 1) for y in range(r[1], r[3] + 1))
    if hasattr(P, 'altura'): fech |= set((bx + i, by - k) for bx, by in arv for i in (0, 1) for k in (1, 2) if by >= k and g[by - k][bx + i] in ('erva', 'alta'))      # debaixo das copas nao se anda (no jogo fica fechado)
    vis = {P.INICIO: 0}; f = deque([P.INICIO])
    passa = {}
    for p in P.PREDIOS:
        if p['tipo'] == 'passagem': (a, b), (c, d) = p['portas']; 
        if p['tipo'] == 'passagem':
            for i in (0, 1): u, v = (0, i) if b == d else (i, 0); passa[(a + u, b + v)] = (c + u, d + v); passa[(c + u, d + v)] = (a + u, b + v)      # casa virada a leste e oeste: portas na mesma linha
    while f:
        q = f.popleft(); viz = [(q[0] + a, q[1] + b) for a, b in ((0, 1), (0, -1), (1, 0), (-1, 0))] + ([passa[q]] if q in passa else [])
        for n in viz:
            if n in oeste and n[0] - q[0] != -1: continue
            if n not in vis and n not in fech and livre(*n): vis[n] = vis[q] + (9 if n == passa.get(q) else 1); f.append(n)
    for p in P.PREDIOS:
        for q in p['portas']: assert q[1] < 0 or not 0 <= q[0] < W or q in vis, ('porta onde nao se chega', p['nome'], q)
    for (n, t, x, y) in P.PONTOS: assert 'a nadar' in t or any((x + i, y + j) in vis for i in range(-3, 4) for j in range(-3, 4)), ('sitio onde nao se chega', t)
    return g, arv, vis, oc
S = 24
C = {'erva': (126, 204, 150), 'terra': (216, 188, 128), 'calcada': (228, 222, 208), 'alta': (62, 146, 92), 'agua': (62, 118, 226), 'ponte': (170, 166, 160), 'escada': (206, 200, 190), 'jardim': (112, 184, 104), 'carril': (150, 140, 120), 'arvore': (44, 92, 48), 'penhasco': (158, 128, 96), 'queda': (120, 176, 248)}
def tijolo(d, x0, y0, x1, y1, base=(150, 146, 142)):
    d.rectangle([x0, y0, x1, y1], fill=base); e = tuple(int(v * .84) for v in base)
    for k, y in enumerate(range(int(y0), int(y1), 8)):
        d.line([x0, y, x1, y], fill=e)
        for x in range(int(x0) + (0 if k % 2 else 9), int(x1), 18): d.line([x, y, x, min(y + 8, y1)], fill=e)
def predio(d, p):
    X, Y, w, h, t = p['x'] * S, p['y'] * S, p['w'] * S, p['h'] * S, p['tipo']; X1, Y1 = X + w, Y + h; cx = X + w // 2; T1, T2 = (206, 92, 62), (176, 70, 48)
    def telha(y0, y1, c1=T1, c2=T2, ns=False):
        if ns: d.polygon([(X, y0 + 26), (cx, y0), (cx, y1), (X, y1)], fill=c1); d.polygon([(X1, y0 + 26), (cx, y0), (cx, y1), (X1, y1)], fill=c2)
        else:
            d.rectangle([X, y0, X1 - 1, y1], fill=c1)
            for y in range(int(y0), int(y1), 7): d.line([X, y, X1 - 1, y], fill=c2)
    def porta(x, l=S, a=30, c=(96, 62, 36)): d.rectangle([x - l // 2, Y1 - a, x + l // 2, Y1], fill=c, outline=(50, 34, 22)); 
    def jan(xs, y, c=(74, 90, 130), l=12, a=16):
        for x in xs: d.rectangle([x - l // 2, y, x + l // 2, y + a], fill=c, outline=(60, 60, 70))
    pt = [(q[0] + .5) * S for q in p['portas']]
    if t == 'passagem' and p['portas'][0][1] == p['portas'][1][1]:
        d.rectangle([X, Y, X1, Y1], fill=(70, 150, 160), outline=(40, 80, 90), width=2); d.rectangle([X + 14, Y + 14, X1 - 14, Y1 - 52], fill=(130, 206, 214)); d.rectangle([X, Y1 - 46, X1, Y1], fill=(232, 228, 214), outline=(40, 80, 90)); jan([X + 40 + k * 34 for k in range(5)], Y1 - 34, (120, 190, 220))
        for a in (X, X1 - 12): d.rectangle([a, (p['portas'][0][1]) * S, a + 12, (p['portas'][0][1] + 2) * S], fill=(120, 190, 220), outline=(40, 80, 90), width=2)
    elif t == 'penedo':
        P1, P2, P3 = (150, 146, 140), (116, 112, 108), (182, 178, 170)
        def roc(q, c=P1): d.polygon(q, fill=c, outline=(70, 68, 66)); d.line(q[:2], fill=P3, width=4)
        roc([(X, Y1), (X + 4, Y + 60), (X + 34, Y + 26), (X + 66, Y + 40), (X + 74, Y1)]); roc([(X1 - 70, Y1), (X1 - 66, Y + 34), (X1 - 30, Y + 14), (X1 - 4, Y + 56), (X1, Y1)])
        tijolo(d, X + 58, Y + 78, X1 - 58, Y1, (170, 160, 146)); d.polygon([(X + 50, Y + 84), (cx, Y + 40), (X1 - 50, Y + 84)], fill=T1, outline=T2); d.polygon([(cx, Y + 40), (X1 - 50, Y + 84), (cx, Y + 84)], fill=T2)
        roc([(X + 44, Y + 40), (X + 70, Y + 6), (X1 - 74, Y), (X1 - 52, Y + 34), (cx, Y + 56)], P2); jan([cx - 32, cx + 32], Y + 100); porta(cx, 24, 34)
    elif t == 'passagem': d.rectangle([X, Y, X1, Y1], fill=(70, 150, 160), outline=(40, 80, 90), width=2); d.rectangle([X + 14, Y + 14, X1 - 14, Y1 - 40], fill=(130, 206, 214)); d.rectangle([X, Y1 - 34, X1, Y1], fill=(232, 228, 214), outline=(40, 80, 90)); porta((p['portas'][0][0] + 1) * S, 44, 28, (120, 190, 220))
    elif t in ('centro', 'loja'): c = (232, 110, 60) if t == 'centro' else (50, 120, 220); d.rounded_rectangle([X, Y, X1, Y1], 10, fill=c, outline=(50, 50, 60), width=2); d.rectangle([X + 4, Y + h * .52, X1 - 4, Y1], fill=(240, 238, 230), outline=(80, 80, 90)); d.ellipse([cx - 13, Y + 10, cx + 13, Y + 36], fill='white', outline=(60, 60, 60)); porta(pt[0], 26, 30, (120, 190, 235))
    elif t in ('casa', 'azul'):
        tijolo(d, X, Y + h * .5, X1, Y1, (152, 148, 142) if t == 'casa' else (96, 140, 206)); telha(Y + 10, Y + h * .55); porta(pt[0], 22, 32, (40, 104, 70)); jan([X + w * .7], Y + h * .66)
    elif t == 'torre': tijolo(d, X, Y - 30, X1, Y1); [d.rectangle([X + k * (w - 16) / 3, Y - 44, X + k * (w - 16) / 3 + 16, Y - 30], fill=(176, 172, 166), outline=(110, 106, 102)) for k in range(4)]; jan([cx], Y + 10); jan([cx], Y + 60); porta(pt[0], 22, 32)
    elif t == 'arco':
        tijolo(d, X, Y - 34, X1, Y1, (190, 184, 172)); a = p['passa'][0] * S; d.rectangle([a, Y - 2, a + 2 * S, Y1], fill=C['calcada']); d.pieslice([a, Y - 24, a + 2 * S, Y + 24], 180, 360, fill=C['calcada']); d.polygon([(X, Y - 34), (cx, Y - 62), (X1, Y - 34)], fill=(206, 200, 188), outline=(120, 114, 104)); d.rectangle([cx - 3, Y - 78, cx + 3, Y - 58], fill=(160, 154, 144))
    elif t == 'se':
        telha(Y + 6, Y + h * .62, ns=True); tijolo(d, X, Y + h * .6, X1, Y1)
        for a in (X, X1 - 58): tijolo(d, a, Y + 24, a + 58, Y1, (168, 162, 154)); d.polygon([(a, Y + 24), (a + 29, Y - 8), (a + 58, Y + 24)], fill=(188, 182, 172), outline=(110, 104, 98)); d.rectangle([a + 20, Y + 50, a + 38, Y + 80], fill=(60, 56, 60))
        d.ellipse([cx - 18, Y + h * .64, cx + 18, Y + h * .64 + 36], fill=(74, 90, 150), outline=(70, 66, 62), width=2); porta(cx, 34, 42)
    elif t == 'estufa':
        d.rounded_rectangle([X, Y + 4, X1, Y1], 26, fill=(166, 222, 206), outline=(52, 110, 92), width=3)
        for x in range(X + 22, X1, 22): d.line([x, Y + 8, x, Y1], fill=(104, 168, 146), width=2)
        for y in range(Y + 30, Y1, 26): d.line([X + 2, y, X1 - 2, y], fill=(104, 168, 146), width=2)
        for x in range(X + 14, X1 - 8, 30): d.ellipse([x, Y1 - 34, x + 22, Y1 - 8], fill=(56, 140, 74))
        d.rectangle([cx - 40, Y1 - 52, cx + 40, Y1], fill=(238, 234, 222), outline=(52, 110, 92), width=2); d.ellipse([cx - 9, Y1 - 50, cx + 9, Y1 - 34], fill=(80, 170, 84)); porta(cx, 26, 32, (52, 120, 80))
    elif t == 'arcada':
        telha(Y, Y + 44); d.rectangle([X, Y + 44, X1, Y1], fill=(238, 232, 214), outline=(120, 112, 100)); jan([X + 14 + k * 23.6 for k in range(11)], Y + 52, l=10, a=14)
        for k in range(11): a = X + 3 + k * 23.7; d.rectangle([a + 3, Y1 - 34, a + 19, Y1], fill=(92, 82, 76)); d.pieslice([a + 3, Y1 - 43, a + 19, Y1 - 25], 180, 360, fill=(92, 82, 76))
    elif t == 'palacio': telha(Y - 6, Y + 20); d.rectangle([X, Y + 20, X1, Y1], fill=(72, 122, 206), outline=(60, 60, 80)); [d.rectangle([a, Y + 20, a + 9, Y1], fill=(196, 190, 180)) for a in (X, X1 - 9)]; jan([X + 28, X + 58, X1 - 58, X1 - 28], Y + 30, (236, 232, 222)); jan([X + 28, X + 58, X1 - 58, X1 - 28], Y + 62, (236, 232, 222)); d.polygon([(cx - 26, Y + 20), (cx, Y), (cx + 26, Y + 20)], fill=(214, 208, 196)); porta(cx, 26, 34)
    elif t == 'teatro': telha(Y - 6, Y + 16, (150, 150, 156), (124, 124, 130)); d.rectangle([X, Y + 16, X1, Y1], fill=(236, 214, 178), outline=(120, 100, 80)); jan([X + 18 + k * 26 for k in range(6)], Y + 28, l=14, a=22); d.rectangle([X + 20, Y + 58, X1 - 20, Y + 64], fill=(170, 60, 60)); [porta(cx + k * 32, 22, 28, (130, 50, 46)) for k in (-1, 0, 1)]
    elif t == 'termas': telha(Y + 6, Y + h * .5); d.rectangle([X, Y + h * .5, X1, Y1], fill=(244, 240, 228), outline=(120, 112, 100)); jan([X + 22, X + 50, X1 - 50, X1 - 22], Y + h * .62, (110, 170, 214)); porta(cx, 26, 34, (50, 110, 150))
    elif t == 'bomjesus':
        d.rectangle([X + 14, Y + 34, X1 - 14, Y1], fill=(246, 244, 236), outline=(120, 116, 110)); telha(Y + 14, Y + 40)
        for a in (X, X1 - 46): d.rectangle([a, Y + 10, a + 46, Y1], fill=(246, 244, 236), outline=(130, 126, 118), width=2); d.polygon([(a, Y + 10), (a + 23, Y - 22), (a + 46, Y + 10)], fill=(150, 146, 140)); d.rectangle([a + 15, Y + 26, a + 31, Y + 52], fill=(70, 66, 70)); [d.rectangle([a + e, Y + 10, a + e + 6, Y1], fill=(166, 160, 152)) for e in (0, 40)]
        d.polygon([(X + 46, Y + 52), (cx, Y + 20), (X1 - 46, Y + 52)], fill=(214, 208, 198), outline=(130, 126, 118)); jan([cx], Y + 62); porta(cx, 28, 38)
def desenhar(P):
    g, arv, vis, oc = preparar(P); W, H = P.W, P.H; im = Image.new('RGB', (W * S, H * S)); d = ImageDraw.Draw(im); R = random.Random(7)
    for y in range(H):
        for x in range(W):
            t = g[y][x]; a, b = x * S, y * S; d.rectangle([a, b, a + S - 1, b + S - 1], fill=C[t])
            if t in ('erva', 'terra'):
                for _ in range(3): u, v = a + R.randrange(S - 2), b + R.randrange(S - 2); d.rectangle([u, v, u + 1, v + 1], fill=tuple(int(k * .9) for k in C[t]))
            elif t == 'calcada': d.line([a, b + 12, a + 12, b, a + 23, b + 12, a + 12, b + 23, a, b + 12], fill=(120, 118, 128))
            elif t == 'alta': [d.polygon([(a + i, b + j + 11), (a + i + 4, b + j), (a + i + 8, b + j + 11)], fill=(40, 112, 70)) for i in (1, 13) for j in (0, 12)]
            elif t == 'agua': d.arc([a + 2, b + 5, a + 14, b + 13], 200, 340, fill=(150, 196, 250), width=2); d.arc([a + 11, b + 14, a + 22, b + 22], 200, 340, fill=(110, 166, 246), width=2)
            elif t == 'escada': [d.line([a, b + k, a + S, b + k], fill=(150, 144, 136), width=2) for k in (2, 10, 18)]
            elif t == 'penhasco':
                d.rectangle([a, b, a + S - 1, b + S - 1], fill=(158, 128, 96)); d.line([a, b + 7, a + 10, b + 4, a + S, b + 9], fill=(112, 86, 62), width=2); d.line([a + 4, b + 19, a + 15, b + 15, a + S, b + 20], fill=(190, 160, 124), width=2)
            elif t == 'queda':
                d.rectangle([a, b, a + S - 1, b + S - 1], fill=(120, 176, 248)); [d.line([a + i, b, a + i, b + S], fill=(226, 240, 255), width=3) for i in (4, 12, 20)]
            elif t == 'ponte': d.rectangle([a, b, a + S - 1, b + S - 1], outline=(130, 126, 120))
            elif t == 'jardim': [d.ellipse([a + i, b + j, a + i + 7, b + j + 7], fill=R.choice([(232, 84, 104), (250, 208, 80), (244, 244, 250), (190, 110, 214)])) for i, j in ((2, 2), (13, 5), (5, 14), (15, 15))]
            elif t == 'carril': d.line([a, b + 6, a + S, b + 6], fill=(100, 84, 66), width=4); d.line([a, b + 18, a + S, b + 18], fill=(100, 84, 66), width=4); d.line([a + (4 if x % 2 == 0 else 20), b, a + (4 if x % 2 == 0 else 20), b + S], fill=(70, 70, 78), width=3)
    for y in range(H):                                  # rebordos
        for x in range(W):
            t = g[y][x]
            if t not in RUA + ('agua',): continue
            for i, j, l in ((0, -1, (0, 0, S, 0)), (0, 1, (0, S - 1, S, S - 1)), (-1, 0, (0, 0, 0, S)), (1, 0, (S - 1, 0, S - 1, S))):
                if 0 <= x + i < W and 0 <= y + j < H and g[y + j][x + i] in ('erva', 'arvore', 'jardim', 'alta') and (t == 'agua' or g[y + j][x + i] != 'alta'): d.line([x * S + l[0], y * S + l[1], x * S + l[2], y * S + l[3]], fill=(168, 122, 78) if t in ('agua', 'terra') else (140, 134, 128), width=3)
    for (x0, y0, x1, y1) in getattr(P, 'MUROS', []): tijolo(d, x0 * S, y0 * S + 6, (x1 + 1) * S, (y1 + 1) * S - 4)
    for (x0, y0, x1, y1) in getattr(P, 'RESSALTOS', []): d.rectangle([x0 * S, y0 * S + 4, (x1 + 1) * S, y0 * S + 9], fill=(190, 224, 150)); d.rectangle([x0 * S, y0 * S + 9, (x1 + 1) * S, y0 * S + 20], fill=(150, 104, 66))
    for (x, y) in getattr(P, 'CASTRO', []): d.ellipse([x * S + 2, y * S + 2, (x + 2) * S - 2, (y + 2) * S - 2], fill=(196, 176, 128), outline=(128, 124, 118), width=8); d.rectangle([x * S + 18, (y + 2) * S - 12, x * S + 30, (y + 2) * S], fill=(196, 176, 128))
    for (x, y) in getattr(P, 'CHAFARIZ', []): d.ellipse([x * S, y * S, (x + 2) * S, (y + 2) * S], fill=(176, 172, 166), outline=(100, 96, 92), width=3); d.ellipse([x * S + 8, y * S + 8, (x + 2) * S - 8, (y + 2) * S - 8], fill=(62, 118, 226)); d.ellipse([x * S + 18, y * S + 18, x * S + 30, y * S + 30], fill=(210, 206, 200))
    for (x0, y0, x1, y1) in getattr(P, 'PEDRA', []): tijolo(d, x0 * S, y0 * S, (x1 + 1) * S, (y1 + 1) * S, (168, 162, 154)); d.rectangle([x0 * S + 6, y1 * S + 4, (x1 + 1) * S - 6, (y1 + 1) * S - 3], fill=(62, 118, 226))
    for (x0, y0, x1, y1) in getattr(P, 'RESSALTO_OESTE', []): d.rectangle([x0 * S + 4, y0 * S, x0 * S + 15, (y1 + 1) * S], fill=(150, 104, 66)); d.rectangle([x0 * S + 15, y0 * S, x0 * S + 20, (y1 + 1) * S], fill=(190, 224, 150))
    for (x, y) in getattr(P, 'ESPIGUEIROS', []):
        a, b = x * S, y * S; [d.rectangle([a + k, b + 26, a + k + 7, b + 46], fill=(140, 136, 130)) for k in (4, 40, 76, 108)]; d.rectangle([a, b + 2, a + 119, b + 28], fill=(196, 188, 172), outline=(110, 104, 96), width=2); [d.line([a + k, b + 6, a + k, b + 25], fill=(130, 122, 110), width=2) for k in range(8, 116, 8)]; d.polygon([(a - 4, b + 4), (a + 6, b - 12), (a + 114, b - 12), (a + 124, b + 4)], fill=(206, 92, 62), outline=(150, 60, 44))
    for (x, y) in getattr(P, 'EOLICAS', []):
        import math
        a, b = x * S + 24, y * S; d.ellipse([a - 13, b + 30, a + 13, b + 46], fill=(170, 168, 164)); d.polygon([(a - 5, b + 38), (a + 5, b + 38), (a + 3, b - 34), (a - 3, b - 34)], fill=(244, 246, 248), outline=(120, 124, 130))
        for k in range(3): t = math.radians(20 + 120 * k); d.line([a, b - 34, a + 40 * math.sin(t), b - 34 - 40 * math.cos(t)], fill=(120, 124, 130), width=8); d.line([a, b - 34, a + 40 * math.sin(t), b - 34 - 40 * math.cos(t)], fill=(250, 251, 252), width=5)
        d.ellipse([a - 6, b - 40, a + 6, b - 28], fill=(210, 214, 220), outline=(120, 124, 130))
    coisas = [(p['y'] + p['h'], 0, p) for p in P.PREDIOS] + [(by + 2, 1, (bx, by)) for bx, by in arv]
    for _, k, o in sorted(coisas, key=lambda c: (c[0], c[1])):
        if k == 0: predio(d, o)
        else:
            a, b = o[0] * S, o[1] * S; d.ellipse([a + 1, b + 26, a + 47, b + 48], fill=(38, 84, 44)); d.ellipse([a, b - 6, a + 48, b + 42], fill=(66, 132, 58), outline=(40, 90, 44)); d.ellipse([a + 8, b - 4, a + 34, b + 20], fill=(104, 170, 72))
    return im, vis, g, arv
if __name__ == '__main__':
    from folha2 import pdf
    for P, n in ((rota2, 'rota2'), (braga, 'braga')):
        g, arv, vis, oc = preparar(P); print(n, 'passos:', vis.get((42, 9) if n == 'rota2' else (63, 31)), '| manchas', len(getattr(P, 'ALTA', [])))
    pdf(sys.argv[1], desenhar, rota2, braga)
