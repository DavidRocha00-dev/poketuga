"""Edificios soltos: cada um e um modelo proprio (como as casas do HeartGold), em vez de fazer parte do modelo do chao.
Assim um edificio nao conta para o limite de 61440 bytes do bloco e pode ter volume a serio, texturas suas e sombra no chao."""
import struct, sys
sys.path.insert(0, '/home/claude/hg/calcada')
from genmapa import lista_quads, M_, Y0
from nsbtx_junta import dicionario
from nitro import Tex0
_NO = None
_grosso = lambda n: tuple(int(round(k / 32)) * 32 if abs(k) < 496 else (511 if k > 0 else -511) for k in n)      # normais em 32 passos: mais faces seguidas com a mesma, menos bytes
def _reg(alfa=31, repete=True, larg=32, alt=32):
    """registo de material (44 bytes), igual ao das casas do jogo."""
    return struct.pack('<HHIIIIIIHHHHii', 0, 44, 0x7fffe739, 0, 0x8081 | (alfa << 16) | (0x08000000 if alfa == 31 else 0x01000000 if alfa > 9 else 0), 0x3f1ff8ff, 0x00030000 if repete else 0, 0xffffffff, 0, 0x1fce, larg, alt, 4096, 4096)
import math
_VISTAS = [(math.sin(math.radians(y)) * math.cos(math.radians(p)), math.sin(math.radians(p)), math.cos(math.radians(y)) * math.cos(math.radians(p))) for p in (32, 48, 66) for y in (-32, 0, 32)]
def visivel(vs):
    """falso se a face nunca se vira para a camara do jogo (que so olha de sul e de cima)."""
    a, b, c, d = (v[:3] for v in vs)
    for p, q, r in ((a, b, c), (a, c, d), (a, b, d), (b, c, d)):          # por triangulos: ha quads tortos ou concavos
        u = [q[k] - p[k] for k in range(3)]; w = [r[k] - p[k] for k in range(3)]; n = (u[1] * w[2] - u[2] * w[1], u[2] * w[0] - u[0] * w[2], u[0] * w[1] - u[1] * w[0]); m = sum(k * k for k in n) ** .5
        if m > 60 and any(sum(i * j for i, j in zip(n, v)) > .02 * m for v in _VISTAS): return True
    return False
def lista_curta(quads):
    """lista de desenho com vertices de 10 bits (coordenadas ja multiplas de 64): 4 bytes por vertice em vez de 4 a 8."""
    from genmapa import tiras, _empacotar
    fitas, soltos = tiras(quads); soltos.sort(key=lambda q: ([v[5] for v in q], [v[3:5] for v in q])); cmds = []; nrm = uv = None
    for tipo, grupos in ((1, [[v for q in soltos for v in q]] if soltos else []), (3, fitas)):
        for g in grupos:
            cmds.append((0x40, [tipo]))
            for x, y, z, s, t, n in g:
                if n != nrm: cmds.append((0x21, [(n[0] & 1023) | ((n[1] & 1023) << 10) | ((n[2] & 1023) << 20)])); nrm = n
                if (s, t) != uv: cmds.append((0x22, [((t & 0xFFFF) << 16) | (s & 0xFFFF)])); uv = (s, t)      # cor lisa: uma so coordenada de textura para muitas faces
                cmds.append((0x24, [((x >> 6) & 1023) | (((y >> 6) & 1023) << 10) | (((z >> 6) & 1023) << 20)]))
            cmds.append((0x41, []))
    return _empacotar(cmds)
def modelo(nome, mats, quads, no):
    """mats: [(material, textura, paleta, alfa, repete)]; quads: {material: quads em unidades do mapa, ja relativos ao centro do edificio, y = 0 no chao}. no: bytes da seccao de nos de uma casa original."""
    quads = {m: [(n, [tuple(v[:3]) + tuple(v[3:5]) + ((_grosso(v[5]),) if len(v) > 5 else ()) for v in vs]) for n, vs in l if visivel(vs)] for m, l in quads.items()}
    alc = max(abs(c) for l in quads.values() for _, vs in l for v in vs for c in v[:3]); curto = alc < 12000; fz = 32600 / alc if curto else 1      # vertices curtos (10 bits): a escala do modelo ajusta-se para a grelha ficar abaixo de 0,4 pixeis
    if curto: quads = {m: [(n, [tuple(int(round(c * fz / 64)) * 64 for c in v[:3]) + tuple(v[3:]) for v in vs]) for n, vs in l] for m, l in quads.items()}
    cx_ = struct.pack('<2i', int(round(4 * 64 * 4096 / fz)), int(round(16 * fz)))
    esc = struct.pack('<2i', int(round(64 * 4096 / fz)), int(round(64 * fz)))
    ordem = [m[0] for m in mats if quads.get(m[0])]; mats = sorted(m for m in mats if quads.get(m[0])); n = len(mats); nomes = [m[0] for m in mats]      # por ordem alfabetica, como nos modelos do jogo
    pts = [v for m in nomes for _, q in quads[m] for v in q]; lo = [min(p[k] for p in pts) for k in range(3)]; hi = [max(p[k] for p in pts) for k in range(3)]
    sbc = bytes.fromhex('2600000000' '020001' '0b') + b''.join(bytes([4, i, 5, i]) for i in (nomes.index(k) for k in ordem))      # a sombra (ultima da lista) desenha-se no fim
    sbc += b'\x2b\x01'; sbc += bytes(-len(sbc) % 4)
    # materiais
    dm = dicionario(nomes, [bytes(4)] * n); td = sorted(set(m[1] for m in mats)); pd = sorted(set(m[2] for m in mats)); dt = dicionario(td, [bytes(4)] * len(td)); dp = dicionario(pd, [bytes(4)] * len(pd))
    ot = 4 + len(dm); op = ot + len(dt); o = op + len(dp); idx = b''; et, ep = [], []
    for l, k, e in ((td, 1, et), (pd, 2, ep)):
        for t in l: us = [i for i, m in enumerate(mats) if m[k] == t]; e.append(struct.pack('<HBB', o + len(idx), len(us), 0)); idx += bytes(us)
    idx += bytes(-(o + len(idx)) % 4); om = o + len(idx)
    dm = dicionario(nomes, [struct.pack('<I', om + 44 * i) for i in range(n)]); dt = dicionario(td, et); dp = dicionario(pd, ep)
    mat = struct.pack('<HH', ot, op) + dm + dt + dp + idx + b''.join(_reg(m[3], m[4]) for m in mats)
    # malhas
    nms = ['poly%d' % i for i in range(n)]; tam = len(dicionario(nms, [bytes(4)] * n)); dls = [(lista_curta if curto else lista_quads)(quads[m]) for m in nomes]
    shp = dicionario(nms, [struct.pack('<I', tam + 16 * i) for i in range(n)]); p = tam + 16 * n
    for i, dl in enumerate(dls): shp += struct.pack('<HHIII', 0, 16, 5, p - (tam + 16 * i), len(dl)); p += len(dl)
    shp += b''.join(dls); o_sbc = 64 + len(no); o_mat = o_sbc + len(sbc); o_shp = o_mat + len(mat); total = o_shp + len(shp); nq = sum(len(quads[m]) for m in nomes)
    cab = struct.pack('<5I', total, o_sbc, o_mat, o_shp, total) + bytes([0, 0, 0, 1, n, n, 1, 0]) + esc + struct.pack('<4H', 4 * nq, nq, 0, nq) + struct.pack('<6h', *[a // 4 - 1 for a in lo], *[(b - a) // 4 + 3 for a, b in zip(lo, hi)]) + cx_      # caixa que o jogo usa para saber se o edificio esta no ecra: em escala 4 vezes maior, senao os largos nao cabiam em 16 bits e desapareciam
    assert len(cab) == 64, len(cab)
    m = cab + no + sbc + mat + shp; d = dicionario([nome], [struct.pack('<I', 8 + len(dicionario([nome], [bytes(4)])))]); mdl = b'MDL0' + struct.pack('<I', 8 + len(d) + len(m)) + d + m
    return b'BMD0' + struct.pack('<HHIHHI', 0xfeff, 2, 20 + len(mdl), 16, 1, 20) + mdl, dict(quads=nq, bytes=20 + len(mdl))
def btx(lista):
    """lista: [(nome, paleta, w, h, transparente, bytes 4bpp, bytes da paleta)] -> pacote minimo, para juntar ao dos predios."""
    lg = {8: 0, 16: 1, 32: 2, 64: 3, 128: 4}; ti, pi, T, C = [], [], b'', b''
    for nome, pal, w, h, tr, tex, cor in lista:
        ti.append(struct.pack('<HHI', len(T) >> 3, (3 << 10) | (lg[w] << 4) | (lg[h] << 7) | (int(tr) << 13), 0x80000000 | w | (h << 11))); T += tex; pi.append(struct.pack('<HH', len(C) >> 3, 0)); C += cor.ljust(32, b'\0')
    d1, d2 = dicionario([x[0] for x in lista], ti), dicionario([x[1] for x in lista], pi); o = 0x3C + len(d1) + len(d2); z = -o % 8; o += z; cab = bytearray(0x3C); cab[:4] = b'TEX0'
    struct.pack_into('<I', cab, 4, o + len(T) + len(C)); struct.pack_into('<HH', cab, 0x0C, len(T) >> 3, 0x3C); struct.pack_into('<I', cab, 0x14, o); struct.pack_into('<HH', cab, 0x1C, 0, 0x3C); struct.pack_into('<II', cab, 0x24, o + len(T), o + len(T))
    struct.pack_into('<H', cab, 0x30, len(C) >> 3); struct.pack_into('<II', cab, 0x34, 0x3C + len(d1), o + len(T)); t = bytes(cab) + d1 + d2 + bytes(z) + T + C
    return b'BMD0' + struct.pack('<HHIHHII', 0xfeff, 2, 24 + len(t), 16, 2, 24, 24) + t      # nsbtx_junta le o TEX0 pelo 2.o bloco
def desenho(nome, g, pal, tr):
    b = bytearray(len(g) * len(g[0]) // 2)
    for k, v in enumerate(v for r in g for v in r): b[k // 2] |= v << (4 * (k % 2))
    return (nome, nome + '_pl', len(g[0]), len(g), tr, bytes(b), b''.join(struct.pack('<H', (c[0] >> 3) | ((c[1] >> 3) << 5) | ((c[2] >> 3) << 10)) for c in pal))
def do_pacote(pacote, nome, novo, paleta):
    """copia uma textura de 16 cores de um pacote de mapa."""
    b = bytes(pacote); base = struct.unpack_from('<I', b, 16)[0]; t = Tex0(b, base); x = next(x for x in t.tex if x['name'] == nome); assert x['fmt'] == 3, x; p = next(p for p in t.pal if p['name'] == paleta)
    a = t.tex_abs(x); o = base + t.paldata_off + p['off']; return (novo, novo + '_pl', x['w'], x['h'], 0, b[a:a + x['w'] * x['h'] // 2], b[o:o + 32])
def relativo(q, cx, cz, h=0):
    """quads em coordenadas do bloco -> relativos a (cx, cz) (unidades do mapa) e ao chao."""
    return {m: [(n, [(v[0] - cx, v[1] - Y0 - int(h * M_), v[2] - cz) + tuple(v[3:]) for v in vs]) for n, vs in l] for m, l in q.items()}
def registo(ident, cx, cz, h=0): return struct.pack('<I11i', ident, cx * 64, int((16 + 16 * h) * 4096), cz * 64, 0, 0, 0, 4096, 4096, 4096, 0, 0)
def matshp(d, novos, rep=()):
    """tabela dos pares material/malha por edificio: o jogo usa-a em vez da lista do modelo. (0, 0xffff) = seguir o modelo."""
    n, t = struct.unpack_from('<2H', d, 0); return struct.pack('<2H', n + novos, t) + b''.join(struct.pack('<2H', 0, 0xffff) if i in rep else d[4 + 4 * i:8 + 4 * i] for i in range(n)) + struct.pack('<2H', 0, 0xffff) * novos + d[4 + 4 * n:]
