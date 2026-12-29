"""Monta folhas de provas legendadas. uso: folhas.py pasta [por_folha]"""
import sys, json
from PIL import Image, ImageDraw, ImageFont
pasta = sys.argv[1]; N = int(sys.argv[2]) if len(sys.argv) > 2 else 8
P = json.load(open(pasta + '/fotos.json')); f = ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf', 15)
for k in range(0, len(P), N):
    lote = P[k:k + N]; o = Image.new('RGB', (4 * 516, ((len(lote) + 3) // 4) * 420), 'white'); d = ImageDraw.Draw(o)
    for i, (nome, leg) in enumerate(lote):
        x, y = (i % 4) * 516, (i // 4) * 420
        o.paste(Image.open(f'{pasta}/{nome}.png').convert('RGB').crop((0, 0, 256, 192)).resize((512, 384), Image.NEAREST), (x, y + 32))
        d.text((x + 4, y + 6), (nome[:2] + '. ' + leg)[:62], fill='black', font=f)
    o.save(f'{pasta}/folha_{k // N + 1}.png')
print((len(P) + N - 1) // N, 'folhas')
