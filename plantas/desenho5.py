"""Verifica e desenha as plantas da Rota 4, das minas de Tresminas e de Braganca. uso: desenho5.py saida.pdf"""
import sys
from reportlab.pdfgen import canvas
from reportlab.lib.utils import ImageReader
from reportlab.pdfbase import pdfmetrics
from PIL import ImageDraw
import desenho2 as D, rota4, tresminas, braganca, folha2
mm = 72 / 25.4; LP, AP = 297 * mm, 210 * mm
def ver(P):
    im, vis, g, arv = D.desenhar(P)
    if hasattr(P, 'altura'):
        for (x, y) in vis:
            for n in ((x + 1, y), (x, y + 1)):
                if n in vis: a, b = P.altura(x, y), P.altura(*n); assert a is None or b is None or a == b, ('muda de altura fora das escadas', x, y)
            if P.altura(x, y) is None: assert g[y][x] == 'escada', (x, y, g[y][x])
    tarde = lambda x, y: P is tresminas and 15 <= x <= 31 and y >= 14
    for q in P.ITENS: assert q in vis or tarde(*q), ('item onde nao se chega', q)
    fig = set((x, y) for _, x, y in getattr(P, 'FIGURAS', []))
    for r in getattr(P, 'CALCADA', []) + getattr(P, 'CAM', []) + getattr(P, 'TERRA', []) + getattr(P, 'LARGO', []) + getattr(P, 'CHAO', []):
        for y in range(r[1], r[3] + 1):
            for x in range(r[0], r[2] + 1):
                if g[y][x] in D.RUA: assert (x, y) in vis or (x, y) in fig or tarde(x, y) or (x, y) in getattr(P, 'PEDREGULHO', []), ('caminho cortado', P.__name__, x, y)
    return im, vis
def passos(P, a, b):
    i0 = P.INICIO; P.INICIO = a; v = D.preparar(P)[2][b]; P.INICIO = i0; return v
def main(saida):
    mina = passos(tresminas, (8, 30), (54, 30)); rota4.CUSTO_MINA = mina
    ida = passos(rota4, (13, 63), (121, 40)); volta = passos(rota4, (121, 40), (13, 63))
    c = canvas.Canvas(saida, pagesize=(LP, AP)); c.setTitle('Rota 4, Tresminas e Bragança - plantas propostas')
    def texto(t, x, y, larg, f='N', tam=9.5, cor=(.15, .15, .18), esp=1.35):
        out, l = [], ''
        for w in t.split():
            if pdfmetrics.stringWidth((l + ' ' + w).strip(), f, tam) > larg: out.append(l); l = w
            else: l = (l + ' ' + w).strip()
        c.setFillColorRGB(*cor)
        for l in out + [l]: c.setFont(f, tam); c.drawString(x, y, l); y -= tam * esp
        return y
    def bola(n, X, Y, predio):
        c.setFillColorRGB(*((.18, .2, .36) if predio else (.8, .14, .16))); c.setStrokeColorRGB(1, 1, 1); c.setLineWidth(1); c.circle(X, Y, 2.5 * mm, fill=1, stroke=1); c.setFillColorRGB(1, 1, 1); c.setFont('B', 7.8); c.drawCentredString(X, Y - 2.8, str(n))
    def mapa(P, X0, Y0, L, etiquetas):
        im, vis = ver(P); d = ImageDraw.Draw(im); S = D.S; k = L / P.W; A = P.H * k
        if P is rota4 or P is tresminas:
            for (x, y) in ((28, 28), (46, 13)) if P is rota4 else (): d.pieslice([x * S - 6, y * S - 26, (x + 2) * S + 6, (y + 1) * S + 26], 180, 360, fill=(34, 28, 30), outline=(96, 74, 56), width=4)
        c.drawImage(ImageReader(im), X0, Y0, L, A); c.setStrokeColorRGB(1, 1, 1); c.setLineWidth(.6); c.setDash(4, 4)
        for q in range(32, P.W, 32): c.line(X0 + q * k, Y0, X0 + q * k, Y0 + A)
        for q in range(32, P.H, 32): c.line(X0, Y0 + q * k, X0 + L, Y0 + q * k)
        c.setDash(); leg = []
        for p in P.PREDIOS:
            if p['n']: bola(p['n'], X0 + (p['x'] + p['w'] * (.14 if p['tipo'] == 'mascara' else .5)) * k, Y0 + A - (p['y'] + p['h'] * .2) * k, True); leg.append((p['n'], p['nome'], True))
        for (n, t, x, y) in P.PONTOS: bola(n, X0 + (x + .5) * k, Y0 + A - (y + .5) * k, False); leg.append((n, t, False))
        for (t, x, y) in etiquetas:
            w = pdfmetrics.stringWidth(t, 'B', 8.5) + 8; X = min(X0 + x * k, X0 + L - w); Y = Y0 + A - y * k; c.setFillColorRGB(1, 1, 1); c.roundRect(X, Y - 4, w, 13, 3, fill=1, stroke=0); c.setFillColorRGB(.1, .1, .14); c.setFont('B', 8.5); c.drawString(X + 4, Y, t)
        return sorted(leg)
    def lista(leg, x, y, larg):
        for (n, t, p) in leg: bola(n, x + 3 * mm, y + 3, p); y = min(texto(t, x + 7.5 * mm, y, larg - 7.5 * mm, tam=8.8, esp=1.2) - 3.5, y - 5.7 * mm)
        return y
    M = 9 * mm; LC = LP - 2 * M
    def larga(P, titulo, sub, etq, ncol, L=None):                        # folha com o mapa por cima e a legenda em colunas
        L = L or LC; y = texto(titulo, M, AP - 14 * mm, LC, 'B', 18, esp=1.1); y = texto(sub, M, y - 1, LC, tam=10); A = L * P.H / P.W; Y0 = y + 2 - A; leg = mapa(P, M + (LC - L) / 2, Y0, L, etq); n = -(-len(leg) // ncol); col = LC / ncol; b = 99999
        for i in range(ncol): b = min(b, lista(leg[i * n:(i + 1) * n], M + i * col, Y0 - 7 * mm, col - 5 * mm))
        assert b > 3 * mm, (titulo, b); c.showPage()
    larga(rota4, 'Rota 4', 'De Vila Real a Bragança: %d passos na ida, já com a mina, e %d na volta pelo atalho. A Rota 3 tem 213. Azul-escuro: edifícios. Vermelho: sítios.' % (ida, volta), [('↓ Vila Real', 1.5, 62.6), ('Bragança →', 128, 47), ('Planalto de Tresminas', 31, 9.5)], 4, 262 * mm)
    larga(tresminas, 'Minas romanas de Tresminas', 'A primeira gruta do jogo, a meio da Rota 4. São %d passos de uma boca à outra, e é preciso atravessá-la.' % mina, [], 3, 250 * mm)
    L = 192 * mm; leg = mapa(braganca, M, M, L, [('← Rota 4, Vila Real', .4, 45), ('↓ Rota 5, Miranda do Douro', 32.6, 62.8), ('Cidadela, no alto', 50, 27.2)])
    x = M + L + 7 * mm; larg = LP - x - 7 * mm; y = texto('Bragança', x, AP - 17 * mm, larg, 'B', 20, esp=1.1) - 3
    y = texto('A cidade em baixo, junto ao Fervença, e a cidadela no alto, com o segundo ginásio lá dentro.', x, y, larg) - 7; y = lista(leg, x, y, larg)
    y = texto('Azul-escuro: edifícios. Vermelho: sítios. Linhas brancas: limites dos blocos do jogo.', x, y - 3, larg, tam=8, cor=(.36, .36, .4)); assert y > 4 * mm, y; c.showPage()
    NOTAS = (('Rota 4', ['A ordem segue o caminho real para nordeste: Tresminas, Murça, Mirandela, Azibo e Podence. As distâncias estão muito encurtadas, e Tresminas fica mais perto da estrada do que na realidade.',
                         'O penhasco corta o caminho, por isso passa-se sempre pela mina. No regresso há um atalho que só se salta para oeste.']),
             ('Tresminas', ['A Galeria do Pilar, a dos Alargamentos e a Corta de Covas existem mesmo. O lago lá dentro é invenção minha.',
                            'Uma câmara fica fechada por um pedregulho, para voltares com o movimento Força.']),
             ('Bragança', ['O ginásio fica dentro da cidadela, ao pé do Museu da Máscara. É a oficina às escuras do Mestre Chocalho, que já estava na história.',
                           'Mudei de propósito: a Porta da Vila e as fachadas estão viradas a sul, porque no jogo só se veem bem assim.']),
             ('Entrar nos edifícios', ['Na Rota 4 abrem todos. Em Bragança abrem o Centro, a loja, o ginásio, o Museu da Máscara, as cinco casas sem número e a casa de passagem.',
                                       'Só com frase, para a tua lista: a antiga Sé, os dois museus da cidade, São Vicente, a Domus, Santa Maria e o castelo.']),
             ('Saída de Bragança', ['A sul, para a Rota 5 e Miranda do Douro. Fica fechada até teres o segundo crachá e a rota existir.']),
             ('Por experimentar no jogo', ['A areia da praia, os castanheiros, a cratera, o poço de luz na mina e as figuras (porca, careto e berrão).',
                                          'O desenho é um esquema. A água será a do HeartGold, e os edifícios terão volume e bordas redondas.']))
    m = 20 * mm; col = (LC - 2 * m + 2 * M - 14 * mm) / 2; texto('O que preciso que aproves', m, AP - 24 * mm, LP, 'B', 20)
    for i, (t, ps) in enumerate(NOTAS):
        X = m + (i % 2) * (col + 14 * mm); Y0 = AP - 42 * mm - (i // 2) * 54 * mm; Y = texto(t, X, Y0, col, 'B', 12.5, esp=1.6)
        for q in ps: Y = texto(q, X, Y, col, tam=10.5, esp=1.4) - 4
        assert Y > Y0 - 52 * mm, (t, Y)
    c.showPage(); c.save(); print('mina', mina, 'ida', ida, 'volta', volta, 'ginasio', passos(braganca, (0, 40), (52, 23)), 'rota5', passos(braganca, (0, 40), (28, 54)))
if __name__ == '__main__': main(sys.argv[1])
