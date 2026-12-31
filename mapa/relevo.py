"""Terreno com varias alturas: sobe o que o gerador fez plano e escreve as alturas em que se anda (BDHC), com rampas."""
import struct
import genmapa as G
from genmapa import mx, orientar
def relevar(mat, xo, yo, nivel, cortes_x, cortes_z, agua=None):
    """nivel(x, y): altura do mosaico; cortes: colunas e linhas da planta onde a altura muda. (xo, yo) = canto do bloco na planta."""
    nivel_ = nivel; tx, tz = (lambda X: X / 1024 + 16 + xo), (lambda Z: Z / 1024 + 16 + yo); sai = {}
    for m, qs in mat.items():
        out = sai[m] = []; nivel = agua if agua and m in ('sea_un', 'sea_on') else nivel_
        for n, vs in qs:
            xs, ys, zs = [v[0] for v in vs], [v[1] for v in vs], [v[2] for v in vs]
            if max(ys) - min(ys) > 2:
                z = tz(min(zs)) + .4 if m == 'pond_line' else tz(max(zs)) - .3                      # margens: contam pelo principio; copas: pelo pe
                h = nivel(int(tx(sum(xs) / 4)), int(z)); out.append((n, [(v[0], v[1] + int(h * 1024)) + tuple(v[2:]) for v in vs])); continue
            X0, X1, Z0, Z1 = min(xs), max(xs), min(zs), max(zs)
            cx = [X0] + [int(mx(c - xo)) for c in cortes_x if X0 < int(mx(c - xo)) < X1] + [X1]; cz = [Z0] + [int(mx(c - yo)) for c in cortes_z if Z0 < int(mx(c - yo)) < Z1] + [Z1]
            niv = {(i, j): nivel(int(tx((cx[i] + cx[i + 1]) / 2)), int(tz((cz[j] + cz[j + 1]) / 2))) for i in range(len(cx) - 1) for j in range(len(cz) - 1)}
            if len(set(niv.values())) == 1: h = int(next(iter(niv.values())) * 1024); out.append((n, [(v[0], v[1] + h) + tuple(v[2:]) for v in vs])); continue
            q = {(v[0], v[2]): v for v in vs}; a, b, c = q[(X0, Z0)], q[(X1, Z0)], q[(X0, Z1)]
            for (i, j), h in niv.items():
                def pt(X, Z): u, w = (X - X0) / (X1 - X0), (Z - Z0) / (Z1 - Z0); return (X, vs[0][1] + int(h * 1024), Z, int(round(a[3] + (b[3] - a[3]) * u + (c[3] - a[3]) * w)), int(round(a[4] + (b[4] - a[4]) * u + (c[4] - a[4]) * w)))
                out.append((n, orientar([pt(cx[i], cz[j + 1]), pt(cx[i + 1], cz[j + 1]), pt(cx[i + 1], cz[j]), pt(cx[i], cz[j])], (0, 1, 0))))
    return sai
def bdhc(planas, rampas, xo, yo):
    """planas: (x0, z0, x1, z1, h); rampas: (x0, z0, x1, z1, altura em z1, altura em z0). mosaicos da planta; 16 unidades por mosaico, chao a 16."""
    fx = lambda v: int(round(v * 4096)); pl = [(x0, z0, x1, z1, (0, 4096, 0), 16 + 16 * h, z0) for x0, z0, x1, z1, h in planas]
    for x0, z0, x1, z1, hb, hc in rampas: d = (hc - hb) / (z1 - z0); m = (1 + d * d) ** .5; pl.append((x0, z0, x1, z1, (0, int(round(4096 / m)), int(round(4096 * d / m))), 16 + 16 * hb, z1))
    pts, nrs, cts, placas = [], [], [], []; idx = lambda l, v: l.index(v) if v in l else (l.append(v), len(l) - 1)[1]; U = lambda t, o: fx((t - o - 16) * 16)
    for x0, z0, x1, z1, n, h, zref in pl:
        k = -(n[1] * h + n[2] * (zref - yo - 16) * 16); placas.append((idx(pts, (U(x0, xo), U(z0, yo))), idx(pts, (U(x1, xo), U(z1, yo))), idx(nrs, n), idx(cts, int(round(k)))))
    zs = sorted(set(q[3] for q in pl) | set(q[1] for q in pl if q[1] > yo)); faixas, ix = [], []; ant = yo
    for z in zs: l = [i for i, q in enumerate(pl) if q[1] < z and q[3] > ant]; faixas.append((U(z, yo), len(l), len(ix))); ix += l; ant = z
    return (b'BDHC' + struct.pack('<6H', len(pts), len(nrs), len(cts), len(placas), len(faixas), len(ix)) + b''.join(struct.pack('<2i', *q) for q in pts) + b''.join(struct.pack('<3i', *q) for q in nrs)
            + struct.pack('<%di' % len(cts), *cts) + b''.join(struct.pack('<4H', *q) for q in placas) + b''.join(struct.pack('<iHH', *q) for q in faixas) + struct.pack('<%dH' % len(ix), *ix))
