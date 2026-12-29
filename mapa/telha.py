"""Texturas pequenas (16x16) para as formas novas: telha, janela (as duas partilham uma paleta de 16 cores), tijolo (8 cores) e porta (16 cores).
A cor 0 e transparente nestas texturas do jogo, por isso nenhuma a usa."""
from PIL import Image
def _h(a, b, s=0):
    v = (a * 73856093) ^ (b * 19349663) ^ (s * 83492791); return ((v ^ (v >> 13)) * 1274126177) & 0xFFFF
PAL_TJ = [(255, 0, 255), (204, 98, 66), (168, 72, 50), (226, 130, 94), (124, 50, 38), (240, 160, 120),          # 1-5 telha
          (170, 166, 156), (150, 146, 137), (186, 182, 172), (122, 118, 110),                                # 6-9 granito
          (40, 52, 84), (64, 84, 128), (120, 150, 190), (24, 28, 44), (98, 94, 88), (0, 0, 0)]               # 10-13 vidro, 14 junta
def telha():
    g = [[1] * 16 for _ in range(16)]
    for y in range(16):
        f = y // 4; ly = y % 4
        for x in range(16):
            lx = (x + (f % 2) * 2) % 4
            c = 1 if _h(x // 4 + f, f, 3) % 3 else 3
            if ly == 3: c = 4                      # sombra por baixo de cada fiada
            elif ly == 0: c = 3 if lx in (1, 2) else 5 if lx == 1 else c
            if lx == 0 and ly != 3: c = 2          # canal entre telhas
            g[y][x] = c
    return g
def janela():
    g = [[6 if _h(x, y, 5) % 6 else (7 if _h(x, y, 6) % 2 else 8) for x in range(16)] for y in range(16)]
    for x in range(16): g[15][x] = 14; g[7][x] = 14 if x % 8 != 3 else g[7][x]
    for y in range(2, 14):
        for x in range(4, 12):
            arco = y == 2 and x in (4, 11)
            if arco: continue
            borda = x in (4, 11) or y in (2, 13)
            g[y][x] = 9 if borda else (10 if (x + y) % 5 else 11)
    for y in range(3, 13): g[y][7] = 9; g[y][8] = 9
    for x in range(5, 11): g[7][x] = 9
    g[4][5] = 12; g[5][5] = 12; g[4][6] = 12; g[9][9] = 12
    return g
PAL_TIJ = [(255, 0, 255), (182, 88, 62), (150, 64, 46), (206, 112, 82), (214, 196, 176), (120, 50, 38), (0, 0, 0), (0, 0, 0)]
def tijolo():
    g = [[1] * 16 for _ in range(16)]
    for y in range(16):
        f = y // 4
        for x in range(16):
            lx = (x + (f % 2) * 4) % 8
            c = (1, 3, 1, 2)[_h((x + (f % 2) * 4) // 8, f, 2) % 4]
            if y % 4 == 3 or lx == 7: c = 4
            g[y][x] = c
    return g
PAL_PORTA = [(255, 0, 255), (170, 166, 156), (150, 146, 137), (186, 182, 172), (122, 118, 110), (112, 74, 44), (88, 56, 34), (136, 94, 58), (60, 40, 26), (190, 170, 110), (40, 36, 34), (98, 94, 88)] + [(0, 0, 0)] * 4
def porta():
    g = [[1 if _h(x, y, 5) % 6 else (2 if _h(x, y, 6) % 2 else 3) for x in range(16)] for y in range(16)]
    for y in range(1, 16):
        for x in range(2, 14):
            if y == 1 and x in (2, 3, 12, 13): continue
            if y == 2 and x in (2, 13): continue
            aro = x in (2, 13) or (y == 1) or (y == 2 and x in (3, 12))
            g[y][x] = 4 if aro else (5 if (x % 3) else 6)
    for y in range(3, 16): g[y][7] = 8; g[y][8] = 7
    for x in range(3, 13): g[6][x] = 8; g[11][x] = 8
    g[9][6] = 9; g[9][9] = 9; g[15] = [11] * 2 + g[15][2:14] + [11] * 2
    return g
PAL_FRANJA = [(255, 0, 255), (214, 188, 132), (198, 170, 114), (226, 204, 154)]
def franja():
    """remate da terra batida: a terra entra pela erva vizinha com um recorte irregular (o lado de cima encosta a terra). 4 cores; a 0 e transparente."""
    g = [[0] * 16 for _ in range(16)]
    for x in range(16):
        fundo = 3 + (_h(x // 2, 0, 17) % 3) + (1 if _h(x, 1, 19) % 4 == 0 else 0)
        for y in range(fundo):
            g[y][x] = 2 if y >= fundo - 1 else (3 if _h(x, y, 23) % 9 == 0 else 1)
        if _h(x, 7, 29) % 5 == 0: g[min(15, fundo + 1)][x] = 2        # graos soltos
    return g
if __name__ == '__main__':
    o = Image.new('RGB', (4 * 36, 32), 'white')
    for k, (f, pal) in enumerate(((telha, PAL_TJ), (janela, PAL_TJ), (tijolo, PAL_TIJ), (porta, PAL_PORTA))):
        g = f(); assert all(v != 0 for r in g for v in r), f.__name__; im = Image.new('RGB', (32, 32))
        for y in range(32):
            for x in range(32): im.putpixel((x, y), pal[g[y % 16][x % 16]])
        o.paste(im, (k * 36, 0))
    o.resize((1152, 256), Image.NEAREST).save('telha.png')

PAL_OL = [(255, 0, 255), (118, 136, 100), (86, 104, 76), (160, 172, 132), (60, 74, 56), (232, 228, 214), (84, 70, 58), (156, 144, 126)]
def oliva_letreiro():
    """16x16: linhas 0-7 = folhagem de oliveira (verde-acinzentado); linhas 8-15 = faixa de cal com letras gravadas (inscricao da muralha)."""
    g = [[1] * 16 for _ in range(16)]
    for y in range(6):
        for x in range(16):
            r = _h(x, y, 11) % 10
            g[y][x] = 3 if r < 2 else 2 if r < 5 else 4 if r == 5 and y > 3 else 1
    for y in (6, 7):                      # casca da oliveira: cinzento-acastanhado, com veios ao alto
        for x in range(16): g[y][x] = 6 if (x % 4 == 0 or _h(x, y, 13) % 7 == 0) else 7
    letras = ['## # ###  # ## #', '# ## # # ## #  #', '## # ## # # ## #', '# ## #  ## # # #']
    for y in range(8, 16):
        for x in range(16):
            if y in (8, 15): g[y][x] = 7
            elif 10 <= y <= 13 and letras[y - 10][x] == '#': g[y][x] = 6
            else: g[y][x] = 5
    return g
