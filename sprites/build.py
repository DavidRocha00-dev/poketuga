import os, shutil, zipfile
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageOps
from engine import setup, colors_of
import extras
from extras import FRONT, BACK, CHIBI

OUT = '/home/claude/sprites/out'
GAME = f'{OUT}/jogo'
EDIT = f'{OUT}/editar'
for d in (GAME, EDIT):
    shutil.rmtree(d, ignore_errors=True)
    os.makedirs(d)

LINES = [('leao', 'Leão', 'Planta', 'Planta / Fada'),
         ('dragao', 'Dragão', 'Água', 'Água / Dragão'),
         ('aguia', 'Águia', 'Fogo', 'Fogo / Voador')]
BG = (96, 152, 128)


def h2r(h):
    h = h.lstrip('#')
    return tuple(int(h[i:i + 2], 16) for i in (0, 2, 4))


SHINY = {
    'leao': {'#16321f': '#3a1c12', '#8ed16b': '#f0c860', '#52a25a': '#cc9440', '#d2f09a': '#fbe8a0',
             '#2f7a4a': '#9a6428', '#2f8a40': '#c84a2a', '#1d5c2e': '#8a2a1e', '#62c257': '#ec7a3a',
             '#f7a8c4': '#ffd9e6', '#f0b030': '#40b0e0'},
    'dragao': {'#12224a': '#2a1444', '#4a96e6': '#a070e0', '#3460c0': '#7048b8', '#8ad0f8': '#cfa8f8',
               '#263f96': '#4c2c8c', '#d6f0ff': '#fff0d0', '#a6cfea': '#e8c890', '#5fe0d4': '#f8d048',
               '#2fa9a6': '#d09a20', '#1f7f86': '#96640c', '#f8d030': '#40e0c0'},
    'aguia': {'#42101a': '#10183a', '#e23c32': '#3c58c8', '#aa2238': '#283c98', '#f8845a': '#6c94ec',
              '#74162c': '#1a2668', '#f89030': '#38d8f0', '#e0601c': '#1898d0', '#fff0a0': '#e0ffff'},
}
SHINY = {k: {h2r(a): h2r(b) for a, b in v.items()} for k, v in SHINY.items()}


def recolor(img, cmap):
    arr = np.array(img)
    out = arr.copy()
    for a, b in cmap.items():
        m = (arr[:, :, 3] > 0) & (arr[:, :, 0] == a[0]) & (arr[:, :, 1] == a[1]) & (arr[:, :, 2] == a[2])
        out[m, :3] = b
    return Image.fromarray(out, 'RGBA')


def center(img, base=77):
    n = img.size[0]
    x0, y0, x1, y1 = img.getbbox()
    dx = (n - (x1 - x0)) // 2 - x0
    dy = min(base - y1, 0) if y1 > base else 0
    if y0 + dy < 1:
        dy = 1 - y0
    out = Image.new('RGBA', img.size, (0, 0, 0, 0))
    out.paste(img, (dx, dy))
    return out


def ground(img, bottom):
    """Centra na horizontal e assenta os pes na linha indicada."""
    n = img.size[0]
    x0, y0, x1, y1 = img.getbbox()
    out = Image.new('RGBA', img.size, (0, 0, 0, 0))
    out.paste(img, ((n - (x1 - x0)) // 2 - x0, bottom - y1))
    return out


def bob(img):
    """Segundo frame: o corpo baixa 1 pixel (respiracao), os pes ficam no sitio."""
    x0, y0, x1, y1 = img.getbbox()
    cut = int(y0 + (y1 - y0) * 0.55)
    out = img.copy()
    upper = img.crop((0, 0, img.size[0], cut))
    out.paste(Image.new('RGBA', (img.size[0], cut), (0, 0, 0, 0)), (0, 0))
    out.paste(upper, (0, 1))
    return out


def mini_side(fn, bbox, target, canvas=32):
    x0, y0, x1, y1 = bbox
    w, h = x1 - x0, y1 - y0
    u = target / max(w, h)
    setup(px=canvas, u=u, ox=x0 - (canvas / u - w) / 2, oy=y1 - (canvas - 2) / u)
    img = fn()
    setup()
    return img


def indexed(frames, pal, size):
    """Junta frames RGBA numa imagem indexada (4bpp) com a paleta dada (indice 0 = transparente)."""
    W, H = size
    idx = np.zeros((H, W), np.uint8)
    lut = {c: i for i, c in enumerate(pal)}
    for (ox, oy), fr in frames:
        arr = np.array(fr)
        for y in range(arr.shape[0]):
            for x in range(arr.shape[1]):
                r, g, b, a = arr[y, x]
                if a:
                    idx[oy + y, ox + x] = lut[(int(r), int(g), int(b))]
    im = Image.fromarray(idx, 'P')
    flat = [v for c in pal for v in c] + [0] * (3 * (16 - len(pal)))
    im.putpalette(flat)
    return im


def jasc(pal, path):
    pal = list(pal) + [(0, 0, 0)] * (16 - len(pal))
    with open(path, 'w', newline='\r\n') as f:
        f.write('JASC-PAL\n0100\n16\n')
        for c in pal:
            f.write('%d %d %d\n' % c)


fb = ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf', 24)
fm = ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf', 17)
fs = ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf', 15)


def place(img, dx, dy):
    out = Image.new('RGBA', img.size, (0, 0, 0, 0))
    out.paste(img, (dx, dy))
    return out


def offsets(img, base):
    """Deslocamento para centrar na horizontal e assentar na linha de base (ou manter, se cortado em baixo)."""
    n = img.size[0]
    x0, y0, x1, y1 = img.getbbox()
    dx = (n - (x1 - x0)) // 2 - x0
    if y1 >= n - 1:                      # sprite cortado em baixo: nao mexer na vertical
        return dx, 0
    dy = base - y1
    if y0 + dy < 1:
        dy = 1 - y0
    return dx, dy


def two_frames(fn, base, px=80):
    out = []
    for fr in (0, 1):
        setup(px=px, frame=fr)
        out.append(fn())
    setup(frame=0)
    dx, dy = offsets(out[0], base)
    return [place(im, dx, dy) for im in out]


report = []
anim = {}
for key, nome, t1, t2 in LINES:
    rows = []
    for st in (1, 2, 3):
        name = f'{key}_{st}'
        front = two_frames(FRONT[(key, st)], 77)
        back = two_frames(lambda: BACK[key](st), 77)
        down = two_frames(lambda: CHIBI[key](st, 'down'), 31, 32)
        up = two_frames(lambda: CHIBI[key](st, 'up'), 31, 32)
        left = two_frames(lambda: CHIBI[key](st, 'side'), 31, 32)
        right = [ImageOps.mirror(f) for f in left]
        setup()
        cmap = SHINY[key]
        anim[name] = (front, back, down, up, left)
        # ---------- verificacoes ----------
        cols = sorted(set().union(*[colors_of(f) for f in front + back]))
        ow_cols = sorted(set().union(*[colors_of(f) for f in down + up + left]))
        report.append((name, len(colors_of(front[0])), len(colors_of(back[0])), len(cols), len(ow_cols)))
        assert len(cols) <= 15, (name, len(cols))
        assert len(ow_cols) <= 15, (name, 'ow', len(ow_cols))
        # ---------- ficheiros do jogo ----------
        pal = [BG] + cols
        spal = [BG] + [cmap.get(c, c) for c in cols]
        for sex in ('male', 'female'):
            os.makedirs(f'{GAME}/{name}/{sex}', exist_ok=True)
            indexed([((0, 0), front[0]), ((80, 0), front[1])], pal, (160, 80)).save(f'{GAME}/{name}/{sex}/front.png', bits=4)
            bk = indexed([((0, 0), back[0]), ((80, 0), back[1])], pal, (160, 80))
            bk.putpalette([v for c in spal for v in c] + [0] * (3 * (16 - len(spal))))
            bk.save(f'{GAME}/{name}/{sex}/back.png', bits=4)
        ipal = [BG] + sorted(colors_of(down[0]))
        indexed([((0, 0), down[0]), ((0, 32), bob(down[0]))], ipal, (32, 64)).save(f'{GAME}/{name}/icon.png', bits=4)
        opal = [BG] + ow_cols
        frames = [up[0], up[1], down[0], down[1], left[0], left[1], right[0], right[1]]
        os.makedirs(f'{GAME}/{name}/overworld', exist_ok=True)
        indexed([((0, 32 * i), f) for i, f in enumerate(frames)], opal, (32, 256)).save(
            f'{GAME}/{name}/overworld/seguidor.png', bits=4)
        jasc(opal, f'{GAME}/{name}/overworld/normal.pal')
        jasc([BG] + [cmap.get(c, c) for c in ow_cols], f'{GAME}/{name}/overworld/shiny.pal')
        # ---------- PNG soltos para retocar ----------
        for label, im in (('frente', front[0]), ('frente_frame2', front[1]), ('costas', back[0]),
                          ('costas_frame2', back[1]), ('icone', down[0]), ('seguidor_baixo', down[0]),
                          ('seguidor_cima', up[0]), ('seguidor_lado', left[0])):
            im.save(f'{EDIT}/{name}_{label}.png')
        rows.append((st, front[0], back[0], recolor(front[0], cmap), recolor(back[0], cmap), down[0], up[0],
                     left[0], right[0], recolor(down[0], cmap)))

    # ---------- folha de revisao da linha ----------
    Z, ZS = 3, 3
    C, c = 80 * Z, 32 * ZS
    PAD, TOP, LEFT = 18, 92, 150
    W = LEFT + 4 * (C + PAD) + 3 * (c + 10) + PAD
    H = TOP + 3 * (C + PAD) + PAD
    sheet = Image.new('RGB', (W, H), '#f3f1ea')
    d = ImageDraw.Draw(sheet)
    d.text((PAD, 16), f'{nome} — conjunto completo para aprovação (rascunho 7)', font=fb, fill='#222222')
    heads = ['Frente', 'Costas', 'Frente shiny', 'Costas shiny']
    for i, h in enumerate(heads):
        d.text((LEFT + i * (C + PAD) + C / 2, 70), h, font=fm, fill='#444444', anchor='mm')
    bx = LEFT + 4 * (C + PAD)
    d.text((bx + (3 * c + 20) / 2, 70), 'Ícone e seguidor (32×32)', font=fm, fill='#444444', anchor='mm')
    for r, (st, front0, back0, sfront, sback, down0, up0, left0, right0, sdown) in enumerate(rows):
        y = TOP + r * (C + PAD)
        d.text((PAD, y + C / 2 - 30), f'Fase {st}', font=fb, fill='#222222')
        d.text((PAD, y + C / 2 + 6), t1 if st == 1 else t2, font=fs, fill='#555555')
        for i, im in enumerate((front0, back0, sfront, sback)):
            x = LEFT + i * (C + PAD)
            d.rounded_rectangle((x, y, x + C, y + C), 8, fill='#ffffff', outline='#d8d4c8')
            big = im.resize((C, C), Image.NEAREST)
            sheet.paste(big, (x, y), big)
        small = [('Ícone', down0), ('Baixo', down0), ('Cima', up0), ('Esquerda', left0), ('Direita', right0), ('Shiny', sdown)]
        for j, (lab, im) in enumerate(small):
            x = bx + (j % 3) * (c + 10)
            yy = y + 6 + (j // 3) * (c + 26)
            d.rounded_rectangle((x, yy, x + c, yy + c), 6, fill='#ffffff', outline='#d8d4c8')
            big = im.resize((c, c), Image.NEAREST)
            sheet.paste(big, (x, yy), big)
            d.text((x + c / 2, yy + c + 11), lab, font=fs, fill='#555555', anchor='mm')
    sheet.save(f'{OUT}/Iniciais - {nome} - conjunto completo.png')

# ---------- GIF com os dois frames (combate e seguidor a andar) ----------
Z = 2
gf = []
for fr in (0, 1):
    W = 150 + 6 * (160 + 10) + 5 * (96 + 8) + 20
    H = 60 + 3 * (160 + 12) + 10
    im = Image.new('RGB', (W, H), '#f3f1ea')
    d = ImageDraw.Draw(im)
    d.text((16, 14), 'Animação: os dois frames de cada sprite', font=fb, fill='#222222')
    for r, (key, nome, t1, t2) in enumerate(LINES):
        y = 60 + r * (160 + 12)
        d.text((16, y + 66), nome, font=fb, fill='#222222')
        for st in (1, 2, 3):
            front, back, down, up, left = anim[f'{key}_{st}']
            for col, src in ((st - 1, front), (st + 2, back)):
                x = 150 + col * (160 + 10)
                d.rounded_rectangle((x, y, x + 160, y + 160), 8, fill='#ffffff', outline='#d8d4c8')
                big = src[fr].resize((160, 160), Image.NEAREST)
                im.paste(big, (x, y), big)
        x0 = 150 + 6 * (160 + 10)
        front, back, down, up, left = anim[f'{key}_3']
        strip = [down, up, left, [ImageOps.mirror(f) for f in left]]
        f1 = anim[f'{key}_1']
        strip.append(f1[2])
        for j, src in enumerate(strip):
            x = x0 + j * (96 + 8)
            d.rounded_rectangle((x, y + 32, x + 96, y + 128), 6, fill='#ffffff', outline='#d8d4c8')
            big = src[fr].resize((96, 96), Image.NEAREST)
            im.paste(big, (x, y + 32), big)
    gf.append(im)
gf[0].save(f'{OUT}/Iniciais - animação.gif', save_all=True, append_images=[gf[1]], duration=420, loop=0)

for r in report:
    print('%-9s frente=%2d costas=%2d paleta_combate=%2d paleta_seguidor=%2d' % r)

open(f'{GAME}/LEIA-ME.txt', 'w').write("""Iniciais - ficheiros no formato do hg-engine (rascunho 7)

Por especie (leao_1 ... aguia_3):
  male/front.png, female/front.png   160x80, 2 frames de 80x80, 16 cores indexadas, paleta NORMAL
  male/back.png,  female/back.png    160x80, mesma ordem de cores, paleta SHINY (e assim que o hg-engine a le)
  icon.png                           32x64, 2 frames; falta converter para uma das 3 paletas partilhadas do jogo
  overworld/seguidor.png             32x256, 8 frames de 32x32: cima, cima2, baixo, baixo2, esq, esq2, dir, dir2
  overworld/normal.pal, shiny.pal    paletas JASC-PAL do seguidor

Por confirmar ao montar no jogo: ordem exata dos frames do seguidor (segue o JSON copiado de um seguidor
existente) e a paleta partilhada de cada icone. Macho e femea usam o mesmo desenho.
A pasta 'editar' tem os PNG soltos (com transparencia) para retocar num editor de pixel art.
""")
zpath = f'{OUT}/Iniciais - ficheiros do jogo.zip'
if os.path.exists(zpath):
    os.remove(zpath)
with zipfile.ZipFile(zpath, 'w', zipfile.ZIP_DEFLATED) as z:
    for base in (GAME, EDIT):
        for root, _, files in os.walk(base):
            for f in files:
                full = os.path.join(root, f)
                z.write(full, os.path.relpath(full, OUT))
print('zip ok', len(zipfile.ZipFile(zpath).namelist()), 'ficheiros')
