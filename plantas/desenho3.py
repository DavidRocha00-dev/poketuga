"""Verifica a planta da Rota 3 e desenha a folha para aprovar. uso: desenho3.py saida.pdf"""
import sys
from collections import deque
from reportlab.pdfgen import canvas
from reportlab.lib.utils import ImageReader
from reportlab.pdfbase import pdfmetrics
import desenho2 as D, rota3 as P, folha2
mm = 72 / 25.4; LP, AP = 297 * mm, 210 * mm
NOTAS = (('Fiel ao terreno', 'A ordem é a real: Fafe, o Tâmega em Mondim, as Fisgas de Ermelo e o planalto do Alvão, antes de descer para Vila Real. As distâncias estão muito encurtadas.'),
         ('A serra sobe mesmo', 'Vale, meia encosta e planalto são três alturas, ligadas por escadas de pedra, com a técnica do escadório de Braga. A água cai de um nível para o outro.'),
         ('Atalhos de regresso', 'Os dois ressaltos só se saltam para oeste. Quem vem de Braga tem de passar pela Casa do Penedo e pelo planalto; quem volta corta caminho.'),
         ('Por experimentar no jogo', 'A queda de água, os rochedos, as eólicas a rodar, os ressaltos de lado e as casas de passagem viradas a leste e oeste ainda não foram feitos. O desenho é um esquema: a água será a do HeartGold.'))
def verificar():
    im, vis, g, arv = D.desenhar(P); W, H = P.W, P.H
    for (x, y) in vis:
        for n in ((x + 1, y), (x, y + 1)):
            if n in vis: a, b = P.altura(x, y), P.altura(*n); assert a is None or b is None or a == b, ('muda de altura fora das escadas', x, y)
    for (x, y) in P.ITENS: assert (x, y) in vis, ('item onde nao se chega', x, y)
    for (x, y) in vis:
        if P.altura(x, y) is None: assert g[y][x] == 'escada', (x, y, g[y][x])
    ida = vis[(89, 44)]
    i0 = P.INICIO; P.INICIO = (89, 44); volta = D.preparar(P)[2][i0]; P.INICIO = i0
    return im, ida, volta
def folha(saida):
    im, ida, volta = verificar(); c = canvas.Canvas(saida, pagesize=(LP, AP)); c.setTitle('Rota 3 - planta proposta')
    def texto(t, x, y, larg, f='N', tam=9.5, cor=(.15, .15, .18), esp=1.35):
        out, l = [], ''
        for w in t.split():
            if pdfmetrics.stringWidth((l + ' ' + w).strip(), f, tam) > larg: out.append(l); l = w
            else: l = (l + ' ' + w).strip()
        c.setFillColorRGB(*cor)
        for l in out + [l]: c.setFont(f, tam); c.drawString(x, y, l); y -= tam * esp
        return y
    M = 9 * mm; L = 201 * mm; k = L / P.W; A = P.H * k; y0 = AP - M - A
    c.drawImage(ImageReader(im), M, y0, L, A); c.setStrokeColorRGB(1, 1, 1); c.setLineWidth(.6); c.setDash(4, 4)
    for q in (32, 64): c.line(M + q * k, y0, M + q * k, y0 + A)
    c.line(M, y0 + A / 2, M + L, y0 + A / 2); c.setDash()
    def bola(n, X, Y, predio):
        c.setFillColorRGB(*((.18, .2, .36) if predio else (.8, .14, .16))); c.setStrokeColorRGB(1, 1, 1); c.setLineWidth(1); c.circle(X, Y, 2.5 * mm, fill=1, stroke=1); c.setFillColorRGB(1, 1, 1); c.setFont('B', 7.8); c.drawCentredString(X, Y - 2.8, str(n))
    leg = []
    for p in P.PREDIOS: bola(p['n'], M + (p['x'] + p['w'] / 2) * k, y0 + A - (p['y'] + p['h'] * .28) * k, True); leg.append((p['n'], p['nome'], True))
    for (n, t, x, y) in P.PONTOS:
        bola(n, M + (x + .5) * k, y0 + A - (y + .5) * k, False)
        if t: leg.append((n, t, False))
    for (t, x, y) in (('← Braga', .6, 57.6), ('Vila Real →', 96, 50), ('Vale', 57, 48.6), ('Meia encosta', 84.5, 21.6), ('Planalto', 72.5, 14.4)):
        w = pdfmetrics.stringWidth(t, 'B', 8.5) + 8; X = min(M + x * k, M + L - w); Y = y0 + A - y * k; c.setFillColorRGB(1, 1, 1); c.roundRect(X, Y - 4, w, 13, 3, fill=1, stroke=0); c.setFillColorRGB(.1, .1, .14); c.setFont('B', 8.5); c.drawString(X + 4, Y, t)
    x = M + L + 6 * mm; larg = LP - x - 7 * mm; y = AP - 16 * mm; y = texto('Rota 3', x, y, larg, 'B', 20, esp=1.1) - 3
    y = texto('De Braga a Vila Real, pela serra do Alvão. São %d passos na ida e %d na volta, com os atalhos.' % (ida, volta), x, y, larg) - 6
    for (n, t, p) in sorted(leg): bola(n, x + 3 * mm, y + 3, p); y = min(texto(t, x + 7.5 * mm, y, larg - 7.5 * mm, tam=8.6, esp=1.2) - 4, y - 5.6 * mm)
    y = texto('Azul-escuro: edifícios. Vermelho: sítios. Linhas brancas: limites dos blocos do jogo.', x, y - 2, larg, tam=8, cor=(.36, .36, .4)); assert y > 5 * mm, y
    col = (L - 8 * mm) / 2
    for i, (t, tx) in enumerate(NOTAS):
        X = M + (i % 2) * (col + 8 * mm); Y = y0 - 9 * mm - (i // 2) * 27 * mm; Y = texto(t, X, Y, col, 'B', 11, esp=1.5); Y = texto(tx, X, Y, col, tam=9.2, esp=1.4); assert Y > 3 * mm, (t, Y)
    c.showPage(); c.save(); print('ida', ida, 'volta', volta, 'manchas', len(P.ALTA))
if __name__ == '__main__': folha(sys.argv[1])
