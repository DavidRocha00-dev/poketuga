"""Texturas so de Braga e o pacote (NSBTX) que as leva. Braga tem um pacote proprio (area 3), porque so se entra pela casa de passagem.
paredes  32x64  quatro faixas de um mosaico de altura: cal branca, salmao (teatro), creme (Arcada), granito claro aparelhado
azulejo  32x32  azul e branco, repete        vidro 32x32  metade de cima vidraca, metade de baixo vidraca com plantas
flores   32x32  canteiro visto de cima       carril 16x16
vaos_a / vaos_b  32x32  quatro desenhos de 16x16 com fundo transparente (janelas, portas, rosacea, sino...)"""
import struct, sys
sys.path.insert(0, '/home/claude/hg/calcada')
from nitro import btx_tex0
def _h(a, b, s=0):
    v = (a * 73856093) ^ (b * 19349663) ^ (s * 83492791); return ((v ^ (v >> 13)) * 1274126177) & 0xFFFF
M = (255, 0, 255)
PAL_PAREDES = [M, (244, 241, 230), (232, 228, 214), (214, 208, 192), (232, 178, 146), (220, 160, 128), (198, 136, 108), (240, 222, 172), (228, 206, 152), (206, 182, 130), (190, 186, 176), (174, 170, 160), (206, 202, 192), (142, 138, 130), (120, 116, 108), (250, 248, 242)]
def paredes():
    g = []
    for f, (a, b, c) in enumerate(((1, 2, 3), (4, 5, 6), (7, 8, 9))):
        for y in range(16): g.append([b if _h(x, y, 3 + f) % 11 == 0 else (15 if f == 0 and _h(x, y, 5) % 17 == 0 else a) for x in range(32)])
        if f: g[-1] = [c] * 32
        else: g[-1] = [2] * 32
    for y in range(16):
        r = []
        for x in range(32):
            bx = (x + (y // 8) * 8) // 16; c = (10, 12, 11)[_h(bx, y // 8, 4) % 3]
            if y % 8 == 7 or (x + (y // 8) * 8) % 16 == 15: c = 13
            elif y % 8 == 0: c = 12
            elif _h(x, y, 9) % 13 == 0: c = 11
            r.append(c)
        g.append(r)
    return g
PAL_AZUL = [M, (240, 242, 246), (52, 92, 176), (88, 130, 206), (36, 62, 130), (150, 180, 226), (212, 222, 238)] + [(0, 0, 0)] * 9
def azulejo():
    """quadro de 8x8: flor branca de quatro petalas sobre azul, com losango claro nos cantos."""
    q = ['32222223', '22155122', '21566512', '25644652', '25644652', '21566512', '22155122', '32222223']
    return [[(4 if (x % 16 == 15 or y % 16 == 15) and (x + y) % 2 else int(q[y % 8][x % 8])) for x in range(32)] for y in range(32)]
PAL_VIDRO = [M, (168, 222, 214), (142, 204, 200), (198, 238, 230), (232, 250, 246), (238, 240, 232), (190, 198, 188), (58, 132, 70), (86, 168, 84), (40, 98, 56), (228, 96, 116), (250, 212, 96), (120, 182, 176)] + [(0, 0, 0)] * 3
def vidro():
    g = [[0] * 32 for _ in range(32)]
    for y in range(32):
        for x in range(32):
            lx, ly = x % 8, y % 16
            c = 1 if (x + y) % 16 < 11 else 2
            if (x + ly) % 16 in (3, 4) and ly < 9: c = 3
            if (x + ly) % 16 == 5 and ly < 7: c = 4
            if y >= 16:                                             # plantas por tras do vidro
                alt = (9, 11, 8, 6, 10, 12, 7, 9)[(x // 2 + 3 * (x // 16)) % 8]
                if 15 - ly < alt: c = (8, 7, 7, 9)[_h(x, y, 2) % 4]
                if 15 - ly < alt - 2 and _h(x // 2, y // 2, 8) % 9 == 0: c = 10 if _h(x // 2, y // 2, 1) % 2 else 11
            if lx == 7: c = 5
            if lx == 0: c = 12 if c in (1, 2, 3) else c
            if ly == 15: c = 5
            if ly == 0: c = 6
            g[y][x] = c
    return g
PAL_FLOR = [M, (66, 142, 72), (92, 176, 88), (44, 104, 58), (232, 70, 92), (178, 40, 70), (250, 206, 76), (222, 160, 40), (246, 246, 250), (206, 204, 220), (190, 104, 216), (140, 66, 170), (248, 140, 170)] + [(0, 0, 0)] * 3
def flores():
    g = [[(1, 2, 1, 3)[_h(x, y, 4) % 4] for x in range(32)] for y in range(32)]
    cores = ((4, 5, 6), (6, 7, 4), (8, 9, 6), (10, 11, 6), (12, 4, 8))
    for j in range(8):
        for i in range(8):
            x, y = i * 4 + (j % 2) * 2, j * 4; a, b, m = cores[(_h(i, j, 7) % 5 + j) % 5]
            for dx, dy, c in ((0, 0, a), (1, 0, a), (2, 0, a), (0, 1, a), (1, 1, m), (2, 1, b), (1, 2, b), (0, 2, 3), (2, 2, 3)): g[(y + dy) % 32][(x + dx) % 32] = c
    return g
PAL_CARRIL = [M, (150, 134, 112), (128, 112, 92), (98, 70, 48), (120, 88, 62), (176, 180, 188), (96, 100, 112), (170, 156, 134)] + [(0, 0, 0)] * 8
def carril():
    g = [[(1, 2, 1, 7)[_h(x, y, 6) % 4] for x in range(16)] for y in range(16)]
    for y in range(16):
        if y % 8 in (1, 2, 3):
            for x in range(1, 15): g[y][x] = 4 if y % 8 == 1 else 3
        for x in (3, 11): g[y][x] = 5; g[y][x + 1] = 6
    return g
# --- vaos: letras -> cores; '.' = transparente
PAL_VAOS = [M, (240, 238, 228), (206, 202, 190), (150, 146, 136), (44, 58, 92), (72, 96, 142), (134, 164, 204), (30, 32, 44), (150, 44, 44), (112, 30, 34), (206, 168, 84), (40, 92, 66), (28, 66, 48), (98, 66, 42), (70, 46, 30), (186, 88, 78)]
L = {'.': 0, 'b': 1, 'c': 2, 'g': 3, 'v': 4, 'V': 5, 'l': 6, 'p': 7, 'r': 8, 'R': 9, 'o': 10, 'e': 11, 'E': 12, 'm': 13, 'M': 14, 'x': 15}
JANELA_NOBRE = ['.....bbbbbb.....', '...bbccccccbb...', '..bccbbbbbbccb..', '..gggggggggggg..', '...bbbbbbbbbb...', '...bvvvbbvvvb...', '...bvlVbbvlVb...', '...bvVVbbvVVb...', '...bbbbbbbbbb...', '...bvVVbbvVVb...', '...bvvVbbvvVb...', '...bvvvbbvvvb...', '...bbbbbbbbbb...', '..bccccccccccb..', '..gggggggggggg..', '................']
SINO = ['.....gggggg.....', '....gcbbbbcg....', '...gcppppppcg...', '..gcppppppppcg..', '..gcppppppppcg..', '..gcpppoopppcg..', '..gcppooooppcg..', '..gcppooooppcg..', '..gcppooooppcg..', '..gcpoooooopcg..', '..gcpppggpppcg..', '..gcppppppppcg..', '..gcppppppppcg..', '..gcppppppppcg..', '..gccccccccccg..', '..gggggggggggg..']
ROSACEA = ['.....gggggg.....', '...ggcccccbgg...', '..gcccvggvcccg..', '.gccvVlggVlvccg.', '.gcvlVvggvVlvcg.', 'gccVVvoccovVVccg', 'gcvlvocVVcovlvcg', 'gcggggcllcggggcg', 'gcggggcVVcggggcg', 'gcvlvocVVcovlvcg', 'gccVVvoccovVVccg', '.gcvlVvggvVlvcg.', '.gccvVlggVlvccg.', '..gcccvggvcccg..', '...ggcccccbgg...', '.....gggggg.....']
def _porta(a, b, n=True):
    r = ['....gggggggg....', '..ggccccccccgg..', '.gcccbbbbbbcccg.', '.gccbllVVllbccg.', '.gcbvVVVVVVvbcg.', '.gcbbbbbbbbbbcg.']
    for y in range(6, 16):
        h = y in (7, 11)
        r.append('.gc' + (b if h else a) + a + (a if h else b) + a + b + a + (a if h else b) + a + (b if h else a) + '..'.replace('.', a)[:0] + '')
    out = r[:6]
    for y in range(6, 16):
        miolo = ''.join('o' if y == 10 and x in (4, 5) else (b if x in (0, 9) or y in (6, 12) else (b if x in (4, 5) and x == 5 else a)) for x in range(10))
        out.append('.gc' + miolo + 'cg.')
    return out
ARCO = ['....cccccccc....', '..ccbbbbbbbbcc..', '.cbbppppppppbbc.', '.cbppppppppppbc.', 'cbpppppppppppPbc'.replace('P', 'p'), 'cbppppppppppppbc', 'cbppppppppppppbc', 'cbppppppppppppbc', 'cbppppppppppppbc', 'cbppppppppppppbc', 'cbppppppppppppbc', 'cbpppppppppppMbc'.replace('M', 'p'), 'cbppppppppppppbc', 'cbppppppppppppbc', 'cbppppppppppppbc', 'ccggggggggggggcc']
RELOGIO = ['.....gggggg.....', '...ggoobboogg...', '..goobbppbboog..', '.gobbbbppbbbbog.', '.gobbbbppbbbbog.', 'gobbbbbppbbbbbog', 'gobbbbbppbbbbbog', 'gbbbbbbppppppbbg', 'gbbbbbbppppppbbg', 'gobbbbbbbbbbbbog', 'gobbbbbbbbbbbbog', '.gobbbbbbbbbbog.', '.gobbbbbbbbbbog.', '..goobbbbbboog..', '...ggoobboogg...', '.....gggggg.....']
BRASAO = ['..gggggggggggg..', '..gbbbbbbbbbbg..', '..gbrrrrrrrrbg..', '..gbrobrrborbg..', '..gbrrrrrrrrbg..', '..gbrbVbbVbrbg..', '..gbrbbVVbbrbg..', '..gbrbbVVbbrbg..', '..gbrbVbbVbrbg..', '..gbrobbbborbg..', '...gbrrrrrrbg...', '....gbrrrrbg....', '.....gbrrbg.....', '......gbbg......', '.......gg.......', '................']
def _folha(q):
    for d in q:
        for r in d: assert len(r) == 16, (len(r), r)
        assert len(d) == 16
    return [[L[c] for c in q[2 * (y // 16)][y % 16] + q[2 * (y // 16) + 1][y % 16]] for y in range(32)]
def vaos_a(): return _folha([JANELA_NOBRE, SINO, ROSACEA, ARCO])
def vaos_b(): return _folha([_porta('r', 'R'), _porta('e', 'E'), _porta('m', 'M'), RELOGIO])
NOVAS = {   # textura, paleta: (desenho, cores, transparente)
    ('slope', 'slope_pl'): (paredes, PAL_PAREDES, 0), ('cliff01gs', 'cliff01'): (flores, PAL_FLOR, 0), ('egrass', 'egrass_pl'): (vidro, PAL_VIDRO, 0),
    ('egrass_u', 'egrass_u_pl'): (azulejo, PAL_AZUL, 0), ('egrass_v', 'egrass_v_pl'): (carril, PAL_CARRIL, 0), ('egrass_ri', 'egrass_ri_pl'): (vaos_a, PAL_VAOS, 1), ('egrass_ro', 'egrass_ro_pl'): (vaos_b, PAL_VAOS, 1)}
FORA = ('cavekn', 'cliffkn', 'fieldkk', 'roadkk', 'treekn', 'wallkn', 'yo_sp1', 'fence_', 'rock01', 'cavehole', 'etc_a', 'bridge_', 'beach01', 'allpeak', 'grass02')      # texturas do pacote que Braga nao usa: libertam espaco
def pacote(original):
    """original: pacote 2 ja com as cores de Portugal. devolve um pacote com os mesmos nomes, mas com outra arrumacao."""
    b = bytearray(original); t = btx_tex0(b, 0); base = t.b; nt = {k[0]: v for k, v in NOVAS.items()}; np_ = {k[1]: v for k, v in NOVAS.items()}
    from nitro import dict_read
    _, _, pt = dict_read(b, base + t.texinfo_off, 8); _, _, pp = dict_read(b, base + t.palinfo_off, 4)
    bpp = {2: 2, 3: 4, 4: 8, 6: 8}; dados = bytearray(512); feito = {}
    for i, x in enumerate(t.tex):
        o0, prm, w2, u = struct.unpack_from('<4H', b, pt[i])
        if x['name'] in nt:
            f, pal, tr = nt[x['name']]; g = f(); h, w = len(g), len(g[0]); out = bytearray(w * h // 2)
            for k, v in enumerate(v for r in g for v in r): out[k // 2] |= v << (4 * (k % 2))
            lg = lambda n: {8: 0, 16: 1, 32: 2, 64: 3}[n]
            prm = (3 << 10) | (lg(w) << 4) | (lg(h) << 7) | (tr << 13); off = len(dados); dados += out
            dims = struct.unpack_from('<I', b, pt[i] + 4)[0]; dims = (dims & 0x80000000) | w | (h << 11); struct.pack_into('<HHI', b, pt[i], off >> 3, prm, dims); continue
        if x['name'].startswith(FORA): struct.pack_into('<H', b, pt[i], 0); continue
        if x['off'] in feito: off = feito[x['off']]
        else:
            a = t.tex_abs(x); n = x['w'] * x['h'] * bpp[x['fmt']] // 8; off = feito[x['off']] = len(dados); dados += b[a:a + n]
        struct.pack_into('<H', b, pt[i], off >> 3)
    velha = bytes(b[base + t.paldata_off:]); pals = bytearray(velha[:t_pal_tam(t, original)]); 
    for i, p in enumerate(t.pal):
        if p['name'] in np_:
            while len(pals) % 32: pals += b'\0'
            struct.pack_into('<H', b, pp[i], len(pals) >> 3)
            for c in np_[p['name']][1]: pals += struct.pack('<H', (c[0] >> 3) | ((c[1] >> 3) << 5) | ((c[2] >> 3) << 10))
    # montar: cabecalho + dicionarios + texturas + paletas. a zona comprimida (vazia) aponta para o fim das texturas
    cab = bytearray(b[:base + t.texdata_off]); novo = cab + dados; pal_off = t.texdata_off + len(dados); novo += pals
    struct.pack_into('<H', novo, base + 0x0C, len(dados) >> 3); struct.pack_into('<H', novo, base + 0x30, len(pals) >> 3); struct.pack_into('<I', novo, base + 0x38, pal_off)
    struct.pack_into('<I', novo, base + 0x24, pal_off); struct.pack_into('<I', novo, base + 0x28, pal_off)
    struct.pack_into('<I', novo, base + 4, len(novo) - base); struct.pack_into('<I', novo, 8, len(novo))
    return bytes(novo)
def t_pal_tam(t, d): return struct.unpack_from('<H', d, t.b + 0x30)[0] << 3
def molde(m):
    """no molde do mapa, os materiais das texturas novas ficam com as marcas de uma textura de 32x32 que se repete."""
    from nsbmd import Modelo
    M_ = Modelo(m); d = bytearray(m); o0 = M_.mat_off[M_.mat_nomes.index('cliff01')]
    for n in ('egrass', 'egrass_u', 'egrass_v', 'egrass_ri', 'egrass_ro', 'slope'): o = M_.mat_off[M_.mat_nomes.index(n)]; d[o + 4:o + 44] = m[o0 + 4:o0 + 44]
    return bytes(d)
if __name__ == '__main__':
    from PIL import Image
    o = Image.new('RGB', (7 * 270, 530), (120, 200, 150)); 
    for k, ((n, _), (f, pal, tr)) in enumerate(NOVAS.items()):
        g = f(); im = Image.new('RGBA', (len(g[0]), len(g)))
        for y, r in enumerate(g):
            for x, v in enumerate(r): im.putpixel((x, y), pal[v] + ((0,) if v == 0 and tr else (255,)))
        im = im.resize((im.width * 8, im.height * 8), 0); o.paste(im, (k * 270, 0), im)
    o.save('/tmp/braga_tex.png')
