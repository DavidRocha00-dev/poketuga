"""Desenha as duas opcoes de tamanho para Entre-os-Rios no jogo: A = um bloco (32x32), B = dois blocos lado a lado (64x32). Pegadas reais dos predios do HeartGold."""
import sys
sys.path.insert(0, '/home/claude/hg/calcada'); sys.path.insert(0, '/home/claude/hg/portugal/mapa')
from PIL import Image, ImageDraw, ImageFont
import calcada, pedra
P = 16
def h(x, y, s=0):
    v = (x * 73856093) ^ (y * 19349663) ^ (s * 83492791); return ((v ^ (v >> 13)) * 1274126177) & 0xFFFF
FB = lambda n: ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf', n)
FN = lambda n: ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf', n)
CALC = calcada.imagem(calcada.textura('B')); LAJE = pedra.imagem(pedra.lajes(32, 16, 8))

def planta(W, H, ops, mata, predios, reservas, sinais):
    T = [['erva'] * W for _ in range(H)]
    for t, x0, y0, x1, y1 in ops:
        for y in range(y0, y1 + 1):
            for x in range(x0, x1 + 1): T[y][x] = t
    arv = []
    ocup = set()
    for p in predios + reservas:
        for y in range(p['y'], p['y'] + p['h']):
            for x in range(p['x'], p['x'] + p['w']): ocup.add((x, y))
    for x0, y0, x1, y1 in mata:
        for by in range(y0, y1 + 1, 2):
            for bx in range(x0, x1 + 1, 2):
                if bx + 1 < W and by + 1 < H and all(T[by + j][bx + i] == 'erva' and (bx + i, by + j) not in ocup for i in (0, 1) for j in (0, 1)):
                    arv.append((bx, by))
                    for i in (0, 1):
                        for j in (0, 1): T[by + j][bx + i] = 'arvore'
    im = Image.new('RGB', (W * P, H * P)); px = im.load(); d = ImageDraw.Draw(im)
    for y in range(H):
        for x in range(W):
            t = T[y][x]
            for j in range(P):
                for i in range(P):
                    X, Y = x * P + i, y * P + j; k = h(X, Y, 3) % 100
                    if t in ('erva', 'arvore'): c = (88, 168, 67) if k < 6 else (134, 210, 104) if k > 95 else (108, 192, 80)
                    elif t == 'alta': c = (42, 111, 48) if (i + (j // 4) * 2) % 4 == 0 and j % 4 < 3 else (63, 149, 64)
                    elif t == 'vinha': c = (79, 143, 58) if j % 8 in (2, 3, 4, 5) else (138, 106, 72)
                    elif t == 'agua': c = (127, 188, 240) if h(X // 3, Y, 8) % 37 == 0 else (63, 147, 218)
                    elif t == 'calcada': c = CALC.getpixel((X % 32, Y % 32))
                    elif t == 'ponte': c = LAJE.getpixel((X % 32, Y % 32))
                    elif t == 'cais': c = (140, 98, 56) if j % 4 == 3 or i == 0 else (185, 138, 85)
                    elif t == 'nevoa': c = (236, 240, 244)
                    px[X, Y] = c
    # margens de terra onde a terra toca a agua
    for y in range(H):
        for x in range(W):
            if T[y][x] in ('agua',): continue
            if T[y][x] in ('ponte', 'cais'): continue
            for dx, dy in ((0, 1), (0, -1), (1, 0), (-1, 0)):
                nx, ny = x + dx, y + dy
                if 0 <= nx < W and 0 <= ny < H and T[ny][nx] == 'agua':
                    x0, y0 = x * P, y * P
                    r = (x0, y0 + P - 3, x0 + P - 1, y0 + P - 1) if dy == 1 else (x0, y0, x0 + P - 1, y0 + 2) if dy == -1 else (x0 + P - 3, y0, x0 + P - 1, y0 + P - 1) if dx == 1 else (x0, y0, x0 + 2, y0 + P - 1)
                    d.rectangle(r, fill=(150, 108, 66))
    # lancil a volta da calcada
    for y in range(H):
        for x in range(W):
            if T[y][x] != 'calcada': continue
            for dx, dy in ((0, 1), (0, -1), (1, 0), (-1, 0)):
                nx, ny = x + dx, y + dy
                if 0 <= nx < W and 0 <= ny < H and T[ny][nx] in ('erva', 'arvore', 'alta', 'vinha'):
                    x0, y0 = x * P, y * P
                    r = (x0, y0 + P, x0 + P - 1, y0 + P + 1) if dy == 1 else (x0, y0 - 2, x0 + P - 1, y0 - 1) if dy == -1 else (x0 + P, y0, x0 + P + 1, y0 + P - 1) if dx == 1 else (x0 - 2, y0, x0 - 1, y0 + P - 1)
                    d.rectangle(r, fill=(176, 173, 166))
    for bx, by in sorted(arv, key=lambda b: b[1]):
        cx, cy = bx * P + P, by * P + P
        d.ellipse((cx - 15, cy - 9, cx + 15, cy + 15), fill=(40, 104, 52)); d.ellipse((cx - 13, cy - 14, cx + 13, cy + 10), fill=(47, 125, 58)); d.ellipse((cx - 8, cy - 15, cx + 8, cy + 1), fill=(66, 152, 74))
    for p in predios:
        x0, y0, x1, y1 = p['x'] * P, p['y'] * P, (p['x'] + p['w']) * P - 1, (p['y'] + p['h']) * P - 1
        parede = (168, 164, 155) if p.get('granito') else (244, 240, 230)
        d.rectangle((x0 + 2, y1 - 13, x1 - 2, y1 - 1), fill=parede, outline=(90, 84, 76))
        d.rectangle((x0, y0 + 2, x1, y1 - 12), fill=(201, 85, 60), outline=(120, 44, 30)); d.line((x0, (y0 + y1 - 10) // 2, x1, (y0 + y1 - 10) // 2), fill=(150, 58, 40), width=2)
        for yy in range(y0 + 6, y1 - 14, 5): d.line((x0 + 2, yy, x1 - 2, yy), fill=(180, 72, 50))
        px_ = (p['x'] + p.get('porta', p['w'] // 2)) * P
        d.rectangle((px_ + 4, y1 - 11, px_ + 11, y1 - 1), fill=p.get('cor', (106, 70, 40)), outline=(60, 40, 24))
        if p.get('cerca'):
            cx0, cy0, cx1, cy1 = [v * P for v in p['cerca']]; d.rectangle((cx0, cy0, cx1 + P - 1, cy1 + P - 1), outline=(122, 85, 48), width=2)
    for r in reservas:
        x0, y0, x1, y1 = r['x'] * P, r['y'] * P, (r['x'] + r['w']) * P - 1, (r['y'] + r['h']) * P - 1
        for a in range(x0, x1, 8): d.line((a, y0, min(a + 4, x1), y0), fill=(255, 255, 255), width=2); d.line((a, y1, min(a + 4, x1), y1), fill=(255, 255, 255), width=2)
        for a in range(y0, y1, 8): d.line((x0, a, x0, min(a + 4, y1)), fill=(255, 255, 255), width=2); d.line((x1, a, x1, min(a + 4, y1)), fill=(255, 255, 255), width=2)
    for (x, y) in sinais: d.rectangle((x * P + 3, y * P + 3, x * P + 12, y * P + 9), fill=(201, 160, 106), outline=(90, 60, 30)); d.line((x * P + 7, y * P + 10, x * P + 7, y * P + 14), fill=(90, 60, 30), width=2)
    for p in predios + reservas:
        cx, cy = (p['x'] * 2 + p['w']) * P // 2, (p['y'] * 2 + p['h']) * P // 2 - 4
        d.ellipse((cx - 10, cy - 10, cx + 10, cy + 10), fill=(242, 179, 61), outline=(11, 28, 39)); t = str(p['n']); w = d.textlength(t, font=FB(12)); d.text((cx - w / 2, cy - 7), t, font=FB(12), fill=(11, 28, 39))
    return im
def ecra(d, x, y, cor=(255, 255, 255)):
    d.rectangle((x * P, y * P, (x + 16) * P, (y + 12) * P), outline=cor, width=2); d.text((x * P + 5, y * P + 4), 'o que se vê no ecrã de uma vez', font=FB(11), fill=cor)
def seta(d, x, y, txt, anc='la'):
    w = d.textlength(txt, font=FB(11)); x0 = x if anc == 'la' else x - w
    d.rectangle((x0 - 3, y - 2, x0 + w + 3, y + 14), fill=(61, 123, 224)); d.text((x0, y), txt, font=FB(11), fill=(255, 255, 255))

# ---------- Opcao A: um bloco ----------
A_ops = [('agua', 24, 0, 27, 21), ('agua', 0, 22, 31, 25), ('calcada', 0, 14, 23, 15), ('calcada', 8, 12, 13, 16), ('calcada', 9, 17, 10, 20), ('ponte', 9, 21, 10, 26), ('alta', 4, 17, 7, 20), ('calcada', 9, 0, 10, 11), ('nevoa', 0, 14, 0, 15)]
A_mata = [(0, 0, 22, 4), (28, 0, 30, 20), (0, 6, 0, 10), (0, 18, 0, 20), (0, 26, 6, 30), (20, 26, 30, 30), (22, 6, 22, 12), (22, 16, 22, 20)]
A_pred = [dict(n=1, x=3, y=7, w=5, h=5, porta=1, cor=(200, 64, 48)), dict(n=2, x=15, y=7, w=5, h=5, porta=2, cor=(47, 106, 72)), dict(n=5, x=14, y=17, w=7, h=4, porta=1, granito=True, cerca=(11, 17, 21, 20)), dict(n=7, x=12, y=26, w=5, h=5, porta=2, cor=(63, 111, 208))]
A_res = [dict(n=3, x=11, y=7, w=3, h=4), dict(n=6, x=12, y=21, w=2, h=3)]
A = planta(32, 32, A_ops, A_mata, A_pred, A_res, [(13, 13)])
# ---------- Opcao B: dois blocos ----------
B_ops = [('agua', 42, 0, 45, 21), ('agua', 0, 22, 63, 25), ('calcada', 0, 14, 63, 15), ('ponte', 41, 14, 46, 15), ('calcada', 28, 0, 29, 13), ('calcada', 24, 12, 33, 17),
         ('calcada', 20, 16, 21, 20), ('ponte', 20, 21, 21, 26), ('alta', 25, 18, 29, 20), ('alta', 48, 17, 54, 20), ('vinha', 4, 6, 11, 9), ('vinha', 48, 5, 55, 11), ('cais', 24, 21, 25, 23), ('nevoa', 0, 14, 0, 15)]
B_mata = [(0, 0, 26, 2), (30, 0, 40, 2), (46, 0, 62, 2), (0, 4, 2, 12), (0, 16, 8, 20), (0, 26, 16, 30), (30, 26, 62, 30), (56, 4, 62, 12), (56, 16, 62, 20), (12, 4, 12, 4), (38, 16, 40, 20), (46, 16, 46, 20), (46, 4, 46, 12), (10, 16, 16, 20)]
B_pred = [dict(n=1, x=14, y=7, w=5, h=5, porta=1, cor=(200, 64, 48)), dict(n=2, x=20, y=7, w=5, h=5, porta=2, cor=(47, 106, 72)), dict(n=4, x=36, y=7, w=5, h=5, porta=2, cor=(47, 106, 72)),
          dict(n=5, x=31, y=18, w=7, h=3, porta=1, granito=True, cerca=(30, 18, 37, 20)), dict(n=7, x=23, y=26, w=5, h=5, porta=2, cor=(63, 111, 208))]
B_res = [dict(n=3, x=31, y=5, w=3, h=4), dict(n=6, x=26, y=21, w=2, h=3)]
B = planta(64, 32, B_ops, B_mata, B_pred, B_res, [(25, 13), (40, 20)])

M = 24; W = 1024 + 2 * M; Himg = 70 + 512 + 60 + 512 + 150
s = Image.new('RGB', (W, Himg), (246, 244, 239)); d = ImageDraw.Draw(s)
d.text((M, 16), 'Entre-os-Rios no jogo: um bloco ou dois?', font=FB(22), fill=(30, 30, 36))
d.text((M, 46), 'Opção A: um bloco de 32 por 32 passos (a base da versão de teste 5, mais a rua do norte)', font=FB(15), fill=(30, 30, 36))
s.paste(A, (M, 70)); dA = ImageDraw.Draw(s)
ox, oy = M, 70
dA.rectangle((ox + 1 * P, oy + 10 * P, ox + 17 * P, oy + 22 * P), outline=(255, 255, 255), width=2); dA.text((ox + 1 * P + 5, oy + 22 * P - 16), 'o que se vê no ecrã de uma vez', font=FB(11), fill=(255, 255, 255))
seta(dA, ox + 4, oy + 14 * P - 18, 'SAÍDA OESTE: Porto (nevoeiro)'); seta(dA, ox + 11 * P + 4, oy + 4, 'SAÍDA NORTE: Guimarães')
tx = M + 512 + 28; y = 80
for tit, linhas in (('Cabe', ['1  A tua casa', '2  Casa do Ti Albano', '5  Laboratório, com a cerca', '7  Casa do Vasco, na outra margem', 'Praça, rua principal, ponte do Douro', 'Canteiro de erva alta', 'Saídas a norte e a oeste']),
                    ('Fica de fora', ['A margem leste do Tâmega', 'A ponte do Tâmega e a saída a leste', '4  Casa da margem', 'As vinhas em socalcos']),
                    ('Como se sente', ['Tudo a dois passos; lembra a New Bark Town.', 'O Tâmega vê-se, mas não se atravessa.', 'O regresso da Régua teria de entrar por outro lado.'])):
    dA.text((tx, y), tit, font=FB(15), fill=(160, 60, 40)); y += 24
    for l in linhas: dA.text((tx, y), l, font=FN(14), fill=(40, 40, 48)); y += 21
    y += 12
dA.text((tx, y), 'A tracejado: 3 capela e 6 cais, à espera de formas novas.', font=FN(13), fill=(90, 90, 100))
yb = 70 + 512 + 34
d.text((M, yb), 'Opção B: dois blocos lado a lado, 64 por 32 passos', font=FB(15), fill=(30, 30, 36))
s.paste(B, (M, yb + 26)); oy = yb + 26
d.line((M + 32 * P, oy, M + 32 * P, oy + 512), fill=(255, 255, 255), width=1)
for a in range(oy, oy + 512, 12): d.line((M + 32 * P, a, M + 32 * P, a + 6), fill=(11, 28, 39), width=2)
d.text((M + 32 * P + 6, oy + 512 - 18), 'fronteira entre os dois blocos (no jogo não se nota)', font=FB(11), fill=(255, 255, 255))
d.rectangle((M + 17 * P, oy + 9 * P, M + 33 * P, oy + 21 * P), outline=(255, 255, 255), width=2); d.text((M + 17 * P + 5, oy + 21 * P - 16), 'o que se vê no ecrã de uma vez', font=FB(11), fill=(255, 255, 255))
seta(d, M + 4, oy + 14 * P - 18, 'SAÍDA OESTE: Porto (nevoeiro)'); seta(d, M + 30 * P + 4, oy + 4, 'SAÍDA NORTE: Guimarães'); seta(d, M + 1024 - 4, oy + 14 * P - 18, 'SAÍDA LESTE: regresso da Régua', 'ra')
y = oy + 512 + 12
for l in ('Cabe tudo o que aprovaste na planta: a margem leste, a ponte do Tâmega, a saída a leste, a casa da margem (4) e as duas vinhas.',
          'A aldeia fica mais larga e arejada: atravessa-se em cerca de quatro ecrãs, em vez de dois.',
          'Custa-me o dobro do trabalho por localidade, e o bloco a leste deixa de ser o mapa antigo do HeartGold.',
          'A tracejado: 3 capela e 6 cais, à espera de formas novas (iguais nas duas opções).'):
    d.text((M, y), l, font=FN(14), fill=(40, 40, 48)); y += 22
s.save('/home/claude/sprites/out/Entre-os-Rios - um bloco ou dois.png'); print(s.size)
