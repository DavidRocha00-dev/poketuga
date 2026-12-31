"""Verifica as regras do jogo e desenha as plantas da Rota 2 e de Braga (PDF para aprovar). uso: desenho2.py saida.pdf"""
import sys, random
from collections import deque
from PIL import Image, ImageDraw
import rota2, braga
RUA = ('terra', 'calcada', 'ponte', 'escada', 'asfalto', 'passadico', 'areia', 'chao')
def preparar(P):
    g = P.grelha(); W, H = P.W, P.H; oc = {}
    for p in P.PREDIOS:
        assert p['x'] // 32 == (p['x'] + p['w'] - 1) // 32 and p['y'] // 32 == (p['y'] + p['h'] - 1) // 32, ('predio a cavalo em dois blocos', p['nome'])
        for y in range(p['y'], p['y'] + p['h']):
            for x in range(p['x'], p['x'] + p['w']):
                assert (x, y) not in oc, ('sobrepostos', p['nome'], oc[(x, y)])
                if x in p.get('passa', []): continue
                assert g[y][x] in ('erva', 'arvore', p.get('sobre')) or p['tipo'] in ('passagem', 'arco'), (p['nome'], 'em cima de', g[y][x], x, y)
                oc[(x, y)] = p['nome']; g[y][x] = p.get('sobre', 'erva')
        for (x, y) in p['portas']: assert not 0 <= y < H or not 0 <= x < W or g[y][x] in RUA, ('porta sem rua', p['nome'], x, y, g[y][x])
        if p['tipo'] not in ('passagem', 'centro', 'loja', 'casa', 'azul', 'arco', 'torre', 'xisto'): assert p['w'] % 2 and p['portas'][0][0] == p['x'] + p['w'] // 2, ('porta fora do centro', p['nome'])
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
    fech |= set(getattr(P, 'PELOURINHO', [])) | set(getattr(P, 'PEDREGULHO', [])) | set((x, y) for _, x, y in getattr(P, 'FIGURAS', []))
    for (x0, y0, x1, y1) in getattr(P, 'CORTA', []): fech |= set((x, y) for x in range(x0, x1 + 1) for y in range(y0, y1 + 1))
    for (x, y) in getattr(P, 'CASTANHEIROS', []) + getattr(P, 'AMENDOEIRAS', []): fech |= set((x + i, y + j) for i in (0, 1) for j in (-1, 0, 1))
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
    for (a, b) in ([P.MINA] if hasattr(P, 'MINA') else []): passa[a] = b; passa[b] = a
    while f:
        q = f.popleft(); viz = [(q[0] + a, q[1] + b) for a, b in ((0, 1), (0, -1), (1, 0), (-1, 0))] + ([passa[q]] if q in passa else [])
        for n in viz:
            if n in oeste and n[0] - q[0] != -1: continue
            if n not in vis and n not in fech and livre(*n): vis[n] = vis[q] + (getattr(P, 'CUSTO_MINA', 9) if hasattr(P, 'MINA') and q in P.MINA and n in P.MINA else 9 if n == passa.get(q) else 1); f.append(n)
    for p in P.PREDIOS:
        for q in p['portas']: assert not 0 <= q[1] < H or not 0 <= q[0] < W or q in vis, ('porta onde nao se chega', p['nome'], q)
    for (n, t, x, y) in P.PONTOS: assert 'a nadar' in t or 'mais tarde' in t or any((x + i, y + j) in vis for i in range(-3, 4) for j in range(-3, 4)), ('sitio onde nao se chega', t)
    return g, arv, vis, oc
S = 24
EXTRA_P, EXTRA_F, EXTRA_CHAO = {}, {}, None                                # pecas do Ato 2 (pecas7.py)
C = {'erva': (126, 204, 150), 'terra': (216, 188, 128), 'calcada': (228, 222, 208), 'alta': (62, 146, 92), 'agua': (62, 118, 226), 'ponte': (170, 166, 160), 'escada': (206, 200, 190), 'jardim': (112, 184, 104), 'carril': (150, 140, 120), 'arvore': (44, 92, 48), 'penhasco': (158, 128, 96), 'queda': (120, 176, 248), 'asfalto': (112, 114, 122), 'passadico': (186, 142, 92), 'sebe': (40, 104, 62), 'vinha': (168, 134, 92), 'areia': (240, 220, 160), 'chao': (150, 128, 104), 'parede': (70, 58, 52)}
FIG2 = ('pombal', 'burro', 'gravura', 'rabelo', 'pipas', 'anta', 'lousa', 'farol', 'eletrico', 'guindaste')
def tijolo(d, x0, y0, x1, y1, base=(150, 146, 142)):
    d.rectangle([x0, y0, x1, y1], fill=base); e = tuple(int(v * .84) for v in base)
    for k, y in enumerate(range(int(y0), int(y1), 8)):
        d.line([x0, y, x1, y], fill=e)
        for x in range(int(x0) + (0 if k % 2 else 9), int(x1), 18): d.line([x, y, x, min(y + 8, y1)], fill=e)
def predio(d, p):
    if p['tipo'] in EXTRA_P: return EXTRA_P[p['tipo']](d, p)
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
    elif t in ('camara', 'solar', 'museu'):
        telha(Y - 4, Y + 24); d.rectangle([X, Y + 24, X1, Y1], fill=(242, 238, 226) if t != 'solar' else (166, 160, 150), outline=(110, 104, 96), width=2); n = p['w'] - 1; xs = [X + (k + 1) * w / (n + 1) for k in range(n)]
        for a in (X, X1 - 8): d.rectangle([a, Y + 20, a + 8, Y1], fill=(180, 174, 164))
        jan([a for a in xs if abs(a - cx) > 26 or t != 'camara'], Y + 36); jan([a for a in xs if abs(a - cx) > (56 if t == 'camara' else 18)], Y1 - 34, l=10, a=18)
        if t == 'camara':
            d.polygon([(cx - 40, Y + 26), (cx, Y - 2), (cx + 40, Y + 26)], fill=(206, 200, 188), outline=(110, 104, 96)); jan([cx - 20, cx + 20], Y + 38); d.polygon([(cx - 60, Y1), (cx - 20, Y1 - 44), (cx + 20, Y1 - 44), (cx + 60, Y1)], fill=(190, 184, 174), outline=(110, 104, 96)); porta(cx, 26, 40)
        else: porta(cx, 22, 34)
    elif t in ('igreja', 'capela'):
        telha(Y + 4, Y + h * .5, ns=True); c1 = (172, 166, 156) if t == 'igreja' else (240, 234, 220); tijolo(d, X + 6, Y + h * .5, X1 - 6, Y1, c1); d.polygon([(X + 6, Y + h * .52), (cx, Y + h * .3), (X1 - 6, Y + h * .52)], fill=c1, outline=(100, 94, 88))
        if t == 'capela': [d.ellipse([a, Y + h * .52, a + 24, Y1 + 2], fill=(186, 180, 168), outline=(100, 94, 88), width=2) for a in (X + 4, X1 - 28)]; [d.polygon([(a, Y + h * .4), (a + 7, Y + h * .2), (a + 14, Y + h * .4)], fill=(196, 190, 178), outline=(100, 94, 88)) for a in (X + 8, X1 - 22, cx - 7)]
        elif w > 5 * S: [(tijolo(d, a, Y + 16, a + 40, Y1, (182, 176, 166)), d.rectangle([a + 13, Y + 34, a + 27, Y + 58], fill=(60, 56, 60))) for a in (X, X1 - 40)]
        jan([cx], Y + h * .56, l=14, a=14); porta(cx, 24, 34)
    elif t == 'xisto': tijolo(d, X, Y + 30, X1, Y1, (96, 100, 110)); d.polygon([(X - 4, Y + 58), (cx, Y + 8), (X1 + 4, Y + 58)], fill=(64, 70, 82), outline=(40, 44, 52)); jan([X + 26, X1 - 26], Y + 76); porta(cx, 22, 34)
    elif t == 'ruina':
        for a, h0 in ((0, 60), (52, 96), (104, 40), (156, 84), (208, 52)): tijolo(d, X + a, Y1 - h0, X + a + 54, Y1, (168, 160, 144))
        tijolo(d, X + 14, Y - 6, X + 92, Y1, (184, 176, 158)); d.polygon([(X + 14, Y - 6), (X + 40, Y - 26), (X + 60, Y - 4), (X + 92, Y - 14), (X + 92, Y + 6), (X + 14, Y + 6)], fill=(184, 176, 158)); jan([X + 54], Y + 30); d.pieslice([cx - 20, Y1 - 48, cx + 20, Y1 - 8], 180, 360, fill=(60, 56, 54)); d.rectangle([cx - 20, Y1 - 28, cx + 20, Y1], fill=(60, 56, 54))
    elif t in ('estacao', 'camarap', 'carmo'):
        az = (92, 136, 206); d.rectangle([X, Y + 26, X1, Y1], fill=(246, 242, 230) if t != 'camarap' else (206, 198, 184), outline=(110, 104, 96), width=2); telha(Y - 2, Y + 28, *(((150, 150, 156), (124, 124, 130)) if t == 'camarap' else (T1, T2)))
        n = p['w'] - 1; xs = [X + (k + 1) * w / (n + 1) for k in range(n)]
        if t != 'camarap': [d.rectangle([a - 9, Y1 - 30, a + 9, Y1 - 4], fill=az, outline=(230, 236, 246)) for a in xs if abs(a - cx) > 20]
        jan([a for a in xs if abs(a - cx) > 18], Y + 40, l=11, a=18)
        if t == 'camarap': jan([a for a in xs if abs(a - cx) > 30], Y1 - 60, l=11, a=20); tijolo(d, cx - 24, Y - 70, cx + 24, Y1, (214, 206, 192)); d.polygon([(cx - 26, Y - 70), (cx, Y - 104), (cx + 26, Y - 70)], fill=(96, 140, 120), outline=(60, 90, 78)); d.ellipse([cx - 14, Y - 56, cx + 14, Y - 28], fill='white', outline=(60, 60, 60), width=2)
        if t == 'carmo': d.polygon([(X + 10, Y + 28), (cx, Y - 22), (X1 - 10, Y + 28)], fill=(196, 190, 178), outline=(110, 104, 96)); [d.rectangle([a, Y + 26, a + 9, Y1], fill=(186, 180, 168)) for a in (X, X1 - 9)]
        if t == 'estacao': d.ellipse([cx - 13, Y - 2, cx + 13, Y + 24], fill='white', outline=(60, 60, 60), width=2)
        porta(cx, 28, 38)
    elif t == 'clerigos': telha(Y + 60, Y + 110, ns=True); tijolo(d, X + 8, Y + 104, X1 - 8, Y1, (196, 188, 172)); [tijolo(d, cx - e, Y - k, cx + e, Y - k + 62, (206, 198, 182)) for e, k in ((26, -54), (22, 4), (16, 58))]; d.pieslice([cx - 16, Y - 80, cx + 16, Y - 36], 180, 360, fill=(170, 164, 152), outline=(100, 94, 88)); [d.rectangle([cx - 7, Y + k, cx + 7, Y + k + 24], fill=(60, 56, 60)) for k in (-46, 12, 70)]; porta(cx, 26, 40)
    elif t == 'cristal': d.rectangle([X, Y + h * .6, X1, Y1], fill=(214, 220, 226), outline=(110, 116, 124), width=2); d.pieslice([X + 6, Y - 10, X1 - 6, Y + h * 1.3], 180, 360, fill=(126, 170, 170), outline=(70, 104, 106), width=3); [d.arc([X + 6 + k * 24, Y - 10, X1 - 6 - k * 24, Y + h * 1.3], 180, 360, fill=(84, 124, 126), width=2) for k in (1, 2, 3, 4)]; porta(cx, 40, 34, (90, 130, 170))
    elif t == 'musica': d.polygon([(X + 20, Y1), (X, Y + 60), (X + 40, Y - 14), (X1 - 60, Y - 20), (X1, Y + 40), (X1 - 26, Y1)], fill=(236, 236, 234), outline=(130, 130, 134), width=3); d.polygon([(X + 60, Y + 14), (X1 - 80, Y + 10), (X1 - 60, Y + 60), (X + 50, Y + 64)], fill=(110, 150, 180), outline=(80, 90, 104)); porta(cx, 40, 36, (80, 90, 104))
    elif t == 'dragao': d.ellipse([X, Y - 6, X1, Y1], fill=(228, 232, 238), outline=(110, 120, 134), width=4); d.ellipse([X + 40, Y + 26, X1 - 40, Y1 - 56], fill=(60, 110, 190), outline=(40, 70, 130), width=4); d.rectangle([X + 78, Y + 66, X1 - 78, Y1 - 92], fill=(80, 168, 84), outline='white', width=2); d.rectangle([cx - 50, Y1 - 40, cx + 50, Y1], fill=(236, 240, 246), outline=(110, 120, 134), width=2); porta(cx, 40, 32, (40, 70, 130))
    elif t == 'ribeira':
        for k, c in enumerate(((224, 150, 74), (92, 140, 204), (214, 94, 78), (240, 210, 120), (130, 176, 130))): a = X + k * w / 5; d.rectangle([a, Y - 20 - 10 * (k % 2), a + w / 5, Y1], fill=c, outline=(90, 80, 74), width=2); d.polygon([(a, Y - 18 - 10 * (k % 2)), (a + w / 10, Y - 36 - 10 * (k % 2)), (a + w / 5, Y - 18 - 10 * (k % 2))], fill=T1, outline=T2); [jan([a + w / 5 * .3, a + w / 5 * .7], Y + e, l=9, a=14) for e in (-8, 20, 48)]; d.rectangle([a + 6, Y1 - 28, a + w / 5 - 6, Y1], fill=(110, 90, 78))
        porta(cx, 22, 32)
    elif t == 'caves':
        for k in range(3): a = X + k * w / 3; d.rectangle([a, Y + 40, a + w / 3, Y1], fill=(246, 242, 230), outline=(120, 110, 100), width=2); d.polygon([(a - 2, Y + 44), (a + w / 6, Y - 6), (a + w / 3 + 2, Y + 44)], fill=T1, outline=T2)
        jan([X + w / 6, X1 - w / 6], Y1 - 52); porta(cx, 40, 42)
    elif t == 'pilar': d.rectangle([X, Y + 60, X1, Y1], fill=(232, 226, 210), outline=(120, 110, 100), width=2); d.rectangle([cx - 80, Y + 10, cx + 80, Y1], fill=(246, 242, 232), outline=(120, 110, 100), width=3); d.pieslice([cx - 80, Y - 50, cx + 80, Y + 72], 180, 360, fill=(160, 156, 150), outline=(100, 96, 92), width=3); d.rectangle([cx - 12, Y - 70, cx + 12, Y - 46], fill=(240, 236, 226), outline=(120, 110, 100)); jan([X + 30, X + 60, X1 - 60, X1 - 30], Y + 90); jan([cx - 50, cx + 50], Y + 50); porta(cx, 28, 42)
    elif t == 'ferro':
        F1, F2 = (96, 116, 138), (56, 70, 88); d.rectangle([X, Y + 70, X1, Y1], fill=(150, 160, 172), outline=F2, width=3); d.arc([X + 6, Y - 6, X1 - 6, Y + 150], 180, 360, fill=F1, width=9); d.rectangle([X, Y + 4, X1, Y + 16], fill=F1, outline=F2)
        for k in range(13): a = X + 10 + k * (w - 20) / 12; d.line([a, Y + 14, a, Y + 72], fill=F2, width=3); d.line([a, Y + 14, a + (w - 20) / 12, Y + 72], fill=F1, width=2)
        jan([X + 40, X + 80, X1 - 80, X1 - 40], Y + 92, (250, 190, 80)); d.rectangle([cx - 34, Y1 - 48, cx + 34, Y1], fill=F1, outline=F2, width=2); porta(cx, 30, 36, (40, 50, 64))
    elif t == 'domus':
        telha(Y + 4, Y + 40); tijolo(d, X, Y + 38, X1, Y1, (190, 182, 164)); [(d.rectangle([a, Y + 58, a + 12, Y + 76], fill=(66, 60, 58)), d.pieslice([a, Y + 50, a + 12, Y + 66], 180, 360, fill=(66, 60, 58))) for a in range(int(X) + 8, int(X1) - 12, 19)]; d.rectangle([X, Y + 78, X1, Y + 82], fill=(150, 142, 126)); porta(cx, 22, 32)
    elif t == 'castelo':
        def ameias(a0, a1, y): [d.rectangle([a, y - 12, a + 11, y], fill=(184, 176, 160), outline=(110, 104, 94)) for a in range(int(a0), int(a1) - 8, 20)]
        tijolo(d, X, Y + 100, X1, Y1, (172, 164, 148)); ameias(X, X1, Y + 100)
        for a in (X, X1 - 50): tijolo(d, a, Y + 66, a + 50, Y1, (182, 174, 158)); ameias(a, a + 52, Y + 66); d.rectangle([a + 21, Y + 96, a + 27, Y + 122], fill=(60, 56, 54))
        tijolo(d, cx - 62, Y - 30, cx + 62, Y1, (194, 186, 168)); ameias(cx - 62, cx + 64, Y - 30)
        for a in (cx - 30, cx + 30): d.rectangle([a - 8, Y, a + 8, Y + 26], fill=(60, 56, 54)); d.pieslice([a - 8, Y - 9, a + 8, Y + 9], 180, 360, fill=(60, 56, 54))
        [d.rectangle([a - 3, Y + 70, a + 3, Y + 96], fill=(60, 56, 54)) for a in (cx - 34, cx + 34)]; porta(cx, 28, 44)
    elif t == 'mascara':
        telha(Y, Y + 44, (92, 80, 104), (72, 62, 84)); d.rectangle([X, Y + 44, X1, Y1], fill=(118, 96, 84), outline=(60, 46, 42), width=3); [d.rectangle([a, Y + 44, a + 7, Y1], fill=(76, 56, 46)) for a in (X + 48, X1 - 55)]
        jan([X + 24, X1 - 24], Y + 78, (250, 190, 80), l=18, a=20); d.polygon([(cx - 26, Y + 22), (cx + 26, Y + 22), (cx + 20, Y + 62), (cx, Y + 78), (cx - 20, Y + 62)], fill=(206, 50, 44), outline=(70, 16, 16)); d.polygon([(cx - 26, Y + 22), (cx - 34, Y + 2), (cx - 12, Y + 20)], fill=(246, 200, 60)); d.polygon([(cx + 26, Y + 22), (cx + 34, Y + 2), (cx + 12, Y + 20)], fill=(246, 200, 60))
        [d.ellipse([cx + e - 6, Y + 34, cx + e + 6, Y + 44], fill=(20, 14, 18)) for e in (-11, 11)]; d.polygon([(cx, Y + 42), (cx - 5, Y + 56), (cx + 5, Y + 56)], fill=(246, 200, 60)); d.rectangle([cx - 10, Y + 60, cx + 10, Y + 65], fill=(20, 14, 18)); porta(cx, 26, 36, (40, 30, 34))
    elif t == 'mateus':
        G1, B1 = (176, 170, 160), (248, 246, 240); telha(Y + 4, Y + 46)
        d.rectangle([X + 88, Y + 40, X1 - 88, Y1 - 6], fill=B1, outline=G1, width=3); jan([cx - 44, cx, cx + 44], Y + 62); d.polygon([(cx - 46, Y + 44), (cx, Y + 12), (cx + 46, Y + 44)], fill=(214, 208, 196), outline=(110, 104, 96))
        for a in (X, X1 - 90):
            d.rectangle([a, Y + 40, a + 90, Y1], fill=B1, outline=G1, width=4); jan([a + 24, a + 66], Y + 62, l=16, a=24); jan([a + 24, a + 66], Y1 - 48, l=14, a=18); d.polygon([(a - 2, Y + 42), (a + 45, Y + 20), (a + 92, Y + 42)], fill=T1, outline=T2)
            for e in (2, 45, 86): d.polygon([(a + e - 5, Y + 30), (a + e, Y - 4), (a + e + 5, Y + 30)], fill=G1, outline=(110, 104, 96))
        d.polygon([(cx - 58, Y1), (cx - 20, Y1 - 46), (cx + 20, Y1 - 46), (cx + 58, Y1)], fill=(200, 194, 182), outline=(110, 104, 96)); porta(cx, 26, 42)
    elif t == 'bomjesus':
        d.rectangle([X + 14, Y + 34, X1 - 14, Y1], fill=(246, 244, 236), outline=(120, 116, 110)); telha(Y + 14, Y + 40)
        for a in (X, X1 - 46): d.rectangle([a, Y + 10, a + 46, Y1], fill=(246, 244, 236), outline=(130, 126, 118), width=2); d.polygon([(a, Y + 10), (a + 23, Y - 22), (a + 46, Y + 10)], fill=(150, 146, 140)); d.rectangle([a + 15, Y + 26, a + 31, Y + 52], fill=(70, 66, 70)); [d.rectangle([a + e, Y + 10, a + e + 6, Y1], fill=(166, 160, 152)) for e in (0, 40)]
        d.polygon([(X + 46, Y + 52), (cx, Y + 20), (X1 - 46, Y + 52)], fill=(214, 208, 198), outline=(130, 126, 118)); jan([cx], Y + 62); porta(cx, 28, 38)
def desenhar(P):
    g, arv, vis, oc = preparar(P); W, H = P.W, P.H; im = Image.new('RGB', (W * S, H * S)); d = ImageDraw.Draw(im); R = random.Random(7)
    neve = set((x, y) for r in getattr(P, 'NEVE', []) for x in range(r[0], r[2] + 1) for y in range(r[1], r[3] + 1))
    for y in range(H):
        for x in range(W):
            t = g[y][x]; a, b = x * S, y * S; d.rectangle([a, b, a + S - 1, b + S - 1], fill=C[t])
            if (x, y) in neve and t in ('erva', 'arvore', 'alta', 'terra', 'penhasco'):
                if t == 'terra': d.rectangle([a, b, a + S - 1, b + S - 1], fill=(206, 200, 190)); continue
                if t == 'penhasco': d.rectangle([a, b, a + S - 1, b + S - 1], fill=(140, 136, 142)); d.line([a, b + 7, a + 10, b + 4, a + S, b + 9], fill=(240, 246, 252), width=4); d.line([a + 4, b + 19, a + 15, b + 15, a + S, b + 20], fill=(100, 96, 104), width=2); continue
                d.rectangle([a, b, a + S - 1, b + S - 1], fill=C.get('neve')); d.rectangle([a + (x * 7 + y * 5) % 19, b + (x * 3 + y * 11) % 19, a + (x * 7 + y * 5) % 19 + 3, b + (x * 3 + y * 11) % 19 + 1], fill=(206, 220, 236))
                if t == 'alta': [d.polygon([(a + i, b + j + 11), (a + i + 4, b + j), (a + i + 8, b + j + 11)], fill=(110, 164, 170)) for i in (1, 13) for j in (0, 12)]
                continue
            if t == 'calcada' and getattr(P, 'CHAO', None): EXTRA_CHAO(d, a, b, x, y, P.CHAO); continue
            if t == 'salina': d.rectangle([a, b, a + S - 1, b + S - 1], outline=(150, 130, 108) if x % 6 == 0 or y % 5 == 0 else (206, 226, 234)); d.line([a + 4, b + 8, a + 14, b + 8], fill=(240, 250, 255), width=2)
            if t == 'gelo': d.line([a + 3, b + 14, a + 12, b + 5], fill=(232, 248, 255), width=2); d.line([a + 11, b + 19, a + 19, b + 11], fill=(232, 248, 255), width=2); d.rectangle([a, b, a + S - 1, b + S - 1], outline=(158, 208, 236))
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
            elif t == 'asfalto':
                if y % 2: d.line([a + 4, b, a + 16, b], fill=(236, 232, 214), width=2)
            elif t == 'parede':
                d.rectangle([a + 1, b + 1, a + S - 2, b + S - 2], outline=(56, 46, 42)); 
                if y + 1 < H and g[y + 1][x] == 'chao': d.rectangle([a, b, a + S - 1, b + S - 1], fill=(116, 98, 82)); d.line([a, b + 8, a + S, b + 6], fill=(150, 130, 108), width=2); d.line([a + 8, b + 8, a + 6, b + S], fill=(92, 76, 64), width=2)
            elif t in ('chao', 'areia'):
                for _ in range(3): u, v = a + R.randrange(S - 3), b + R.randrange(S - 3); d.rectangle([u, v, u + 2, v + 1], fill=tuple(int(k * .88) for k in C[t]))
            elif t == 'passadico': [d.line([a, b + k, a + S, b + k], fill=(128, 90, 54), width=2) for k in (0, 8, 16)]
            elif t == 'sebe': d.rounded_rectangle([a + 1, b - 4, a + S - 2, b + S - 2], 6, fill=(48, 118, 70), outline=(24, 74, 44)); d.ellipse([a + 5, b, a + 15, b + 9], fill=(84, 152, 88))
            elif t == 'vinha': d.rounded_rectangle([a, b + 2, a + S - 1, b + 17], 5, fill=(62, 134, 66), outline=(36, 92, 46)); [d.ellipse([a + i, b + 9, a + i + 6, b + 15], fill=(112, 60, 140)) for i in (3, 14)]
            elif t == 'ponte': d.rectangle([a, b, a + S - 1, b + S - 1], outline=(130, 126, 120))
            elif t == 'jardim': [d.ellipse([a + i, b + j, a + i + 7, b + j + 7], fill=R.choice([(232, 84, 104), (250, 208, 80), (244, 244, 250), (190, 110, 214)])) for i, j in ((2, 2), (13, 5), (5, 14), (15, 15))]
            elif t == 'carril': d.line([a, b + 6, a + S, b + 6], fill=(100, 84, 66), width=4); d.line([a, b + 18, a + S, b + 18], fill=(100, 84, 66), width=4); d.line([a + (4 if x % 2 == 0 else 20), b, a + (4 if x % 2 == 0 else 20), b + S], fill=(70, 70, 78), width=3)
    for y in range(H):                                  # rebordos
        for x in range(W):
            t = g[y][x]
            if t not in RUA + ('agua',): continue
            for i, j, l in ((0, -1, (0, 0, S, 0)), (0, 1, (0, S - 1, S, S - 1)), (-1, 0, (0, 0, 0, S)), (1, 0, (S - 1, 0, S - 1, S))):
                if 0 <= x + i < W and 0 <= y + j < H and g[y + j][x + i] in ('erva', 'arvore', 'jardim', 'alta', 'sebe', 'vinha') and (t == 'agua' or g[y + j][x + i] != 'alta'): d.line([x * S + l[0], y * S + l[1], x * S + l[2], y * S + l[3]], fill=(168, 122, 78) if t in ('agua', 'terra') else (140, 134, 128), width=3)
    for (x0, y0, x1, y1) in getattr(P, 'MUROS', []): tijolo(d, x0 * S, y0 * S + 6, (x1 + 1) * S, (y1 + 1) * S - 4)
    for (x0, y0, x1, y1) in getattr(P, 'RESSALTOS', []): d.rectangle([x0 * S, y0 * S + 4, (x1 + 1) * S, y0 * S + 9], fill=(190, 224, 150)); d.rectangle([x0 * S, y0 * S + 9, (x1 + 1) * S, y0 * S + 20], fill=(150, 104, 66))
    for (x, y) in getattr(P, 'CASTRO', []): d.ellipse([x * S + 2, y * S + 2, (x + 2) * S - 2, (y + 2) * S - 2], fill=(196, 176, 128), outline=(128, 124, 118), width=8); d.rectangle([x * S + 18, (y + 2) * S - 12, x * S + 30, (y + 2) * S], fill=(196, 176, 128))
    for (x, y) in getattr(P, 'CHAFARIZ', []): d.ellipse([x * S, y * S, (x + 2) * S, (y + 2) * S], fill=(176, 172, 166), outline=(100, 96, 92), width=3); d.ellipse([x * S + 8, y * S + 8, (x + 2) * S - 8, (y + 2) * S - 8], fill=(62, 118, 226)); d.ellipse([x * S + 18, y * S + 18, x * S + 30, y * S + 30], fill=(210, 206, 200))
    for (x, y) in getattr(P, 'ESTATUA', []): a, b = x * S, y * S; d.rectangle([a - 6, b + 4, a + 30, b + 24], fill=(182, 178, 170), outline=(100, 96, 92), width=2); d.rectangle([a + 7, b - 22, a + 17, b + 6], fill=(84, 104, 92), outline=(44, 58, 50)); d.ellipse([a + 6, b - 34, a + 18, b - 20], fill=(84, 104, 92), outline=(44, 58, 50))
    for (x0, y0, x1, y1) in getattr(P, 'LUZ', []):
        o = Image.new('RGBA', im.size, (0, 0, 0, 0)); ImageDraw.Draw(o).ellipse([x0 * S, y0 * S, (x1 + 1) * S, (y1 + 1) * S], fill=(255, 240, 180, 110)); im.paste(Image.alpha_composite(im.convert('RGBA'), o).convert('RGB')); d = ImageDraw.Draw(im)
    for (x0, y0, x1, y1) in getattr(P, 'CORTA', []):
        for k, c in enumerate(((176, 146, 108), (150, 120, 88), (122, 96, 70), (92, 70, 52))): d.ellipse([x0 * S + k * 16, y0 * S + k * 10, (x1 + 1) * S - k * 16, (y1 + 1) * S - k * 10], fill=c, outline=(84, 62, 46), width=2)
    for i, (x, y) in enumerate(getattr(P, 'PEDREGULHO', [])): a, b = x * S, y * S; d.ellipse([a + 1, b + 1, a + S - 1, b + S - 1], fill=(168, 162, 152), outline=(60, 56, 52), width=2)
    for (t, x, y) in getattr(P, 'FIGURAS', []):
        a, b = x * S, y * S; P1, P2 = (186, 182, 174), (92, 88, 84)
        if t in EXTRA_F: EXTRA_F[t](d, a, b); continue
        if t == 'pilar': d.rectangle([a + 1, b - 20, a + S - 1, b + S], fill=(176, 164, 140), outline=P2, width=2); [d.line([a + 2, b + k, a + S - 2, b + k], fill=P2) for k in (-10, 2, 13)]
        elif t == 'pedra': d.polygon([(a + 1, b + 21), (a + 6, b + 4), (a + 17, b + 2), (a + 23, b + 21)], fill=(128, 116, 104), outline=(64, 56, 50))
        else:
            d.rectangle([a - 6, b + 8, a + 30, b + 24], fill=P1, outline=P2, width=2)
            if t in FIG2: d.rectangle([a - 6, b + 8, a + 30, b + 24], fill=C['erva'] if t not in ('rabelo', 'farol') else C['agua'])
            if t == 'pombal': d.rounded_rectangle([a - 12, b - 22, a + 36, b + 22], 14, fill=(246, 244, 236), outline=P2, width=2); d.polygon([(a - 14, b - 10), (a + 12, b - 30), (a + 38, b - 10)], fill=(206, 92, 62), outline=(150, 60, 44)); [d.rectangle([a + k, b, a + k + 5, b + 5], fill=(70, 64, 62)) for k in (-3, 9, 21)]; d.rectangle([a + 7, b + 10, a + 17, b + 22], fill=(96, 62, 36))
            if t == 'burro': d.ellipse([a - 4, b - 6, a + 24, b + 12], fill=(112, 82, 62), outline=(60, 44, 34), width=2); d.ellipse([a + 16, b - 18, a + 32, b - 2], fill=(112, 82, 62), outline=(60, 44, 34), width=2); [d.rectangle([a + k, b + 8, a + k + 4, b + 22], fill=(84, 60, 46)) for k in (0, 18)]; [d.line([a + k, b - 16, a + k - 2, b - 28], fill=(84, 60, 46), width=4) for k in (20, 27)]
            if t == 'gravura': d.rectangle([a - 14, b - 26, a + 38, b + 20], fill=(150, 128, 104), outline=(96, 76, 58), width=2); d.line([a - 6, b + 10, a - 4, b - 6, a + 20, b - 8, a + 24, b + 10], fill=(244, 236, 214), width=3); d.line([a + 20, b - 8, a + 30, b - 18], fill=(244, 236, 214), width=3)
            if t == 'rabelo': d.polygon([(a - 34, b + 6), (a - 20, b + 26), (a + 44, b + 26), (a + 60, b + 2)], fill=(120, 80, 48), outline=(66, 42, 26)); d.rectangle([a + 10, b - 44, a + 14, b + 10], fill=(90, 62, 40)); d.polygon([(a - 16, b - 42), (a + 40, b - 42), (a + 34, b - 6), (a - 10, b - 6)], fill=(250, 244, 226), outline=(150, 140, 120)); [d.ellipse([a + k, b + 6, a + k + 12, b + 18], fill=(170, 116, 66), outline=(84, 54, 30)) for k in (-8, 6, 20)]
            if t == 'pipas': [d.ellipse([a + i, b + j, a + i + 18, b + j + 16], fill=(170, 116, 66), outline=(84, 54, 30), width=2) for i, j in ((-6, 6), (12, 6), (3, -8))]
            if t == 'anta': d.rectangle([a - 14, b - 2, a - 4, b + 22], fill=(150, 146, 140), outline=P2, width=2); d.rectangle([a + 26, b - 2, a + 36, b + 22], fill=(150, 146, 140), outline=P2, width=2); d.ellipse([a - 24, b - 20, a + 46, b + 4], fill=(178, 174, 166), outline=P2, width=2)
            if t == 'lousa': [d.rectangle([a - 8 + k * 3, b + 14 - k * 7, a + 32 - k * 3, b + 20 - k * 7], fill=(74, 80, 92), outline=(44, 48, 58)) for k in range(4)]
            if t == 'farol': d.rectangle([a - 2, b - 40, a + 26, b + 22], fill=(150, 146, 140), outline=P2, width=2); d.rectangle([a + 2, b - 58, a + 22, b - 40], fill=(200, 50, 44), outline=(90, 20, 20)); d.ellipse([a + 6, b - 54, a + 18, b - 42], fill=(255, 236, 130))
            if t == 'eletrico': d.rounded_rectangle([a - 10, b - 22, a + 74, b + 22], 5, fill=(150, 60, 44), outline=(70, 26, 20), width=2); d.rectangle([a - 6, b - 14, a + 70, b + 2], fill=(246, 236, 206)); [d.rectangle([a + k, b - 12, a + k + 12, b], fill=(74, 90, 130)) for k in (0, 18, 36, 54)]
            if t == 'guindaste': d.rectangle([a + 6, b - 90, a + 14, b + 20], fill=(236, 176, 40), outline=(130, 90, 10)); d.rectangle([a - 50, b - 92, a + 70, b - 84], fill=(236, 176, 40), outline=(130, 90, 10)); d.line([a - 40, b - 84, a - 40, b - 50], fill=(60, 60, 60), width=2)
            if t == 'estatua': d.rectangle([a - 6, b - 4, a + 30, b + 24], fill=P1, outline=P2, width=2); d.ellipse([a - 4, b - 24, a + 28, b - 6], fill=(84, 104, 92), outline=(44, 58, 50), width=2); d.rectangle([a + 8, b - 42, a + 16, b - 18], fill=(84, 104, 92))
            if t in ('porca', 'berrao'): d.ellipse([a - 8, b - 14, a + 30, b + 10], fill=(150, 146, 140), outline=P2, width=2); d.ellipse([a - 14, b - 12, a + 4, b + 4], fill=(150, 146, 140), outline=P2, width=2)
            if t == 'berrao': d.rectangle([a + 9, b - 52, a + 16, b - 12], fill=(168, 162, 152), outline=P2); d.rectangle([a, b - 58, a + 25, b - 50], fill=P1, outline=P2)
            if t == 'cruzeiro': d.rectangle([a + 9, b - 44, a + 15, b + 10], fill=P1, outline=P2); d.rectangle([a, b - 34, a + 24, b - 28], fill=P1, outline=P2)
            if t == 'careto':
                for k, c in enumerate(((206, 50, 44), (246, 200, 60), (44, 130, 74), (206, 50, 44), (246, 200, 60))): d.rectangle([a + 2 - k, b - 16 + k * 6, a + 22 + k, b - 10 + k * 6], fill=c)
                d.ellipse([a + 3, b - 34, a + 21, b - 14], fill=(206, 50, 44), outline=(90, 20, 20)); d.polygon([(a + 12, b - 26), (a + 8, b - 18), (a + 16, b - 18)], fill=(246, 200, 60))
    for (x, y) in getattr(P, 'PELOURINHO', []): a, b = x * S, y * S; d.ellipse([a - 10, b + 2, a + 34, b + 26], fill=(188, 184, 176), outline=(100, 96, 92), width=2); d.rectangle([a + 8, b - 36, a + 16, b + 14], fill=(168, 162, 152), outline=(90, 86, 82)); d.ellipse([a + 3, b - 48, a + 21, b - 32], fill=(188, 184, 176), outline=(90, 86, 82), width=2)
    for (x0, y0, x1, y1) in getattr(P, 'PEDRA', []): tijolo(d, x0 * S, y0 * S, (x1 + 1) * S, (y1 + 1) * S, (168, 162, 154)); d.rectangle([x0 * S + 6, y1 * S + 4, (x1 + 1) * S - 6, (y1 + 1) * S - 3], fill=(62, 118, 226))
    for (x0, y0, x1, y1) in getattr(P, 'RESSALTO_OESTE', []): d.rectangle([x0 * S + 4, y0 * S, x0 * S + 15, (y1 + 1) * S], fill=(150, 104, 66)); d.rectangle([x0 * S + 15, y0 * S, x0 * S + 20, (y1 + 1) * S], fill=(190, 224, 150))
    for (x, y) in getattr(P, 'ESPIGUEIROS', []):
        a, b = x * S, y * S; [d.rectangle([a + k, b + 26, a + k + 7, b + 46], fill=(140, 136, 130)) for k in (4, 40, 76, 108)]; d.rectangle([a, b + 2, a + 119, b + 28], fill=(196, 188, 172), outline=(110, 104, 96), width=2); [d.line([a + k, b + 6, a + k, b + 25], fill=(130, 122, 110), width=2) for k in range(8, 116, 8)]; d.polygon([(a - 4, b + 4), (a + 6, b - 12), (a + 114, b - 12), (a + 124, b + 4)], fill=(206, 92, 62), outline=(150, 60, 44))
    for (x, y) in getattr(P, 'EOLICAS', []):
        import math
        a, b = x * S + 24, y * S; d.ellipse([a - 13, b + 30, a + 13, b + 46], fill=(170, 168, 164)); d.polygon([(a - 5, b + 38), (a + 5, b + 38), (a + 3, b - 34), (a - 3, b - 34)], fill=(244, 246, 248), outline=(120, 124, 130))
        for k in range(3): t = math.radians(20 + 120 * k); d.line([a, b - 34, a + 40 * math.sin(t), b - 34 - 40 * math.cos(t)], fill=(120, 124, 130), width=8); d.line([a, b - 34, a + 40 * math.sin(t), b - 34 - 40 * math.cos(t)], fill=(250, 251, 252), width=5)
        d.ellipse([a - 6, b - 40, a + 6, b - 28], fill=(210, 214, 220), outline=(120, 124, 130))
    coisas = [(p['y'] + p['h'], 0, p) for p in P.PREDIOS] + [(by + 2, 1, (bx, by)) for bx, by in arv] + [(y + 2, 2, (x, y)) for x, y in getattr(P, 'CASTANHEIROS', [])] + [(y + 2, 3, (x, y)) for x, y in getattr(P, 'AMENDOEIRAS', [])]
    for _, k, o in sorted(coisas, key=lambda c: (c[0], c[1])):
        if k == 0: predio(d, o)
        elif k == 3: a, b = o[0] * S, o[1] * S; d.rectangle([a + 19, b + 16, a + 29, b + 46], fill=(96, 70, 56), outline=(60, 42, 34)); d.ellipse([a - 4, b - 24, a + 52, b + 28], fill=(244, 196, 214), outline=(196, 132, 158), width=2); d.ellipse([a + 6, b - 18, a + 32, b + 4], fill=(254, 230, 238))
        elif k == 2: a, b = o[0] * S, o[1] * S; d.rectangle([a + 18, b + 20, a + 30, b + 46], fill=(112, 78, 50), outline=(70, 46, 30)); d.ellipse([a - 6, b - 26, a + 54, b + 30], fill=(150, 160, 60), outline=(84, 96, 34), width=2); d.ellipse([a + 6, b - 20, a + 34, b + 4], fill=(190, 192, 88)); [d.ellipse([a + i, b + j, a + i + 6, b + j + 6], fill=(124, 78, 40)) for i, j in ((6, 8), (34, -6), (38, 12), (20, 16))]
        else:
            a, b = o[0] * S, o[1] * S; d.ellipse([a + 1, b + 26, a + 47, b + 48], fill=(38, 84, 44)); d.ellipse([a, b - 6, a + 48, b + 42], fill=(66, 132, 58), outline=(40, 90, 44)); d.ellipse([a + 8, b - 4, a + 34, b + 20], fill=(104, 170, 72)); o in neve and (d.pieslice([a + 2, b - 6, a + 46, b + 26], 180, 360, fill=(242, 247, 253), outline=(180, 198, 216)), d.ellipse([a + 5, b + 3, a + 25, b + 17], fill=(242, 247, 253)), d.ellipse([a + 22, b + 3, a + 43, b + 18], fill=(242, 247, 253)))
    return im, vis, g, arv
if __name__ == '__main__':
    from folha2 import pdf
    for P, n in ((rota2, 'rota2'), (braga, 'braga')):
        g, arv, vis, oc = preparar(P); print(n, 'passos:', vis.get((42, 9) if n == 'rota2' else (63, 31)), '| manchas', len(getattr(P, 'ALTA', [])))
    pdf(sys.argv[1], desenhar, rota2, braga)
