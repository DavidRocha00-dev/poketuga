"""Folha de aprovacao dos novos Pokemon (sem spoilers: so numero e categoria). uso: folha_novos.py"""
import sys, importlib
sys.path.insert(0, '/home/claude/sprites')
from PIL import Image, ImageDraw, ImageFont
import preview, novos
from engine import colors_of

FB = '/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'
FR = '/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf'
LOTE1 = [('encoberto', 'Lendário 1'), ('galo', 'Lendário 2'), ('baleia', 'Lendário 3'),
         ('lobo3', 'Pseudo-lendário A, fase final'), ('touro3', 'Pseudo-lendário B, fase final')]


def sheet(items, title, path, Z=4, cols=5):
    importlib.reload(novos)
    P = 14
    cw, ch = 80 * Z, 80 * Z + 30 + 84
    rows = (len(items) + cols - 1) // cols
    W, H = cols * (cw + P) + P, 50 + rows * (ch + P) + P
    s = Image.new('RGB', (W, H), '#f3f1ea')
    d = ImageDraw.Draw(s)
    d.text((P, 12), title, font=ImageFont.truetype(FB, 22), fill='#222222')
    for i, (n, label) in enumerate(items):
        ims, (w, h), ext, off = preview.fit(getattr(novos, n))
        nc = len(colors_of(ims[0]) | colors_of(ims[1]))
        assert w <= 80 and h <= 79 and nc <= 15, (n, w, h, nc)
        x, y = P + (i % cols) * (cw + P), 50 + (i // cols) * (ch + P)
        s.paste(Image.new('RGB', (cw, 80 * Z), '#dfe9ee'), (x, y))
        big = ims[0].resize((cw, 80 * Z), Image.NEAREST)
        s.paste(big, (x, y), big)
        d.text((x, y + 80 * Z + 6), label, font=ImageFont.truetype(FB, 15), fill='#333333')
        s.paste(Image.new('RGB', (cw, 84), '#dfe9ee'), (x, y + 80 * Z + 30))
        for k in (0, 1):
            s.paste(ims[k], (x + 40 + k * 120, y + 80 * Z + 32), ims[k])
        d.text((x + 6, y + 80 * Z + 34), 'tamanho\nreal', font=ImageFont.truetype(FR, 10), fill='#667')
    s.save(path)
    print(path, s.size)


if __name__ == '__main__':
    sheet(LOTE1, 'Novos Pokémon, lote 1: os três lendários e as fases finais dos dois pseudo-lendários', 'out/Novos Pokémon - lote 1.png')
