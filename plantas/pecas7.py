"""Edificios, figuras e chaos novos das plantas do Ato 2 (esquema; no jogo serao desenhados no estilo do HeartGold)."""
import desenho2 as D
S = D.S; T1, T2 = (206, 92, 62), (176, 70, 48); ESC = (60, 56, 60); PED = (172, 166, 156)
D.C.update(salina=(206, 226, 234), gelo=(176, 222, 246), neve=(238, 244, 250)); D.RUA = D.RUA + ('gelo',)
def cx_(p): X, Y = p['x'] * S, p['y'] * S; w, h = p['w'] * S, p['h'] * S; return X, Y, w, h, X + w, Y + h, X + w // 2
def porta(d, x, Y1, l=24, a=34, c=(96, 62, 36)): d.rectangle([x - l // 2, Y1 - a, x + l // 2, Y1], fill=c, outline=(50, 34, 22))
def jan(d, xs, y, c=(74, 90, 130), l=12, a=16): [d.rectangle([x - l // 2, y, x + l // 2, y + a], fill=c, outline=(60, 60, 70)) for x in xs]
def tri(d, a, b, y0, y1, c=T1, o=T2): d.polygon([(a, y1), ((a + b) / 2, y0), (b, y1)], fill=c, outline=o)
def ameias(d, a0, a1, y, c=(184, 176, 160)): [d.rectangle([a, y - 11, a + 10, y], fill=c, outline=(110, 104, 94)) for a in range(int(a0), int(a1) - 8, 19)]
def telha(d, X, X1, y0, y1, c1=T1, c2=T2):
    d.rectangle([X, y0, X1 - 1, y1], fill=c1); [d.line([X, y, X1 - 1, y], fill=c2) for y in range(int(y0), int(y1), 7)]
def pedracap(d, p):
    X, Y, w, h, X1, Y1, cx = cx_(p); d.polygon([(X - 8, Y1 + 6), (X + 2, Y + 74), (X + 34, Y + 56), (X1 - 28, Y + 60), (X1 + 8, Y1 + 6)], fill=(120, 112, 104), outline=(70, 64, 60))
    d.polygon([(X + 16, Y + 40), (X1 - 16, Y + 40), (X1 - 10, Y1 - 22), (X + 10, Y1 - 22)], fill=(250, 248, 240), outline=(120, 116, 110)); [d.line([a, Y + 40, a, Y1 - 22], fill=(196, 190, 180), width=3) for a in (cx - 18, cx + 18)]; tri(d, X + 6, X1 - 6, Y - 4, Y + 44); d.rectangle([cx - 2, Y - 22, cx + 2, Y - 2], fill=PED)
    porta(d, cx, Y1 - 22, 18, 28); d.polygon([(cx - 14, Y1), (cx - 9, Y1 - 22), (cx + 9, Y1 - 22), (cx + 14, Y1)], fill=(200, 194, 184), outline=(110, 104, 98))
def palheiro(cor):
    def f(d, p):
        X, Y, w, h, X1, Y1, cx = cx_(p); d.polygon([(X + 4, Y1), (X + 4, Y + 46), (cx, Y - 4), (X1 - 4, Y + 46), (X1 - 4, Y1)], fill=(250, 250, 246), outline=(90, 90, 100))
        for a in range(X + 10, X1 - 10, 16): k = Y + 46 - (min(a + 4 - X, X1 - a - 4)) * 50 / (w / 2) + 6; d.rectangle([a, k, a + 7, Y1], fill=cor)
        d.line([X, Y + 48, cx, Y - 6, X1, Y + 48], fill=(120, 60, 46), width=6); jan(d, [cx], Y + 34); jan(d, [X + 26, X1 - 26], Y + 72); porta(d, cx, Y1, 20, 32, (250, 246, 236))
    return f
def farolbarra(d, p):
    X, Y, w, h, X1, Y1, cx = cx_(p); d.rectangle([X + 4, Y1 - 44, X1 - 4, Y1], fill=(250, 248, 240), outline=(110, 106, 100), width=2); telha(d, X + 4, X1 - 4, Y1 - 58, Y1 - 42)
    for k in range(6): y = Y1 - 40 - (k + 1) * 34; e = 24 - k * 2; d.rectangle([cx - e, y, cx + e, y + 34], fill=(206, 52, 46) if k % 2 else (250, 248, 242), outline=(120, 40, 36))
    d.rectangle([cx - 16, Y1 - 268, cx + 16, Y1 - 244], fill=(255, 236, 140), outline=(90, 40, 36), width=2); tri(d, cx - 18, cx + 18, Y1 - 288, Y1 - 268, (206, 52, 46), (120, 40, 36)); porta(d, cx, Y1, 20, 30)
def estaleiro(d, p):
    X, Y, w, h, X1, Y1, cx = cx_(p); d.rectangle([X, Y + 70, X1, Y1], fill=(196, 146, 92), outline=(96, 64, 36), width=3); [d.line([X, y, X1, y], fill=(150, 106, 62), width=2) for y in range(Y + 82, Y1, 12)]
    d.polygon([(X - 8, Y + 78), (X + 40, Y + 6), (X1 - 40, Y + 6), (X1 + 8, Y + 78)], fill=(60, 130, 190), outline=(30, 74, 118)); [d.line([X + k, Y + 76, X + 40 + (k + 8) * (w - 80) / (w + 16), Y + 8], fill=(44, 104, 160), width=2) for k in range(10, w, 26)]
    d.polygon([(cx - 90, Y + 34), (cx - 70, Y + 58), (cx + 70, Y + 58), (cx + 96, Y + 22), (cx + 80, Y + 40), (cx - 76, Y + 42)], fill=(250, 206, 60), outline=(120, 40, 30), width=2); d.line([cx - 66, Y + 50, cx + 76, Y + 50], fill=(206, 52, 46), width=4); jan(d, [X + 40, X + 80, X1 - 80, X1 - 40], Y + 104, (150, 210, 240), 20, 26); d.rectangle([cx - 34, Y1 - 56, cx + 34, Y1], fill=(120, 80, 46), outline=(70, 44, 24), width=2); porta(d, cx, Y1, 32, 40, (40, 90, 140))
def artenova(d, p):
    X, Y, w, h, X1, Y1, cx = cx_(p); d.rectangle([X + 2, Y + 18, X1 - 2, Y1], fill=(238, 214, 196), outline=(130, 104, 90), width=2); d.pieslice([cx - w * .36, Y - 14, cx + w * .36, Y + 60], 180, 360, fill=(246, 230, 214), outline=(130, 104, 90), width=2)
    for y in (Y + 32, Y + 78):
        for a in (X + w * .2, X1 - w * .2): d.rectangle([a - 10, y + 6, a + 10, y + 32], fill=(96, 150, 160), outline=(110, 84, 70)); d.pieslice([a - 10, y - 4, a + 10, y + 16], 180, 360, fill=(96, 150, 160), outline=(110, 84, 70))
    d.ellipse([cx - 15, Y + 24, cx + 15, Y + 58], fill=(96, 150, 160), outline=(110, 84, 70), width=2); d.line([cx - 24, Y + 68, cx + 24, Y + 68], fill=(70, 120, 90), width=5); porta(d, cx, Y1, 24, 40, (70, 110, 90)); d.rectangle([X + 2, Y + 64, X1 - 2, Y + 70], fill=(110, 170, 160))
def feira(d, p):
    X, Y, w, h, X1, Y1, cx = cx_(p); c = (190, 178, 156); D.tijolo(d, X, Y1 - 80, X1, Y1, (176, 166, 146)); ameias(d, X, X1, Y1 - 80); D.tijolo(d, X + 50, Y + 40, X1 - 50, Y1 - 20, c); ameias(d, X + 50, X1 - 50, Y + 40, c)
    for a in (X + 36, X + 112, X1 - 146, X1 - 70): D.tijolo(d, a, Y + 26, a + 34, Y1 - 70, (200, 188, 166)); d.polygon([(a - 4, Y + 28), (a + 17, Y - 34), (a + 38, Y + 28)], fill=(196, 160, 120), outline=(110, 84, 58))
    jan(d, [cx - 40, cx, cx + 40], Y + 70, ESC, 8, 24); d.pieslice([cx - 20, Y1 - 64, cx + 20, Y1 - 24], 180, 360, fill=ESC); porta(d, cx, Y1, 40, 44, ESC)
def misericordia(d, p):
    X, Y, w, h, X1, Y1, cx = cx_(p); d.rectangle([X + 6, Y + 44, X1 - 6, Y1], fill=(250, 248, 242), outline=(130, 124, 116), width=2); d.polygon([(X + 44, Y + 46), (cx - 30, Y + 18), (cx, Y + 4), (cx + 30, Y + 18), (X1 - 44, Y + 46)], fill=(250, 248, 242), outline=(130, 124, 116))
    for a in (X, X1 - 44): d.rectangle([a, Y + 6, a + 44, Y1], fill=(250, 248, 242), outline=PED, width=4); d.pieslice([a, Y - 22, a + 44, Y + 34], 180, 360, fill=PED, outline=(110, 104, 96)); d.rectangle([a + 14, Y + 34, a + 30, Y + 62], fill=ESC)
    jan(d, [cx], Y + 40, l=20, a=30); jan(d, [cx - 42, cx + 42], Y + 84); d.rectangle([cx - 24, Y1 - 60, cx + 24, Y1], fill=PED, outline=(110, 104, 96)); porta(d, cx, Y1, 28, 46)
def viriato_(d, a, b): d.ellipse([a - 20, b - 4, a + 44, b + 34], fill=(150, 146, 140), outline=(90, 86, 82), width=2); d.rectangle([a + 4, b - 30, a + 20, b + 8], fill=(70, 96, 84), outline=(40, 56, 48)); d.ellipse([a + 4, b - 46, a + 20, b - 28], fill=(70, 96, 84), outline=(40, 56, 48)); d.line([a + 26, b - 54, a + 26, b + 8], fill=(60, 80, 70), width=3); d.ellipse([a - 10, b - 26, a + 8, b - 4], fill=(96, 124, 108), outline=(40, 56, 48), width=2)
def segotica(d, p):
    X, Y, w, h, X1, Y1, cx = cx_(p); c = (142, 140, 142); D.tijolo(d, X, Y + 60, X1, Y1, c); D.tijolo(d, cx - 60, Y + 20, cx + 60, Y1, (156, 154, 154)); [d.polygon([(a, Y + e), (a + 7, Y + e - 26), (a + 14, Y + e)], fill=(176, 174, 174), outline=(96, 94, 96)) for a, e in [(X + k, 60) for k in (4, 40, 76)] + [(X1 - k - 14, 60) for k in (4, 40, 76)] + [(cx + k, 20) for k in (-60, -26, 12, 46)]]
    for a in (X, X1 - 46): D.tijolo(d, a, Y + 6, a + 46, Y1, (164, 162, 162)); ameias(d, a, a + 48, Y + 6, (180, 178, 178)); d.rectangle([a + 16, Y + 34, a + 30, Y + 66], fill=ESC); d.pieslice([a + 16, Y + 26, a + 30, Y + 42], 180, 360, fill=ESC)
    d.ellipse([cx - 22, Y + 56, cx + 22, Y + 100], fill=(96, 120, 190), outline=(96, 94, 96), width=4); [d.line([a, Y + 90, a + 0, Y1 - 40], fill=(110, 108, 110), width=4) for a in (X + 70, X1 - 70)]; d.polygon([(cx - 26, Y1), (cx - 26, Y1 - 40), (cx, Y1 - 74), (cx + 26, Y1 - 40), (cx + 26, Y1)], fill=(120, 118, 120), outline=(80, 78, 80)); porta(d, cx, Y1, 30, 44)
def gelo(d, p):
    X, Y, w, h, X1, Y1, cx = cx_(p); D.tijolo(d, X, Y + 74, X1, Y1, (150, 148, 150)); d.polygon([(X - 6, Y + 84), (X + 34, Y + 10), (X1 - 34, Y + 10), (X1 + 6, Y + 84)], fill=(196, 230, 250), outline=(90, 140, 180)); [d.line([X + k, Y + 80, X + 34 + k * (w - 68) / w, Y + 12], fill=(236, 248, 255), width=4) for k in range(14, w, 30)]
    [d.polygon([(a, Y + 82), (a + 5, Y + 104 + 8 * (k % 3)), (a + 10, Y + 82)], fill=(220, 242, 255), outline=(120, 170, 206)) for k, a in enumerate(range(X + 4, X1 - 8, 15))]; jan(d, [X + 44, X + 92, X1 - 92, X1 - 44], Y + 122, (150, 210, 244), 20, 24)
    d.polygon([(cx, Y + 14), (cx + 18, Y + 44), (cx, Y + 74), (cx - 18, Y + 44)], fill=(120, 190, 236), outline=(60, 110, 160), width=2); d.rectangle([cx - 32, Y1 - 54, cx + 32, Y1], fill=(120, 90, 66), outline=(70, 50, 36), width=2); porta(d, cx, Y1, 30, 40, (84, 150, 200))
def radar(d, p):
    X, Y, w, h, X1, Y1, cx = cx_(p); D.tijolo(d, X + 60, Y + 100, X1 - 60, Y1, (160, 156, 154))
    for a in (X + 4, X1 - 82): d.rectangle([a + 8, Y + 90, a + 70, Y1], fill=(206, 206, 210), outline=(120, 120, 128), width=2); d.ellipse([a, Y + 18, a + 78, Y + 100], fill=(246, 248, 252), outline=(150, 156, 170), width=3); [d.arc([a + k, Y + 18, a + 78 - k, Y + 100], 0, 360, fill=(196, 202, 214), width=2) for k in (18, 32)]
    D.tijolo(d, cx - 24, Y + 10, cx + 24, Y1, (178, 172, 168)); ameias(d, cx - 24, cx + 28, Y + 10); jan(d, [cx], Y + 50, ESC); porta(d, cx, Y1)
def chale(d, p):
    X, Y, w, h, X1, Y1, cx = cx_(p); d.rectangle([X + 8, Y + 50, X1 - 8, Y1], fill=(170, 116, 72), outline=(90, 58, 34), width=2); [d.line([X + 8, y, X1 - 8, y], fill=(130, 86, 52), width=2) for y in range(Y + 60, Y1, 10)]; d.polygon([(X - 6, Y + 66), (cx, Y - 10), (X1 + 6, Y + 66)], fill=(244, 248, 252), outline=(150, 160, 176), width=2); jan(d, [X + 36, X1 - 36], Y + 88, (255, 220, 120), 20, 20); porta(d, cx, Y1)
def piodao(d, p):
    X, Y, w, h, X1, Y1, cx = cx_(p); B = (252, 252, 250); d.rectangle([X + 18, Y + 50, X1 - 18, Y1], fill=B, outline=(150, 160, 180)); tri(d, X + 18, X1 - 18, Y + 16, Y + 52, B, (150, 160, 180))
    for a in (X + 2, X + 34, X1 - 58, X1 - 26): d.rounded_rectangle([a, Y + 44, a + 24, Y1], 10, fill=B, outline=(120, 140, 180), width=2); d.polygon([(a, Y + 48), (a + 12, Y + 14), (a + 24, Y + 48)], fill=(80, 120, 190), outline=(50, 80, 140))
    jan(d, [cx], Y + 58, (80, 120, 190), 14, 20); porta(d, cx, Y1, 22, 36, (70, 110, 180))
def universidade(d, p):
    X, Y, w, h, X1, Y1, cx = cx_(p); d.rectangle([X, Y + 86, X1, Y1], fill=(244, 236, 214), outline=(130, 120, 100), width=2); telha(d, X, X1, Y + 62, Y + 90); jan(d, [X + 20 + k * 30 for k in range(12) if abs(X + 20 + k * 30 - cx) > 50], Y + 106); jan(d, [X + 20 + k * 30 for k in range(12) if abs(X + 20 + k * 30 - cx) > 60], Y + 160, l=14, a=26)
    a = X1 - 82; D.tijolo(d, a, Y - 60, a + 56, Y1, (232, 222, 198)); d.rectangle([a - 4, Y - 66, a + 60, Y - 56], fill=(206, 196, 172), outline=(120, 110, 92)); d.ellipse([a + 10, Y + 6, a + 46, Y + 42], fill='white', outline=(70, 66, 60), width=3); d.line([a + 28, Y + 24, a + 28, Y + 12], fill=(40, 40, 40), width=2); d.line([a + 28, Y + 24, a + 37, Y + 28], fill=(40, 40, 40), width=2); [d.rectangle([a + k, Y - 44, a + k + 14, Y - 14], fill=ESC) for k in (10, 32)]
    d.rectangle([cx - 44, Y + 76, cx + 44, Y1], fill=(226, 214, 186), outline=(130, 120, 100), width=2); tri(d, cx - 48, cx + 48, Y + 46, Y + 78, (226, 214, 186), (130, 120, 100)); [d.rectangle([cx + k, Y + 100, cx + k + 7, Y1], fill=(250, 244, 226), outline=(150, 140, 118)) for k in (-40, -24, 18, 34)]; porta(d, cx, Y1, 30, 50)
def joanina(d, p):
    X, Y, w, h, X1, Y1, cx = cx_(p); d.rectangle([X + 2, Y + 40, X1 - 2, Y1], fill=(240, 230, 204), outline=(130, 120, 100), width=2); telha(d, X + 2, X1 - 2, Y + 16, Y + 42); jan(d, [X + 30, X1 - 30], Y + 60, (74, 90, 130), 18, 44); d.rectangle([cx - 28, Y + 66, cx + 28, Y1], fill=(214, 200, 168), outline=(120, 108, 86), width=2); d.ellipse([cx - 16, Y + 34, cx + 16, Y + 66], fill=(236, 196, 80), outline=(140, 104, 30), width=2); [d.rectangle([cx + k, Y + 84, cx + k + 7, Y1], fill=(248, 240, 220), outline=(150, 138, 110)) for k in (-25, 18)]; porta(d, cx, Y1, 26, 56, (60, 110, 80))
def sevelha(d, p):
    X, Y, w, h, X1, Y1, cx = cx_(p); c = (222, 206, 166); D.tijolo(d, X, Y + 40, X1, Y1, c); ameias(d, X, X1, Y + 40, (232, 218, 180)); D.tijolo(d, cx - 44, Y + 10, cx + 44, Y1, (232, 216, 178)); ameias(d, cx - 44, cx + 46, Y + 10, (240, 226, 190)); d.rectangle([cx - 18, Y + 34, cx + 18, Y + 82], fill=(110, 96, 74)); d.pieslice([cx - 18, Y + 18, cx + 18, Y + 52], 180, 360, fill=(110, 96, 74)); jan(d, [X + 28, X1 - 28], Y + 76, ESC, 8, 34); d.pieslice([cx - 26, Y1 - 72, cx + 26, Y1 - 20], 180, 360, fill=(150, 132, 100)); porta(d, cx, Y1, 32, 46)
def santacruz(d, p):
    X, Y, w, h, X1, Y1, cx = cx_(p); d.rectangle([X + 10, Y + 40, X1 - 10, Y1], fill=(238, 224, 190), outline=(130, 116, 90), width=2)
    for a in (X, X1 - 40): d.rectangle([a, Y + 24, a + 40, Y1], fill=(228, 212, 174), outline=(130, 116, 90), width=2); d.polygon([(a - 2, Y + 24), (a + 20, Y - 20), (a + 42, Y + 24)], fill=(214, 196, 156), outline=(130, 116, 90))
    [d.polygon([(a, Y + 42), (a + 6, Y + 16), (a + 12, Y + 42)], fill=(228, 212, 174), outline=(130, 116, 90)) for a in range(X + 48, X1 - 54, 22)]; d.rectangle([cx - 38, Y1 - 124, cx + 38, Y1], fill=(210, 190, 148), outline=(120, 104, 76), width=2); d.pieslice([cx - 38, Y1 - 160, cx + 38, Y1 - 88], 180, 360, fill=(210, 190, 148), outline=(120, 104, 76), width=2); jan(d, [cx], Y1 - 112, l=26, a=36); [d.rectangle([cx + k, Y1 - 54, cx + k + 8, Y1 - 28], fill=(240, 228, 200)) for k in (-32, 24)]; porta(d, cx, Y1, 30, 48)
def exame(d, p):
    X, Y, w, h, X1, Y1, cx = cx_(p); d.rectangle([X, Y + 60, X1, Y1], fill=(236, 228, 238), outline=(110, 90, 130), width=3); telha(d, X, X1, Y + 44, Y + 64, (120, 84, 156), (92, 60, 128)); d.pieslice([cx - 62, Y - 16, cx + 62, Y + 104], 180, 360, fill=(150, 112, 190), outline=(84, 56, 120), width=3); d.ellipse([cx - 18, Y + 6, cx + 18, Y + 30], fill=(250, 246, 255), outline=(84, 56, 120), width=2); d.ellipse([cx - 7, Y + 10, cx + 7, Y + 26], fill=(206, 70, 150))
    [d.rectangle([a, Y + 64, a + 9, Y1], fill=(250, 246, 252), outline=(150, 134, 164)) for a in range(X + 10, X1 - 12, 29) if abs(a + 4 - cx) > 30]; d.rectangle([cx - 34, Y1 - 70, cx + 34, Y1], fill=(214, 200, 226), outline=(110, 90, 130), width=2); porta(d, cx, Y1, 32, 48, (92, 60, 128))
def pequenitos(d, p):
    X, Y, w, h, X1, Y1, cx = cx_(p); d.rectangle([X, Y + 20, X1, Y1], fill=(150, 206, 130), outline=(90, 140, 80), width=2)
    for k, (i, j, c) in enumerate(((8, 32, (250, 248, 240)), (62, 28, (186, 180, 170)), (118, 34, (246, 226, 180)), (166, 30, (250, 248, 240)), (12, 98, (96, 140, 206)), (160, 98, (250, 248, 240)))): d.rectangle([X + i, Y + j + 16, X + i + 40, Y + j + 44], fill=c, outline=(110, 104, 96)); tri(d, X + i - 3, X + i + 43, Y + j - 2, Y + j + 18); d.rectangle([X + i + 15, Y + j + 28, X + i + 25, Y + j + 44], fill=(96, 62, 36))
    d.rectangle([X, Y1 - 26, X1, Y1], fill=(250, 246, 236), outline=(120, 112, 100), width=2); d.rectangle([cx - 30, Y1 - 58, cx + 30, Y1], fill=(206, 92, 62), outline=(120, 50, 34), width=2); porta(d, cx, Y1, 28, 40, (60, 110, 80))
D.EXTRA_P = dict(pedracap=pedracap, palheiro=palheiro((206, 60, 56)), palheiro2=palheiro((50, 110, 200)), palheiro3=palheiro((60, 150, 90)), farolbarra=farolbarra, estaleiro=estaleiro, artenova=artenova, feira=feira, misericordia=misericordia, segotica=segotica, gelo=gelo, radar=radar, chale=chale, piodao=piodao, universidade=universidade, joanina=joanina, sevelha=sevelha, santacruz=santacruz, exame=exame, pequenitos=pequenitos)
def moliceiro(d, a, b): d.polygon([(a - 44, b - 14), (a - 30, b + 20), (a + 56, b + 20), (a + 72, b - 22), (a + 58, b + 2), (a - 24, b + 4)], fill=(40, 40, 44), outline=(20, 20, 24)); d.polygon([(a - 44, b - 14), (a - 34, b + 10), (a - 22, b + 6)], fill=(250, 206, 60)); d.polygon([(a + 72, b - 22), (a + 56, b + 10), (a + 48, b + 4)], fill=(206, 52, 46)); d.line([a - 26, b + 11, a + 52, b + 11], fill=(250, 206, 60), width=4); [d.ellipse([a + k, b - 8, a + k + 12, b + 4], fill=c) for k, c in ((-8, (206, 52, 46)), (12, (60, 130, 200)), (32, (250, 250, 246)))]
def sal(d, a, b): d.polygon([(a - 14, b + 20), (a + 12, b - 20), (a + 38, b + 20)], fill=(255, 255, 255), outline=(150, 170, 190), width=2); d.polygon([(a + 12, b - 20), (a + 38, b + 20), (a + 14, b + 20)], fill=(222, 232, 240))
def barco(d, a, b): d.polygon([(a - 22, b), (a - 12, b + 20), (a + 36, b + 20), (a + 48, b - 4)], fill=(230, 80, 60), outline=(110, 30, 24)); d.line([a - 18, b + 8, a + 42, b + 6], fill=(250, 250, 246), width=4)
def boia(d, a, b): d.ellipse([a, b, a + 22, b + 20], fill=(230, 70, 50), outline=(110, 30, 24), width=2)
def roda(d, a, b):
    import math
    x, y = a + 12, b - 74; d.polygon([(x - 34, b + 26), (x, y), (x + 34, b + 26)], outline=(90, 96, 120), width=5); d.ellipse([x - 74, y - 74, x + 74, y + 74], outline=(230, 90, 120), width=6); d.ellipse([x - 60, y - 60, x + 60, y + 60], outline=(250, 200, 80), width=3)
    for k in range(10): t = math.radians(36 * k); u, v = x + 74 * math.cos(t), y + 74 * math.sin(t); d.line([x, y, u, v], fill=(120, 126, 150), width=2); d.rounded_rectangle([u - 9, v - 6, u + 9, v + 11], 3, fill=((230, 70, 70), (60, 130, 210), (250, 200, 60), (80, 170, 100), (170, 90, 190))[k % 5], outline=(60, 60, 70))
def barraca(d, a, b): d.rectangle([a - 18, b, a + 42, b + 24], fill=(250, 244, 230), outline=(110, 100, 90)); [d.polygon([(a - 24 + k * 12, b + 4), (a - 16 + k * 10, b - 22), (a - 6 + k * 10, b - 22), (a - 12 + k * 12, b + 4)], fill=(214, 60, 60) if k % 2 else (252, 250, 244)) for k in range(6)]
def moinho(d, a, b):
    d.polygon([(a - 8, b + 24), (a - 2, b - 26), (a + 26, b - 26), (a + 32, b + 24)], fill=(250, 248, 242), outline=(120, 116, 108), width=2); tri(d, a - 6, a + 30, b - 50, b - 24, (90, 84, 90), (50, 46, 52)); [d.polygon([(a + 12, b - 28), (a + 12 + i, b - 28 + j), (a + 12 + i - j * .35, b - 28 + j + i * .35)], fill=(252, 246, 226), outline=(120, 96, 70)) for i, j in ((34, -12), (-34, 12), (12, 34), (-12, -34))]; d.rectangle([a + 6, b + 4, a + 18, b + 24], fill=(96, 62, 36))
def ovelha(d, a, b): [d.rectangle([a + k, b + 10, a + k + 4, b + 22], fill=(60, 54, 54)) for k in (0, 16)]; d.ellipse([a - 8, b - 8, a + 26, b + 14], fill=(250, 248, 240), outline=(150, 146, 140), width=2); d.ellipse([a + 18, b - 10, a + 34, b + 6], fill=(74, 66, 66))
def barroco(d, a, b): d.ellipse([a - 18, b - 8, a + 40, b + 24], fill=(146, 144, 144), outline=(86, 84, 86), width=2); d.ellipse([a - 8, b - 34, a + 34, b + 4], fill=(170, 168, 166), outline=(86, 84, 86), width=2); d.arc([a, b - 28, a + 20, b - 8], 180, 280, fill=(204, 202, 200), width=3)
def boneco(d, a, b): d.ellipse([a - 4, b, a + 28, b + 26], fill='white', outline=(140, 156, 180), width=2); d.ellipse([a + 2, b - 20, a + 22, b + 2], fill='white', outline=(140, 156, 180), width=2); d.polygon([(a + 12, b - 10), (a + 26, b - 7), (a + 12, b - 5)], fill=(240, 140, 50))
def boaestrela(d, a, b): d.polygon([(a - 34, b + 24), (a - 26, b - 50), (a + 6, b - 78), (a + 44, b - 54), (a + 58, b + 24)], fill=(150, 146, 146), outline=(84, 82, 84), width=2); d.polygon([(a - 6, b + 10), (a + 4, b - 34), (a + 20, b - 34), (a + 30, b + 10)], fill=(190, 186, 184), outline=(110, 106, 108)); d.ellipse([a + 3, b - 52, a + 21, b - 32], fill=(190, 186, 184), outline=(110, 106, 108)); d.rectangle([a - 8, b + 10, a + 34, b + 22], fill=(206, 200, 196), outline=(110, 106, 108))
def livraria(d, a, b): [d.polygon([(a - 10 + k * 18, b + 20), (a - 4 + k * 18, b - 66 - 14 * (k % 3)), (a + 8 + k * 18, b - 60 - 14 * (k % 3)), (a + 6 + k * 18, b + 20)], fill=((176, 146, 110), (150, 120, 90), (196, 168, 130))[k % 3], outline=(92, 70, 50), width=2) for k in range(6)]
D.EXTRA_F = dict(moliceiro=moliceiro, sal=sal, barco=barco, boia=boia, roda=roda, barraca=barraca, moinho=moinho, ovelha=ovelha, barroco=barroco, boneco=boneco, boaestrela=boaestrela, livraria=livraria, viriato=viriato_)
def chao(d, a, b, x, y, estilo):
    if estilo == 'ondas': d.rectangle([a, b, a + S - 1, b + S - 1], fill=(244, 242, 236)); [d.arc([a - 6 + k * 12, b + 4 + j, a + 6 + k * 12, b + 14 + j], 180 * (k % 2), 180 * (k % 2) + 180, fill=(52, 92, 150), width=3) for k in (0, 1, 2) for j in (0,)]
    elif estilo == 'lajes': d.rectangle([a, b, a + S - 1, b + S - 1], fill=(214, 200, 176)); d.line([a, b, a + S, b], fill=(168, 152, 126), width=2); d.line([a + (12 if y % 2 else 0), b, a + (12 if y % 2 else 0), b + S], fill=(168, 152, 126), width=2)
    elif estilo == 'granito': d.rectangle([a, b, a + S - 1, b + S - 1], fill=(158, 158, 166)); [d.rounded_rectangle([a + i, b + j, a + i + 10, b + j + 10], 3, fill=c, outline=(122, 122, 132)) for i, j, c in ((1, 1, (176, 176, 184)), (13, 1, (146, 146, 156)), (1, 13, (150, 150, 160)), (13, 13, (180, 180, 188)))]
    elif estilo == 'calcario': d.rectangle([a, b, a + S - 1, b + S - 1], fill=(248, 236, 204)); (d.line([a, b + 23, a + 23, b], fill=(186, 86, 66), width=3), d.line([a, b, a + 23, b + 23], fill=(226, 208, 166), width=2)) if (x + y) % 2 else d.rectangle([a + 8, b + 8, a + 15, b + 15], fill=(226, 208, 166))
D.EXTRA_CHAO = chao

def cristal_(d, a, b): d.polygon([(a + 2, b + 22), (a + 4, b + 4), (a + 11, b - 12), (a + 19, b + 2), (a + 22, b + 22)], fill=(120, 176, 220), outline=(50, 96, 150), width=2); d.polygon([(a + 7, b + 18), (a + 8, b + 4), (a + 12, b - 6), (a + 12, b + 18)], fill=(216, 240, 255))
D.EXTRA_F['cristal_'] = cristal_
def bocas(d, P):
    for (x, y) in getattr(P, 'BOCAS', []): a, b = x * S, y * S; d.pieslice([a - 8, b - 44, a + 2 * S + 8, b + 40], 180, 360, fill=(110, 104, 112), outline=(70, 66, 74), width=3); d.pieslice([a + 4, b - 30, a + 2 * S - 4, b + 34], 180, 360, fill=(30, 34, 54)); d.rectangle([a + 4, b, a + 2 * S - 4, b + S], fill=(30, 34, 54)); [d.polygon([(a + k, b - 26 + abs(k - 23) // 2), (a + k + 4, b - 8), (a + k + 8, b - 26 + abs(k - 23) // 2)], fill=(200, 232, 250)) for k in (12, 20, 28)]
