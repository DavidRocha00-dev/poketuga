"""Lajes de granito para as pontes (texturas bridge_c 32x32 e bridge_b 16x16; 8 cores cada)."""
from PIL import Image
PAL = [(96, 94, 92), (134, 130, 125), (156, 152, 146), (172, 168, 161), (186, 182, 175), (204, 200, 193), (118, 126, 104), (148, 144, 138)]
def _h(a, b, s=0):
    v = (a * 73856093) ^ (b * 19349663) ^ (s * 83492791); return ((v ^ (v >> 13)) * 1274126177) & 0xFFFF
def lajes(n=32, lw=16, lh=8):
    g = [[0] * n for _ in range(n)]
    for y in range(n):
        for x in range(n):
            b = y // lh; xo = (x + (lw // 2 if b % 2 else 0)) % n; sx = xo // lw; lx, ly = xo % lw, y % lh
            base = 2 + _h(b, sx, n) % 3
            if lx == 0 or ly == 0: c = 6 if _h(x, y, 5) % 23 == 0 else 0
            elif ly == 1 or lx == 1: c = min(5, base + 1)
            elif ly == lh - 1 or lx == lw - 1: c = 1
            else:
                k = _h(x, y, 9) % 100; c = base + (1 if k < 7 and base < 5 else 0) - (1 if k > 92 else 0)
                if c == 1 and k > 96: c = 7
            g[y][x] = c
    return g
def imagem(g, s=1):
    im = Image.new('RGB', (len(g[0]), len(g))); im.putdata([PAL[v] for r in g for v in r])
    return im.resize((im.width * s, im.height * s), Image.NEAREST) if s > 1 else im
if __name__ == '__main__':
    a = imagem(lajes(32, 16, 8)); b = imagem(lajes(16, 8, 8))
    sh = Image.new('RGB', (560, 280), (40, 40, 40)); sh.paste(a.resize((256, 256), Image.NEAREST), (10, 10))
    t = Image.new('RGB', (96, 96)); [t.paste(a, (i * 32, j * 32)) for i in range(3) for j in range(3)]; sh.paste(t, (280, 10)); sh.paste(b.resize((128, 128), Image.NEAREST), (400, 10)); sh.save('pedra.png')
