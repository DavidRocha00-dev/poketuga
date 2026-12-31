"""Verifica a planta de Vila Real e desenha a folha para aprovar. uso: desenho4.py saida.pdf"""
import sys
from reportlab.pdfgen import canvas
from reportlab.lib.utils import ImageReader
from reportlab.pdfbase import pdfmetrics
from PIL import ImageDraw
import desenho2 as D, vreal as P, folha2
mm = 72 / 25.4; LP, AP = 297 * mm, 210 * mm
NOTAS = (('Porque é assim', ['Vila Real está mesmo num planalto entre escarpas, na ponta onde o Corgo e o Cabril se juntam, com a Vila Velha nessa ponta. É isso que a distingue de Braga e de Guimarães, por isso a cidade fica em cima e os rios em baixo.',
                            'Tem o dobro da área de Guimarães e menos de metade da de Braga. Mais de um terço é Mateus e o rio.']),
         ('Mudei de propósito', ['A Câmara fica no fundo da Avenida, como na realidade, mas virada a sul. O mesmo para a Sé, a Capela Nova e Mateus, porque no jogo só se veem bem as fachadas viradas a sul.',
                                'Mateus fica a uns 3 km do centro na vida real; aqui é logo do outro lado da ponte.']),
         ('O que há para fazer', ['Não há ginásio: o segundo é em Bragança. O interesse está em Mateus, onde se entra e se fazem três combates seguidos com prémio, no oleiro, que dá uma peça de barro negro, e nos passadiços, com Pokémon selvagens e dois treinadores.',
                                'Há ainda quatro itens escondidos.']),
         ('Entrar nos edifícios', ['Abrem onze: o Centro, a loja, a Casa de Diogo Cão, a confeitaria, o oleiro, as quatro casas sem número, Mateus e a casa de passagem.',
                                  'Só têm uma frase, e vão para a tua lista: a Câmara, a Sé, a Capela Nova, São Pedro, a Casa dos Marqueses, São Dinis e o museu.']),
         ('Saídas', ['A oeste, a Rota 3 e Braga. A norte, a casa de passagem para a Rota 4 e Bragança, tapada por um agente até essa rota existir.']),
         ('Por experimentar no jogo', ['Já fiz: escadas que sobem, penhascos, queda de água, jardins com flores e edifícios com volume. Por experimentar: margem mais baixa do que a cidade, a ponte por cima do vale, as sebes altas e o passadiço de madeira.',
                                      'O desenho é um esquema. A água será a do HeartGold, e os edifícios terão volume e bordas redondas.']))
def verificar():
    im, vis, g, arv = D.desenhar(P)
    for (x, y) in vis:
        for n in ((x + 1, y), (x, y + 1)):
            if n in vis: a, b = P.altura(x, y), P.altura(*n); assert a is None or b is None or a == b, ('muda de altura fora das escadas', x, y)
        if P.altura(x, y) is None: assert g[y][x] == 'escada', (x, y, g[y][x])
    for q in P.ITENS: assert q in vis, ('item onde nao se chega', q)
    for q in P.ESTATUA: assert g[q[1]][q[0]] == 'jardim'
    for r in P.CALCADA + P.PASSADICO + P.TERRA + P.ASFALTO:
        for y in range(r[1], r[3] + 1):
            for x in range(r[0], r[2] + 1): assert (x, y) in vis or (x, y) in P.PELOURINHO, ('rua cortada', x, y)
    d = ImageDraw.Draw(im); S = D.S                                     # meta do circuito e pneus
    for i in range(4):
        for j in range(4): d.rectangle([57 * S + i * 12, 24 * S + j * 12, 57 * S + i * 12 + 11, 24 * S + j * 12 + 11], fill='white' if (i + j) % 2 else (24, 24, 28))
    return im, vis
def folha(saida):
    im, vis = verificar(); c = canvas.Canvas(saida, pagesize=(LP, AP)); c.setTitle('Vila Real - planta proposta')
    def texto(t, x, y, larg, f='N', tam=9.5, cor=(.15, .15, .18), esp=1.35):
        out, l = [], ''
        for w in t.split():
            if pdfmetrics.stringWidth((l + ' ' + w).strip(), f, tam) > larg: out.append(l); l = w
            else: l = (l + ' ' + w).strip()
        c.setFillColorRGB(*cor)
        for l in out + [l]: c.setFont(f, tam); c.drawString(x, y, l); y -= tam * esp
        return y
    M = 9 * mm; L = 192 * mm; k = L / P.W; c.drawImage(ImageReader(im), M, M, L, L)
    c.setStrokeColorRGB(1, 1, 1); c.setLineWidth(.6); c.setDash(4, 4); c.line(M + L / 2, M, M + L / 2, M + L); c.line(M, M + L / 2, M + L, M + L / 2); c.setDash()
    def bola(n, X, Y, predio):
        c.setFillColorRGB(*((.18, .2, .36) if predio else (.8, .14, .16))); c.setStrokeColorRGB(1, 1, 1); c.setLineWidth(1); c.circle(X, Y, 2.6 * mm, fill=1, stroke=1); c.setFillColorRGB(1, 1, 1); c.setFont('B', 8); c.drawCentredString(X, Y - 2.9, str(n))
    leg = []
    for p in P.PREDIOS:
        if p['n']: bola(p['n'], M + (p['x'] + p['w'] / 2) * k, M + L - (p['y'] + p['h'] * .2) * k, True); leg.append((p['n'], p['nome'], True))
    for (n, t, x, y) in P.PONTOS: bola(n, M + (x + .5) * k, M + L - (y + .5) * k, False); leg.append((n, t, False))
    for (t, x, y) in (('← Rota 3, Braga', .4, 47.3), ('↑ Rota 4, Bragança', 17.3, 1.2), ('Rio Corgo', 42.3, 53), ('Rio Cabril', 2, 62.6)):
        w = pdfmetrics.stringWidth(t, 'B', 8.5) + 8; X = M + x * k; Y = M + L - y * k; c.setFillColorRGB(1, 1, 1); c.roundRect(X, Y - 4, w, 13, 3, fill=1, stroke=0); c.setFillColorRGB(.1, .1, .14); c.setFont('B', 8.5); c.drawString(X + 4, Y, t)
    x = M + L + 7 * mm; larg = LP - x - 7 * mm; y = AP - 17 * mm; y = texto('Vila Real', x, y, larg, 'B', 20, esp=1.1) - 3
    y = texto('A cidade no alto das escarpas, com o Corgo em baixo e Mateus do outro lado da ponte.', x, y, larg) - 7
    for (n, t, p) in sorted(leg): bola(n, x + 3 * mm, y + 3, p); y = min(texto(t, x + 8 * mm, y, larg - 8 * mm, tam=8.8, esp=1.2) - 4, y - 5.6 * mm)
    y = texto('Azul-escuro: edifícios. Vermelho: sítios. Linhas brancas: limites dos blocos do jogo.', x, y - 3, larg, tam=8, cor=(.36, .36, .4)); assert y > 4 * mm, y
    c.showPage(); m = 20 * mm; col = (LP - 2 * m - 14 * mm) / 2; texto('O que preciso que aproves', m, AP - 24 * mm, LP, 'B', 20)
    for i, (t, ps) in enumerate(NOTAS):
        X = m + (i % 2) * (col + 14 * mm); Y = AP - 44 * mm - (i // 2) * 54 * mm; Y = texto(t, X, Y, col, 'B', 12.5, esp=1.6)
        for q in ps: Y = texto(q, X, Y, col, tam=10.5, esp=1.42) - 4
        assert Y > AP - 44 * mm - (i // 2 + 1) * 54 * mm + 4 * mm, (t, Y)
    c.showPage(); c.save(); print('ate Rota 4:', vis[(13, 9)], '| ate Mateus:', vis[(56, 11)], '| passadicos:', vis[(18, 59)], '| area util', len(vis))
if __name__ == '__main__': folha(sys.argv[1])
