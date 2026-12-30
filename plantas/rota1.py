"""Planta da Rota 1 nova (proposta do Pokemoner, do Gamefreaker e do Vistoriador): 6 blocos em S, 64 x 128 mosaicos. Fonte unica para a app e para o jogo."""
W, H = 64, 128
def grelha():
    """tudo o que e mata e agua fica em limites pares (as arvores sao blocos de 2x2)."""
    g = [['arvore'] * W for _ in range(H)]
    def ret(t, x0, y0, x1, y1, so=None):
        for y in range(max(0, y0), min(H, y1 + 1)):
            for x in range(max(0, x0), min(W, x1 + 1)):
                if so is None or g[y][x] in so: g[y][x] = t
    par = lambda r: (r[0] - r[0] % 2, r[1] - r[1] % 2, r[2] + 1 - r[2] % 2, r[3] + 1 - r[3] % 2)
    CAM = [(24, 100, 25, 127), (10, 100, 25, 101), (10, 80, 11, 101), (10, 80, 45, 81), (44, 44, 45, 81), (15, 44, 45, 45), (15, 0, 16, 45)]      # o caminho de terra, de sul para norte
    for (x0, y0, x1, y1) in CAM: ret('erva', *par((x0 - 4, y0 - 4, x1 + 4, y1 + 4)))
    for r in [(2, 82, 9, 95), (46, 66, 61, 79), (46, 44, 61, 61), (16, 34, 33, 43), (6, 12, 25, 31), (32, 82, 43, 89)]: ret('erva', *r)      # clareiras maiores
    # o Tamega: vem de leste, faz uma curva junto ao caminho e segue para a vila (liga ao rio de Entre-os-Rios, x 44-47)
    ret('agua', 28, 98, 63, 103); ret('agua', 28, 98, 33, 115); ret('agua', 28, 110, 47, 115); ret('agua', 44, 110, 47, 127)
    ret('arvore', 0, 116, 21, 127); ret('arvore', 28, 116, 43, 127); ret('arvore', 48, 98, 63, 127, so=['erva'])                                   # dos dois lados da casa de passagem a mata encosta as paredes
    ret('arvore', 0, 0, 12, 11); ret('arvore', 19, 0, 63, 11)
    ret('agua', 50, 46, 59, 55); ret('erva', 54, 50, 55, 51)                                                                                      # lagoa com um ilheu (nadar, mais tarde)
    for (x0, y0, x1, y1) in CAM: ret('terra', x0, y0, x1, y1)
    ret('terra', 46, 74, 50, 75)                                                                                                                  # entrada da quinta
    for r in [(20, 109, 22, 115), (23, 104, 26, 106), (3, 84, 8, 92), (12, 86, 15, 90), (33, 83, 41, 87), (30, 78, 35, 81), (40, 50, 43, 57), (47, 60, 53, 61), (18, 35, 30, 41), (24, 44, 29, 45), (6, 19, 13, 28), (14, 22, 16, 25), (18, 13, 23, 16)]: ret('alta', *r, so=['erva', 'terra'])
    ret('vinha', 55, 70, 61, 75)
    recortar(g)
    return g
def recortar(g):
    """tira o ar de caixa as clareiras: algumas arvores avancam da orla, sem tocar em caminhos, erva alta, agua ou sitios marcados."""
    marcados = set((x, y) for (n, t, x, y) in PONTOS) | set((x, y) for x, y in PENEDOS + ALMINHAS + CRUZEIRO) | set(LIVRES)
    for p in PREDIOS: marcados |= set((x, y) for x in range(p['x'] - 1, p['x'] + p['w'] + 1) for y in range(p['y'] - 3, p['y'] + p['h'] + 2))
    for (x0, y0, x1, y1) in MUROS + RESSALTOS + ESPIGUEIRO: marcados |= set((x, y) for x in range(x0, x1 + 1) for y in range(y0 - 1, y1 + 2))
    orig = [r[:] for r in g]
    for by in range(12, 116, 2):
        for bx in range(2, 62, 2):
            if any(orig[by + j][bx + i] != 'erva' for i in (0, 1) for j in (0, 1)): continue
            if not any(orig[y][x] == 'arvore' for x, y in ((bx - 1, by), (bx + 2, by), (bx, by - 1), (bx, by + 2))): continue
            if any(orig[y][x] not in ('erva', 'arvore') for y in range(by - 1, min(H, by + 5)) for x in range(max(0, bx - 1), min(W, bx + 3))): continue      # as copas tapam para norte
            if any((x, y) in marcados for x in range(bx - 1, bx + 3) for y in range(by - 3, by + 3)): continue
            if (bx * 7 + by * 13 + (bx * by) % 11) % 5 < 2: 
                for i in (0, 1):
                    for j in (0, 1): g[by + j][bx + i] = 'arvore'
# casas de passagem do HeartGold: porta sul na ultima linha, porta norte uma linha acima do predio
PREDIOS = [dict(n=1, nome='Casa de passagem de Entre-os-Rios', x=22, y=118, w=6, h=9, porta_sul=(24, 126), porta_norte=(24, 117)),
           dict(n=5, nome='Quinta do Tâmega', x=48, y=69, w=5, h=5, porta_sul=(49, 73)),
           dict(n=9, nome='Casa de passagem de Guimarães', x=13, y=2, w=6, h=9, porta_sul=(15, 10), porta_norte=(15, 1))]
PONTOS = [(2, 'Margem do rio: o pescador dá-te uma cana', 27, 110), (3, 'Treinador 1', 18, 98), (4, 'Poção à vista', 5, 93), (6, 'Vinha e espigueiro da quinta', 58, 72), (7, 'Lagoa: item no ilhéu (nadar, mais tarde)', 54, 50),
          (8, 'Treinador 2', 37, 47), (10, 'Item escondido atrás da erva', 31, 36), (11, 'Treinador 3', 19, 30), (12, 'Socalco: atalho para descer no regresso', 21, 18)]
RESSALTOS = [(18, 18, 25, 18)]
MUROS = [(17, 18, 17, 27), (14, 77, 23, 77), (20, 47, 28, 47), (55, 77, 61, 77)]      # muros de pedra solta, baixos
ESPIGUEIRO = [(55, 66, 59, 67)]
ALMINHAS = [(13, 98)]; CRUZEIRO = [(48, 42)]
PENEDOS = [(7, 97), (15, 104), (27, 97), (38, 77), (47, 57), (32, 48), (21, 29), (24, 21), (12, 46), (8, 14), (41, 61)]
LIVRES = [(26, 114), (22, 107), (21, 107), (21, 103), (20, 103), (17, 13), (47, 73), (53, 74), (22, 109)]      # placas, amigo, dona da quinta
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
