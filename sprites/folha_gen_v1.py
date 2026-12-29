"""Folhas de aprovacao dos sprites convertidos das ilustracoes geradas (gen/<nome>.png)."""
import sys
sys.path.insert(0, '/home/claude/sprites')
from PIL import Image, ImageDraw, ImageFont

FB = '/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'
FR = '/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf'
L1 = [('encoberto', 'Lendário 1'), ('galo', 'Lendário 2'), ('baleia', 'Lendário 3'), ('lobo3', 'Pseudo-lendário A, fase final'),
      ('touro3', 'Pseudo-lendário B, fase final')]
L2 = [('lobo1', 'Pseudo-lendário A, fase 1'), ('lobo2', 'Pseudo-lendário A, fase 2'), ('lobo3', 'Pseudo-lendário A, fase 3'),
      ('touro1', 'Pseudo-lendário B, fase 1'), ('touro2', 'Pseudo-lendário B, fase 2'), ('touro3', 'Pseudo-lendário B, fase 3')]
L3 = [('cao1', 'Linha C, fase 1'), ('cao2', 'Linha C, fase 2'), ('lince1', 'Linha D, fase 1'), ('lince2', 'Linha D, fase 2'),
      ('ourico1', 'Linha E, fase 1'), ('ourico2', 'Linha E, fase 2'), ('cegonha1', 'Linha F, fase 1'), ('cegonha2', 'Linha F, fase 2'),
      ('sardinha1', 'Linha G, fase 1'), ('sardinha2', 'Linha G, fase 2'), ('burro', 'Sem evolução H'), ('caravela', 'Sem evolução I')]


def sheet(items, title, path, Z=4, cols=5):
    P = 14
    cw, ch = 80 * Z, 80 * Z + 30 + 84
    rows = (len(items) + cols - 1) // cols
    W, H = cols * (cw + P) + P, 50 + rows * (ch + P) + P
    s = Image.new('RGB', (W, H), '#f3f1ea')
    d = ImageDraw.Draw(s)
    d.text((P, 12), title, font=ImageFont.truetype(FB, 22), fill='#222222')
    for i, (n, label) in enumerate(items):
        im = Image.open(f'gen/{n}.png').convert('RGBA')
        x, y = P + (i % cols) * (cw + P), 50 + (i // cols) * (ch + P)
        s.paste(Image.new('RGB', (cw, 80 * Z), '#dfe9ee'), (x, y))
        big = im.resize((cw, 80 * Z), Image.NEAREST)
        s.paste(big, (x, y), big)
        d.text((x, y + 80 * Z + 6), label, font=ImageFont.truetype(FB, 15), fill='#333333')
        s.paste(Image.new('RGB', (cw, 84), '#dfe9ee'), (x, y + 80 * Z + 30))
        s.paste(im, (x + cw // 2 - 40, y + 80 * Z + 32), im)
        d.text((x + 6, y + 80 * Z + 34), 'tamanho\nreal', font=ImageFont.truetype(FR, 10), fill='#667')
    s.save(path)
    print(path, s.size)


if __name__ == '__main__':
    sheet(L1, 'Novos Pokémon, lote 1 (a partir de ilustrações geradas)', 'out/Novos Pokémon - lote 1.png')
    sheet(L2, 'Novos Pokémon, lote 2 (a partir de ilustrações geradas)', 'out/Novos Pokémon - lote 2.png', Z=4, cols=3)
    sheet(L3, 'Novos Pokémon, lote 3 (a partir de ilustrações geradas)', 'out/Novos Pokémon - lote 3.png', Z=3, cols=6)
