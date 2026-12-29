"""Motor v3: corpos construidos em volume (3D), iluminados e passados a pixel art.

O modelo e feito de volumes simples (elipsoides, cones redondos, laminas, triangulos). Volumes do mesmo grupo
fundem-se suavemente (o tronco fica uma forma so). A vista e ortografica, a tres quartos. Os contornos sao
calculados no tamanho final: 1 pixel a volta da silhueta e linhas interiores so onde uma forma tapa outra.
"""
import os
import math
import ctypes
import subprocess
import numpy as np
from PIL import Image
from engine import CFG, _rgb, _luma, _catmull, _bres

HERE = os.path.dirname(os.path.abspath(__file__))
_SRC, _LIB = os.path.join(HERE, 'r3d.c'), os.path.join(HERE, 'libr3d.so')
if not os.path.exists(_LIB) or os.path.getmtime(_LIB) < os.path.getmtime(_SRC):
    subprocess.check_call(['gcc', '-O3', '-march=native', '-ffast-math', '-shared', '-fPIC', _SRC, '-o', _LIB, '-lm'])
_lib = ctypes.CDLL(_LIB)
NP = 28


def V3(*a):
    if len(a) == 1:
        return np.array(a[0], float)
    return np.array(a, float)


def unit(v):
    v = np.array(v, float)
    n = np.linalg.norm(v)
    return v / n if n > 1e-12 else v


def rot(yaw=0.0, pitch=0.0, roll=0.0):
    """Rotacao (graus). yaw>0 vira a frente para o lado esquerdo do bicho (o lado da camara); pitch>0 levanta."""
    a, b, c = (math.radians(t) for t in (yaw, pitch, roll))
    Ry = np.array([[math.cos(a), 0, math.sin(a)], [0, 1, 0], [-math.sin(a), 0, math.cos(a)]])
    Rp = np.array([[math.cos(b), -math.sin(b), 0], [math.sin(b), math.cos(b), 0], [0, 0, 1]])
    Rr = np.array([[1, 0, 0], [0, math.cos(c), -math.sin(c)], [0, math.sin(c), math.cos(c)]])
    return Ry @ Rp @ Rr


class Frame:
    """Referencial local: x = frente, y = cima, z = direita do bicho."""

    def __init__(self, o=(0, 0, 0), M=None):
        self.o = np.array(o, float)
        self.M = np.eye(3) if M is None else np.array(M, float)

    def p(self, x, y=None, z=None):
        v = np.array(x if y is None else (x, y, z), float)
        return self.o + self.M @ v

    def v(self, x, y=None, z=None):
        v = np.array(x if y is None else (x, y, z), float)
        return self.M @ v

    def sub(self, o=(0, 0, 0), yaw=0.0, pitch=0.0, roll=0.0):
        return Frame(self.p(o), self.M @ rot(yaw, pitch, roll))


WORLD = Frame()


# Vista alternativa para tirar as costas dos mesmos modelos: {'dyaw': 180, 'zoom': 1.25, 'pitch': 16, 'cull': True, 'far': -1}
VIEW = {}


def far_side():
    """Sinal de z do lado de la (o lado afastado da camara): +1 nas frentes, -1 nas costas."""
    return VIEW.get('far', 1)


class Model:
    def __init__(self, outline):
        self.outline = outline
        self.fams = []
        self.prims = []
        self.ng = 0
        self.nl = 0
        self.strokes = []
        self.stamps = []
        self.overlays = []
        self.V = np.eye(3)
        self.t = np.zeros(3)
        self.sc = None
        self.nsc = 0

    # ----- familias de cor -----
    def fam(self, base, shadow=None, hi=None, line=None, rim=None, deep=None):
        """Familia de cor com ate 4 tons: sombra funda, sombra, base e luz."""
        sh = shadow or base
        self.fams.append({'ramp': (deep or sh, sh, base, hi or base), 'line': line or self.outline,
                          'rim': rim or line or self.outline})
        return len(self.fams) - 1

    # ----- volumes -----
    def group(self, k=1.2):
        self.ng += 1
        return (self.ng, k)

    def _add(self, kind, fam, g, lid, tone, decal, **data):
        if g is None:
            g = self.group(0.0)
        if lid is None:
            self.nl += 1
            lid = self.nl
        sc = self.sc if self.sc is not None else lid
        self.prims.append(dict(kind=kind, fam=fam, g=g[0], k=g[1], lid=lid, tone=tone, decal=decal, sc=sc, **data))
        return lid

    def shade_class(self, on=True):
        """As pecas criadas a seguir ficam na mesma classe de sombra (nao fazem sombra umas as outras)."""
        if on:
            self.nsc -= 1
            self.sc = self.nsc
        else:
            self.sc = None

    def newlid(self):
        self.nl += 1
        return self.nl

    def ell(self, c, r, fam, g=None, F=None, lid=None, tone=0, decal=None):
        """Elipsoide. Com F, o centro e local e os raios seguem os eixos de F (frente, cima, lado)."""
        if F is None:
            F = WORLD
        if np.isscalar(r):
            r = (r, r, r)
        return self._add(0, fam, g, lid, tone, decal, c=F.p(c), R=F.M.T.copy(), r=np.array(r, float))

    def cone(self, a, b, r1, r2, fam, g=None, lid=None, tone=0, decal=None, flat=1.0, nrm=None):
        """Cone redondo de a (raio r1) a b (raio r2). flat<1 achata-o segundo a direcao nrm (folhas, penas)."""
        a, b = np.array(a, float), np.array(b, float)
        x = unit(b - a)
        h = float(np.linalg.norm(b - a))
        if nrm is None:
            nrm = (0, 0, 1) if abs(x[2]) < 0.9 else (0, 1, 0)
        z = np.array(nrm, float)
        z = unit(z - x * float(z @ x))
        y = np.cross(z, x)
        return self._add(1, fam, g, lid, tone, decal, a=a, R=np.array([x, y, z]), s=np.array([1.0, 1.0, flat]),
                         h=max(h, 1e-3), r1=float(r1), r2=float(r2))

    def tri(self, a, b, c, th, fam, g=None, lid=None, tone=0, decal=None):
        return self._add(2, fam, g, lid, tone, decal, v=np.array([a, b, c], float), th=float(th))

    def limb(self, pts, rs, fam, g=None, lid=None, tone=0, decal=None):
        """Membro articulado: cadeia de cones redondos pelos pontos, com os raios dados."""
        if lid is None:
            lid = self.newlid()
        if g is None:
            g = self.group(0.6)
        for i in range(len(pts) - 1):
            self.cone(pts[i], pts[i + 1], rs[i], rs[i + 1], fam, g, lid, tone, decal)
        return lid

    def blade(self, base, tip, w, th, nrm, fam, g=None, lid=None, tone=0, decal=None, belly=0.42, r0=0.3, r1=0.25):
        """Folha/pena/espinho achatado: estreita na base, mais larga a 'belly' do comprimento, ponta afiada."""
        base, tip = np.array(base, float), np.array(tip, float)
        if lid is None:
            lid = self.newlid()
        if g is None:
            g = self.group(0.4)
        mid = base + (tip - base) * belly
        fl = max(th / w, 0.08)
        self.cone(base, mid, w * r0, w / 2, fam, g, lid, tone, None, flat=fl, nrm=nrm)
        self.cone(mid, tip, w / 2, r1, fam, g, lid, tone, decal, flat=fl, nrm=nrm)
        return lid

    # ----- camara -----
    def camera(self, yaw=40.0, pitch=14.0, at=(40.0, 72.0), origin=(0, 0, 0), scale=1.0, roll=0.0):
        """Ortografica. yaw: quanto o bicho roda para a camara (0 = perfil a olhar para a esquerda, 90 = de frente).
        roll: inclina a imagem (graus, positivo = roda no sentido dos ponteiros do relogio), para voos e saltos."""
        if VIEW:
            yaw = VIEW.get('yaw', yaw)
            yaw += VIEW.get('dyaw', 0)
            pitch = VIEW.get('pitch', pitch)
            scale *= VIEW.get('zoom', 1.0)
        self.cull = bool(VIEW.get('cull', False))
        t, f, r = math.radians(yaw), math.radians(pitch), math.radians(roll)
        A = np.array([[-math.cos(t), 0, -math.sin(t)],
                      [0, -1, 0],
                      [-math.sin(t), 0, math.cos(t)]])
        Pm = np.array([[1, 0, 0], [0, math.cos(f), -math.sin(f)], [0, math.sin(f), math.cos(f)]])
        Rz = np.array([[math.cos(r), -math.sin(r), 0], [math.sin(r), math.cos(r), 0], [0, 0, 1]])
        self.V = (Rz @ Pm @ A) * scale
        self.scale = scale
        self.t = np.array([at[0], at[1], 0.0]) - self.V @ np.array(origin, float)

    def to_cam(self):
        """Direcao (no espaco do modelo) que aponta para a camara."""
        return -(self.V[2] / self.scale)

    def proj(self, p):
        q = self.V @ np.array(p, float) + self.t
        return float(q[0]), float(q[1])

    # ----- pormenores 2D por cima -----
    def stroke(self, pts3, color, lid=None, on=None):
        """Traco de 1 pixel por pontos 3D; com lid, so risca em cima dessa peca; com on, so por cima dessas cores."""
        if VIEW.get('mini') and not VIEW.get('keep'):
            return                                   # nas miniaturas de 32x32 os riscos finos so fazem ruido
        self.strokes.append(([self.proj(p) for p in pts3], color, lid, on, [self.depth(p) for p in pts3]))

    def depth(self, p):
        return float((self.V @ np.array(p, float) + self.t)[2])

    def stroke2(self, pts2, color, lid=None, on=None):
        self.strokes.append((list(pts2), color, lid, on, None))

    def stamp(self, p, rows, legend, dx=0, dy=0, center=True):
        if VIEW.get('mini') and not VIEW.get('keep'):
            # miniaturas: so ficam os olhos, reduzidos a um ponto escuro; o resto dos carimbos nao cabe
            if 'I' not in legend or 'K' not in legend or len(p) != 3:
                return
            rows = ['KK', 'KK'] if self.scale >= VIEW.get('eye2', 0.3) else ['K', 'K']
            legend = {'K': legend['K']}
            dx = dy = 0
            center = True
        x, y = self.proj(p) if len(p) == 3 else p
        anchor = (x, y, self.depth(p)) if len(p) == 3 else None
        if center:
            x -= len(rows[0]) / 2.0
            y -= len(rows) / 2.0
        self.stamps.append((x + dx, y + dy, rows, legend, anchor))

    def overlay(self, p, rows, legend, dx=0, dy=0, center=True):
        """Arte desenhada a mao (pixel a pixel) por cima de tudo: ao contrario do carimbo, pode sair fora da silhueta do modelo."""
        x, y = self.proj(p) if len(p) == 3 else p
        if center:
            x -= len(rows[0]) / 2.0
            y -= len(rows) / 2.0
        self.overlays.append((x + dx, y + dy, rows, legend))

    # ----- desenho -----
    def render(self, S=4, light=(-0.32, -0.68, -0.66), hi=0.88, sh=0.05, zline=2.0, shadows=True,
               slight=(-0.15, -0.93, -0.33), smax=12.0, soff=1.1, hlight=(-0.45, -0.80, -0.40), dsh=-0.45,
               clean=True, holes=0):
        sh = VIEW.get('sh', sh)
        smax = VIEW.get('smax', smax)
        N = CFG['px']
        ox, oy = CFG['ox'], CFG['oy']
        s = self.scale
        V = self.V
        Rv = V / s
        order = sorted(range(len(self.prims)), key=lambda i: self.prims[i]['g'])
        prims = [self.prims[i] for i in order]
        P = np.zeros((len(prims), NP))
        for i, p in enumerate(prims):
            q = P[i]
            q[0], q[1], q[2] = p['kind'], p['g'], p['k'] * s
            mg = p['k'] * s * 0.5 + 0.3
            if p['kind'] == 0:
                c = V @ p['c'] + self.t
                R = p['R'] @ Rv.T
                r = p['r'] * s
                q[3:6], q[6] = c, r.max() + mg
                q[7:10], q[10:19], q[19:22] = c, R.ravel(), r
            elif p['kind'] == 1:
                a = V @ p['a'] + self.t
                R = p['R'] @ Rv.T
                h, r1, r2 = p['h'] * s, p['r1'] * s, p['r2'] * s
                q[3:6] = a + R[0] * (h / 2)
                q[6] = h / 2 + max(r1, r2) + mg
                q[7:10], q[10:19], q[19:22] = a, R.ravel(), p['s']
                q[22], q[23], q[24] = h, r1, r2
            else:
                v = (V @ p['v'].T).T + self.t
                c = v.mean(0)
                q[3:6], q[6] = c, np.linalg.norm(v - c, axis=1).max() + p['th'] * s + mg
                q[7:16], q[16] = v.ravel(), p['th'] * s
        W = N * S
        L = unit(light)
        L2 = unit(slight)
        o_prim = np.zeros((W, W), np.int32)
        o_z = np.zeros((W, W), np.float32)
        o_n = np.zeros((W, W, 3), np.float32)
        o_uvw = np.zeros((W, W, 3), np.float32)
        o_lit = np.zeros((W, W), np.uint8)
        Pc = np.ascontiguousarray(P)
        _lib.r3d_render(Pc.ctypes.data_as(ctypes.c_void_p), ctypes.c_int(len(prims)), ctypes.c_int(W), ctypes.c_int(W),
                        ctypes.c_double(S), ctypes.c_double(ox), ctypes.c_double(oy),
                        L2.ctypes.data_as(ctypes.c_void_p), ctypes.c_int(1 if shadows else 0),
                        ctypes.c_double(smax * s), ctypes.c_double(soff),
                        np.ascontiguousarray(np.array([p['sc'] for p in prims], np.int32)).ctypes.data_as(ctypes.c_void_p),
                        o_prim.ctypes.data_as(ctypes.c_void_p), o_z.ctypes.data_as(ctypes.c_void_p),
                        o_n.ctypes.data_as(ctypes.c_void_p), o_uvw.ctypes.data_as(ctypes.c_void_p),
                        o_lit.ctypes.data_as(ctypes.c_void_p))
        hit = o_prim >= 0
        pf = np.where(hit, o_prim, 0)
        fam_of = np.array([p['fam'] for p in prims], np.int32)
        lid_of = np.array([p['lid'] for p in prims], np.int32)
        bias_of = np.array([p['tone'] for p in prims], np.int32)
        grp_of_lid = np.zeros(self.nl + 2, np.int32)
        for p in prims:
            grp_of_lid[p['lid']] = p['g']
        fam_s = fam_of[pf].copy()
        ndl = o_n @ L.astype(np.float32)
        ndh = o_n @ unit(hlight).astype(np.float32)
        nds = o_n @ L2.astype(np.float32)
        tone = np.full((W, W), 2, np.int32)                       # 0 fundo, 1 sombra, 2 base, 3 luz
        tone[ndh >= hi] = 3
        tone[(ndl < sh) | (o_lit == 0)] = 1
        tone[((ndl < sh) & (o_lit == 0)) | ((ndl < dsh) & (nds <= 0.0))] = 0
        bias = bias_of[pf]
        t2 = tone + bias
        t2 = np.where((bias < 0) & (tone >= 1), np.maximum(t2, 1), t2)     # escurecer um membro nao cria sombra funda
        tone = np.clip(t2, 0, 3)
        for i, p in enumerate(prims):
            if p['decal'] is not None:
                m = o_prim == i
                if m.any():
                    f2, t2 = p['decal'](o_uvw[m, 0], o_uvw[m, 1], o_uvw[m, 2], tone[m], fam_s[m])
                    if f2 is not None:
                        fam_s[m] = f2
                    if t2 is not None:
                        tone[m] = np.clip(t2, 0, 3)
        code = (fam_s * 4 + tone).astype(np.int32)
        lid_s = np.where(hit, lid_of[pf], -1).astype(np.int32)
        code[~hit] = -1
        p_lid = np.zeros((N, N), np.int32)
        p_code = np.zeros((N, N), np.int32)
        p_z = np.zeros((N, N), np.float32)
        _lib.r3d_reduce(np.ascontiguousarray(lid_s).ctypes.data_as(ctypes.c_void_p),
                        np.ascontiguousarray(code).ctypes.data_as(ctypes.c_void_p),
                        o_z.ctypes.data_as(ctypes.c_void_p), ctypes.c_int(N), ctypes.c_int(N), ctypes.c_int(S),
                        p_lid.ctypes.data_as(ctypes.c_void_p), p_code.ctypes.data_as(ctypes.c_void_p),
                        p_z.ctypes.data_as(ctypes.c_void_p))
        return self._ink(p_lid, p_code, p_z, grp_of_lid, zline, clean, holes)

    @staticmethod
    def _clean_tones(lid, fam, tone, opaque, passes=2, island=None):
        """Limpa o sombreado: tira saliencias e reentrancias de 1 pixel e ilhas minusculas de tom."""
        N = lid.shape[0]
        N4 = ((-1, 0), (1, 0), (0, -1), (0, 1))
        tone = tone.copy()
        pts = [tuple(p) for p in np.argwhere(opaque)]
        if island is None:
            island = CFG.get('island', 2)

        def same(y, x, yy, xx):
            return 0 <= yy < N and 0 <= xx < N and opaque[yy, xx] and lid[yy, xx] == lid[y, x] and fam[yy, xx] == fam[y, x]

        for _ in range(passes):
            new = tone.copy()
            for y, x in pts:
                cnt = {}
                for dy, dx in N4:
                    yy, xx = y + dy, x + dx
                    if same(y, x, yy, xx):
                        t = int(tone[yy, xx])
                        cnt[t] = cnt.get(t, 0) + 1
                if sum(cnt.values()) >= 3:
                    b = max(cnt, key=cnt.get)
                    if b != tone[y, x] and cnt[b] >= 3:
                        new[y, x] = b
            tone = new
        # ilhas pequenas
        seen = np.zeros((N, N), bool)
        for y, x in pts:
            if seen[y, x]:
                continue
            comp, stack, t = [], [(y, x)], tone[y, x]
            seen[y, x] = True
            border = {}
            while stack:
                cy, cx = stack.pop()
                comp.append((cy, cx))
                for dy, dx in N4:
                    yy, xx = cy + dy, cx + dx
                    if same(cy, cx, yy, xx):
                        if tone[yy, xx] == t:
                            if not seen[yy, xx]:
                                seen[yy, xx] = True
                                stack.append((yy, xx))
                        else:
                            k = int(tone[yy, xx])
                            border[k] = border.get(k, 0) + 1
            lim = island if t != 3 else min(island, 2)
            if len(comp) <= lim and border:
                b = max(border, key=border.get)
                for cy, cx in comp:
                    tone[cy, cx] = b
        return tone

    def _ink(self, p_lid, p_code, p_z, grp_of_lid, zline, clean=True, holes=0):
        N = p_lid.shape[0]
        ox, oy = CFG['ox'], CFG['oy']
        p_lid, p_code, p_z = p_lid.copy(), p_code.copy(), p_z.copy()
        N4 = ((-1, 0), (1, 0), (0, -1), (0, 1))
        if holes:
            # buraquinhos fechados no meio do desenho (ate 'holes' pixeis): tapar com a peca vizinha
            op = p_lid >= 0
            seen = np.zeros((N, N), bool)
            for y0, x0 in np.argwhere(~op):
                if seen[y0, x0]:
                    continue
                comp, stack, edge = [], [(y0, x0)], False
                seen[y0, x0] = True
                while stack:
                    cy, cx = stack.pop()
                    comp.append((cy, cx))
                    for dy, dx in N4:
                        yy, xx = cy + dy, cx + dx
                        if not (0 <= yy < N and 0 <= xx < N):
                            edge = True
                        elif not op[yy, xx] and not seen[yy, xx]:
                            seen[yy, xx] = True
                            stack.append((yy, xx))
                if edge or len(comp) > holes:
                    continue
                todo = set(comp)
                while todo:
                    done = []
                    for (cy, cx) in todo:
                        nb = [(cy + dy, cx + dx) for dy, dx in N4 if op[cy + dy, cx + dx]]
                        if nb:
                            lids = [int(p_lid[q]) for q in nb]
                            q = nb[lids.index(max(set(lids), key=lids.count))]
                            done.append(((cy, cx), q))
                    if not done:
                        break
                    for c, q in done:
                        p_lid[c], p_code[c], p_z[c] = p_lid[q], p_code[q], p_z[q]
                        todo.discard(c)
                    for c, q in done:
                        op[c] = True
        if clean:
            # entalhes de 1 pixel na silhueta: fechar com a peca vizinha mais comum
            op = p_lid >= 0
            for y, x in np.argwhere(~op):
                nb = [(y + dy, x + dx) for dy, dx in N4 if 0 <= y + dy < N and 0 <= x + dx < N and op[y + dy, x + dx]]
                if len(nb) >= 3:
                    lids = [int(p_lid[q]) for q in nb]
                    q = nb[lids.index(max(set(lids), key=lids.count))]
                    p_lid[y, x], p_code[y, x], p_z[y, x] = p_lid[q], p_code[q], p_z[q]
        opaque = p_lid >= 0
        lidc = np.where(opaque, p_lid, 0)
        grp = np.where(opaque, grp_of_lid[lidc], -1)
        famp = np.where(opaque, p_code // 4, 0)
        tonep = np.where(opaque, p_code % 4, 0)
        if clean:
            tonep = self._clean_tones(p_lid, famp, tonep, opaque)
        ramp = np.array([[_rgb(c) for c in f['ramp']] for f in self.fams], np.uint8)       # fam, tom (4), rgba
        linec = np.array([_rgb(f['line']) for f in self.fams], np.uint8)
        linel = np.array([_luma(f['line']) for f in self.fams])
        rimc = np.array([_rgb(f['rim']) for f in self.fams], np.uint8)
        fill = np.zeros((N, N, 4), np.uint8)
        fill[opaque] = ramp[famp[opaque], tonep[opaque]]
        res = fill.copy()
        # linhas interiores: grupos diferentes, ou pecas diferentes com salto de profundidade; no pixel de tras
        inner = np.zeros((N, N), bool)
        best_l = np.full((N, N), 1e9)
        best_f = np.zeros((N, N), np.int64)
        pad = lambda a, v: np.pad(a, 1, constant_values=v)
        Pl, Pg, Pz, Po, Pf = pad(p_lid, -1), pad(grp, -1), pad(p_z, 1e9), pad(opaque, False), pad(famp, 0)
        for dy, dx in ((-1, 0), (1, 0), (0, -1), (0, 1)):
            sl = (slice(1 + dy, 1 + dy + N), slice(1 + dx, 1 + dx + N))
            nl, ng, nz, no, nf = Pl[sl], Pg[sl], Pz[sl], Po[sl], Pf[sl]
            dz = p_z - nz
            if VIEW.get('mini'):                     # miniaturas: linha interior so onde ha um degrau de profundidade a serio
                cond = opaque & no & (nl != p_lid) & (np.abs(dz) > VIEW.get('zmini', 3.0)) & (famp != nf)
            else:
                cond = opaque & no & ((ng != grp) | ((nl != p_lid) & (np.abs(dz) > zline)))
            far = (dz > 0.3) | ((np.abs(dz) <= 0.3) & (p_lid < nl))
            m = cond & far
            inner |= m
            # cor da linha: a mais escura das duas familias
            cl = np.minimum(linel[famp], linel[nf])
            cf = np.where(linel[famp] <= linel[nf], famp, nf)
            upd = m & (cl < best_l)
            best_l[upd] = cl[upd]
            best_f[upd] = cf[upd]
        res[inner] = linec[best_f[inner]]
        # contorno exterior: 1 pixel a volta da silhueta; mais claro do lado da luz (cima/esquerda)
        Pm = np.pad(opaque, 1)
        up, down = Pm[0:N, 1:N + 1], Pm[2:N + 2, 1:N + 1]
        left, right = Pm[1:N + 1, 0:N], Pm[1:N + 1, 2:N + 2]
        grow = ~opaque & (up | down | left | right)
        res[grow] = _rgb(self.outline)
        pinch = grow & ((left & right) | (up & down))
        for y, x in np.argwhere(pinch):
            cand = []
            for dy, dx in N4:
                yy, xx = y + dy, x + dx
                if 0 <= yy < N and 0 <= xx < N and opaque[yy, xx]:
                    cand.append(int(famp[yy, xx]))
            fbest = min(cand, key=lambda k: linel[k])
            res[y, x] = linec[fbest]
        # lado da luz: decidido pela direcao da silhueta (sem pontilhado nas diagonais)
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
        lit = grow & ~pinch & (((-vx / nrm) * -0.51 + (-vy / nrm) * -0.86) > 0.42)
        for y, x in np.argwhere(lit):
            for dy, dx in ((1, 0), (0, 1), (0, -1), (-1, 0), (1, 1), (1, -1), (-1, 1), (-1, -1)):
                yy, xx = y + dy, x + dx
                if 0 <= yy < N and 0 <= xx < N and opaque[yy, xx]:
                    res[y, x] = rimc[famp[yy, xx]]
                    break
        alpha = opaque | grow
        line = inner | grow
        # limpeza: pixeis isolados tomam a cor vizinha mais comum
        cur = res.copy()
        white = (255, 255, 255, 255)
        ys, xs = np.nonzero(opaque & ~line)
        for y, x in zip(ys, xs):
            c = tuple(int(v) for v in cur[y, x])
            if c == white:
                continue
            around = [tuple(int(v) for v in cur[y + dy, x + dx]) for dy in (-1, 0, 1) for dx in (-1, 0, 1)
                      if (dx or dy) and 0 <= y + dy < N and 0 <= x + dx < N and alpha[y + dy, x + dx]]
            if around and c not in around:
                four = [tuple(int(v) for v in cur[y + dy, x + dx]) for dy, dx in ((-1, 0), (1, 0), (0, -1), (0, 1))
                        if 0 <= y + dy < N and 0 <= x + dx < N and opaque[y + dy, x + dx] and not line[y + dy, x + dx]]
                pool = four or around
                res[y, x] = max(set(pool), key=pool.count)
        # tracos finos (1 pixel)
        cull = getattr(self, 'cull', False)

        def seen(x, y, z, tol=3.0):
            xi, yi = int(math.floor(x - ox)), int(math.floor(y - oy))
            return 0 <= xi < N and 0 <= yi < N and p_lid[yi, xi] >= 0 and z <= p_z[yi, xi] + tol

        for pts, color, slid, son, zs in self.strokes:
            if cull and zs is not None:
                vis = [seen(x, y, z) for (x, y), z in zip(pts, zs)]
                if sum(vis) * 2 <= len(vis):
                    continue
            allow = None if son is None else {_rgb(c) for c in son}
            samp = _catmull(list(pts), per=16)
            px = [(int(math.floor(x - ox)), int(math.floor(y - oy))) for x, y in samp]
            out = []
            for (x0, y0), (x1, y1) in zip(px[:-1], px[1:]):
                for p in _bres(x0, y0, x1, y1):
                    if not out or out[-1] != p:
                        out.append(p)
            i = 1
            while i < len(out) - 1:
                a, b, c = out[i - 1], out[i], out[i + 1]
                if (a[0] == b[0] or a[1] == b[1]) and (c[0] == b[0] or c[1] == b[1]) and a[0] != c[0] and a[1] != c[1]:
                    out.pop(i)
                else:
                    i += 1
            rgb = _rgb(color)
            for x, y in out:
                if 0 <= x < N and 0 <= y < N and opaque[y, x] and not inner[y, x] and (slid is None or p_lid[y, x] == slid):
                    if allow is None or tuple(int(v) for v in res[y, x]) in allow:
                        res[y, x] = rgb
        # carimbos
        for x0, y0, rows, legend, anchor in self.stamps:
            if cull and anchor is not None and not seen(*anchor):
                continue
            xi, yi = int(round(x0 - ox)), int(round(y0 - oy))
            for j, row in enumerate(rows):
                for i, ch in enumerate(row):
                    if ch != '.' and 0 <= yi + j < N and 0 <= xi + i < N:
                        res[yi + j, xi + i] = _rgb(legend[ch])
        res[~alpha] = 0
        for x0, y0, rows, legend in self.overlays:
            xi, yi = int(round(x0 - ox)), int(round(y0 - oy))
            for j, row in enumerate(rows):
                for i, ch in enumerate(row):
                    if 0 <= yi + j < N and 0 <= xi + i < N:
                        if ch == '_':
                            res[yi + j, xi + i] = 0                    # '_' apaga o que esta por baixo
                        elif ch != '.':
                            res[yi + j, xi + i] = _rgb(legend[ch])
        return Image.fromarray(res, 'RGBA')
