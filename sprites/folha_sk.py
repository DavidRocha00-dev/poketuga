"""Folha dos 3 esbocos da linha D: cada design com fase 1 e fase 2, ampliado x3 e no tamanho real."""
import sys
sys.path.insert(0, '/home/claude/sprites')
from PIL import Image, ImageDraw, ImageFont
from gen2sprite import convert
import glob, os
D = [('Design 1', 'd1'), ('Design 2', 'd2'), ('Design 3', 'd3')]
Z = 3
font = ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf', 18)
small = ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf', 12)
cw, ch = 80 * Z + 110, 80 * Z + 40
W = Image.new('RGB', (2 * cw + 30, 50 + 3 * ch), (243, 240, 234))
d = ImageDraw.Draw(W)
d.text((14, 14), 'Linha D (lince): 3 esboços de design', fill=(30, 30, 30), font=font)
for r, (nome, k) in enumerate(D):
    for c, f in enumerate(('f1', 'f2')):
        src = next(p for p in (f'sk/{k}{f}_src.png', f'sk/{k}{f}_src.jpg') if os.path.exists(p))
        hi = src.endswith('.png')
        size = (56, 62) if f == 'f1' else (80, 79)
        im = convert(src, *size, mode=True, ink=1.2) if hi else convert(src, *size, clean=True)
        im.save(f'sk/{k}{f}.png')
        x, y = 14 + c * cw, 50 + r * ch
        d.rectangle([x, y, x + 80 * Z, y + 80 * Z], fill=(224, 232, 238))
        b = im.resize((80 * Z, 80 * Z), Image.NEAREST)
        W.paste(b, (x, y), b)
        d.rectangle([x + 80 * Z + 8, y + 80 * Z - 96, x + 80 * Z + 96, y + 80 * Z], fill=(224, 232, 238))
        W.paste(im, (x + 80 * Z + 12, y + 80 * Z - 84), im)
        d.text((x + 80 * Z + 10, y + 80 * Z - 112), 'tamanho real', fill=(90, 90, 90), font=small)
        d.text((x, y + 80 * Z + 6), f'{nome}, fase {c + 1}', fill=(40, 40, 40), font=font)
        cols = {p[:3] for p in im.getdata() if p[3]}
        print(k + f, im.getbbox(), len(cols), 'alta' if hi else 'miniatura')
W.save('out/Linha D - 3 esboços.png')
print(W.size)
