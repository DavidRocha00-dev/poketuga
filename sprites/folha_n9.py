"""Folha: ajustes e novos (n9/). Ampliado x3 + tamanho real."""
import sys
sys.path.insert(0, '/home/claude/sprites')
from PIL import Image, ImageDraw, ImageFont
from gen2sprite import convert
from retoque import retocar
Z = 3
font = ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf', 17)
big = ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf', 21)
small = ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf', 12)
cw, ch = 80 * Z + 110, 80 * Z + 44
IT = [('Dragoeiro fase 3, versão A', '1_dragoeiro3', (80, 79)), ('Dragoeiro fase 3, versão B', '5_dragoeiro3b', (80, 79)), ('Golfinho do Algarve', '2_golfinho', (74, 74)),
      ('Rei fundador (novo)', '3_rei', (80, 79)), ('Padeira de Aljubarrota (nova)', '4_padeira', (80, 78))]
OPT = {}
W = Image.new('RGB', (3 * cw + 20, 60 + 2 * ch), (243, 240, 234))
d = ImageDraw.Draw(W)
d.text((14, 14), 'Ajustes e novos', fill=(30, 30, 30), font=big)
for i, (label, k, size) in enumerate(IT):
    kw = dict(mode=True, ink=1.2); kw.update(OPT.get(k, {}))
    im = convert(f'n9/{k}.jpg', *size, **kw)
    retocar(im, 'n9' + k[0]); im.save(f'n9/{k}.png')
    x, y = 14 + (i % 3) * cw, 54 + (i // 3) * ch
    d.rectangle([x, y, x + 80 * Z, y + 80 * Z], fill=(224, 232, 238))
    b = im.resize((80 * Z, 80 * Z), Image.NEAREST); W.paste(b, (x, y), b)
    d.rectangle([x + 80 * Z + 8, y + 80 * Z - 96, x + 80 * Z + 96, y + 80 * Z], fill=(224, 232, 238))
    W.paste(im, (x + 80 * Z + 12, y + 80 * Z - 84), im)
    d.text((x + 80 * Z + 10, y + 80 * Z - 112), 'tamanho real', fill=(90, 90, 90), font=small)
    d.text((x, y + 80 * Z + 6), label, fill=(40, 40, 40), font=font)
    print(k, im.getbbox(), len({p[:3] for p in im.getdata() if p[3]}))
W.save('out/Ajustes e novos.png'); print(W.size)
