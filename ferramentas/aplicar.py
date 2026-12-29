"""Calcada completa no pacote 2: chao (road01), bordas (road01_r) e marcas na areia (road01_sub)."""
import sys; sys.path.insert(0, '/home/claude/hg/calcada')
from por_textura import *
import calcada

def ler_grelha(rom, t, tex):
    a = t.tex_abs(tex); bits = {2: 2, 3: 4}[tex['fmt']]; w = tex['w']
    return [[(rom[a + (y * w + x) * bits // 8] >> (bits * (y * w + x) % 8)) & ((1 << bits) - 1) for x in range(w)] for y in range(tex['h'])]

def calcada_completa(rom, pos, variante='B'):
    por(rom, pos, 'road01', 'road01', calcada.textura(variante), calcada.PAL)
    # bordas: o miolo de areia (indice 1) passa a calcario liso; o rebordo de areia (2, 3) passa a lancil de pedra
    t, tex, pal = ler(rom, pos, 'road01_r', 'road01_r')
    g = ler_grelha(rom, t, tex)
    cores = t.colors(pal, 16)
    assert not any(v in (10, 11, 12) for r in g for v in r)
    for y in range(32):
        for x in range(32):
            if g[y][x] == 1:
                h = calcada._h(x // 2, y // 2, 32) % 4
                g[y][x] = 10 if h > 1 else (11 if h else 12)
    cores[10], cores[11], cores[12] = calcada.CRE, calcada.CRE2, calcada.CIN
    cores[2], cores[3] = (206, 201, 190), (176, 173, 166)
    por(rom, pos, 'road01_r', 'road01_r', g, cores)
    # marcas na areia: ficam transparentes
    por(rom, pos, 'road01_sub', 'road01_sub_pl', [[0] * 16 for _ in range(16)])

if __name__ == '__main__':
    src, dst = sys.argv[1], sys.argv[2]
    rom = bytearray(open(src, 'rb').read())
    pos, n = localizar(rom, 2)
    calcada_completa(rom, pos)
    open(dst, 'wb').write(rom)
    print('ok', hex(pos), n)
