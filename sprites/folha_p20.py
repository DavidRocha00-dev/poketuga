"""Folha das 20 propostas novas (sem patas, sem comida): ampliado x3 + tamanho real, em tres grupos."""
import sys, os
sys.path.insert(0, '/home/claude/sprites')
from PIL import Image, ImageDraw, ImageFont
from gen2sprite import convert
from retoque import retocar
G = [
 ('Mais fracos, para apanhar cedo', [
  ('1. Manjerico', '01_manjerico', (54, 58)), ('2. Rolha', '02_rolha', (52, 62)), ('3. Polvinho', '03_polvinho', (60, 56)),
  ('4. Chaminé', '04_chamine', (54, 62)), ('5. Lenço', '05_lenco', (60, 58)), ('6. Moinho', '06_moinho', (64, 62)), ('7. Calçada', '07_calcada', (56, 58))]),
 ('Interessantes, com ar de boss', [
  ('8. Careto', '08_careto', (74, 74)), ('9. Guitarra', '09_guitarra', (74, 76)), ('10. Elétrico', '10_eletrico', (72, 66)),
  ('11. Coração de Viana', '11_coracao', (72, 74)), ('12. Gárgula', '12_gargula', (76, 76)), ('13. Torre', '13_torre', (78, 76)),
  ('14. Moliceiro', '14_moliceiro', (78, 74)), ('15. Farol', '15_farol', (78, 76)), ('16. Fumarola', '16_fumarola', (76, 76)), ('17. Gigantone', '17_gigantone', (72, 78))]),
 ('Os fodilhões', [
  ('18. Serpente de ferro', '18_ponte', (80, 79)), ('19. Peixe-espada preto', '19_espada', (80, 79)), ('20. Cavaleiro de azulejo', '20_cavaleiro', (80, 79)), ('20b. Cavaleiro, versão simples', '20b_cavaleiro', (80, 79))]),
]
OPT = {'19_espada': dict(ink=2.5)}
Z, COLS = 3, 5
font = ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf', 17)
big = ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf', 21)
small = ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf', 12)
cw, ch = 80 * Z + 110, 80 * Z + 44
rows = sum((len(l) + COLS - 1) // COLS for _, l in G)
W = Image.new('RGB', (COLS * cw + 20, 20 + len(G) * 44 + rows * ch), (243, 240, 234))
d = ImageDraw.Draw(W)
y = 14
for title, lst in G:
    d.text((14, y), title, fill=(30, 30, 30), font=big)
    y += 40
    for i, (label, k, size) in enumerate(lst):
        kw = dict(mode=True, ink=1.2)
        kw.update(OPT.get(k, {}))
        im = convert(f'p20/{k}.jpg', *size, **kw)
        retocar(im, 'p' + k[:2])
        im.save(f'p20/{k}.png')
        x, yy = 14 + (i % COLS) * cw, y + (i // COLS) * ch
        d.rectangle([x, yy, x + 80 * Z, yy + 80 * Z], fill=(224, 232, 238))
        b = im.resize((80 * Z, 80 * Z), Image.NEAREST)
        W.paste(b, (x, yy), b)
        d.rectangle([x + 80 * Z + 8, yy + 80 * Z - 96, x + 80 * Z + 96, yy + 80 * Z], fill=(224, 232, 238))
        W.paste(im, (x + 80 * Z + 12, yy + 80 * Z - 84), im)
        d.text((x + 80 * Z + 10, yy + 80 * Z - 112), 'tamanho real', fill=(90, 90, 90), font=small)
        d.text((x, yy + 80 * Z + 6), label, fill=(40, 40, 40), font=font)
        print(k, im.getbbox(), len({p[:3] for p in im.getdata() if p[3]}))
    y += ((len(lst) + COLS - 1) // COLS) * ch + 4
W.save('out/20 propostas de Pokémon.png')
print(W.size)
