"""Cabecalhos, matrizes e ficheiros de mapa do HeartGold (US)."""
import struct, sys
sys.path.insert(0, '/home/claude/hg/calcada')
from nitro import narc_files
B = '/home/claude/hg/hg-engine/base/'
ARM9 = open(B + 'arm9.bin', 'rb').read()
TAB = 0xF6BE0
def cab(n):
    r = ARM9[TAB + 24 * n: TAB + 24 * n + 24]
    wild, area, unk, matriz, scr, lvl, txt, md, mn, ev, loc, ic = struct.unpack_from('<BBHHHHHHHHBB', r)
    return dict(n=n, wild=wild, area=area, matriz=matriz, scr=scr, lvl=lvl, txt=txt, musica=(md, mn), ev=ev, loc=loc, resto=r[19:].hex())
def narc(p):
    d = open(B + 'root/a/' + p, 'rb').read(); return d, narc_files(d)
def matriz(n):
    d, fs = narc('0/4/1'); s, e = fs[n]; m = d[s:e]
    w, h, temcab, temalt, nl = m[0], m[1], m[2], m[3], m[4]
    p = 5 + nl; nome = m[5:5 + nl].decode('ascii', 'replace')
    cabs = alts = None
    if temcab: cabs = struct.unpack_from('<%dH' % (w * h), m, p); p += 2 * w * h
    if temalt: alts = m[p:p + w * h]; p += w * h
    mapas = struct.unpack_from('<%dH' % (w * h), m, p)
    return dict(w=w, h=h, nome=nome, cabs=cabs, alts=alts, mapas=mapas)
def mapa(n):
    d, fs = narc('0/6/5'); s, e = fs[n]; m = d[s:e]
    perm, pred, mdl, bdhc = struct.unpack_from('<4I', m, 0)
    bgs = struct.unpack_from('<HH', m, 16)                 # HGSS: assinatura 0x1234 + tamanho
    p = 16
    if bgs[0] == 0x1234: p += 4 + bgs[1]
    o = dict(perm=(p, perm)); p += perm; o['pred'] = (p, pred); p += pred; o['mdl'] = (p, mdl); p += mdl; o['bdhc'] = (p, bdhc)
    return m, o, s
def predios(m, o):
    p, n = o['pred']; out = []
    for k in range(n // 48):
        r = m[p + 48 * k: p + 48 * k + 48]
        idm = struct.unpack_from('<I', r, 0)[0]
        x, y, z = [v / 4096 for v in struct.unpack_from('<3i', r, 4)]
        rot = struct.unpack_from('<3i', r, 16); esc = [v / 4096 for v in struct.unpack_from('<3i', r, 28)]
        out.append(dict(k=k, id=idm, x=round(x, 2), y=round(y, 2), z=round(z, 2), rot=rot, esc=esc))
    return out
if __name__ == '__main__':
    achados = [c for c in map(cab, range(540)) if c['txt'] == 542]
    for c in achados: print(c)
    M = matriz(0); print('matriz 0:', M['w'], M['h'], M['nome'])
    for c in achados:
        cel = [(i % M['w'], i // M['w'], M['mapas'][i]) for i, h in enumerate(M['cabs']) if h == c['n']]
        print('celulas (x, y, mapa):', cel)
