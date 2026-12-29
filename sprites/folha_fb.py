"""Folhas: lote tematico (n8/) e fases dos 5 novos aprovados (fb/). Ampliado x3 + tamanho real."""
import sys, os
sys.path.insert(0, '/home/claude/sprites')
from PIL import Image, ImageDraw, ImageFont
from gen2sprite import convert
from retoque import retocar
Z = 3
font = ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf', 17)
big = ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf', 21)
small = ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf', 12)
cw, ch = 80 * Z + 110, 80 * Z + 44
OPT = {}

def cell(W, d, x, y, src, size, label, key):
    kw = dict(mode=True, ink=1.2); kw.update(OPT.get(key, {}))
    im = convert(src, *size, **kw)
    retocar(im, key)
    im.save(src.rsplit('.', 1)[0] + ('_s.png' if src.endswith('.png') else '.png'))
    d.rectangle([x, y, x + 80 * Z, y + 80 * Z], fill=(224, 232, 238))
    b = im.resize((80 * Z, 80 * Z), Image.NEAREST)
    W.paste(b, (x, y), b)
    d.rectangle([x + 80 * Z + 8, y + 80 * Z - 96, x + 80 * Z + 96, y + 80 * Z], fill=(224, 232, 238))
    W.paste(im, (x + 80 * Z + 12, y + 80 * Z - 84), im)
    d.text((x + 80 * Z + 10, y + 80 * Z - 112), 'tamanho real', fill=(90, 90, 90), font=small)
    d.text((x, y + 80 * Z + 6), label, fill=(40, 40, 40), font=font)
    print(key, im.getbbox(), len({p[:3] for p in im.getdata() if p[3]}))

N8 = [('1. Ace de D. Sebastião', '1_ace2.jpg', (80, 79)), ('2. Rei fundador', '2_rei.jpg', (78, 79)), ('3. Padeira de Aljubarrota', '3_padeira.jpg', (78, 78)),
      ('4. Coca', '4_coca.jpg', (80, 78)), ('5. Espadarte-cavaleiro', '5_espadarte.jpg', (80, 76)), ('6. Orca dos lemes', '6_orca.jpg', (80, 78)),
      ('7. Passarola', '7_passarola.jpg', (80, 70)), ('8. Coruja-das-torres', '8_coruja.jpg', (80, 74)), ('1b. Ace, versão mais névoa', '1_ace.png', (80, 79))]
W = Image.new('RGB', (4 * cw + 20, 60 + 3 * ch), (243, 240, 234))
d = ImageDraw.Draw(W)
d.text((14, 14), 'Lote temático (forma principal de cada um)', fill=(30, 30, 30), font=big)
for i, (label, f, size) in enumerate(N8):
    cell(W, d, 14 + (i % 4) * cw, 54 + (i // 4) * ch, f'n8/{f}', size, label, 't' + f[0])
W.save('out/Lote temático.png'); print(W.size)

LINHAS = [
 [('Guerreiro de granito', [('granito1', (58, 62)), ('granito2', (78, 76))]), ('Rainha morta', [('rainha1', (52, 64)), ('rainha2', (76, 79))])],
 [('Gigante da onda', [('onda1', (60, 58)), ('onda2', (72, 72)), ('onda3', (80, 79))]), ('Dragoeiro', [('dragoeiro1', (56, 62)), ('dragoeiro2', (74, 72)), ('dragoeiro3', (80, 79))])],
 [('Guardião do sobreiro', [('sobreiro1', (52, 64)), ('sobreiro2', (78, 78))])],
]
W = Image.new('RGB', (6 * cw + 20, 20 + len(LINHAS) * (ch + 44)), (243, 240, 234))
d = ImageDraw.Draw(W)
y = 14
for row in LINHAS:
    x = 14
    for nome, fases in row:
        d.text((x, y), nome, fill=(30, 30, 30), font=big)
        for i, (k, size) in enumerate(fases):
            cell(W, d, x, y + 36, f'fb/{k}.jpg', size, f'Fase {i + 1}', k)
            x += cw
    y += ch + 44
W.save('out/Novos aprovados - fases.png'); print(W.size)
