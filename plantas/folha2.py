"""Folha em PDF com as plantas da Rota 2 e de Braga, para aprovacao."""
from reportlab.pdfgen import canvas
from reportlab.lib.utils import ImageReader
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
D = '/usr/share/fonts/truetype/dejavu/'; pdfmetrics.registerFont(TTFont('N', D + 'DejaVuSans.ttf')); pdfmetrics.registerFont(TTFont('B', D + 'DejaVuSans-Bold.ttf'))
mm = 72 / 25.4; LP, AP = 297 * mm, 210 * mm
DECIDIR = (('Fiel à cidade', 'Os marcos são reais e mantêm a posição uns em relação aos outros: a Avenida sobe do rio Este até à Praça da República, a Rua do Souto segue para oeste até ao Arco, com a Sé a sul e o Jardim de Santa Bárbara a norte, e o Bom Jesus fica no alto, a leste.'),
    ('Mudei de propósito', 'O Arco, a Sé, a Arcada e o palácio estão virados a sul, porque no jogo só se veem bem as fachadas viradas a sul. O Bom Jesus e a Citânia de Briteiros estão muito mais perto do que na vida real.'),
    ('O ginásio', 'É uma estufa ao cimo do Jardim de Santa Bárbara, porque a Hortênsia é a jardineira-chefe da cidade. Na vida real não há lá estufa.'),
    ('Saídas de Braga', 'A sul entra-se da Rota 2. A leste sai a Rota 3, para Vila Real, que só abre depois do primeiro crachá. A oeste fica a estrada para Viana do Castelo, fechada por agora.'),
    ('Entrar nos edifícios', 'Abrem o Centro, a loja, o ginásio, as casas e as termas. A Sé, o Bom Jesus, o Theatro Circo, o palácio, a Arcada e a Torre têm só uma frase para ler, como a igreja de Guimarães.'),
    ('Por experimentar no jogo', 'O escadório do Bom Jesus, o vidro da estufa, as casas redondas da Citânia e os canteiros de flores são formas que ainda não fiz. Se o escadório não puder subir de verdade, faço-o plano, com degraus desenhados. Estas folhas são um esquema: os gráficos do jogo serão os do HeartGold e os que já fizemos.'))
def pdf(saida, desenhar, rota2, braga):
    c = canvas.Canvas(saida, pagesize=(LP, AP)); c.setTitle('Rota 2 e Braga - plantas propostas')
    def texto(t, x, y, larg, f='N', tam=9.5, cor=(.15, .15, .18), esp=1.35):
        out, l = [], ''
        for w in t.split():
            if pdfmetrics.stringWidth((l + ' ' + w).strip(), f, tam) > larg: out.append(l); l = w
            else: l = (l + ' ' + w).strip()
        c.setFillColorRGB(*cor)
        for l in out + [l]: c.setFont(f, tam); c.drawString(x, y, l); y -= tam * esp
        return y
    def pagina(P, titulo, sub, bordas, notas):
        im = desenhar(P)[0]; M = 9 * mm; L = 192 * mm; c.drawImage(ImageReader(im), M, M, L, L); k = L / P.W
        c.setStrokeColorRGB(1, 1, 1); c.setLineWidth(.6); c.setDash(4, 4); c.line(M + L / 2, M, M + L / 2, M + L); c.line(M, M + L / 2, M + L, M + L / 2); c.setDash()
        def bola(n, X, Y, predio):
            c.setFillColorRGB(*((.18, .2, .36) if predio else (.8, .14, .16))); c.setStrokeColorRGB(1, 1, 1); c.setLineWidth(1.1); c.circle(X, Y, 2.7 * mm, fill=1, stroke=1); c.setFillColorRGB(1, 1, 1); c.setFont('B', 8.5); c.drawCentredString(X, Y - 3, str(n))
        leg = []
        for p in P.PREDIOS:
            if p['n']: bola(p['n'], M + (p['x'] + p['w'] / 2) * k, M + L - (p['y'] + p['h'] * .3) * k, True); leg.append((p['n'], p['nome'], True))
        for (n, t, x, y) in P.PONTOS: bola(n, M + min(max(x + .5, 1.3), P.W - 1.3) * k, M + L - (y + .5) * k, False); leg.append((n, t, False))
        for (t, x, y) in bordas:
            w = pdfmetrics.stringWidth(t, 'B', 9) + 8; X = min(M + x * k, M + L - w); Y = M + L - y * k; c.setFillColorRGB(1, 1, 1); c.roundRect(X, Y - 4, w, 14, 3, fill=1, stroke=0); c.setFillColorRGB(.1, .1, .14); c.setFont('B', 9); c.drawString(X + 4, Y, t)
        x = M + L + 7 * mm; larg = LP - x - 8 * mm; y = AP - 17 * mm; y = texto(titulo, x, y, larg, 'B', 20, esp=1.1) - 3; y = texto(sub, x, y, larg) - 7
        for (n, t, p) in sorted(leg): bola(n, x + 3 * mm, y + 3, p); y = min(texto(t, x + 8 * mm, y, larg - 8 * mm, tam=8.8, esp=1.2) - 4.5, y - 5.6 * mm)
        y -= 3
        for t in notas: y = texto(t, x, y, larg, tam=8.3, cor=(.36, .36, .4), esp=1.3) - 4
        assert y > 4 * mm, ('texto fora da pagina', titulo, y); c.showPage()
    pagina(rota2, 'Rota 2', 'De Guimarães a Braga, pelo vale do Ave. São 130 passos de ponta a ponta; a Rota 1 tem cerca de 190.', [('Guimarães →', 55, 56.7), ('↑ Braga', 47, 1.6)],
           ['Azul-escuro: edifícios. Vermelho: sítios. Linhas brancas: limites dos blocos do jogo.', 'Há 12 manchas de erva alta, e 3 tapam o caminho.', 'As casas de passagem são as do HeartGold, como na Rota 1.'])
    pagina(braga, 'Braga', 'O dobro da área de Guimarães, à volta da Avenida e da Rua do Souto.', [('↓ Rota 2', 45.5, 62.8)], ['Portas sempre centradas num mosaico. Sem vinhas nem terra de cultivo.'])
    x = 20 * mm; larg = LP - 40 * mm; y = texto('O que preciso que aproves', x, AP - 24 * mm, larg, 'B', 20) - 8
    for t, tx in DECIDIR: y = texto(t, x, y, larg, 'B', 12.5, esp=1.5); y = texto(tx, x, y, larg, tam=11, esp=1.45) - 9
    assert y > 8 * mm; c.showPage(); c.save()
