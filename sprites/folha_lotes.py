"""Folhas por lotes (so o que foi desenvolvido na conta quality.trainee). Ampliado x3 + tamanho real."""
import sys
sys.path.insert(0, '/home/claude/sprites')
from PIL import Image, ImageDraw, ImageFont
from gen2sprite import convert
from retoque import retocar
Z = 3
font = ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf', 17)
big = ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf', 21)
huge = ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf', 25)
small = ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf', 12)
cw, ch = 80 * Z + 110, 80 * Z + 44
OPT = {'fc/ace3': dict(ink=1.2)}

def cell(W, d, x, y, src, size, label):
    key = src.rsplit('.', 1)[0]
    kw = dict(mode=True, ink=1.2); kw.update(OPT.get(key, {}))
    im = convert(src, *size, **kw)
    retocar(im, key.split('/')[-1])
    im.save('lotes/' + key.replace('/', '_') + '.png')
    d.rectangle([x, y, x + 80 * Z, y + 80 * Z], fill=(224, 232, 238))
    b = im.resize((80 * Z, 80 * Z), Image.NEAREST); W.paste(b, (x, y), b)
    d.rectangle([x + 80 * Z + 8, y + 80 * Z - 96, x + 80 * Z + 96, y + 80 * Z], fill=(224, 232, 238))
    W.paste(im, (x + 80 * Z + 12, y + 80 * Z - 84), im)
    d.text((x + 80 * Z + 10, y + 80 * Z - 112), 'tamanho real', fill=(90, 90, 90), font=small)
    d.text((x, y + 80 * Z + 6), label, fill=(40, 40, 40), font=font)
    print(key, im.getbbox(), len({p[:3] for p in im.getdata() if p[3]}))

def folha(path, titulo, rows, cols):
    W = Image.new('RGB', (cols * cw + 20, 60 + len(rows) * (ch + 44)), (243, 240, 234))
    d = ImageDraw.Draw(W)
    d.text((14, 12), titulo, fill=(20, 20, 20), font=huge)
    y = 56
    for row in rows:
        x = 14
        for nome, fases in row:
            d.text((x, y), nome, fill=(30, 30, 30), font=big)
            for label, src, size in fases:
                cell(W, d, x, y + 36, src, size, label)
                x += cw
        y += ch + 44
    W.save(path); print(path, W.size)

import os; os.makedirs('lotes', exist_ok=True)
F1, F2, F3 = 'Fase 1', 'Fase 2', 'Fase 3'
folha('out/Aprovados - lote 1.png', 'Aprovados, lote 1', [
  [('Guerreiro de granito', [(F1, 'fb/granito1.jpg', (58, 62)), (F2, 'fb/granito2.jpg', (78, 76))]),
   ('Rainha morta', [(F1, 'fb/rainha1.jpg', (52, 64)), (F2, 'fb/rainha2.jpg', (76, 79))])],
  [('Guardião do sobreiro', [(F1, 'fb/sobreiro1.jpg', (52, 64)), (F2, 'fb/sobreiro2.jpg', (78, 78))])]], 4)
folha('out/Aprovados - lote 2.png', 'Aprovados, lote 2', [
  [('Gigante da onda', [(F1, 'fb/onda1.jpg', (60, 58)), (F2, 'fb/onda2.jpg', (72, 72)), (F3, 'fb/onda3.jpg', (80, 79))])],
  [('Dragoeiro', [(F1, 'fb/dragoeiro1.jpg', (56, 62)), (F2, 'fb/dragoeiro2.jpg', (74, 72)), (F3, 'fb/dragoeiro3.jpg', (80, 79))])]], 3)
folha('out/Aprovados - lote 3.png', 'Aprovados, lote 3', [
  [('Ace de D. Sebastião', [(F1, 'fc/ace1.jpg', (58, 60)), (F2, 'fc/ace2.jpg', (76, 72)), (F3, 'fc/ace3.jpg', (80, 79))])],
  [('Golfinho do Algarve', [(F1, 'fc/golfinho1.jpg', (64, 66)), (F2, 'fc/golfinho2.jpg', (80, 78))])]], 3)
folha('out/Rei fundador.png', 'Rei fundador, duas fases', [
  [('Rei fundador', [(F1, 'fc/urso1.jpg', (58, 62)), (F2, 'fc/urso2.jpg', (76, 72))])]], 2)
folha('out/Novos - Ordem dos Templários.png', 'Ordem dos Templários: os três membros', [
  [('Cavaleiro de azulejo', [(F1, 'fa/cavaleiro1.jpg', (56, 60)), (F2, 'fa/cavaleiro2.jpg', (68, 72)), (F3, 'fa/cavaleiro3.jpg', (80, 79))])],
  [('Cavaleiro templário', [('Fase 1: Escudeiro', 'tp/1_escudeiro.jpg', (54, 62)), ('Fase 2: Sargento', 'tp/2_sargento.jpg', (70, 76)), ('Fase 3: Cavaleiro', 'tp/3_cavaleiro.jpg', (80, 79))])],
  [('Mestre da Ordem', [(F1 + ' (nova)', 'tp/5_mestre1.jpg', (56, 64)), (F2 + ' (nova)', 'tp/5_mestre2.jpg', (74, 76)), (F3, 'tp/5_mestre.jpg', (80, 79))])]], 3)

folha('out/Animais de Portugal.png', 'Animais de Portugal', [
  [('Grifo do Douro (novo, mítico)', [(F1, 'an/grifo1.jpg', (58, 62)), (F2, 'an/grifo2.jpg', (80, 79))]),
   ('Lobo-marinho da Madeira (aprovado)', [(F1, 'an/lobomarinho1.jpg', (62, 54)), (F2, 'an/lobomarinho2.jpg', (80, 74))])],
  [('Dinossauro da Lourinhã', [(F1, 'an/lourinha1.jpg', (58, 60)), (F2 + ' (boss, escudo de ossos)', 'an/lourinha2.jpg', (80, 79))]),
   ('Dinossauro de placas', [(F1, 'an/miragaia1.jpg', (60, 60)), (F2 + ' (boss, escudo de metal)', 'an/miragaia2.jpg', (80, 79))])]], 4)
