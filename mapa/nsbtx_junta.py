"""Acrescenta a um pacote de texturas (NSBTX) as texturas de um modelo que as traz dentro (NSBMD com TEX0). Reescreve os dicionarios de nomes, arvore de procura incluida."""
import struct, sys
sys.path.insert(0, '/home/claude/hg/calcada')
from nitro import Tex0, dict_read
def _bit(nome, n): return (struct.unpack_from('<4I', nome.encode().ljust(16, b'\0'))[n >> 5] >> (n & 31)) & 1
def dicionario(nomes, dados):
    """dicionario do NITRO: arvore Patricia (bit de referencia, esquerda, direita, indice), dados e nomes de 16 letras."""
    nos = [[127, 0, 0, 0]]
    def procura(nome):
        p, x = 0, nos[0][1]
        while nos[p][0] > nos[x][0]: p, x = x, nos[x][1 + _bit(nome, nos[x][0])]
        return x
    for i, nome in enumerate(nomes):
        if not i: k = next(b for b in range(127, -1, -1) if _bit(nome, b)); outro = None
        else:
            x = procura(nome); outro = nomes[nos[x][3]] if x else '\0'; k = next((b for b in range(127, -1, -1) if _bit(nome, b) != _bit(outro, b)), None); assert k is not None, nome
        p, x, lado = 0, nos[0][1], 1
        while nos[p][0] > nos[x][0] and nos[x][0] > k: lado = 1 + _bit(nome, nos[x][0]); p, x = x, nos[x][lado]
        n = len(nos); nos.append([k, n, x, i] if _bit(nome, k) == 0 else [k, x, n, i]); nos[p][lado] = n
    for i, nome in enumerate(nomes): assert nos[procura(nome)][3] == i and procura(nome), nome
    e = len(dados[0]); n = len(nomes); corpo = b''.join(bytes(q) for q in nos) + struct.pack('<HH', e, 4 + e * n) + b''.join(dados) + b''.join(m.encode().ljust(16, b'\0') for m in nomes)
    return struct.pack('<BBHHH', 0, n, 8 + len(corpo), 8, 8 + 4 * len(nos)) + corpo
def filtrar(pacote, texs, pals):
    """o mesmo pacote so com estas texturas e paletas (menos memoria a carregar)."""
    b = bytes(pacote); base = struct.unpack_from('<I', b, 16)[0]; t = Tex0(b, base); tn, ti, _ = dict_read(b, base + t.texinfo_off, 8); pn, pi, _ = dict_read(b, base + t.palinfo_off, 4); bpp = {1: 8, 2: 2, 3: 4, 4: 8, 6: 8}; T, C, a, p = b'', b'', [], []
    for n, i, x in zip(tn, ti, t.tex):
        if n in texs: o = t.tex_abs(x); a.append((n, struct.pack('<H', len(T) >> 3) + bytes(i[2:]))); T += b[o:o + x['w'] * x['h'] * bpp[x['fmt']] // 8]; assert len(T) % 8 == 0
    lim = sorted(set([x['off'] for x in t.pal] + [struct.unpack_from('<H', b, base + 0x30)[0] << 3]))
    for n, i, x in zip(pn, pi, t.pal):
        if n in pals: fim = lim[lim.index(x['off']) + 1]; C += bytes(-len(C) % 32); p.append((n, struct.pack('<H', len(C) >> 3) + bytes(i[2:]))); o = base + t.paldata_off + x['off']; C += b[o:o + fim - x['off']]
    C += bytes(-len(C) % 16); d1, d2 = dicionario([n for n, _ in a], [v for _, v in a]), dicionario([n for n, _ in p], [v for _, v in p]); cab = bytearray(b[base:base + 0x3C]); o1 = 0x3C; o2 = o1 + len(d1); d = o2 + len(d2); d += -d % 8; f = d + len(T)
    struct.pack_into('<HH', cab, 0x0C, len(T) >> 3, o1); struct.pack_into('<I', cab, 0x14, d); struct.pack_into('<H', cab, 0x1C, 0); struct.pack_into('<II', cab, 0x24, f, f); struct.pack_into('<H', cab, 0x30, len(C) >> 3); struct.pack_into('<II', cab, 0x34, o2, f); novo = bytes(cab) + d1 + d2
    novo += bytes(d - len(novo)) + T + C; novo = bytearray(novo); struct.pack_into('<I', novo, 4, len(novo)); out = bytearray(b[:base]) + novo; struct.pack_into('<I', out, 8, len(out)); return bytes(out)
def juntar(pacote, modelo):
    """devolve o pacote com as texturas (e paletas) do modelo no fim. As texturas comprimidas do pacote ficam como estavam."""
    b = bytes(pacote); base = struct.unpack_from('<I', b, 16)[0]; t = Tex0(b, base); mb = struct.unpack_from('<I', modelo, 20)[0]; u = Tex0(modelo, mb)
    ntam = struct.unpack_from('<H', b, base + 0x0C)[0] << 3; ctam = struct.unpack_from('<H', b, base + 0x1C)[0] << 3; ptam = struct.unpack_from('<H', b, base + 0x30)[0] << 3
    tn, ti, _ = dict_read(b, base + t.texinfo_off, 8); pn, pi, _ = dict_read(b, base + t.palinfo_off, 4); un, ui, _ = dict_read(modelo, mb + u.texinfo_off, 8); qn, qi, _ = dict_read(modelo, mb + u.palinfo_off, 4)
    utam = struct.unpack_from('<H', modelo, mb + 0x0C)[0] << 3; vtam = struct.unpack_from('<H', modelo, mb + 0x30)[0] << 3; assert not struct.unpack_from('<H', modelo, mb + 0x1C)[0] and not set(tn) & set(un) and not set(pn) & set(qn)
    tex = b[base + t.texdata_off:base + t.texdata_off + ntam]; pal = b[base + t.paldata_off:base + t.paldata_off + ptam]; pal += bytes(-len(pal) % 16)
    ti = list(ti) + [struct.pack('<H', struct.unpack_from('<H', x)[0] + (ntam >> 3)) + bytes(x[2:]) for x in ui]; pi = list(pi) + [struct.pack('<H', struct.unpack_from('<H', x)[0] + (len(pal) >> 3)) + bytes(x[2:]) for x in qi]
    tex += modelo[mb + u.texdata_off:mb + u.texdata_off + utam]; pal += modelo[mb + u.paldata_off:mb + u.paldata_off + vtam]
    comp = b[base + t.ctex_off:base + t.ctex_off + ctam]; ci = b[base + t.ctexinfo_off:base + t.ctexinfo_off + ctam // 2]
    d1, d2 = dicionario(tn + un, ti), dicionario(pn + qn, pi); cab = bytearray(b[base:base + 0x3C]); o1 = 0x3C; o2 = o1 + len(d1); d = o2 + len(d2); d += -d % 8; oc = d + len(tex); oi = oc + len(comp); op = oi + len(ci)
    struct.pack_into('<HH', cab, 0x0C, len(tex) >> 3, o1); struct.pack_into('<I', cab, 0x14, d); struct.pack_into('<II', cab, 0x24, oc, oi); struct.pack_into('<H', cab, 0x30, len(pal) >> 3); struct.pack_into('<II', cab, 0x34, o2, op)
    novo = bytes(cab) + d1 + d2; novo += bytes(d - len(novo)) + tex + comp + ci + pal; novo = bytearray(novo); struct.pack_into('<I', novo, 4, len(novo)); out = bytearray(b[:base]) + novo; struct.pack_into('<I', out, 8, len(out))
    a, z = Tex0(bytes(out), base), t
    for x, y in zip(a.tex, z.tex): assert x['name'] == y['name'] and out[a.tex_abs(x):a.tex_abs(x) + 32] == b[t.tex_abs(y):t.tex_abs(y) + 32]
    return bytes(out)
