"""Folhas: fases das linhas aprovadas (fa/) e 7 propostas novas (n7/). Ampliado x3 + tamanho real."""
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
OPT = {}

def cell(W, d, x, y, src, size, label, key):
    kw = dict(mode=True, ink=1.2); kw.update(OPT.get(key, {}))
    im = convert(src, *size, **kw)
    retocar(im, key)
    im.save(src.rsplit('.', 1)[0] + '.png')
    d.rectangle([x, y, x + 80 * Z, y + 80 * Z], fill=(224, 232, 238))
    b = im.resize((80 * Z, 80 * Z), Image.NEAREST)
    W.paste(b, (x, y), b)
    d.rectangle([x + 80 * Z + 8, y + 80 * Z - 96, x + 80 * Z + 96, y + 80 * Z], fill=(224, 232, 238))
    W.paste(im, (x + 80 * Z + 12, y + 80 * Z - 84), im)
    d.text((x + 80 * Z + 10, y + 80 * Z - 112), 'tamanho real', fill=(90, 90, 90), font=small)
    d.text((x, y + 80 * Z + 6), label, fill=(40, 40, 40), font=font)
    print(key, im.getbbox(), len({p[:3] for p in im.getdata() if p[3]}))

S1, S2 = (56, 60), (68, 70)
LINHAS = [
 [('Careto', [('careto1', S1), ('careto2', (74, 74))]), ('Coração de Viana', [('coracao1', (52, 58)), ('coracao2', (72, 74)), ('coracao3', (78, 78))])],
 [('Gárgula', [('gargula1', (58, 62)), ('gargula2', (76, 76))]), ('Torre', [('torre1', (60, 62)), ('torre2', (78, 76))])],
 [('Serpente de ferro', [('ponte1', (58, 58)), ('ponte2', (70, 72)), ('ponte3', (80, 79))]), ('Cavaleiro de azulejo', [('cavaleiro1', (56, 60)), ('cavaleiro2', (68, 72)), ('cavaleiro3', (80, 79))])],
 [('Peixe-espada preto (design novo)', [('espada1', (62, 54)), ('espada2', (80, 79))])],
]
W = Image.new('RGB', (6 * cw + 20, 20 + len(LINHAS) * (ch + 44)), (243, 240, 234))
d = ImageDraw.Draw(W)
y = 14
for row in LINHAS:
    x = 14
    for nome, fases in row:
        d.text((x, y), nome, fill=(30, 30, 30), font=big)
        for i, (k, size) in enumerate(fases):
            cell(W, d, x, y + 36, f'fa/{k}.jpg', size, f'Fase {i + 1}', k)
            x += cw
    y += ch + 44
W.save('out/Aprovados - fases.png'); print(W.size)

N7 = [('A. Pauliteiro', '1_pauliteiro', (76, 76)), ('B. Guerreiro de granito', '2_granito', (78, 76)), ('C. Rainha morta', '3_rainha', (76, 79)),
      ('D. Gigante da onda', '4_onda', (80, 79)), ('E. Poupa', '5_poupa', (74, 74)), ('F. Guardião do sobreiro', '6_sobreiro', (78, 78)), ('G. Dragoeiro', '7_dragoeiro', (80, 79))]
W = Image.new('RGB', (4 * cw + 20, 60 + 2 * ch), (243, 240, 234))
d = ImageDraw.Draw(W)
d.text((14, 14), '7 propostas novas (forma principal de cada linha)', fill=(30, 30, 30), font=big)
for i, (label, k, size) in enumerate(N7):
    cell(W, d, 14 + (i % 4) * cw, 54 + (i // 4) * ch, f'n7/{k}.jpg', size, label, 'n' + k)
W.save('out/7 propostas novas.png'); print(W.size)
