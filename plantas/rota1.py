"""Planta da Rota 1 nova (proposta do Pokemoner, do Gamefreaker e do Vistoriador): 6 blocos em S, 64 x 128 mosaicos. Fonte unica para a app e para o jogo."""
W, H = 64, 128
def grelha():
    g = [['arvore'] * W for _ in range(H)]
    def ret(t, x0, y0, x1, y1, so=None):
        for y in range(max(0, y0), min(H, y1 + 1)):
            for x in range(max(0, x0), min(W, x1 + 1)):
                if so is None or g[y][x] in so: g[y][x] = t
    CAM = [(24, 100, 25, 127), (10, 100, 25, 101), (10, 80, 11, 101), (10, 80, 45, 81), (44, 44, 45, 81), (15, 44, 45, 45), (15, 0, 16, 45)]      # o caminho de terra, de sul para norte
    for (x0, y0, x1, y1) in CAM: ret('erva', x0 - 4, y0 - 4, x1 + 4, y1 + 4)                                                                      # clareira a volta do caminho
    for r in [(26, 108, 33, 120), (2, 82, 9, 94), (46, 66, 62, 80), (46, 44, 61, 60), (17, 34, 32, 43), (6, 8, 24, 30), (33, 82, 43, 88)]: ret('erva', *r)      # clareiras maiores
    ret('agua', 29, 98, 33, 127); ret('erva', 34, 98, 63, 127, so=['erva'])                                                                       # rio a leste do 1.o troco (pesca)
    ret('agua', 50, 46, 59, 56)                                                                                                                  # lagoa (nadar, mais tarde)
    for (x0, y0, x1, y1) in CAM: ret('terra', x0, y0, x1, y1)
    for r in [(18, 112, 22, 118), (23, 106, 26, 108), (3, 84, 8, 92), (12, 86, 15, 90), (34, 83, 41, 87), (30, 78, 35, 81), (38, 50, 43, 56), (47, 60, 53, 63), (19, 35, 30, 41), (24, 44, 29, 45), (7, 18, 13, 28), (18, 9, 23, 16), (15, 22, 16, 25)]: ret('alta', *r, so=['erva', 'terra'])
    ret('vinha', 55, 68, 61, 76)
    return g
PREDIOS = [dict(n=1, nome='Casa de passagem de Entre-os-Rios', x=21, y=121, w=8, h=5), dict(n=5, nome='Quinta do Tâmega', x=48, y=70, w=5, h=4), dict(n=9, nome='Casa de passagem de Guimarães', x=12, y=2, w=8, h=5)]
PONTOS = [(2, 'Margem do rio: pesca', 28, 110), (3, 'Treinador 1', 20, 103), (4, 'Poção à vista', 5, 93), (6, 'Vinha da quinta (quem lá mora cura os Pokémon uma vez)', 58, 72), (7, 'Lagoa: nadar mais tarde; item na outra margem', 55, 51),
          (8, 'Treinador 2', 40, 46), (10, 'Item escondido atrás da erva', 31, 36), (11, 'Treinador 3', 16, 30), (12, 'Ressalto: atalho para descer no regresso', 20, 19)]
RESSALTOS = [(18, 18, 24, 18)]
if __name__ == '__main__':
    from PIL import Image, ImageDraw, ImageFont
    C = 8; g = grelha(); fn = ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf', 13); fb = ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf', 15)
    cor = {'erva': (126, 200, 150), 'terra': (214, 184, 120), 'alta': (60, 140, 90), 'arvore': (40, 110, 50), 'vinha': (120, 150, 70), 'agua': (60, 110, 220)}
    im = Image.new('RGB', (W * C + 470, H * C + 40), 'white'); d = ImageDraw.Draw(im); d.text((6, 8), 'ROTA 1 — proposta (norte em cima): 6 blocos, 64 x 128 mosaicos', fill='black', font=fb)
    oy = 34
    for y in range(H):
        for x in range(W): d.rectangle([x * C, oy + y * C, x * C + C - 1, oy + y * C + C - 1], fill=cor[g[y][x]])
    for k in range(1, 4): d.line([0, oy + k * 32 * C, W * C, oy + k * 32 * C], fill=(255, 255, 255), width=1)
    d.line([32 * C, oy, 32 * C, oy + H * C], fill=(255, 255, 255), width=1)
    for (x0, y0, x1, y1) in RESSALTOS: d.line([x0 * C, oy + y0 * C + 4, (x1 + 1) * C, oy + y0 * C + 4], fill=(120, 80, 40), width=3)
    def marca(n, x, y, c=(200, 40, 40)): d.ellipse([x * C - 9, oy + y * C - 9, x * C + 9, oy + y * C + 9], fill=c, outline='white'); d.text((x * C - (7 if n > 9 else 4), oy + y * C - 8), str(n), fill='white', font=fn)
    for p in PREDIOS: d.rectangle([p['x'] * C, oy + p['y'] * C, (p['x'] + p['w']) * C - 1, oy + (p['y'] + p['h']) * C - 1], fill=(150, 90, 70), outline=(30, 30, 30)); marca(p['n'], p['x'] + p['w'] / 2, p['y'] + p['h'] / 2, (90, 50, 30))
    for (n, t, x, y) in PONTOS: marca(n, x, y)
    d.text((24 * C - 30, oy + H * C - 16), '↓ Entre-os-Rios', fill='white', font=fn); d.text((17 * C + 6, oy + 2), '↑ Guimarães', fill='white', font=fn)
    leg = [(p['n'], p['nome']) for p in PREDIOS] + [(n, t) for (n, t, x, y) in PONTOS]; leg.sort()
    x0 = W * C + 16; d.text((x0, oy), 'Legenda', fill='black', font=fb)
    for i, (n, t) in enumerate(leg): d.text((x0, oy + 26 + i * 22), f'{n}. {t}', fill='black', font=fn)
    yy = oy + 26 + len(leg) * 22 + 14
    for nome, c in (('caminho de terra batida', 'terra'), ('erva alta (13 manchas; 4 em cima do caminho)', 'alta'), ('erva', 'erva'), ('mata', 'arvore'), ('água', 'agua'), ('vinha', 'vinha')):
        d.rectangle([x0, yy, x0 + 16, yy + 14], fill=cor[c], outline=(60, 60, 60)); d.text((x0 + 24, yy), nome, fill='black', font=fn); yy += 22
    for t in ('', 'Caminho a andar: cerca de 190 mosaicos', '(Guimarães de sul a norte são cerca de 60).', 'Linhas brancas: limites dos blocos do jogo.', 'Casas de passagem e casa da quinta: as do', 'HeartGold, por fora e por dentro.'):
        d.text((x0, yy), t, fill=(60, 60, 60), font=fn); yy += 20
    im.save('/home/claude/sprites/out/Rota 1 - planta proposta.png'); print(im.size, sum(r.count('terra') for r in g) // 2)
