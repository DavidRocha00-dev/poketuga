"""Folha do cao de agua portugues: 3 fases, ampliado x3 + tamanho real."""
import sys, os
sys.path.insert(0, '/home/claude/sprites')
from PIL import Image, ImageDraw, ImageFont
from gen2sprite import convert
from retoque import retocar
IT = [('Fase 1', 'ca1', (54, 60)), ('Fase 2', 'ca2', (72, 68)), ('Mega Evolução', 'ca3', (80, 78))]
Z = 3
font = ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf', 17)
small = ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf', 12)
cw, ch = 80 * Z + 110, 80 * Z + 40
W = Image.new('RGB', (len(IT) * cw + 20, 50 + ch), (243, 240, 234))
d = ImageDraw.Draw(W)
d.text((14, 14), 'Cão de água português: duas fases e a Mega Evolução', fill=(30, 30, 30), font=font)
for i, (label, k, size) in enumerate(IT):
    im = convert(f'sk/{k}_src.jpg', *size, mode=True, ink=1.2)
    retocar(im, k)
    im.save(f'sk/{k}.png')
    x, y = 14 + i * cw, 50
    d.rectangle([x, y, x + 80 * Z, y + 80 * Z], fill=(224, 232, 238))
    b = im.resize((80 * Z, 80 * Z), Image.NEAREST)
    W.paste(b, (x, y), b)
    d.rectangle([x + 80 * Z + 8, y + 80 * Z - 96, x + 80 * Z + 96, y + 80 * Z], fill=(224, 232, 238))
    W.paste(im, (x + 80 * Z + 12, y + 80 * Z - 84), im)
    d.text((x + 80 * Z + 10, y + 80 * Z - 112), 'tamanho real', fill=(90, 90, 90), font=small)
    d.text((x, y + 80 * Z + 6), label, fill=(40, 40, 40), font=font)
    print(k, im.getbbox(), len({p[:3] for p in im.getdata() if p[3]}))
W.save('out/Cão de água - 2 fases e Mega.png')
print(W.size)
