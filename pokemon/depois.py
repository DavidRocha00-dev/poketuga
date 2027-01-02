#!/usr/bin/env python3
"""O que o pacote deixa por fazer no motor: poe os iniciais e os Pokemon novos a cabeca da Pokedex regional (data/RegionalDex.c).
Uso, na raiz do hg-engine, depois do aplicar.py:  python3 caminho/depois.py . Pode correr mais do que uma vez."""
import json, os, re
D = json.load(open(os.path.dirname(os.path.abspath(__file__)) + '/pokemon.json', encoding='utf8')); f = 'data/RegionalDex.c'; s = open(f).read()
novos = [p['slot'] for p in D['iniciais'] + D['pokemon'] if not p['slot'].startswith('MEGA_')]
antigos = [a for a, n in sorted(re.findall(r'\[SPECIES_(\w+)\] = (\d+),', s), key=lambda t: int(t[1])) if int(n) and a not in novos]
i, j = s.index('{\n', s.index('RegionalDex[]')) + 2, s.rindex('};'); s = s[:i] + ''.join('    [SPECIES_%s] = %d,\n' % (a, k + 1) for k, a in enumerate(novos + antigos)) + s[j:]; open(f, 'w').write(s); print('Pokedex regional:', len(novos), 'nossos +', len(antigos))
# O jogo descodifica cada imagem de combate a partir dos 4 primeiros pixeis (canto de cima, a esquerda): se nao forem transparentes, a imagem sai toda baralhada.
from PIL import Image
for p in D['iniciais'] + D['pokemon']:
    for g in ('male', 'female'):
        for v in ('front', 'back'):
            f = 'data/graphics/sprites/%s/%s/%s.png' % (p['slot'].lower(), g, v); i = Image.open(f); px = i.load()
            if any(px[x, 0] for x in range(4)):
                for x in range(4): px[x, 0] = 0
                i.save(f, bits=4); print('canto limpo:', f)
# Espada Real e Coroa da Rainha: desenhos proprios (estavam com o de duas macas) e descricoes em portugues dos quatro itens.
from PIL import ImageDraw
def icone(nome, cores, faz):
    f = 'data/graphics/item/%s.png' % nome; velho = Image.open(f); i = Image.new('P', velho.size, 0); pal = [200, 168, 200] + sum(cores, []); i.putpalette(pal + [0] * (768 - len(pal))); faz(ImageDraw.Draw(i), i.load()); i.save(f, bits=4)
def espada(d, p):        # 1 contorno 2 aco escuro 3 aco 4 aco claro 5 ouro escuro 6 ouro 7 punho 8 rubi
    for k in range(17):
        x, y = 27 - k, 4 + k
        for dx, dy, c in ((-1, -1, 1), (0, -1, 1), (-1, 0, 4), (0, 0, 3), (1, 0, 2), (0, 1, 2), (1, 1, 1), (2, 0, 1), (0, 2, 1)):
            if 0 <= x + dx < 32 and 0 <= y + dy < 32 and (c != 1 or p[x + dx, y + dy] == 0): p[x + dx, y + dy] = c
    for k in range(-4, 5):
        x, y = 10 + k, 21 + k
        for dx, dy, c in ((0, 0, 6), (1, 0, 5), (0, -1, 6), (-1, 0, 1), (0, 1, 1), (2, 0, 1), (0, -2, 1), (1, -1, 1)):
            if c != 1 or p[x + dx, y + dy] in (0,): p[x + dx, y + dy] = c
    for k in range(4):
        x, y = 8 - k, 23 + k
        for dx, dy, c in ((0, 0, 7), (1, 0, 7), (-1, 0, 1), (2, 0, 1), (0, 1, 1)):
            if c != 1 or p[x + dx, y + dy] == 0: p[x + dx, y + dy] = c
    d.ellipse((2, 25, 7, 30), fill=6, outline=1); p[4, 27] = 8; p[5, 27] = 8; p[4, 28] = 8; p[5, 28] = 8
def coroa(d, p):
    d.polygon([(4, 11), (9, 17), (15, 7), (16, 7), (22, 17), (27, 11), (25, 24), (6, 24)], fill=6, outline=1)
    d.rectangle((7, 21, 24, 23), fill=5); d.line((7, 20, 24, 20), fill=4)
    for x, y in ((4, 9), (15, 5), (27, 9)): d.ellipse((x - 2, y - 2, x + 2, y + 2), fill=8, outline=1); p[x - 1, y - 1] = 4
    for x in (10, 15, 20): d.rectangle((x, 21, x + 1, 22), fill=8)
    for k in range(4): p[7 + k // 2, 15 + k] = 4; p[14 - k // 2, 11 + k] = 4
CORES = [[40, 32, 40], [104, 112, 136], [168, 176, 200], [240, 248, 248], [184, 120, 24], [248, 200, 56], [120, 64, 40], [216, 40, 56]]
icone('tart_apple', CORES, espada); icone('sweet_apple', CORES, coroa)
DESC = {'SOOTHE_BELL': 'Chocalho de careto. Quem o leva\\nganha amizade mais depressa. De\\nnoite, acorda a magia dos Maskid.', 'TART_APPLE': 'A espada de um rei antigo. Há um\\nPokémon que espera por ela para\\nse tornar num cavaleiro.',
        'SWEET_APPLE': 'A coroa de uma rainha que chegou\\ntarde ao trono. Há um Pokémon\\nque ainda chora por ela.', 'DIANCITE': 'Uma Mega Pedra que cheira a mar.\\nDada a um Tidehound, deixa-o\\nmegaevoluir em combate.'}
for k, arq, n in (('SOOTHE_BELL', 830, 219), ('DIANCITE', 838, 126), ('SWEET_APPLE', 846, 43), ('TART_APPLE', 846, 44)):      # numero da linha no arquivo de descricoes de cada geracao
    f = 'data/text/%d.txt' % arq; b = open(f, newline='', encoding='utf-8').read(); nl = '\r\n' if '\r\n' in b else '\n'; l = b.split(nl); l[n - 1] = DESC[k]; open(f, 'w', newline='', encoding='utf-8').write(nl.join(l))
