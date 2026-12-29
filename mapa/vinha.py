"""Vinha em socalco: filas de videiras sobre terra. Vai para a textura 'slope' (32x32, opaca, 16 cores proprias), que so alguns mapas
antigos e distantes usam. NAO usar: sea_rock (o jogo anima-a e troca-lhe a imagem) nem tree01gs (e a arvore solta da floresta de enchimento
que rodeia quase todos os mapas)."""
from PIL import Image
PAL = [(150, 118, 80), (132, 100, 66), (170, 138, 96), (112, 84, 56),            # 0-3 terra: base, escura, clara, sombra
       (36, 84, 40), (52, 116, 48), (76, 148, 60), (108, 176, 72), (148, 204, 96),  # 4-8 folhagem do escuro ao claro
       (196, 168, 120), (120, 92, 60),                                            # 9-10 estaca clara e escura
       (104, 64, 136), (148, 104, 176),                                           # 11-12 uvas
       (24, 56, 32), (0, 0, 0), (0, 0, 0)]                                        # 13 contorno da folhagem
def _h(a, b, s=0):
    v = (a * 73856093) ^ (b * 19349663) ^ (s * 83492791); return ((v ^ (v >> 13)) * 1274126177) & 0xFFFF
def textura():
    g = [[0] * 32 for _ in range(32)]
    for y in range(32):                                       # terra com graos
        for x in range(32):
            k = _h(x, y, 1) % 17; g[y][x] = 1 if k < 3 else (2 if k == 3 else 0)
    for fila in range(2):                                     # uma fila de videiras por mosaico
        y0 = fila * 16
        for x in range(32):
            g[y0 + 12][x] = 3; g[y0 + 13][x] = 1 if _h(x, fila, 2) % 2 else 3     # sombra da fila no chao
        for x in range(3, 32, 8):                             # estacas
            for dy in (10, 11, 12): g[y0 + dy][x] = 9
            g[y0 + 12][x] = 10
        for c in range(4):                                    # quatro cepas por fila
            cx = c * 8 + 4 + (fila * 4) % 8; alto = 8; meio = 4
            for dy in range(alto + 1):
                yy = y0 + 2 + dy
                rr = meio if 1 <= dy < alto else meio - 1
                for dx in range(-rr, rr + 1):
                    x = (cx + dx) % 32
                    luz = 8 - (dy + 1) // 2 - (1 if dx > 1 else 0) + (1 if dx < -2 else 0) + (_h(x, yy, 4) % 3 == 0)
                    g[yy][x] = max(5, min(8, luz))
                    if dy == alto or (abs(dx) == rr and dy > 4): g[yy][x] = 4
                    elif abs(dx) == rr and dy <= 1: g[yy][x] = 6
                g[y0 + 2 + alto + 1][(cx - 1) % 32] = 13; g[y0 + 2 + alto + 1][cx % 32] = 13; g[y0 + 2 + alto + 1][(cx + 1) % 32] = 13
            for k in range(2):                                # cachos
                if _h(c, fila, 20 + k) % 2 == 0:
                    x = (cx - 2 + 3 * k) % 32; yy = y0 + 7 + _h(c, fila, 40 + k) % 2
                    g[yy][x] = 11; g[yy + 1][x] = 11; g[yy][(x + 1) % 32] = 12
    return g
if __name__ == '__main__':
    g = textura(); im = Image.new('RGB', (96, 96))
    for y in range(96):
        for x in range(96): im.putpixel((x, y), (104, 184, 88) if (x < 16 or y < 16) else PAL[g[y % 32][x % 32]])
    im.resize((480, 480), Image.NEAREST).save('vinha.png'); print(sorted(set(v for r in g for v in r)))
