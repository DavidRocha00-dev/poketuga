"""Folha de entrega: planta do que ficou no jogo (dois blocos) + capturas do emulador."""
import sys, io, contextlib
sys.path.insert(0, '/home/claude/hg/portugal/mapa'); sys.argv = ['x', '--so-ver']
with contextlib.redirect_stdout(io.StringIO()): import entre_jogo as E
from PIL import Image, ImageDraw, ImageFont
F = lambda n, b=False: ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans%s.ttf' % ('-Bold' if b else ''), n)
C = {'erva': (120, 196, 104), 'calcada': (222, 200, 150), 'ponte': (176, 168, 156), 'alta': (56, 140, 72), 'agua': (64, 120, 208), 'arvore': (40, 104, 56), 'vinha': (150, 118, 80)}
S = 22; W, H = 64 * S, 32 * S
pl = Image.new('RGB', (W, H)); d = ImageDraw.Draw(pl)
for y in range(32):
    for x in range(64):
        t = E.T[y][x]; d.rectangle((x * S, y * S, x * S + S - 1, y * S + S - 1), fill=C[t])
        if t == 'vinha': d.line((x * S, y * S + S // 2, x * S + S, y * S + S // 2), fill=(60, 132, 56), width=5)
        if t == 'arvore' and x % 2 == 0 and y % 2 == 0: d.ellipse((x * S + 4, y * S + 4, x * S + 2 * S - 4, y * S + 2 * S - 4), fill=(30, 84, 44))
PRED = {1: ('casa', 'A tua casa'), 2: ('albano', 'Casa do Ti Albano'), 4: ('margem', 'Casa da margem'), 5: ('lab', 'Laboratório'), 7: ('vasco', 'Casa do Vasco')}
for n, (g, nome) in PRED.items():
    x0, y0, x1, y1 = E.GRUPOS[g]['col']; dx, dy = E.GRUPOS[g]['d']
    if g == 'lab': x0 += 3
    d.rectangle(((x0 + dx) * S, (y0 + dy) * S, (x1 + dx + 1) * S - 1, (y1 + dy + 1) * S - 1), fill=(200, 96, 64), outline=(96, 40, 28), width=3)
def bola(n, x, y):
    cx, cy = int(x * S), int(y * S); d.ellipse((cx - 15, cy - 15, cx + 15, cy + 15), fill='white', outline=(30, 30, 30), width=2)
    t = str(n); w = d.textlength(t, font=F(17, True)); d.text((cx - w / 2, cy - 10), t, fill=(20, 20, 20), font=F(17, True))
for n, (x, y) in {1: (16, 6.5), 2: (22, 6.5), 4: (39, 6.5), 5: (39, 19), 7: (25.5, 28.5), 8: (21, 24), 9: (46, 12), 10: (28, 11.5), 11: (8, 6)}.items(): bola(n, x, y)
bola(11, 54, 7)
d.line((32 * S, 0, 32 * S, H), fill=(255, 255, 255), width=2)
for k in range(0, H, 16): d.line((32 * S, k, 32 * S, k + 7), fill=(40, 40, 40), width=2)
fotos = [('p1', 'A tua casa, a vinha e a Casa do Ti Albano'), ('p2', 'Praça, placa da vila e rua do norte'), ('p3', 'Casa da margem, laboratório e ponte do Tâmega'), ('p4', 'Em cima da ponte de pedra do Tâmega'),
         ('p5', 'Margem leste: vinha em socalco e erva alta'), ('d1', 'Laboratório virado para o Douro'), ('q2', 'Ponte do Douro'), ('q1', 'Casa do Vasco, na margem sul')]
FW, FH = 352, 264; M = 16
LW = 4 * FW + 5 * M
o = Image.new('RGB', (LW, 86 + H + 70 + 2 * (FH + 44) + 20), (250, 248, 244)); do = ImageDraw.Draw(o)
do.text((M, 14), 'Entre-os-Rios no jogo: dois blocos (opção B)', fill=(20, 20, 20), font=F(30, True))
do.text((M, 54), 'Em cima: a planta que está dentro do jogo. Em baixo: capturas do emulador, jogadas desde o arranque.', fill=(70, 70, 70), font=F(17))
o.paste(pl, ((LW - W) // 2, 86)); x0 = (LW - W) // 2
do.text((x0 + 6, 86 + H + 6), 'Bloco oeste', fill=(60, 60, 60), font=F(15, True)); do.text((x0 + 32 * S + 8, 86 + H + 6), 'Bloco leste (novo)', fill=(60, 60, 60), font=F(15, True))
leg = '1 A tua casa   2 Casa do Ti Albano   4 Casa da margem   5 Laboratório   7 Casa do Vasco   8 Ponte do Douro   9 Ponte do Tâmega   10 Praça   11 Vinhas'
do.text((x0 + 6, 86 + H + 32), leg, fill=(30, 30, 30), font=F(16))
y = 86 + H + 70
for k, (f, leg) in enumerate(fotos):
    im = Image.open('/home/claude/hg/calcada/%s.png' % f).crop((0, 0, 256, 192)).resize((FW, FH), Image.NEAREST)
    px, py = M + (k % 4) * (FW + M), y + (k // 4) * (FH + 44)
    o.paste(im, (px, py)); do.rectangle((px, py, px + FW - 1, py + FH - 1), outline=(40, 40, 40))
    do.text((px, py + FH + 6), leg, fill=(30, 30, 30), font=F(14))
o.save('/home/claude/sprites/out/Entre-os-Rios no jogo - dois blocos.png'); print(o.size)
