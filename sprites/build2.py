"""Conjunto completo dos nove iniciais no formato do hg-engine: frentes e costas aprovadas, icones e seguidores."""
import os, shutil, sys, zipfile
sys.path.insert(0, '/home/claude/sprites')
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageOps
from engine import colors_of
import chibi as minis
from shiny import shiny

OUT = '/home/claude/sprites/out'
GAME, EDIT = f'{OUT}/jogo', f'{OUT}/editar'
for d_ in (GAME, EDIT):
    shutil.rmtree(d_, ignore_errors=True)
    os.makedirs(d_)
LINES = [('leao', 'Leão'), ('dragao', 'Dragão'), ('aguia', 'Águia')]
BG = (96, 152, 128)


def indexed(frames, pal, size):
    W, H = size
    idx = np.zeros((H, W), np.uint8)
    lut = {c: i for i, c in enumerate(pal)}
    for (ox, oy), fr in frames:
        arr = np.array(fr)
        ys, xs = np.nonzero(arr[:, :, 3])
        for y, x in zip(ys, xs):
            idx[oy + y, ox + x] = lut[tuple(int(v) for v in arr[y, x, :3])]
    im = Image.fromarray(idx, 'P')
    im.putpalette([v for c in pal for v in c] + [0] * (3 * (16 - len(pal))))
    return im


def jasc(pal, path):
    pal = list(pal) + [(0, 0, 0)] * (16 - len(pal))
    with open(path, 'w', newline='\r\n') as f:
        f.write('JASC-PAL\n0100\n16\n')
        for c in pal:
            f.write('%d %d %d\n' % c)


def load(kind, key, st):
    return [Image.open(f'{OUT}/{kind}_{key}_{st}{s}.png').convert('RGBA') for s in ('', '_frame2')]


fb = ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf', 24)
fm = ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf', 15)
fs = ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf', 14)
Z = 4
c = 32 * Z
PAD, TOP, LEFT = 16, 96, 150
COLS = ['Ícone', 'Baixo', 'Cima', 'Esquerda', 'Direita']
W = LEFT + 5 * (2 * c + 14) + PAD
H = TOP + 9 * (c + 12) + PAD
sheet = Image.new('RGB', (W, H), '#f3f1ea')
d = ImageDraw.Draw(sheet)
d.text((PAD, 14), 'Iniciais — ícones e seguidores para aprovação (32×32, dois frames)', font=fb, fill='#222222')
d.text((PAD, 48), 'Desenhados de raiz como miniaturas de mapa: cabeça grande, pose de andar e o traço de cada fase bem marcado.', font=fs, fill='#555555')
for i, h in enumerate(COLS):
    d.text((LEFT + i * (2 * c + 14) + c, TOP - 14), h, font=fm, fill='#444444', anchor='mm')
row = 0
for key, nome in LINES:
    for st in (1, 2, 3):
        name = f'{key}_{st}'
        front, back = load('frente', key, st), load('costas', key, st)
        icon = minis.mini(key, st, 'icone')[0]
        down = minis.mini(key, st, 'baixo')[0]
        up = minis.mini(key, st, 'cima')[0]
        left = minis.mini(key, st, 'lado')[0]
        right = [ImageOps.mirror(f) for f in left]
        cols = sorted(set().union(*[colors_of(f) for f in front + back]))
        ow = sorted(set().union(*[colors_of(f) for f in down + up + left]))
        ic = sorted(set().union(*[colors_of(f) for f in icon]))
        assert len(cols) <= 15 and len(ow) <= 15 and len(ic) <= 15, (name, len(cols), len(ow), len(ic))
        pal = [BG] + cols
        for sex in ('male', 'female'):
            os.makedirs(f'{GAME}/{name}/{sex}', exist_ok=True)
            indexed([((0, 0), front[0]), ((80, 0), front[1])], pal, (160, 80)).save(f'{GAME}/{name}/{sex}/front.png', bits=4)
            bk = indexed([((0, 0), back[0]), ((80, 0), back[1])], pal, (160, 80))
            spal = [BG] + [shiny(key, c_) for c_ in cols]
            bk.putpalette([v for c_ in spal for v in c_] + [0] * (3 * (16 - len(spal))))
            bk.save(f'{GAME}/{name}/{sex}/back.png', bits=4)
        indexed([((0, 0), icon[0]), ((0, 32), icon[1])], [BG] + ic, (32, 64)).save(f'{GAME}/{name}/icon.png', bits=4)
        os.makedirs(f'{GAME}/{name}/overworld', exist_ok=True)
        fr8 = [up[0], up[1], down[0], down[1], left[0], left[1], right[0], right[1]]
        indexed([((0, 32 * i), f) for i, f in enumerate(fr8)], [BG] + ow, (32, 256)).save(f'{GAME}/{name}/overworld/seguidor.png', bits=4)
        jasc([BG] + ow, f'{GAME}/{name}/overworld/normal.pal')
        jasc([BG] + [shiny(key, c_) for c_ in ow], f'{GAME}/{name}/overworld/shiny.pal')
        for label, im in (('frente', front[0]), ('frente_frame2', front[1]), ('costas', back[0]), ('costas_frame2', back[1]),
                          ('icone', icon[0]), ('icone_frame2', icon[1]), ('seguidor_baixo', down[0]), ('seguidor_baixo_frame2', down[1]),
                          ('seguidor_cima', up[0]), ('seguidor_cima_frame2', up[1]), ('seguidor_lado', left[0]),
                          ('seguidor_lado_frame2', left[1])):
            im.save(f'{EDIT}/{name}_{label}.png')
        y = TOP + row * (c + 12)
        d.text((PAD, y + c / 2 - 22), nome, font=fm, fill='#222222')
        d.text((PAD, y + c / 2), f'fase {st}', font=fs, fill='#555555')
        for i, pair in enumerate((icon, down, up, left, right)):
            x = LEFT + i * (2 * c + 14)
            d.rounded_rectangle((x - 1, y - 1, x + 2 * c + 2, y + c), 6, fill='#ffffff', outline='#d8d4c8')
            for j, im in enumerate(pair):
                big = im.resize((c, c), Image.NEAREST)
                sheet.paste(big, (x + j * (c + 2), y), big)
        print('%-9s combate=%2d cores  seguidor=%2d  icone=%2d' % (name, len(cols), len(ow), len(ic)))
        row += 1
sheet.save(f'{OUT}/Iniciais - ícones e seguidores.png')
open(f'{GAME}/LEIA-ME.txt', 'w').write("""Iniciais - ficheiros no formato do hg-engine

Por especie (leao_1 ... aguia_3):
  male/front.png, female/front.png   160x80, 2 frames de 80x80, 16 cores indexadas (indice 0 = fundo), paleta NORMAL
  male/back.png,  female/back.png    160x80, mesma ordem de cores, com a paleta SHINY (e assim que o hg-engine a le):
                                     leao em tons de outono, dragao roxo e dourado, aguia azul com chama azul-clara
  icon.png                           32x64, 2 frames; falta converter para uma das 3 paletas partilhadas do jogo
  overworld/seguidor.png             32x256, 8 frames de 32x32: cima, cima2, baixo, baixo2, esq, esq2, dir, dir2
  overworld/normal.pal, shiny.pal    paletas JASC-PAL do seguidor

Por confirmar ao montar no jogo: ordem exata dos frames do seguidor (segue o JSON copiado de um seguidor
existente), a paleta partilhada de cada icone e a altura a que a aguia da fase 3 fica no ar (esta em voo).
Macho e femea usam o mesmo desenho. A pasta 'editar' tem os PNG soltos, com transparencia, para retocar.
""")
zpath = f'{OUT}/Iniciais - ficheiros do jogo.zip'
if os.path.exists(zpath):
    os.remove(zpath)
with zipfile.ZipFile(zpath, 'w', zipfile.ZIP_DEFLATED) as z:
    for base in (GAME, EDIT):
        for root, _, files in os.walk(base):
            for f in files:
                full = os.path.join(root, f)
                z.write(full, os.path.relpath(full, OUT))
print('zip ok', len(zipfile.ZipFile(zpath).namelist()), 'ficheiros', sheet.size)
