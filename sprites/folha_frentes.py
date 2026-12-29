"""Folha de revisao com os sprites de frente (rascunho 11: fases 3 novas, mais agressivas e imponentes)."""
import sys
sys.path.insert(0, '/home/claude/sprites')
from PIL import Image, ImageDraw, ImageFont
import designs
import designs3d
import fase3
from preview import fit
from engine import colors_of

OUT = '/home/claude/sprites/out'
fb = ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf', 24)
fm = ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf', 17)
fs = ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf', 15)

LINES = [('leao', 'Leão', 'Planta', 'Planta / Fada'),
         ('dragao', 'Dragão', 'Água', 'Água / Dragão'),
         ('aguia', 'Águia', 'Fogo', 'Fogo / Voador')]
KEPT = {('leao', 1), ('aguia', 1)}
TAG = {1: 'aprovada', 2: 'aprovada', 3: 'nova: pose e silhueta próprias'}


def new(key, st):
    if st == 3:
        return getattr(fase3, f'{key}3')
    return getattr(designs if (key, st) in KEPT else designs3d, f'{key}{st}')


def strip(d, sheet, y, title, ims, W, PAD):
    d.text((PAD, y), title, font=fm, fill='#444444')
    y += 30
    d.rounded_rectangle((PAD, y, W - PAD, y + 176), 8, fill='#ffffff', outline='#d8d4c8')
    total = sum(im.size[0] * 2 for im in ims)
    gap = (W - 2 * PAD - 24 - total) / (len(ims) - 1)
    assert gap >= 2, gap
    x = PAD + 12
    for im in ims:
        big = im.resize((im.size[0] * 2, im.size[1] * 2), Image.NEAREST)
        sheet.paste(big, (int(x), y + 168 - big.size[1]), big)
        x += big.size[0] + gap
    return y + 176


Z = 4
C = 80 * Z
PAD, GAP, TOP, LEFT = 18, 70, 96, 180
ROW = C + 40
W = LEFT + 3 * C + 2 * GAP + PAD + 12
H = TOP + 3 * ROW + 2 * 230 + 4
sheet = Image.new('RGB', (W, H), '#f3f1ea')
d = ImageDraw.Draw(sheet)
d.text((PAD, 16), 'Iniciais — fases 3 novas para aprovação (rascunho 11)', font=fb, fill='#222222')
for i in range(3):
    d.text((LEFT + i * (C + GAP) + C / 2, 74), f'Fase {i + 1}', font=fm, fill='#444444', anchor='mm')
small, old = [], []
for r, (key, nome, t1, t2) in enumerate(LINES):
    y = TOP + r * ROW
    d.text((PAD, y + C / 2 - 30), nome, font=fb, fill='#222222')
    d.text((PAD, y + C / 2 + 6), t1, font=fs, fill='#555555')
    d.text((PAD, y + C / 2 + 26), '→ ' + t2, font=fs, fill='#555555')
    for st in (1, 2, 3):
        ims, (w, h), ext, off = fit(new(key, st))
        n = len(colors_of(ims[0]) | colors_of(ims[1]))
        assert w <= 80 and h <= 79 and n <= 15, (key, st, w, h, n)
        x = LEFT + (st - 1) * (C + GAP)
        d.rounded_rectangle((x, y, x + C, y + C), 8, fill='#ffffff', outline='#d8d4c8')
        big = ims[0].resize((C, C), Image.NEAREST)
        sheet.paste(big, (x, y), big)
        d.text((x + C / 2, y + C + 13), TAG[st], font=fs, fill='#888888' if st < 3 else '#2a7a3a', anchor='mm')
        small.append(ims[0].crop(ims[0].getbbox()))
        ims[0].save(f'{OUT}/frente_{key}_{st}.png')
        ims[1].save(f'{OUT}/frente_{key}_{st}_frame2.png')
        if st == 3:
            o = Image.open(f'{OUT}/r10/frente_{key}_3.png')
            old.append(o.crop(o.getbbox()))
            old.append(ims[0].crop(ims[0].getbbox()))
        print(key, st, f'{w}x{h}', n, 'cores')
y = TOP + 3 * ROW + 6
y = strip(d, sheet, y, 'Tamanho no jogo (aqui a 2×)', small, W, PAD)
strip(d, sheet, y + 20, 'Fases 3, antes e agora: rascunho 10 à esquerda de cada par, rascunho 11 à direita', old, W, PAD)
sheet.save(f'{OUT}/Iniciais - folha de sprites.png')
print(sheet.size)
