"""Motor de pixel art v2.

Desenha formas em grande (sem contornos) e reduz por voto maioritario. Os contornos sao calculados ja no
tamanho final, com exatamente 1 pixel: contorno exterior a volta da silhueta e linhas interiores onde uma
peca fica a frente de outra. Tracos finos (dedos, bocas, escamas) sao riscados pixel a pixel.
"""
import math
import numpy as np
from PIL import Image, ImageDraw, ImageChops

S = 6                                                        # sobreamostragem por pixel final
CFG = {'px': 80, 'u': 1.0, 'ox': 0.0, 'oy': 0.0, 'frame': 0}  # tamanho, escala, origem da vista, frame


def setup(px=80, u=1.0, ox=0.0, oy=0.0, frame=None):
    CFG.update(px=px, u=u, ox=ox, oy=oy)
    if frame is not None:
        CFG['frame'] = frame


def _k():
    return CFG['u'] * S


def _t(x, y):
    k = _k()
    return (x - CFG['ox']) * k, (y - CFG['oy']) * k


def _rgb(c):
    c = c.lstrip('#')
    return tuple(int(c[i:i + 2], 16) for i in (0, 2, 4)) + (255,)


def _luma(c):
    r, g, b = _rgb(c)[:3]
    return 0.299 * r + 0.587 * g + 0.114 * b


# ---------- formas ----------
def ell(cx, cy, rx, ry, rot=0):
    a = math.radians(rot)
    pts = []
    for i in range(48):
        t = 2 * math.pi * i / 48
        x, y = rx * math.cos(t), ry * math.sin(t)
        pts.append(_t(cx + x * math.cos(a) - y * math.sin(a), cy + x * math.sin(a) + y * math.cos(a)))
    return lambda d: d.polygon(pts, fill=255)


def poly(points):
    pts = [_t(x, y) for x, y in points]
    return lambda d: d.polygon(pts, fill=255)


def leaf(bx, by, L, W, ang, sharp=0.75, skew=0.85):
    """Folha/pena/chama: oval pontiaguda com base em (bx,by), direcao ang (graus; 0=direita, 90=baixo)."""
    a = math.radians(ang)
    up, dn = [], []
    n = 16
    for i in range(n + 1):
        t = i / n
        w = (W / 2) * (math.sin(math.pi * (t ** skew)) ** sharp)
        x = L * t
        for sign, arr in ((1, up), (-1, dn)):
            y = sign * w
            arr.append(_t(bx + x * math.cos(a) - y * math.sin(a), by + x * math.sin(a) + y * math.cos(a)))
    pts = up + dn[::-1]
    return lambda d: d.polygon(pts, fill=255)


def _catmull(points, per=24):
    if len(points) < 3:
        (x0, y0), (x1, y1) = points
        return [(x0 + (x1 - x0) * i / per, y0 + (y1 - y0) * i / per) for i in range(per + 1)]
    p = [points[0]] + list(points) + [points[-1]]
    out = []
    for i in range(1, len(p) - 2):
        p0, p1, p2, p3 = p[i - 1], p[i], p[i + 1], p[i + 2]
        for j in range(per):
            t = j / per
            t2, t3 = t * t, t * t * t
            out.append(tuple(
                0.5 * ((2 * p1[c]) + (-p0[c] + p2[c]) * t +
                       (2 * p0[c] - 5 * p1[c] + 4 * p2[c] - p3[c]) * t2 +
                       (-p0[c] + 3 * p1[c] - 3 * p2[c] + p3[c]) * t3) for c in (0, 1)))
    out.append(points[-1])
    return out


def curve(points, w0, w1=None):
    """Tubo suave que passa pelos pontos; largura de w0 a w1 (membros, caudas, pescocos)."""
    if w1 is None:
        w1 = w0
    pts = [_t(x, y) for x, y in _catmull(points)]
    k = _k()

    def draw(d):
        n = len(pts) - 1
        for i, (x, y) in enumerate(pts):
            r = (w0 + (w1 - w0) * i / max(n, 1)) / 2 * k
            d.ellipse((x - r, y - r, x + r, y + r), fill=255)
    return draw


def blob(points, per=10):
    """Forma organica fechada que passa pelos pontos."""
    n = len(points)
    out = []
    for i in range(n):
        p0, p1, p2, p3 = points[(i - 1) % n], points[i], points[(i + 1) % n], points[(i + 2) % n]
        for j in range(per):
            t = j / per
            t2, t3 = t * t, t * t * t
            out.append(tuple(
                0.5 * ((2 * p1[c]) + (-p0[c] + p2[c]) * t +
                       (2 * p0[c] - 5 * p1[c] + 4 * p2[c] - p3[c]) * t2 +
                       (-p0[c] + 3 * p1[c] - 3 * p2[c] + p3[c]) * t3) for c in (0, 1)))
    return poly(out)


def _bres(x0, y0, x1, y1):
    dx, dy = abs(x1 - x0), -abs(y1 - y0)
    sx, sy = (1 if x0 < x1 else -1), (1 if y0 < y1 else -1)
    err = dx + dy
    out = []
    while True:
        out.append((x0, y0))
        if x0 == x1 and y0 == y1:
            return out
        e2 = 2 * err
        if e2 >= dy:
            err += dy
            x0 += sx
        if e2 <= dx:
            err += dx
            y0 += sy


# ---------- sprite ----------
class Sprite:
    def __init__(self, outline, line_for=None, rim_for=None, protect=()):
        self.px = CFG['px']
        self.u = CFG['u']
        self.small = False
        self.size = (self.px * S, self.px * S)
        self.img = Image.new('RGBA', self.size, (0, 0, 0, 0))
        self.ids = Image.new('I', self.size, 0)      # que peca esta em cada ponto (0 = fundo)
        self.nid = 0
        self.id_line = {}                            # cor de linha da familia de cada peca
        self.outline = outline
        self.line_for = line_for or {}
        self.rim_for = rim_for or {}
        self.protect = set(protect) | {'#ffffff'}
        self.cut_bottom = False
        self.stamps = []
        self.strokes = []

    # ----- desenho -----
    def _mask(self, shapes):
        if callable(shapes):
            shapes = [shapes]
        mask = Image.new('L', self.size, 0)
        d = ImageDraw.Draw(mask)
        for s in shapes:
            s(d)
        return mask

    def _shift(self, mask, dx, dy):
        k = _k()
        return mask.transform(self.size, Image.AFFINE, (1, 0, -dx * k, 0, 1, -dy * k))

    def part(self, shapes, base, shadow=None, hi=None, ow=1.0, sd=(2.2, 2.6), hd=(1.3, 1.6), outline=None,
             keep=False):
        """Uma peca. ow>0: peca com contorno proprio. ow=0: pormenor pintado sobre a peca que esta por baixo."""
        mask = self._mask(shapes)
        if ow > 0 or self.nid == 0:
            self.nid += 1
            self.id_line[self.nid] = outline or self.line_for.get(base, self.outline)
            self.ids.paste(self.nid, mask=mask)
        else:
            free = (np.asarray(mask) > 0) & (np.asarray(self.ids) == 0)
            if free.any():
                self.ids.paste(self.nid, mask=Image.fromarray((free * 255).astype(np.uint8)))
        self.img.paste(_rgb(base), mask=mask)
        if shadow:
            sh = ImageChops.subtract(mask, self._shift(mask, -sd[0], -sd[1]))
            self.img.paste(_rgb(shadow), mask=sh)
        if hi:
            h = ImageChops.subtract(mask, self._shift(mask, hd[0], hd[1]))
            self.img.paste(_rgb(hi), mask=h)
        return mask

    def inside(self, mask, shapes, color):
        """Pinta formas so dentro da mascara de uma peca (sombras projetadas, marcas, riscas)."""
        tmp = self._mask(shapes)
        self.img.paste(_rgb(color), mask=ImageChops.multiply(tmp, mask))

    def stroke(self, points, color):
        """Traco de 1 pixel, limpo (sem cantos duplos), preso a peca que esta por baixo do seu ponto medio."""
        u, ox, oy = self.u, CFG['ox'], CFG['oy']
        samp = _catmull(list(points), per=16)
        px = [(int(math.floor((x - ox) * u)), int(math.floor((y - oy) * u))) for x, y in samp]
        out = []
        for (x0, y0), (x1, y1) in zip(px[:-1], px[1:]):
            for p in _bres(x0, y0, x1, y1):
                if not out or out[-1] != p:
                    out.append(p)
        if not out:
            out = px[:1]
        i = 1
        while i < len(out) - 1:
            a, b, c = out[i - 1], out[i], out[i + 1]
            if (a[0] == b[0] or a[1] == b[1]) and (c[0] == b[0] or c[1] == b[1]) and a[0] != c[0] and a[1] != c[1]:
                out.pop(i)
            else:
                i += 1
        mx, my = _t(*samp[len(samp) // 2])
        owner = 0
        if 0 <= mx < self.size[0] and 0 <= my < self.size[1]:
            owner = int(self.ids.getpixel((int(mx), int(my))))
        self.strokes.append((out, color, owner))

    def stamp(self, x, y, rows, legend):
        """Carimbo de pixel art exato (olhos, bocas, dentes), aplicado no fim."""
        self.stamps.append((int(round((x - CFG['ox']) * self.u)), int(round((y - CFG['oy']) * self.u)), rows, legend))

    # ----- reducao e contornos -----
    def render(self):
        N = self.px
        arr = np.array(self.img)
        packed = arr.view(np.uint32).reshape(N * S, N * S)
        ids = np.asarray(self.ids).astype(np.int64)
        pid = np.zeros((N, N), np.int64)
        col = np.zeros((N, N), np.uint32)
        for y in range(N):
            for x in range(N):
                ib = ids[y * S:(y + 1) * S, x * S:(x + 1) * S].ravel()
                vals, counts = np.unique(ib, return_counts=True)
                p = int(vals[counts.argmax()])
                pid[y, x] = p
                if p:
                    cb = packed[y * S:(y + 1) * S, x * S:(x + 1) * S].ravel()[ib == p]
                    v, c = np.unique(cb, return_counts=True)
                    col[y, x] = v[c.argmax()]
        fill = col.view(np.uint8).reshape(N, N, 4).copy()
        res = fill.copy()
        opaque = pid > 0
        # linhas interiores: no pixel da peca de tras, com a cor mais escura das duas familias
        P = np.pad(pid, 1)
        best = np.zeros((N, N), np.int64)
        for dy, dx in ((-1, 0), (1, 0), (0, -1), (0, 1)):
            nb = P[1 + dy:1 + dy + N, 1 + dx:1 + dx + N]
            best = np.maximum(best, np.where(opaque & (nb > pid), nb, 0))
        inner = best > 0
        for y, x in np.argwhere(inner):
            la, lb = self.id_line[int(pid[y, x])], self.id_line[int(best[y, x])]
            res[y, x] = _rgb(la if _luma(la) < _luma(lb) else lb)
        # contorno exterior: 1 pixel a volta da silhueta; mais claro do lado da luz (cima/esquerda)
        Pm = np.pad(opaque, 1)
        up, down = Pm[0:N, 1:N + 1], Pm[2:N + 2, 1:N + 1]
        left, right = Pm[1:N + 1, 0:N], Pm[1:N + 1, 2:N + 2]
        grow = ~opaque & (up | down | left | right)
        res[grow] = _rgb(self.outline)
        if self.rim_for:
            rim = {_rgb(a)[:3]: _rgb(b) for a, b in self.rim_for.items()}
            # lado da luz decidido pela direcao da silhueta (sem pontilhado nas diagonais)
            opf = opaque.astype(np.float64)
            R = 3
            Pf = np.pad(opf, R)
            vx = np.zeros((N, N))
            vy = np.zeros((N, N))
            for dy in range(-R, R + 1):
                for dx in range(-R, R + 1):
                    w = Pf[R + dy:R + dy + N, R + dx:R + dx + N]
                    vx += w * dx
                    vy += w * dy
            nrm = np.sqrt(vx * vx + vy * vy) + 1e-9
            lit = grow & (((-vx / nrm) * -0.51 + (-vy / nrm) * -0.86) > 0.42)
            for y, x in np.argwhere(lit):
                for dy, dx in ((1, 0), (0, 1), (0, -1), (-1, 0), (1, 1), (1, -1), (-1, 1), (-1, -1)):
                    yy, xx = y + dy, x + dx
                    if 0 <= yy < N and 0 <= xx < N and opaque[yy, xx]:
                        c = rim.get(tuple(int(v) for v in fill[yy, xx, :3]))
                        if c:
                            res[y, x] = c
                        break
        alpha = opaque | grow
        line = inner | grow
        # limpeza: pixeis isolados tomam a cor vizinha mais comum
        prot = {_rgb(c) for c in self.protect}
        cur = res.copy()
        for y in range(N):
            for x in range(N):
                if not opaque[y, x] or line[y, x]:
                    continue
                c = tuple(int(v) for v in cur[y, x])
                if c in prot:
                    continue
                around = [tuple(int(v) for v in cur[y + dy, x + dx]) for dy in (-1, 0, 1) for dx in (-1, 0, 1)
                          if (dx or dy) and 0 <= y + dy < N and 0 <= x + dx < N and alpha[y + dy, x + dx]]
                if around and c not in around:
                    four = [tuple(int(v) for v in cur[y + dy, x + dx]) for dy, dx in ((-1, 0), (1, 0), (0, -1), (0, 1))
                            if 0 <= y + dy < N and 0 <= x + dx < N and opaque[y + dy, x + dx] and not line[y + dy, x + dx]]
                    pool = four or around
                    res[y, x] = max(set(pool), key=pool.count)
        # tracos finos
        for pts, color, owner in self.strokes:
            rgb = _rgb(color)
            for x, y in pts:
                if 0 <= x < N and 0 <= y < N and opaque[y, x] and not inner[y, x] and (owner == 0 or pid[y, x] == owner):
                    res[y, x] = rgb
        # carimbos
        for x0, y0, rows, legend in self.stamps:
            for j, row in enumerate(rows):
                for i, ch in enumerate(row):
                    if ch != '.' and 0 <= y0 + j < N and 0 <= x0 + i < N:
                        res[y0 + j, x0 + i] = _rgb(legend[ch])
        return Image.fromarray(res, 'RGBA')


def colors_of(img):
    arr = np.array(img).reshape(-1, 4)
    return {tuple(int(v) for v in c[:3]) for c in arr if c[3] > 0}


def count_colors(img):
    return len(colors_of(img))
