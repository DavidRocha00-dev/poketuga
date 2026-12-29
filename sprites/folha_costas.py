"""Folha de aprovacao das costas dos nove iniciais (tiradas dos mesmos modelos das frentes aprovadas)."""
import sys
sys.path.insert(0, '/home/claude/sprites')
from PIL import Image, ImageDraw, ImageFont
from engine import colors_of
import backs

OUT = '/home/claude/sprites/out'
LINES = [('leao', 'Leão'), ('dragao', 'Dragão'), ('aguia', 'Águia')]
FB = '/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'
FR = '/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf'
fb, fm, fs, fh = (ImageFont.truetype(FB, 24), ImageFont.truetype(FB, 16), ImageFont.truetype(FR, 14), ImageFont.truetype(FB, 16))
Z, PAD, LAB, TOP = 4, 18, 150, 96
C = 80 * Z
W = LAB + 3 * (C + 70) + PAD
H = TOP + 3 * (C + 40) + 250
sheet = Image.new('RGB', (W, H), '#f3f1ea')
d = ImageDraw.Draw(sheet)
d.text((PAD, 16), 'Iniciais — costas para aprovação', font=fb, fill='#222222')
d.text((PAD, 50), 'Tiradas dos mesmos modelos das frentes aprovadas: câmara por trás e mais perto; o que não cabe sai por baixo, como no jogo.',
       font=fs, fill='#555555')
pairs, frames2 = [], []
for r, (key, name) in enumerate(LINES):
    y = TOP + r * (C + 40)
    d.text((PAD, y + C / 2 - 12), name, font=fb, fill='#222222')
    for st in (1, 2, 3):
        ims, wh = backs.back(key, st)
        front = [Image.open(f'{OUT}/frente_{key}_{st}{s}.png').convert('RGBA') for s in ('', '_frame2')]
        n = len(colors_of(ims[0]) | colors_of(ims[1]) | colors_of(front[0]) | colors_of(front[1]))
        assert n <= 15, (key, st, n)
        x = LAB + (st - 1) * (C + 70) + 35
        if r == 0:
            d.text((x + C / 2, TOP - 14), f'Fase {st}', font=fm, fill='#444444', anchor='mm')
        d.rounded_rectangle((x - 1, y - 1, x + C, y + C), 10, fill='#ffffff', outline='#d8d4c8')
        big = ims[0].resize((C, C), Image.NEAREST)
        sheet.paste(big, (x, y), big)
        d.text((x + C / 2, y + C + 13), f'aproximação {wh[2]:.2f}× · paleta da frente ({n} cores)', font=fs, fill='#888888', anchor='mm')
        ims[0].save(f'{OUT}/costas_{key}_{st}.png')
        ims[1].save(f'{OUT}/costas_{key}_{st}_frame2.png')
        pairs.append((front[0], ims[0]))
        frames2.append(ims)
        print(key, st, wh, n, 'cores')
y = TOP + 3 * (C + 40) + 4
d.text((PAD, y), 'Frente e costas de cada um, lado a lado (miniaturas)', font=fh, fill='#444444')
d.rounded_rectangle((PAD, y + 26, W - PAD, y + 26 + 200), 10, fill='#ffffff', outline='#d8d4c8')
step = (W - 2 * PAD - 16) / 9.0
for i, (f, b) in enumerate(pairs):
    for j, im in enumerate((f, b)):
        t = im.resize((int(step / 2) - 2, int(step / 2) - 2), Image.NEAREST)
        sheet.paste(t, (int(PAD + 8 + i * step + j * step / 2), y + 26 + 100 - t.size[1] // 2), t)
sheet.save(f'{OUT}/Iniciais - folha de costas.png')
# GIF com os dois frames das costas
Zg = 3; Cg = 80 * Zg; P = 12; T = 50
gf = []
for fr in (0, 1):
    im = Image.new('RGB', (3 * (Cg + P) + P, T + 3 * (Cg + P)), '#f3f1ea')
    dd = ImageDraw.Draw(im)
    dd.text((P, 14), 'Iniciais — os dois frames das costas', font=ImageFont.truetype(FB, 20), fill='#222222')
    for i, pr in enumerate(frames2):
        x, yy = P + (i % 3) * (Cg + P), T + (i // 3) * (Cg + P)
        dd.rounded_rectangle((x, yy, x + Cg, yy + Cg), 8, fill='#ffffff', outline='#d8d4c8')
        b = pr[fr].resize((Cg, Cg), Image.NEAREST)
        im.paste(b, (x, yy), b)
    gf.append(im)
gf[0].save(f'{OUT}/Iniciais - animação das costas.gif', save_all=True, append_images=[gf[1]], duration=450, loop=0)
gf[1].save(f'{OUT}/_bf2.png')
print(sheet.size)
