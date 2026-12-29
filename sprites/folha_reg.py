"""Folha das formas regionais do lince (linha D): 5 formas x 2 fases, ampliado x3 + tamanho real."""
import sys, os
sys.path.insert(0, '/home/claude/sprites')
from PIL import Image, ImageDraw, ImageFont
from gen2sprite import convert
from retoque import retocar
F = [('Forma da Noite', 'd2'), ('Forma Fantasma', 'd3'), ('Forma da Seara', 'd4'), ('Forma do Conquistador (rara)', 'd7'), ('Forma das Tormentas (rara)', 'd8'),
     ('Forma do Navegador (rara)', 'd9'),
     ('Forma da Moura Encantada (rara)', 'd10')]
Z = 3
font = ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf', 15)
small = ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf', 12)
cw, ch = 80 * Z + 110, 80 * Z + 40
W = Image.new('RGB', (2 * cw + 20, 50 + len(F) * ch), (243, 240, 234))
d = ImageDraw.Draw(W)
d.text((14, 14), 'Linha D (lince): formas regionais', fill=(30, 30, 30), font=font)
for r, (nome, k) in enumerate(F):
    for c, f in enumerate(('f1', 'f2')):
        if not any(os.path.exists(f'sk/{k}{f}_src.{e}') for e in ('png', 'jpg')):
            continue
        src = next(p for p in (f'sk/{k}{f}_src.png', f'sk/{k}{f}_src.jpg') if os.path.exists(p))
        size = ((60, 66) if k in ('d7', 'd8', 'd9', 'd10') else (56, 62)) if f == 'f1' else (80, 79)
        im = convert(src, *size, mode=True, ink=1.2)
        retocar(im, k + f)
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
        print(k + f, im.getbbox(), len(cols))
W.save('out/Linha D - formas regionais.png')
print(W.size)
