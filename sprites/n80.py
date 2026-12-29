"""Versoes 'pensadas para 80x80' (n80/<nome>.jpg = miniatura do Figma) -> n80/<nome>.png e folhas out/* 80x80.png"""
import sys, os
sys.path.insert(0, '/home/claude/sprites')
from PIL import Image, ImageDraw, ImageFont
from gen2sprite import convert

SIZE = {'leao1': (52, 58), 'leao2': (66, 64), 'leao3': (78, 78), 'dragao1': (56, 54), 'dragao2': (70, 66), 'dragao3': (80, 78),
        'aguia1': (50, 58), 'aguia2': (70, 68), 'aguia3': (80, 76), 'encoberto': (80, 79), 'galo': (78, 78), 'baleia': (80, 78),
        'lobo1': (52, 56), 'lobo2': (70, 66), 'lobo3': (80, 74), 'touro1': (54, 54), 'touro2': (72, 66), 'touro3': (80, 76)}
HOLES = set()
FOLHAS = {
    'Iniciais - 80x80': ('Iniciais redesenhados a pensar nos 80×80', 3, [
        ('Rebentim (fase 1)', 'leao1'), ('Folhuba (fase 2)', 'leao2'), ('Silvarrei (fase 3)', 'leao3'),
        ('Gotiço (fase 1)', 'dragao1'), ('Vagalhão (fase 2)', 'dragao2'), ('Dragastor (fase 3)', 'dragao3'),
        ('Brasito (fase 1)', 'aguia1'), ('Chamiço (fase 2)', 'aguia2'), ('Ardáguia (fase 3)', 'aguia3')]),
    'Lendários e pseudo-lendários - 80x80': ('Lendários e pseudo-lendários redesenhados a pensar nos 80×80', 3, [
        ('Lendário 1', 'encoberto'), ('Lendário 2', 'galo'), ('Lendário 3', 'baleia'),
        ('Pseudo-lendário A, fase 1', 'lobo1'), ('Pseudo-lendário A, fase 2', 'lobo2'), ('Pseudo-lendário A, fase 3', 'lobo3'),
        ('Pseudo-lendário B, fase 1', 'touro1'), ('Pseudo-lendário B, fase 2', 'touro2'), ('Pseudo-lendário B, fase 3', 'touro3')]),
}
Z = 3
font = ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf', 17)
small = ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf', 12)


def conv(n):
    src = f'n80/{n}.jpg'
    if not os.path.exists(src):
        return None
    im = convert(src, *SIZE[n], mode=True, ink=1.2, pure_holes=n in HOLES)
    im.save(f'n80/{n}.png')
    cols = {p[:3] for p in im.getdata() if p[3]}
    print('%-10s %s cores=%d' % (n, im.getbbox(), len(cols)))
    return im


def folha(nome, titulo, ncol, itens):
    cw, ch = 80 * Z + 110, 80 * Z + 40
    rows = (len(itens) + ncol - 1) // ncol
    W = Image.new('RGB', (ncol * cw + 20, 50 + rows * ch), (243, 240, 234))
    d = ImageDraw.Draw(W)
    d.text((14, 14), titulo, fill=(30, 30, 30), font=font)
    for i, (label, n) in enumerate(itens):
        x, y = 14 + (i % ncol) * cw, 50 + (i // ncol) * ch
        d.rectangle([x, y, x + 80 * Z, y + 80 * Z], fill=(224, 232, 238))
        d.text((x, y + 80 * Z + 6), label, fill=(40, 40, 40), font=font)
        im = conv(n)
        if im is None:
            d.text((x + 60, y + 110), 'por gerar', fill=(150, 90, 90), font=font)
            continue
        b = im.resize((80 * Z, 80 * Z), Image.NEAREST)
        W.paste(b, (x, y), b)
        d.rectangle([x + 80 * Z + 8, y + 80 * Z - 96, x + 80 * Z + 96, y + 80 * Z], fill=(224, 232, 238))
        W.paste(im, (x + 80 * Z + 12, y + 80 * Z - 84), im)
        d.text((x + 80 * Z + 10, y + 80 * Z - 112), 'tamanho real', fill=(90, 90, 90), font=small)
    W.save(f'out/{nome}.png')
    print(nome, W.size)


if __name__ == '__main__':
    for nome, (titulo, ncol, itens) in FOLHAS.items():
        folha(nome, titulo, ncol, itens)
