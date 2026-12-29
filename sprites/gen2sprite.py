"""Converte uma ilustracao gerada (fundo magenta) num sprite de 80x80 com <=15 cores, cores de acento preservadas e contorno a cores.
uso: gen2sprite.py entrada saida.png [largura_max altura_max]"""
import sys
import colorsys
import numpy as np
from PIL import Image


def _components(op):
    h, w = op.shape
    lab = np.zeros((h, w), int)
    n = 0
    sizes = [0]
    for y in range(h):
        for x in range(w):
            if op[y, x] and not lab[y, x]:
                n += 1
                st = [(y, x)]
                lab[y, x] = n
                c = 0
                while st:
                    cy, cx = st.pop()
                    c += 1
                    for dy, dx in ((1, 0), (-1, 0), (0, 1), (0, -1)):
                        yy, xx = cy + dy, cx + dx
                        if 0 <= yy < h and 0 <= xx < w and op[yy, xx] and not lab[yy, xx]:
                            lab[yy, xx] = n
                            st.append((yy, xx))
                sizes.append(c)
    return lab, sizes


def palette(px, ncol, n_acc=4, iters=12):
    """Paleta com cores de acento garantidas: as cores mais saturadas e raras nao se perdem na quantizacao."""
    px = px.astype(float)
    hsv = np.array([colorsys.rgb_to_hsv(*(p / 255.0)) for p in px])
    sat = hsv[:, 1] * hsv[:, 2]
    main = Image.fromarray(px.astype(np.uint8).reshape(1, -1, 3), 'RGB').quantize(ncol - n_acc, method=Image.MEDIANCUT, dither=Image.NONE)
    cen = [np.array(c, float) for c in np.array(main.getpalette()[:(ncol - n_acc) * 3]).reshape(-1, 3)]
    # acentos: pixeis muito saturados que ficam longe de todos os centros
    for _ in range(n_acc):
        d = np.min([np.sum((px - c) ** 2, axis=1) for c in cen], axis=0)
        score = d * (0.25 + sat)
        i = int(np.argmax(score))
        if d[i] < 30 ** 2:
            break
        cen.append(px[i].copy())
    cen = np.array(cen)
    for _ in range(iters):
        d = ((px[:, None, :] - cen[None, :, :]) ** 2).sum(axis=2)
        lab = d.argmin(axis=1)
        for k in range(len(cen)):
            sel = px[lab == k]
            if len(sel):
                # os acentos puxam para a cor mais viva do grupo, para nao ficarem baços
                cen[k] = sel.mean(axis=0) if k < ncol - n_acc else np.percentile(sel, 60, axis=0)
    for k in range(ncol - n_acc, len(cen)):                       # avivar um pouco os acentos
        h, s_, v = colorsys.rgb_to_hsv(*(cen[k] / 255.0))
        cen[k] = np.array(colorsys.hsv_to_rgb(h, min(1.0, s_ * 1.25), min(1.0, v * 1.12))) * 255
    return cen.round().astype(int)


def background(a):
    """Mascara do fundo: cor tirada dos cantos; fundos saturados (magenta, verde) saem em todo o lado, fundo branco so o que liga a beira."""
    h, w, _ = a.shape
    cs = np.concatenate([a[:6, :6].reshape(-1, 3), a[:6, -6:].reshape(-1, 3), a[-6:, :6].reshape(-1, 3), a[-6:, -6:].reshape(-1, 3)])
    bg = np.median(cs, axis=0)
    dist = np.sqrt(((a - bg) ** 2).sum(axis=2))
    sat = bg.max() - bg.min()
    if sat > 120:
        return dist < 115, bg
    cand = dist < 38
    seen = np.zeros((h, w), bool)
    st = [(y, x) for y in range(h) for x in (0, w - 1)] + [(y, x) for x in range(w) for y in (0, h - 1)]
    while st:
        y, x = st.pop()
        if 0 <= y < h and 0 <= x < w and cand[y, x] and not seen[y, x]:
            seen[y, x] = True
            st += [(y + 1, x), (y - 1, x), (y, x + 1), (y, x - 1)]
    return seen, bg


def convert(src, maxw=80, maxh=79, ncol=15, base=77, thr=0.6, minc=6, pure_holes=False, clean=False, mode=False, ink=1.0):
    im = Image.open(src).convert('RGB')
    a = np.asarray(im).astype(float)
    r, g, b = a[..., 0], a[..., 1], a[..., 2]
    mag, bg = background(a)
    if pure_holes:
        # fundo branco preso dentro do desenho (entre patas, laco da cauda): manchas grandes de branco puro tambem saem
        pure = (np.sqrt(((a - bg) ** 2).sum(axis=2)) < 16) & ~mag
        lab, sizes = _components(pure)
        for i, sz in enumerate(sizes):
            if i and sz >= 45:
                mag = mag | (lab == i)
    a2 = a.copy()
    if bg[0] > 180 and bg[2] > 180 and bg[1] < 110:                 # reflexo magenta
        spill = np.clip(np.minimum(r, b) - g, 0, None)
        a2[..., 0] = r - spill * 0.85
        a2[..., 2] = b - spill * 0.85
        a2 += (spill * 0.55)[..., None]
    elif bg[1] > 180 and bg[0] < 110 and bg[2] < 110:               # reflexo verde
        spill = np.clip(g - np.maximum(r, b), 0, None)
        a2[..., 1] = g - spill * 0.9
    a2 = a2.clip(0, 255)
    alpha = (~mag).astype(float)
    ys, xs = np.where(alpha > 0)
    x0, x1, y0, y1 = xs.min(), xs.max() + 1, ys.min(), ys.max() + 1
    a2, alpha = a2[y0:y1, x0:x1], alpha[y0:y1, x0:x1]
    k = min(maxw / a2.shape[1], maxh / a2.shape[0])
    w, h = max(1, round(a2.shape[1] * k)), max(1, round(a2.shape[0] * k))
    pre = (a2 * alpha[..., None]).astype(np.uint8)
    srgb = np.asarray(Image.fromarray(pre, 'RGB').resize((w, h), Image.BOX)).astype(float)
    sa = np.asarray(Image.fromarray((alpha * 255).astype(np.uint8), 'L').resize((w, h), Image.BOX)).astype(float) / 255.0
    op = sa > thr
    lab, sizes = _components(op)
    for i, s in enumerate(sizes):
        if i and s < minc:
            op[lab == i] = False
    rgb = (srgb / np.maximum(sa[..., None], 0.01)).clip(0, 255)
    pal = palette(rgb[op], ncol)
    d = ((rgb[:, :, None, :] - pal[None, None, :, :]) ** 2).sum(axis=3)
    idx = d.argmin(axis=2)
    if mode:
        # fonte em alta resolucao: cada pixel do sprite fica com a cor MAIS FREQUENTE do seu bloco (nao a media), para o pixel art sair nitido.
        # ink > 1 da mais peso as cores escuras (contornos e olhos nao desaparecem quando o bloco tem varios pixeis logicos).
        H, W = a2.shape[:2]
        full = np.zeros((H, W), np.int16)
        for y in range(0, H, 64):
            blk = a2[y:y + 64]
            full[y:y + 64] = ((blk[:, :, None, :] - pal[None, None, :, :]) ** 2).sum(axis=3).argmin(axis=2)
        lum = pal @ np.array([0.3, 0.59, 0.11])
        wgt = np.where(lum < 70, ink, 1.0)
        ysb = np.linspace(0, H, h + 1).round().astype(int)
        xsb = np.linspace(0, W, w + 1).round().astype(int)
        for y in range(h):
            for x in range(w):
                if not op[y, x]:
                    continue
                fb = full[ysb[y]:ysb[y + 1], xsb[x]:xsb[x + 1]]
                ab = alpha[ysb[y]:ysb[y + 1], xsb[x]:xsb[x + 1]] > 0
                if ab.any():
                    c = np.bincount(fb[ab], minlength=len(pal)) * wgt
                    idx[y, x] = int(c.argmax())
        rgb = pal[idx].astype(float)
    if clean:
        # limpeza do pixel: pixeis sozinhos no meio de outra cor passam a cor mais comum a volta (menos acentos, brilhos e pretos)
        lum = pal @ np.array([0.3, 0.59, 0.11])
        keep = set(range(len(pal) - 4, len(pal))) | {int(np.argmax(lum)), int(np.argmin(lum))}
        new = idx.copy()
        for y in range(1, h - 1):
            for x in range(1, w - 1):
                if not op[y, x] or idx[y, x] in keep or not op[y - 1:y + 2, x - 1:x + 2].all():
                    continue
                nb = [idx[y + dy, x + dx] for dy in (-1, 0, 1) for dx in (-1, 0, 1) if (dy or dx)]
                if nb.count(idx[y, x]) == 0:
                    new[y, x] = max(set(nb), key=nb.count)
        idx = new
    out = np.zeros((h, w, 4), np.uint8)
    out[op, :3] = pal[idx[op]]
    out[op, 3] = 255
    # contorno a cores: a beira escurece para a cor da paleta mais proxima da propria cor escurecida (mais do lado da sombra)
    P = np.pad(op, 1)
    up, down, left, right = P[:-2, 1:-1], P[2:, 1:-1], P[1:-1, :-2], P[1:-1, 2:]
    edge = op & ~(up & down & left & right)
    lit = edge & (~up | ~left) & down & right
    phsv = np.array([colorsys.rgb_to_hsv(*(c / 255.0)) for c in pal])
    for y, x in zip(*np.where(edge)):
        f = 0.62 if lit[y, x] else 0.38
        t = rgb[y, x] * f
        h0, s0, v0 = colorsys.rgb_to_hsv(*(rgb[y, x] / 255.0))
        dh = np.abs(phsv[:, 0] - h0)
        dh = np.minimum(dh, 1 - dh)
        ok = (phsv[:, 1] < 0.3) | (dh < 0.1) if s0 >= 0.3 else (phsv[:, 1] < 0.45) | (dh < 0.08)
        d2 = ((pal - t) ** 2).sum(axis=1) + np.where(ok, 0, 1e9)
        out[y, x, :3] = pal[d2.argmin()]
    res = Image.new('RGBA', (80, 80), (0, 0, 0, 0))
    res.paste(Image.fromarray(out, 'RGBA'), ((80 - w) // 2, base - h))
    return res


if __name__ == '__main__':
    a = sys.argv
    im = convert(a[1], int(a[3]) if len(a) > 3 else 80, int(a[4]) if len(a) > 4 else 79)
    im.save(a[2])
    cols = {p[:3] for p in im.getdata() if p[3]}
    print(a[2], im.getbbox(), 'cores', len(cols))
