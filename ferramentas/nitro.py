"""Leitura de NARC e de pacotes de texturas NSBTX (BTX0/TEX0) da DS."""
import struct
from PIL import Image

def narc_files(data):
    assert data[:4] == b'NARC'
    off = 16
    assert data[off:off+4] == b'BTAF'
    size, n = struct.unpack_from('<II', data, off+4)
    ents = [struct.unpack_from('<II', data, off+12+8*i) for i in range(n)]
    off += size
    assert data[off:off+4] == b'BTNF'
    off += struct.unpack_from('<I', data, off+4)[0]
    assert data[off:off+4] == b'GMIF'
    base = off + 8
    return [(base+s, base+e) for s, e in ents]

def dict_read(data, off, elem):
    n = data[off+1]
    p = off + 4
    p += 8 + 4*n                 # bloco desconhecido
    esz, dsz = struct.unpack_from('<HH', data, p); p += 4
    assert esz == elem, (esz, elem)
    info = [data[p+elem*i:p+elem*(i+1)] for i in range(n)]
    infop = [p+elem*i for i in range(n)]
    p += elem*n
    names = [data[p+16*i:p+16*(i+1)].rstrip(b'\0').decode('ascii', 'replace') for i in range(n)]
    return names, info, infop

class Tex0:
    def __init__(self, data, base):
        self.d, self.b = data, base
        assert data[base:base+4] == b'TEX0', data[base:base+4]
        d, b = data, base
        self.texinfo_off = struct.unpack_from('<H', d, b+0x0E)[0]
        self.texdata_off = struct.unpack_from('<I', d, b+0x14)[0]
        self.ctex_off = struct.unpack_from('<I', d, b+0x24)[0]
        self.ctexinfo_off = struct.unpack_from('<I', d, b+0x28)[0]
        self.palsize = struct.unpack_from('<I', d, b+0x30)[0] << 3
        self.palinfo_off = struct.unpack_from('<I', d, b+0x34)[0]
        self.paldata_off = struct.unpack_from('<I', d, b+0x38)[0]
        tn, ti, _ = dict_read(d, b+self.texinfo_off, 8)
        self.tex = []
        for name, inf in zip(tn, ti):
            o, prm, w2, _u = struct.unpack_from('<HHHH', inf)
            fmt = (prm >> 10) & 7
            w = 8 << ((prm >> 4) & 7); h = 8 << ((prm >> 7) & 7)
            self.tex.append(dict(name=name, off=o << 3, fmt=fmt, w=w, h=h, c0=(prm >> 13) & 1, prm=prm))
        pn, pi, _ = dict_read(d, b+self.palinfo_off, 4)
        self.pal = [dict(name=n, off=struct.unpack_from('<H', i)[0] << 3) for n, i in zip(pn, pi)]
    def tex_abs(self, t):
        return self.b + (self.ctex_off if t['fmt'] == 5 else self.texdata_off) + t['off']
    def pal_abs(self, p):
        return self.b + self.paldata_off + p['off']
    def colors(self, p, n):
        a = self.pal_abs(p)
        out = []
        for i in range(n):
            if a+2*i+2 > len(self.d): break
            v = struct.unpack_from('<H', self.d, a+2*i)[0]
            out.append(((v & 31) << 3, ((v >> 5) & 31) << 3, ((v >> 10) & 31) << 3))
        return out
    def image(self, t, p):
        w, h, f = t['w'], t['h'], t['fmt']
        a = self.tex_abs(t); d = self.d
        im = Image.new('RGBA', (w, h))
        px = im.load()
        ncol = {1: 32, 2: 4, 3: 16, 4: 256, 6: 8}.get(f)
        if ncol is None: return im
        col = self.colors(p, ncol)
        for y in range(h):
            for x in range(w):
                i = y*w + x
                al = 255
                if f == 2: c = (d[a + i//4] >> (2*(i % 4))) & 3
                elif f == 3: c = (d[a + i//2] >> (4*(i % 2))) & 15
                elif f == 4: c = d[a+i]
                elif f == 1: c = d[a+i] & 31; al = (d[a+i] >> 5) * 255 // 7
                elif f == 6: c = d[a+i] & 7; al = (d[a+i] >> 3) * 255 // 31
                if f in (2, 3, 4) and t['c0'] and c == 0: al = 0
                r, g, b = col[c] if c < len(col) else (255, 0, 255)
                px[x, y] = (r, g, b, al)
        return im

def btx_tex0(data, start):
    assert data[start:start+4] == b'BTX0', data[start:start+4]
    nsec = struct.unpack_from('<H', data, start+14)[0]
    o = struct.unpack_from('<I', data, start+16)[0]
    return Tex0(data, start+o)
