"""Maqueta do ecra de combate (256x192, como o ecra de cima da DS) com os sprites dos iniciais. Desenho proprio e
simplificado: serve para ver tamanhos e posicoes, nao e o jogo a correr."""
import sys
sys.path.insert(0, '/home/claude/sprites')
from PIL import Image, ImageDraw, ImageFont
from shiny import recolor

OUT = '/home/claude/sprites/out'
Z = 3
FB = '/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'
FR = '/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf'
f1, f2, f3 = ImageFont.truetype(FB, 20), ImageFont.truetype(FB, 16), ImageFont.truetype(FR, 22)
NAMES = {('leao', 1): 'Rebentim', ('leao', 2): 'Folhuba', ('leao', 3): 'Silvarrei', ('dragao', 1): 'Gotiço',
         ('dragao', 2): 'Vagalhão', ('dragao', 3): 'Dragastor', ('aguia', 1): 'Brasito', ('aguia', 2): 'Chamiço',
         ('aguia', 3): 'Ardáguia'}


def scene(me, foe, lv_me, lv_foe, hp, text, foe_shiny=False):
    im = Image.new('RGB', (256, 192), '#d6ecf2')
    d = ImageDraw.Draw(im)
    for y in range(192):                                         # ceu claro a passar para relva
        t = y / 191.0
        d.line((0, y, 255, y), fill=(int(214 - 30 * t), int(236 - 14 * t), int(242 - 86 * t)))
    for cx, cy, rx, ry in ((192, 90, 58, 13), (62, 148, 78, 17)):  # plataformas
        d.ellipse((cx - rx, cy - ry, cx + rx, cy + ry), fill='#8fbf6a', outline='#5f9447')
        d.ellipse((cx - rx + 6, cy - ry + 3, cx + rx - 6, cy + ry - 4), fill='#a6d07c')
    fs = Image.open(f'{OUT}/frente_{foe[0]}_{foe[1]}.png').convert('RGBA')
    if foe_shiny:
        fs = recolor(fs, foe[0])
    lift = 8 if foe == ('aguia', 3) else 0                       # a aguia da fase 3 esta em voo: fica no ar, com sombra
    if lift:
        d.ellipse((192 - 26, 88, 192 + 26, 97), fill='#6f9d55')
    im.paste(fs, (152, 16 - lift), fs)
    bs = Image.open(f'{OUT}/costas_{me[0]}_{me[1]}.png').convert('RGBA')
    im.paste(bs, (22, 64), bs)
    big = im.resize((256 * Z, 192 * Z), Image.NEAREST)
    d = ImageDraw.Draw(big)

    def box(x0, y0, x1, y1, name, lv, frac, nums=None):
        d.rounded_rectangle((x0 * Z, y0 * Z, x1 * Z, y1 * Z), 10, fill='#f6f4e8', outline='#3a4048', width=4)
        d.text((x0 * Z + 12, y0 * Z + 6), name.upper(), font=f1, fill='#2a2f36')
        d.text((x1 * Z - 12, y0 * Z + 8), f'Nv{lv}', font=f2, fill='#2a2f36', anchor='ra')
        bx0, by = x0 * Z + 44, y0 * Z + 38
        bx1 = x1 * Z - 14
        d.text((x0 * Z + 12, by - 4), 'PS', font=f2, fill='#c8782a')
        d.rounded_rectangle((bx0, by, bx1, by + 12), 5, fill='#3a4048')
        d.rounded_rectangle((bx0 + 3, by + 3, bx0 + 3 + int((bx1 - bx0 - 6) * frac), by + 9), 3,
                            fill='#4fc060' if frac > 0.5 else '#e8b830')
        if nums:
            d.text((x1 * Z - 14, by + 16), nums, font=f2, fill='#2a2f36', anchor='ra')

    box(4, 16, 116, 40, NAMES[foe], lv_foe, 0.42)
    box(138, 98, 252, 132, NAMES[me], lv_me, hp[0] / hp[1], f'{hp[0]}/{hp[1]}')
    d.rectangle((0, 144 * Z, 256 * Z, 192 * Z), fill='#3a4048')
    d.rounded_rectangle((6, 144 * Z + 6, 256 * Z - 7, 192 * Z - 7), 10, fill='#f6f4e8', outline='#c8503c', width=4)
    d.text((26, 144 * Z + 26), text, font=f3, fill='#2a2f36')
    return big


S = [scene(('leao', 3), ('aguia', 3), 38, 36, (112, 131), 'O que vai fazer o SILVARREI?'),
     scene(('dragao', 3), ('leao', 3), 40, 38, (96, 128), 'É super eficaz... contra ti!'),
     scene(('aguia', 3), ('dragao', 3), 37, 40, (61, 118), 'O ARDÁGUIA usou Lança-Chamas!'),
     scene(('dragao', 1), ('leao', 3), 7, 36, (23, 23), 'Um SILVARREI shiny apareceu!', foe_shiny=True)]
P = 14
W, H = 2 * 768 + 3 * P, 2 * 576 + 3 * P + 44
sh = Image.new('RGB', (W, H), '#f3f1ea')
d = ImageDraw.Draw(sh)
d.text((P, 10), 'Maqueta do ecrã de combate com os teus iniciais (desenho simplificado, não é o jogo a correr)',
       font=ImageFont.truetype(FB, 22), fill='#222222')
for i, s in enumerate(S):
    sh.paste(s, (P + (i % 2) * (768 + P), 44 + P + (i // 2) * (576 + P)))
sh.save(f'{OUT}/Iniciais - maqueta de combate.png')
sh.resize((W // 2, H // 2), Image.LANCZOS).save(f'{OUT}/_mq.png')
print(sh.size)
