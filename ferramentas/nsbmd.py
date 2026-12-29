"""Leitura do modelo de um mapa (BMD0/MDL0) da DS: materiais, malhas e listas de desenho."""
import struct
def dic(d, off):
    """dicionario de nomes: devolve (nomes, dados brutos por entrada, tamanho total em bytes)."""
    n = d[off + 1]; tam = struct.unpack_from('<H', d, off + 2)[0]
    p = off + 4 + 8 + 4 * n
    esz, dsz = struct.unpack_from('<HH', d, p); p += 4
    dados = [d[p + esz * i: p + esz * (i + 1)] for i in range(n)]; pd = p; p += esz * n
    nomes = [d[p + 16 * i: p + 16 * (i + 1)].rstrip(b'\0').decode('ascii', 'replace') for i in range(n)]
    return nomes, dados, tam, pd
CMD = {0x00: ('NOP', 0), 0x10: ('MTX_MODE', 1), 0x11: ('MTX_PUSH', 0), 0x12: ('MTX_POP', 1), 0x13: ('MTX_STORE', 1), 0x14: ('MTX_RESTORE', 1), 0x15: ('MTX_IDENTITY', 0),
       0x1B: ('MTX_SCALE', 3), 0x1C: ('MTX_TRANS', 3), 0x20: ('COLOR', 1), 0x21: ('NORMAL', 1), 0x22: ('TEXCOORD', 1), 0x23: ('VTX_16', 2), 0x24: ('VTX_10', 1),
       0x25: ('VTX_XY', 1), 0x26: ('VTX_XZ', 1), 0x27: ('VTX_YZ', 1), 0x28: ('VTX_DIFF', 1), 0x29: ('POLYGON_ATTR', 1), 0x2A: ('TEXIMAGE_PARAM', 1), 0x2B: ('PLTT_BASE', 1),
       0x30: ('DIF_AMB', 1), 0x31: ('SPE_EMI', 1), 0x32: ('LIGHT_VECTOR', 1), 0x33: ('LIGHT_COLOR', 1), 0x34: ('SHININESS', 32), 0x40: ('BEGIN', 1), 0x41: ('END', 0)}
def s16(v): return v - 65536 if v & 0x8000 else v
def s10(v): return v - 1024 if v & 0x200 else v
def lista(dl):
    """descodifica uma lista de desenho em [(nome, params)]."""
    out = []; p = 0
    while p < len(dl):
        cs = dl[p:p + 4]; p += 4
        for c in cs:
            nome, np_ = CMD.get(c, ('?%02x' % c, 0))
            pr = struct.unpack_from('<%dI' % np_, dl, p); p += 4 * np_
            out.append((nome, pr))
    return out
def vertices(cmds):
    """segue os comandos e devolve primitivas: [(tipo, [(x,y,z,s,t,cor,normal)])] com x,y,z em unidades fx16 (4096 = 1.0)."""
    prims = []; cur = None; x = y = z = 0; s = t = 0; cor = None; nrm = None
    for nome, pr in cmds:
        if nome == 'BEGIN': cur = (pr[0] & 3, []); prims.append(cur)
        elif nome == 'END': cur = None
        elif nome == 'TEXCOORD': s, t = s16(pr[0] & 0xFFFF), s16(pr[0] >> 16)
        elif nome == 'COLOR': cor = pr[0] & 0x7FFF
        elif nome == 'NORMAL': nrm = (s10(pr[0] & 1023), s10((pr[0] >> 10) & 1023), s10((pr[0] >> 20) & 1023))
        elif nome.startswith('VTX'):
            if nome == 'VTX_16': x, y, z = s16(pr[0] & 0xFFFF), s16(pr[0] >> 16), s16(pr[1] & 0xFFFF)
            elif nome == 'VTX_10': x, y, z = s10(pr[0] & 1023) << 6, s10((pr[0] >> 10) & 1023) << 6, s10((pr[0] >> 20) & 1023) << 6
            elif nome == 'VTX_XY': x, y = s16(pr[0] & 0xFFFF), s16(pr[0] >> 16)
            elif nome == 'VTX_XZ': x, z = s16(pr[0] & 0xFFFF), s16(pr[0] >> 16)
            elif nome == 'VTX_YZ': y, z = s16(pr[0] & 0xFFFF), s16(pr[0] >> 16)
            elif nome == 'VTX_DIFF': x += s10(pr[0] & 1023) >> 0; y += s10((pr[0] >> 10) & 1023); z += s10((pr[0] >> 20) & 1023)
            if cur is not None: cur[1].append((x, y, z, s, t, cor, nrm))
    return prims
class Modelo:
    def __init__(self, d):
        self.d = d
        assert d[:4] == b'BMD0'
        self.mdl0 = struct.unpack_from('<I', d, 16)[0]; b = self.mdl0
        assert d[b:b + 4] == b'MDL0'; self.mdl0_tam = struct.unpack_from('<I', d, b + 4)[0]
        nomes, dados, tam, _ = dic(d, b + 8); self.nome = nomes[0]
        self.m = m = b + struct.unpack_from('<I', dados[0])[0]
        (self.tam, self.o_sbc, self.o_mat, self.o_shp, self.o_evp) = struct.unpack_from('<5I', d, m)
        self.n_node, self.n_mat, self.n_shp = d[m + 0x17], d[m + 0x18], d[m + 0x19]
        self.pos_scale = struct.unpack_from('<i', d, m + 0x1C)[0] / 4096
        self.contagens = struct.unpack_from('<4H', d, m + 0x24)
        self.caixa = struct.unpack_from('<6h', d, m + 0x2C)
        # materiais
        mo = m + self.o_mat
        o_tex, o_pal = struct.unpack_from('<HH', d, mo)
        self.mat_nomes, mdados, _, _ = dic(d, mo + 4)
        self.mat_off = [mo + struct.unpack_from('<I', x)[0] for x in mdados]
        tn, td, _, _ = dic(d, mo + o_tex); pn, pdd, _, _ = dic(d, mo + o_pal)
        self.tex = {}; self.pal = {}
        for nm, x in zip(tn, td):
            off, num, bound = struct.unpack_from('<HBB', x)
            for i in d[mo + off: mo + off + num]: self.tex[i] = nm
        for nm, x in zip(pn, pdd):
            off, num, bound = struct.unpack_from('<HBB', x)
            for i in d[mo + off: mo + off + num]: self.pal[i] = nm
        # malhas
        so = m + self.o_shp
        self.shp_nomes, sdados, self.shp_dic_tam, self.shp_dic_dados = dic(d, so)
        self.shp_off = [so + struct.unpack_from('<I', x)[0] for x in sdados]
        self.shp = []
        for o in self.shp_off:
            tag, tam, flag, odl, sdl = struct.unpack_from('<HHIII', d, o)
            self.shp.append(dict(off=o, flag=flag, dl=o + odl, tam=sdl))
        self.sbc = d[m + self.o_sbc: m + self.o_mat]
    def comandos(self, i):
        s = self.shp[i]; return lista(self.d[s['dl']: s['dl'] + s['tam']])
if __name__ == '__main__':
    import sys
    M = Modelo(open(sys.argv[1], 'rb').read())
    print('modelo', M.nome, 'tam', M.tam, 'nos', M.n_node, 'materiais', M.n_mat, 'malhas', M.n_shp, 'escala', M.pos_scale, 'contagens', M.contagens, 'caixa', M.caixa)
    print('offsets: sbc', M.o_sbc, 'mat', M.o_mat, 'shp', M.o_shp, 'evp', M.o_evp, '| mdl0 em', M.mdl0, 'tam', M.mdl0_tam, '| ficheiro', len(M.d))
    print('sbc:', M.sbc.hex())
    for i, nm in enumerate(M.mat_nomes):
        c = M.comandos(i) if i < M.n_shp else []
        pr = vertices(c)
        nv = sum(len(p[1]) for p in pr); tipos = sorted(set(p[0] for p in pr))
        usados = sorted(set(n for n, _ in c))
        print('%2d %-14s tex=%-12s pal=%-12s dl=%5d bytes  prims=%3d verts=%4d tipos=%s %s' % (i, nm, M.tex.get(i), M.pal.get(i), M.shp[i]['tam'] if i < M.n_shp else -1, len(pr), nv, tipos, usados))
    print('malhas:', M.shp_nomes[:6], '... flags', sorted(set(s['flag'] for s in M.shp)))

def pares_sbc(sbc):
    """devolve [(material, malha)] pela ordem de desenho."""
    out = []; p = 0; mat = None
    while p < len(sbc):
        c = sbc[p]; op = c & 0x1F
        if op == 0x00: p += 1
        elif op == 0x01: break
        elif op == 0x02: p += 3
        elif op == 0x03: p += 2
        elif op == 0x04: mat = sbc[p + 1]; p += 2
        elif op == 0x05: out.append((mat, sbc[p + 1])); p += 2
        elif op == 0x06: p += 4 + (1 if c & 0x20 else 0) + (1 if c & 0x40 else 0)
        elif op == 0x0B: p += 1
        else: raise ValueError('sbc desconhecido %02x em %d' % (c, p))
    return out
