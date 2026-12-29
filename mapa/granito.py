"""Texturas desenhadas a mao para Guimaraes: terra batida (vai para 'cliff01gs'), face de muro de granito ('wall01_g') e topo de muro ('wall01_d').
Todas 32x32, 16 cores, opacas."""
from PIL import Image
def _h(a, b, s=0):
    v = (a * 73856093) ^ (b * 19349663) ^ (s * 83492791); return ((v ^ (v >> 13)) * 1274126177) & 0xFFFF
PAL_TERRA = [(214, 188, 132), (200, 172, 116), (226, 204, 154), (182, 154, 104), (160, 156, 146), (236, 218, 172)] + [(0, 0, 0)] * 10
def terra():
    g = [[0] * 32 for _ in range(32)]
    for y in range(32):
        for x in range(32):
            k = _h(x, y, 3) % 23; g[y][x] = 1 if k < 4 else 2 if k < 7 else 3 if k == 7 else 0
    for i in range(7):                                    # pedrinhas e riscos de terra
        x, y = _h(i, 1, 9) % 30, _h(i, 2, 9) % 31; g[y][x] = 4; g[y][x + 1] = 4; g[y + 1][x] = 3
    for i in range(5):
        x, y = _h(i, 5, 9) % 28, _h(i, 6, 9) % 32; g[y][x] = g[y][x + 1] = g[y][x + 2] = 5
    return g
PAL_GRAN = [(170, 166, 156), (150, 146, 137), (186, 182, 172), (122, 118, 110), (98, 94, 88), (202, 198, 188), (136, 140, 132), (160, 152, 140)] + [(0, 0, 0)] * 8
def lado():
    """silhares de granito: fiadas de 8 pixeis, juntas desencontradas."""
    g = [[0] * 32 for _ in range(32)]
    for y in range(32):
        fi = y // 8
        for x in range(32):
            bx = (x + (fi % 2) * 8) // 16; k = _h(bx, fi, 2) % 4; base = (0, 1, 0, 7)[k]
            g[y][x] = base if _h(x, y, 5) % 9 else (2 if _h(x, y, 6) % 2 else 6)
            if y % 8 == 7: g[y][x] = 3
            elif y % 8 == 0: g[y][x] = 2 if _h(x, y, 7) % 3 else base
            if (x + (fi % 2) * 8) % 16 == 15 and y % 8 != 7: g[y][x] = 3
    for y in (7, 15, 23, 31):
        for x in range(32):
            if _h(x, y, 8) % 5 == 0: g[y][x] = 4
    return g
def topo():
    """topo do muro: uma laje por mosaico, com rebordo escuro, para se ler como ameia vista de cima."""
    g = [[0] * 32 for _ in range(32)]
    for y in range(32):
        for x in range(32):
            lx, ly = x % 16, y % 16
            c = 2 if _h(x, y, 4) % 7 else 5
            if lx in (0, 15) or ly in (0, 15): c = 4
            elif lx in (1, 14) or ly in (1, 14): c = 3 if (lx == 14 or ly == 14) else 5
            elif _h(x, y, 11) % 13 == 0: c = 0
            g[y][x] = c
    return g
if __name__ == '__main__':
    o = Image.new('RGB', (3 * 70, 64), 'white')
    for k, (f, pal) in enumerate(((terra, PAL_TERRA), (lado, PAL_GRAN), (topo, PAL_GRAN))):
        g = f(); im = Image.new('RGB', (64, 64))
        for y in range(64):
            for x in range(64): im.putpixel((x, y), pal[g[y % 32][x % 32]])
        o.paste(im, (k * 70, 0))
    o.resize((840, 256), Image.NEAREST).save('granito.png')
