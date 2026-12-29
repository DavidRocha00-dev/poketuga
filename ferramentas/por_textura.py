"""Substitui texturas num pacote NSBTX dentro do ROM, sem mudar tamanhos (nomes, formatos e dimensoes ficam iguais)."""
import sys, struct
sys.path.insert(0, '/home/claude/hg/calcada')
from nitro import narc_files, btx_tex0

BASE_NARC = '/home/claude/hg/hg-engine/base/root/a/0/4/4'

def localizar(rom, pacote):
    d = open(BASE_NARC, 'rb').read()
    s, e = narc_files(d)[pacote]
    blob = d[s:e]
    pos = rom.find(blob)
    assert pos >= 0, 'pacote nao encontrado no ROM'
    assert rom.find(blob, pos + 1) < 0, 'pacote aparece duas vezes'
    return pos, len(blob)

def bgr555(c):
    r, g, b = c
    return (r >> 3) | ((g >> 3) << 5) | ((b >> 3) << 10)

def por(rom, pos, texname, palname, grelha=None, cores=None):
    """grelha: linhas de indices; cores: lista RGB (ate ao tamanho da paleta do formato)."""
    t = btx_tex0(rom, pos)
    tex = next(x for x in t.tex if x['name'] == texname)
    w, h, f = tex['w'], tex['h'], tex['fmt']
    if grelha is not None:
        assert len(grelha) == h and len(grelha[0]) == w, (w, h)
        bits = {2: 2, 3: 4, 4: 8}[f]
        flat = [v for r in grelha for v in r]
        assert max(flat) < (1 << bits)
        out = bytearray(w * h * bits // 8)
        for i, v in enumerate(flat):
            out[i * bits // 8] |= v << (bits * i % 8)
        a = t.tex_abs(tex); rom[a:a + len(out)] = out
    if cores is not None:
        pal = next(p for p in t.pal if p['name'] == palname)
        n = {2: 4, 3: 16, 4: 256}[f]
        assert len(cores) <= n
        outros = [p for p in t.pal if p is not pal and abs(p['off'] - pal['off']) < 2 * n and p['off'] >= pal['off']]
        assert not outros, ('paleta partilhada/sobreposta', [p['name'] for p in outros])
        a = t.pal_abs(pal)
        for i, c in enumerate(cores):
            struct.pack_into('<H', rom, a + 2 * i, bgr555(c))
    return tex

def ler(rom, pos, texname, palname):
    t = btx_tex0(rom, pos)
    tex = next(x for x in t.tex if x['name'] == texname); pal = next(p for p in t.pal if p['name'] == palname)
    return t, tex, pal
