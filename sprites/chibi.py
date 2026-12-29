"""Miniaturas de mapa (icone e seguidor, 32x32) desenhadas de raiz: cabeca grande, pose de andar, o traco de cada fase
bem marcado. Modelos 3D proprios, a escala do pixel, para as quatro direcoes baterem certo."""
import sys, math
sys.path.insert(0, '/home/claude/sprites')
import numpy as np
from PIL import Image
from engine import setup
import r3d
from r3d import Model, unit
from designs import (WHITE, MOUTH, LO, FUR, FUR_DEEP, CRM, LEAF, NOSE, PINK, AMBER, DO, BLU, BLU_DEEP, BEL, FIN, FIN_DEEP,
                     HORN, DYEL, EO, RED, RED_DEEP, ECR, YEL, FLM, FLY)
import designs3d as D
from designs3d import F

V3 = lambda *a: np.array(a, float)
P = {}


def par(k, v):
    return P.get(k, v)


def eyes(m, c, dx, dy, dz, st, K, I, W=WHITE):
    """Olhos de miniatura: redondos e brilhantes nas fases 1 e 2, rasgados e com cor na fase 3."""
    for sg in (1, -1):
        p = c + (dx, dy, sg * dz)
        if st < 3:
            m.stamp(p, ['WK', 'KK', 'KK'] if sg > 0 else ['KW', 'KK', 'KK'], {'K': K, 'W': W})
        else:
            m.stamp(p, ['KKK', 'IWK'] if sg > 0 else ['KKK', 'KWI'], {'K': K, 'W': W, 'I': I})


def legs4(m, fam, g, xs, z, r, foot=None, y0=4.5):
    """Quatro patas curtas a andar: pares cruzados alternam entre os dois frames."""
    for i, (x, sg) in enumerate(((xs[0], 1), (xs[0], -1), (xs[1], 1), (xs[1], -1))):
        st = F(1.4, -1.4) if i in (0, 3) else F(-1.4, 1.4)
        up = F(0.0, 0.8) if i in (0, 3) else F(0.8, 0.0)
        a, b = V3(x, y0, sg * z), V3(x + st, 1.3 + up, sg * z)
        m.cone(a, b, r, r * 0.92, fam, g)
        if foot is not None:
            m.ell(b + (0.4, -0.3, 0), (r * 1.15, r * 0.8, r * 1.05), foot)


def leao(st):
    m = Model(LO)
    f = D.lion_fams(m)
    fur, leaf, leaf2 = f['fur'], f['leaf'], f['leaf2']
    k = {1: 0.9, 2: 1.0, 3: 0.95}[st]
    m.camera(yaw=40, pitch=12, at=(16, 30), scale=k)
    B = m.group(1.6)
    bob = F(0, -0.7)
    # cauda com tufo de folhas (e flor a partir da fase 2)
    sw = F(0, 1.2)
    tp = [V3(-7.5, 7.5, 0), V3(-11.5, 8.5, sw * 0.4), V3(-13.5, 12 + (st > 1), sw)]
    m.limb(tp, [1.2, 1.1, 1.0], fur)
    for dd in ((-2.5, 3.6, 0), (2.2, 3.4, 0), (-0.2, 5.2, 0)):
        m.blade(tp[-1], tp[-1] + dd, 3.6, 1.4, (0, 0, 1), leaf if dd[0] else leaf2, r1=0.2)
    if st > 1:
        m.stamp(tp[-1] + (0, 1.6, -1.2), ['PP', 'PP'], {'P': PINK})
    # corpo e patas
    m.ell((-1.5, 7.2 + bob * 0.4, 0), (7.4 + 0.5 * (st == 3), 4.9 + 0.3 * st, 5.0 + 0.3 * st), fur, B)
    legs4(m, fur, B, (3.6, -5.6), 3.0, 1.9, foot=leaf if st == 3 else None)
    # cabeca grande
    c = V3(6.2, 14.6 + bob + 0.6 * (st == 3), 0)
    R = {1: 7.6, 2: 7.2, 3: 7.0}[st]
    nrm = (1, 0, 0)
    if st == 1:
        for a in (130, 180, 230):                               # gola de folhas
            r_ = math.radians(a)
            m.blade(c + (-2, 2.5 * math.cos(r_), 2.5 * math.sin(r_)), c + (-3, 9.6 * math.cos(r_), 9.6 * math.sin(r_)), 5, 1.5, nrm, leaf, r1=0.2)
    else:
        n = 8 if st == 2 else 10
        L = 11.6 if st == 2 else 13.4
        for i in range(n):                                      # juba de folhas a toda a volta
            r_ = math.radians(360.0 * i / n + (22 if st == 2 else 18))
            lf = leaf if i % 2 == 0 else leaf2
            m.blade(c + (-1.5, 2.5 * math.cos(r_), 2.5 * math.sin(r_)),
                    c + (-3.2 + (i % 2), (L - (i % 2)) * math.cos(r_), (L - (i % 2)) * math.sin(r_)), 6.4, 1.6, nrm, lf, r1=0.15)
    if st == 3:                                                 # coroa de ramos de espinhos
        for sg in (1, -1):
            m.limb([c + (-1, 5, sg * 3), c + (-1.6, 10.5, sg * 6.2), c + (-1.6, 14.2, sg * 5.0)], [1.2, 1.0, 0.3], f['nose'])
            m.cone(c + (-1.6, 11, sg * 6.4), c + (-1.6, 13, sg * 9.6), 0.9, 0.2, f['nose'])
    G = m.group(1.4)
    hl = m.newlid()
    m.ell(c, (R, R * 0.95, R * 1.08), fur, G, lid=hl)
    m.ell(c + (R * 0.72, -R * 0.36, 0), (R * 0.36, R * 0.36, R * 0.56), f['crm'], G, lid=hl)
    if st < 3:
        for sg in (1, -1):
            m.ell(c + (0, R * 0.86, sg * R * 0.7), (1.3, 2.3, 2.1), fur, G, lid=hl)
            m.ell(c + (0.9, R * 0.86, sg * R * 0.7), (0.8, 1.4, 1.3), f['pink'], G, lid=hl)
    if st < 3:                                                  # rebento no cimo da cabeca
        for sg in (1, -1):
            m.blade(c + (0, R * 0.9, 0), c + (-0.4, R * 0.9 + 3.6, sg * 3.3), 3.3, 1.4, nrm, leaf if st == 1 else leaf2, r1=0.2)
    eyes(m, c, R * 0.8, R * 0.12, R * 0.47, st, LO, AMBER)
    m.stamp(c + (R * 1.06, -R * 0.2, 0), ['NN'], {'N': NOSE})
    if st == 3:
        m.stamp(c + (R * 1.04, -R * 0.52, 0), ['WMMW'], {'W': WHITE, 'M': MOUTH})
    if st > 1:
        m.stamp(c + (-1, R * 0.2, -(R + 3.2)), ['PP', 'PP'], {'P': PINK})
    return m.render(smax=3.0, sh=0.08, holes=6)


def dragao(st):
    m = Model(DO)
    f = D.dragon_fams(m)
    blu, bel, fin = f['blu'], f['bel'], f['fin']
    k = {1: 0.9, 2: 0.95, 3: 0.94}[st]
    m.camera(yaw=40, pitch=12, at=(16, 30), scale=k)
    B = m.group(1.6)
    bob = F(0, -0.7)
    sw = F(0, 1.2)
    # cauda grossa com barbatana na ponta
    tp = [V3(-6.5, 6.8, 0), V3(-10.8, 5, sw * 0.4), V3(-13.6, 6.6, sw)]
    m.limb(tp, [3.4, 2.3, 1.2], blu, g=B)
    for dd in ((-2.6, 2.6, 0), (-0.4, 4.4, 0)) + (((-3.6, -0.4, 0),) if st > 1 else ()):
        m.blade(tp[-1], tp[-1] + dd, 3.4, 1.4, (0, 0, 1), fin, r1=0.2)
    # asas (a partir da fase 2), atras do corpo
    if st > 1:
        fl = F(0, -1.6)
        tips = [(-4, 20, 7), (-7, 17.5, 12), (-7.5, 11.5, 12.5)] if st == 2 else [(-5, 24, 9.5), (-8, 21, 15.5), (-9, 14.5, 16.5)]
        for sg in (1, -1):
            s_ = V3(-0.5, 10.5, sg * 3)
            nr = (0.75, 0, sg * 0.66)
            tt = [V3(*t) * (1, 1, sg) + (0, fl * (1 - i_ * 0.3), 0) for i_, t in enumerate(tips)]
            g_ = m.group(0.3)
            wl = m.newlid()
            for a_, b_ in zip(tt[:-1], tt[1:]):                   # membrana entre os dedos, recortada
                m.tri(s_, s_ + (a_ - s_) * 0.74, s_ + (b_ - s_) * 0.74, 1.3, fin, g_, wl, -1)
            for t_ in tt:                                         # dedos de ponta afiada
                m.blade(s_, t_, 3.8, 1.4, nr, fin, g_, wl, belly=0.7, r1=0.1)
            m.cone(s_, tt[0], 1.0, 0.4, blu)
    # corpo, barriga clara e patas
    m.ell((-1.5, 7.2 + bob * 0.4, 0), (7.0 + 0.4 * (st == 3), 5.0 + 0.3 * st, 4.9 + 0.3 * st), blu, B)
    m.ell((3.4, 5.9 + bob * 0.4, 0), (3.6, 3.8, 3.5), bel, B)
    legs4(m, blu, B, (3.6, -5.2), 3.0, 1.9)
    for x, L in ((-1.5, 3.0), (-5.5, 2.6)):                      # barbatanas da espinha
        m.blade((x + 1, 11.4 + 0.3 * st, 0), (x - 1.6, 11.6 + 0.3 * st + L, 0), 3.4, 1.4, (0, 0, 1), fin, r1=0.2)
    # cabeca
    c = V3(6.4, 14.8 + bob + 0.5 * (st == 3), 0)
    R = {1: 7.4, 2: 7.0, 3: 6.8}[st]
    nrm = (1, 0, 0)
    for sg in (1, -1):                                          # barbatanas das orelhas
        for y, L in ((1.8, 5.2),) + (((-2.4, 4.4),) if st > 1 else ()):
            m.blade(c + (-1, y, sg * (R - 1.5)), c + (-2.6, y + 1.6, sg * (R + L)), 4.6, 1.5, nrm, fin, r1=0.2)
    G = m.group(1.4)
    hl = m.newlid()
    m.ell(c, (R, R * 0.94, R * 1.05), blu, G, lid=hl)
    m.ell(c + (R * 0.7, -R * 0.3, 0), (R * 0.46, R * 0.38, R * 0.5), blu, G, lid=hl)
    HL = {1: 3.0, 2: 4.4, 3: 5.6}[st]
    for sg in (1, -1):                                          # chifres
        m.cone(c + (-0.6, R * 0.72, sg * R * 0.42), c + (-2.6, R * 0.72 + HL, sg * (R * 0.42 + 1.4)), 1.3, 0.3, f['horn'])
        if st == 3:
            m.cone(c + (-1.5, R * 0.3, sg * R * 0.86), c + (-4.4, R * 0.5, sg * (R + 3.4)), 1.0, 0.3, f['horn'])
    eyes(m, c, R * 0.72, R * 0.2, R * 0.52, st, DO, DYEL)
    m.stamp(c + (R * 0.82, R * 0.62, 0), ['b', 'b'], {'b': BEL[0]})
    if st == 3:
        m.stamp(c + (R * 1.12, -R * 0.44, 0), ['WMW'], {'W': WHITE, 'M': MOUTH})
    return m.render(smax=3.0, sh=0.08, holes=6)


def aguia(st):
    m = Model(EO)
    f = D.eagle_fams(m)
    red, dark = f['red'], f['dark']
    k = {1: 0.95, 2: 1.0, 3: 0.9}[st]
    m.camera(yaw=40, pitch=12, at=(16, 30), scale=k)
    fly = st == 3
    bob = F(0, -0.7)
    hov = (5.5 + F(0, 1.0)) if fly else 0.0                      # a fase 3 segue a voar
    fl = F(0, -3.2)
    B = m.group(1.5)
    bc = V3(-0.5, 8.4 + hov + bob * 0.3, 0)
    # cauda: penas escuras; na fase 3, tres penas compridas a arder
    for z in ((-2.4, 0, 2.4) if st > 1 else (0,)):
        b_ = bc + (-3.2, -1.5, z * 0.4)
        t_ = bc + ((-7.5, -6.5, z) if not fly else (-7.5, -8.0 + abs(z) * 0.5 + F(0, 0.8), z * 1.4))
        m.blade(b_, t_, 3.4, 1.4, (0.5, 0.86, 0), dark, r1=0.25)
        if st > 1:
            D.flame(m, f, t_ + (1.2, 1.0, 0), t_ + ((-2.4, -2.6, 0) if fly else (-1.4, -1.6, 0)), 2.8, th=1.4)
    # asas
    for sg in (1, -1):
        s_ = bc + (0.2, 2.4, sg * 4.0)
        if st == 1:
            m.ell(bc + (-0.8, 0.2, sg * 5.0), (2.9, 4.4, 1.7), dark)
        else:
            L = 9.5 if st == 2 else 12
            ang = math.radians((-28 if st == 2 else 54) + fl * (3 if st == 2 else 8))
            wn = (0.86, 0, sg * 0.5)                             # asa varrida para tras: tambem se ve de lado
            t_ = s_ + (-4.8, L * math.sin(ang), sg * L * math.cos(ang) * 0.92)
            m.blade(s_, t_, 6.6 if st == 2 else 8, 1.5, wn, dark, belly=0.55, r1=0.2)
            t2 = s_ + (-5.6, L * 0.8 * math.sin(ang - 0.6), sg * L * 0.8 * math.cos(ang - 0.6) * 0.92)
            m.blade(s_, t2, 6.0 if st == 2 else 7.4, 1.5, wn, dark, belly=0.55, r1=0.2)
            for tt in (t_, t2):
                d_ = unit(tt - s_)
                D.flame(m, f, tt - d_ * 2.6, tt + d_ * (1.6 if st == 2 else 2.6), 3.2, th=1.4)
            m.cone(s_, s_ + (t_ - s_) * 0.55, 1.6, 1.0, red)
    # corpo e barriga clara
    m.ell(bc, (5.0, 6.2 + 0.2 * st, 5.2 + 0.2 * st), red, B)
    m.ell(bc + (2.7, -0.8, 0), (2.9, 4.6, 3.7), f['ecr'], B)
    # patas
    for i, sg in enumerate((1, -1)):
        stp = (F(1.3, -1.3) if i == 0 else F(-1.3, 1.3)) if not fly else 1.6
        a_ = bc + (0.6, -5.4, sg * 2.4)
        b_ = a_ + (stp, -2.4 if not fly else -2.0, 0)
        m.cone(a_, b_, 1.15, 1.0, f['yel'])
        m.ell(b_ + (0.9, -0.3, 0), (1.9, 0.8, 1.5), f['yel'])
    # cabeca grande com crista de chamas
    c = bc + (1.8, {1: 9.4, 2: 9.8, 3: 10.0}[st] + bob, 0)
    R = {1: 6.9, 2: 6.6, 3: 6.5}[st]
    cr = {1: ((0, 4.2),), 2: ((-3, 3.2), (3, 3.2), (0, 5.4)), 3: ((-4.6, 3.2), (4.6, 3.2), (-2.3, 5.2), (2.3, 5.2), (0, 7.2))}[st]
    for z, L in cr:
        D.flame(m, f, c + (-0.8, R * 0.72 - abs(z) * 0.2, z), c + (-1.8, R * 0.72 - abs(z) * 0.2 + L + F(0, 0.5), z * 1.25), 3.4, th=1.5)
    G = m.group(1.3)
    hl = m.newlid()
    m.ell(c, (R, R * 0.95, R * 1.06), red, G, lid=hl)
    m.ell(c + (R * 0.7, -R * 0.26, 0), (R * 0.32, R * 0.5, R * 0.72), f['ecr'], G, lid=hl)
    if st == 3:
        for sg in (1, -1):
            m.ell(c + (R * 0.74, R * 0.22, sg * R * 0.52), (1.2, 1.5, 2.6), dark, G, lid=hl)
    bk = m.group(0.6)
    m.cone(c + (R * 0.86, -R * 0.1, 0), c + (R * 1.42, -R * 0.36, 0), 1.9, 0.5, f['yel'], bk)
    eyes(m, c, R * 0.84, R * 0.26, R * 0.5, st, EO, YEL[0])
    return m.render(smax=3.0, sh=0.08, holes=6)


LINE = {'leao': leao, 'dragao': dragao, 'aguia': aguia}
VIEWS = {'icone': dict(yaw=52, pitch=12), 'baixo': dict(yaw=90, pitch=14), 'cima': dict(yaw=270, pitch=14, far=-1),
         'lado': dict(yaw=12, pitch=10)}
MB = 24


def mini(key, st, view):
    """Dois frames 32x32 da vista pedida, centrados e assentes em baixo; avisa se nao couber."""
    ims = []
    for fr in (0, 1):
        r3d.VIEW.clear()
        r3d.VIEW.update(cull=True, mini=True, keep=True, zmini=par('zmini', 2.2), **VIEWS[view])
        setup(px=32 + 2 * MB, ox=-MB, oy=-MB, frame=fr)
        try:
            ims.append(LINE[key](st))
        finally:
            setup(px=80, ox=0, oy=0, frame=0)
            r3d.VIEW.clear()
    bx = [im.getbbox() for im in ims]
    x0, y0 = min(b[0] for b in bx), min(b[1] for b in bx)
    x1, y1 = max(b[2] for b in bx), max(b[3] for b in bx)
    w, h = x1 - x0, y1 - y0
    out = []
    for im in ims:
        o = Image.new('RGBA', (32, 32), (0, 0, 0, 0))
        o.paste(im, ((32 - w) // 2 - x0, 31 - y1))
        out.append(o)
    return out, (w, h)


def sheet(path, keys=None, Z=5, frame=0):
    keys = keys or [(k, s) for k in LINE for s in (1, 2, 3)]
    names = ['icone', 'baixo', 'cima', 'lado']
    sh = Image.new('RGB', (len(names) * (32 * Z + 6) + 6, len(keys) * (32 * Z + 6) + 6), '#f3f1ea')
    for r, k in enumerate(keys):
        sizes = []
        for cc, n in enumerate(names):
            ims, wh = mini(k[0], k[1], n)
            sizes.append(wh)
            x, y = 6 + cc * (32 * Z + 6), 6 + r * (32 * Z + 6)
            big = ims[frame].resize((32 * Z, 32 * Z), Image.NEAREST)
            sh.paste(Image.new('RGB', big.size, '#ffffff'), (x, y))
            sh.paste(big, (x, y), big)
        print(k, sizes, 'FORA' if any(w > 32 or h > 32 for w, h in sizes) else '')
    sh.save(path)


if __name__ == '__main__':
    a = sys.argv
    keys = [(s[:-1], int(s[-1])) for s in a[2].split(',')] if len(a) > 2 and a[2] != 'all' else None
    sheet(a[1], keys, int(a[3]) if len(a) > 3 else 5, int(a[4]) if len(a) > 4 else 0)
