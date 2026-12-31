"""Verifica e desenha as plantas do Ato 2 (Rotas 9 a 12, Aveiro, Viseu, Guarda, Serra da Estrela, gruta de gelo e Coimbra). uso: desenho7.py saida.pdf"""
import sys, importlib
import pecas7, desenho2 as D, desenho6 as D6, folha2
from desenho6 import canvas, ImageReader, pdfmetrics, mm, LP, AP, M, LC
from PIL import Image, ImageDraw
from collections import deque
_des = D.desenhar
def desenhar(P):
    r = _des(P); pecas7.bocas(ImageDraw.Draw(r[0]), P); return r
D.desenhar = desenhar
# folha nova do mapa do jogo (a do Norte esta cheia: acaba na linha 16). (nome, modulo, coluna, linha, largura, altura)
MUNDO = [('Rota 9', 'rota9', 2, 0, 2, 5), ('Aveiro', 'aveiro', 1, 5, 3, 3), ('Rota 10', 'rota10', 4, 5, 4, 2), ('Viseu', 'viseu', 8, 4, 3, 2), ('Rota 11', 'rota11', 11, 4, 4, 2), ('Guarda', 'guarda', 15, 3, 2, 3), ('Serra da Estrela', 'serra', 14, 6, 3, 3), ('Rota 12', 'rota12', 10, 7, 4, 2), ('Coimbra', 'coimbra', 7, 7, 3, 3)]
def encaixa():
    """a saida de cada terra da mesmo na entrada da seguinte"""
    ordem = ['rota9', 'aveiro', 'rota10', 'viseu', 'rota11', 'guarda', 'serra', 'rota12', 'coimbra']; pos = {m: (c, l) for _, m, c, l, _, _ in MUNDO}; T = {m: importlib.import_module(m) for m in ordem}
    def pontas(m):
        P = T[m]; gl = lambda x, y: (pos[m][0] * 32 + x, pos[m][1] * 32 + y); ps = [q for p in P.PREDIOS if p['tipo'] == 'passagem' for q in p['portas'] if not (0 <= q[0] < P.W and 0 <= q[1] < P.H)]
        return [gl(*q) for q in ps], [gl(*P.INICIO), gl(*P.SAIDA)]
    for a, b in zip(ordem, ordem[1:]):
        fa, ea = pontas(a); fb, eb = pontas(b); assert set(fa) & set(eb) or set(fb) & set(ea) or abs(ea[1][0] - eb[0][0]) + abs(ea[1][1] - eb[0][1]) == 1, ('nao encaixa', a, b, fa, ea, fb, eb)
    usado = {}
    for n, m, c, l, w, h in MUNDO:
        assert T[m].W == w * 32 and T[m].H == h * 32, n
        for i in range(w):
            for j in range(h): assert (c + i, l + j) not in usado, (n, usado.get((c + i, l + j))); usado[(c + i, l + j)] = n
    print('encaixa tudo; blocos:', len(usado))
def main(saida):
    encaixa(); c = canvas.Canvas(saida, pagesize=(LP, AP)); c.setTitle('Ato 2 - plantas propostas'); passos = {}
    def texto(t, x, y, larg, f='N', tam=9.5, cor=(.15, .15, .18), esp=1.35):
        out, l = [], ''
        for w in t.split():
            if pdfmetrics.stringWidth((l + ' ' + w).strip(), f, tam) > larg: out.append(l); l = w
            else: l = (l + ' ' + w).strip()
        c.setFillColorRGB(*cor)
        for l in out + [l]: c.setFont(f, tam); c.drawString(x, y, l); y -= tam * esp
        return y
    def etiqueta(t, X, Y, cor=(1, 1, 1), tam=8.5):
        w = pdfmetrics.stringWidth(t, 'B', tam) + 8; c.setFillColorRGB(*cor); c.roundRect(X, Y - 4, w, tam + 4.5, 3, fill=1, stroke=0); c.setFillColorRGB(.1, .1, .14); c.setFont('B', tam); c.drawString(X + 4, Y, t); return w
    def bola(n, X, Y, predio, r=2.5):
        c.setFillColorRGB(*((.18, .2, .36) if predio else (.8, .14, .16))); c.setStrokeColorRGB(1, 1, 1); c.setLineWidth(1); c.circle(X, Y, r * mm, fill=1, stroke=1); c.setFillColorRGB(1, 1, 1); c.setFont('B', r * 3.1); c.drawCentredString(X, Y - r * 1.12, str(n))
    def mapa(P, X0, Y0, L, etq, r=2.5):
        im, vis = D6.ver(P); k = L / P.W; A = P.H * k; c.drawImage(ImageReader(im), X0, Y0, L, A); c.setStrokeColorRGB(1, 1, 1); c.setLineWidth(.6); c.setDash(4, 4)
        for q in range(32, P.W, 32): c.line(X0 + q * k, Y0, X0 + q * k, Y0 + A)
        for q in range(32, P.H, 32): c.line(X0, Y0 + q * k, X0 + L, Y0 + q * k)
        c.setDash(); leg = []
        for p in P.PREDIOS:
            if p['n']: bola(p['n'], X0 + (p['x'] + p['w'] * (.5 if p['tipo'] not in ('camarap', 'clerigos') else .86)) * k, Y0 + A - (p['y'] + p['h'] * .2) * k, True, r); leg.append((p['n'], p['nome'], True))
        for (n, t, x, y) in P.PONTOS: bola(n, X0 + (x + .5) * k, Y0 + A - (y + .5) * k, False, r); leg.append((n, t, False))
        for (t, x, y) in etq: X = min(X0 + x * k, X0 + L - pdfmetrics.stringWidth(t, 'B', 8.5) - 8); etiqueta(t, X, Y0 + A - y * k)
        return sorted(leg), vis
    def lista(leg, x, y, larg, tam=8.8):
        for (n, t, p) in leg: bola(n, x + 3 * mm, y + 3, p); y = min(texto(t, x + 7.5 * mm, y, larg - 7.5 * mm, tam=tam, esp=1.2) - 3.2, y - (5.6 if tam > 8 else 5.25) * mm)
        return y
    RODA = 'Azul-escuro: edifícios. Vermelho: sítios. Linhas brancas: limites dos blocos do jogo.'
    def larga(P, titulo, sub, etq, notas, L):
        y = texto(titulo, M, AP - 14 * mm, LC, 'B', 18, esp=1.1); y = texto(sub, M, y - 1, LC, tam=10); A = L * P.H / P.W; Y0 = y + 2 - A; leg, vis = mapa(P, M + (LC - L) / 2, Y0, L, etq); n = -(-len(leg) // 3); col = LC / 4; b = []
        for i in range(3): b.append(lista(leg[i * n:(i + 1) * n], M + i * col, Y0 - 7 * mm, col - 4 * mm))
        y = Y0 - 7 * mm
        for t in notas: y = texto(t, M + 3 * col, y, col, tam=8.6, cor=(.36, .36, .4)) - 4
        assert min(b + [y]) > 2 * mm, (titulo, b, y); c.showPage()
    def lado(P, titulo, sub, etq, notas, A=192 * mm, r=2.5, tam=8.8):
        L = A * P.W / P.H; leg, vis = mapa(P, M, AP - M - A, L, etq, r); x = M + L + 7 * mm; larg = LP - x - 7 * mm
        y = texto(titulo, x, AP - 17 * mm, larg, 'B', 20, esp=1.1) - 3; y = texto(sub, x, y, larg) - 7
        if larg > 150 * mm:                                               # folha alta: legenda em duas colunas
            n = -(-len(leg) // 2); y = min(lista(leg[:n], x, y, larg / 2 - 4 * mm, tam), lista(leg[n:], x + larg / 2, y, larg / 2, tam)) - 8
        else: y = lista(leg, x, y, larg, tam)
        for t in notas + [RODA]: y = texto(t, x, y - 2, larg, tam=9.5 if larg > 150 * mm else 8.3, cor=(.36, .36, .4)) - 3
        assert y > 3 * mm, (titulo, y); c.showPage()
    y = texto('O Ato 2 no mapa do jogo', M, AP - 14 * mm, LC, 'B', 18, esp=1.1); texto('A ria e a serra: do Porto a Coimbra, tudo à mesma escala.', M, y - 1, LC, tam=10)
    C0, R0, NC, NR = 1, 0, 16, 10; k = min(200 * mm / NC, 172 * mm / NR); X0 = M; Y1 = AP - 27 * mm; c.setFillColorRGB(.17, .36, .19); c.rect(X0, Y1 - NR * k, NC * k, NR * k, fill=1, stroke=0); c.setFillColorRGB(.24, .46, .89); c.rect(X0, Y1 - NR * k, k * .98, NR * k, fill=1, stroke=0)
    for (n, m, cx, cy, w, h) in MUNDO:
        X, Y = X0 + (cx - C0) * k, Y1 - (cy - R0 + h) * k; im = D.desenhar(importlib.import_module(m))[0].resize((w * 200, h * 200), Image.LANCZOS); c.drawImage(ImageReader(im), X, Y, w * k, h * k); c.setStrokeColorRGB(1, 1, 1); c.setLineWidth(1.4); c.rect(X, Y, w * k, h * k, fill=0, stroke=1)
    for (n, m, cx, cy, w, h) in MUNDO: lw = pdfmetrics.stringWidth(n, 'B', 8.5) + 8; etiqueta(n, X0 + (cx - C0 + w / 2) * k - lw / 2, Y1 - (cy - R0 + h / 2) * k - 3)
    etiqueta('↑ Porto', X0 + 2.1 * k, Y1 - 10); x = X0 + NC * k + 7 * mm; larg = LP - x - 8 * mm; y = Y1 - 5 * mm
    for t, tx in (('A ordem', 'Rota 9, Aveiro (4.º crachá), Rota 10, Viseu, Rota 11, Guarda (5.º), Serra da Estrela, Rota 12 e Coimbra (6.º).'), ('Cada terra com o seu chão', 'Ondas azuis em Aveiro, lajes em Viseu, granito escuro na Guarda e pedra clara com riscas vermelhas em Coimbra.'), ('Cada rota com a sua cara', 'Praia, vale do Vouga, planalto de granito, neve e aldeias de xisto.')):
        y = texto(t, x, y, larg, 'B', 11, esp=1.5); y = texto(tx, x, y, larg, tam=9.5) - 8
    c.showPage()
    I = importlib.import_module; ps = lambda m: D.preparar(I(m))[2][I(m).SAIDA]
    lado(I('rota9'), 'Rota 9', 'Do Porto a Aveiro, à beira-mar: %d passos.' % ps('rota9'), [('↑ Porto', 48, 11.5), ('↓ Aveiro', 46, 158), ('Mar', 2, 60)], ['A primeira rota de praia. A areia corre ao lado do caminho, mas os esporões de pedra cortam-na aos bocados: não dá para fugir aos treinadores pela praia.', 'A capela do Senhor da Pedra e o castelo da Feira têm só frase. As casas de Espinho e de Ovar abrem.'])
    lado(I('aveiro'), 'Aveiro', 'Canais, sal e casas às riscas. Ginásio 4, de Água, do Arrais Salgado.', [('↑ Rota 9', 82, 3), ('Rota 10 →', 88, 43.2), ('Ria', 33, 58), ('Mar', .5, 58)], ['Ao ginásio só se chega de moliceiro, como está na história: o barco sai do cais (5).', 'Só com frase: a Sé, a Câmara, o farol e a estação. O resto abre.'], 190 * mm, 2.4, 8.6)
    larga(I('rota10'), 'Rota 10', 'De Aveiro a Viseu, pelo vale do Vouga: %d passos. Abre com o 4.º crachá.' % ps('rota10'), [('← Aveiro', .4, 34.5), ('Viseu →', 128, 16.5), ('Rio Vouga', 30, 27)], ['O rio só se passa na ponte alta do comboio antigo.', 'As Termas de São Pedro do Sul curam a equipa antes de Viseu. A estação antiga tem só frase.'], 240 * mm)
    larga(I('viseu'), 'Viseu', 'Cidade sem ginásio, a meio do ato: a Sé no alto, o Rossio em baixo e uma feira com roda gigante.', [('← Rota 10', .4, 46), ('Rota 11 →', 96, 14.5), ('Alto da Sé', 30.5, 5)], ['A Sé e a Misericórdia ficam lado a lado; na realidade estão frente a frente.', 'Só com frase: a Sé, a Misericórdia e a Câmara.'], 176 * mm)
    larga(I('rota11'), 'Rota 11', 'De Viseu à Guarda, pelo planalto de granito: %d passos.' % ps('rota11'), [('← Viseu', .4, 16.5), ('Guarda →', 128, 40.5), ('Mondego', 27, 6)], ['O castelo de Celorico fica num patamar mais alto, e o caminho passa mesmo por lá.', 'O castelo tem só frase. A queijaria abre e cura a equipa.'], 240 * mm)
    lado(I('guarda'), 'Guarda', 'A cidade mais alta do país, com neve na parte de cima. Ginásio 5, de Gelo, da pastora Estrela.', [('← Rota 11', .4, 71), ('↓ Serra da Estrela', 46.5, 92), ('Cidade alta', 26, 4)], ['A Leonor, da Ordem, aparece aqui pela primeira vez.', 'Só com frase: a Sé, as duas torres e o sanatório. O resto abre.'])
    lado(I('serra'), 'Serra da Estrela', 'Da Guarda ao vale do Zêzere: %d passos, já com a gruta.' % ps('serra'), [('↑ Guarda', 77, 3), ('← Rota 12', .4, 73), ('Planalto', 60, 43.5), ('Vale glaciar', 60, 90)], ['Três alturas: a Torre, o planalto com neve e o vale. Do planalto ao vale só se desce pela gruta.', 'Subir à Torre é opcional, e ela tem só frase. A cabana (11) é onde começa a missão do pastor.'], 190 * mm)
    lado(I('gruta'), 'Gruta de gelo', 'A segunda gruta do jogo. É preciso atravessá-la para chegar a Coimbra.', [('Do planalto', 50, 62.5), ('Para o vale', 15, 62.5)], ['Tem dois tanques de gelo: escorrega-se em linha reta até bater em alguma coisa. Resolvem-se em %d e %d deslizes, e nunca se fica preso.' % (N1, N2), 'A gruta é invenção minha: a serra verdadeira não tem nenhuma assim.', 'A câmara do norte fica fechada até à missão do pastor.'], 186 * mm)
    larga(I('rota12'), 'Rota 12', 'Da serra a Coimbra, pelas aldeias de xisto e pelo Mondego: %d passos.' % ps('rota12'), [('Serra da Estrela →', 128, 47), ('← Coimbra', .4, 16.5), ('Mondego', 34, 60), ('Rio Alva', 58, 10)], ['O Piódão, os moinhos de Penacova e a Livraria do Mondego existem mesmo, mas estão muito mais juntos aqui.', 'Só com frase: a igreja do Piódão.'], 240 * mm)
    lado(I('coimbra'), 'Coimbra', 'A universidade no alto, a Baixa junto ao rio. Ginásio 6, Psíquico, da Lente Sofia.', [('Rota 12 →', 96, 13.5), ('↓ Rota 13', 54.5, 92), ('Mondego', 2, 71), ('A Alta', 30, 5), ('Santa Clara', 80, 87)], ['Só com frase: a universidade, a Sé Nova, a Sé Velha, Santa Cruz, a Câmara, a estação e as ruínas.'], 190 * mm, 2.2, 7.9)
    NOTAS = (('A viagem', ['Cada saída só abre com o crachá da terra. Em Viseu, que não tem ginásio, passa-se logo. A Rota 13, para Leiria, fica fechada até ao Ato 3.', 'A estrada da Guarda para Castelo Branco vê-se, mas fica fechada, como a de Viana no Norte.']),
             ('Os três ginásios', ['Aveiro é um estaleiro de moliceiros, a Guarda um curral de gelo e Coimbra uma sala de exame. Os edifícios são inventados; as cidades à volta são as reais.']),
             ('Mudei de propósito', ['As fachadas estão todas viradas a sul. A Costa Nova e o farol estão colados a Aveiro, e a universidade está mais perto do rio.', 'Os edifícios serão desenhados por mim, com volume e bordas redondas, sem emblemas.']),
             ('Lista dos edifícios sem entrada', ['Estes entram na lista que me pediste. São %d, quase todos monumentos.' % SOFRASE]),
             ('O mapa do Norte está cheio', ['O Ato 2 vai para uma segunda folha do mapa do jogo. A passagem faz-se na casa à saída de Gaia, por isso não se nota ao jogar. Ainda não experimentei esta mudança.']),
             ('Por experimentar no jogo', ['Escorregar no gelo, o barco para o ginásio, a neve, as salinas e a roda gigante.', 'O desenho é um esquema. A água será a do HeartGold.']))
    m = 20 * mm; col = (LP - 2 * m - 14 * mm) / 2; texto('O que preciso que aproves', m, AP - 24 * mm, LP, 'B', 20)
    for i, (t, qs) in enumerate(NOTAS):
        X = m + (i % 2) * (col + 14 * mm); Y0 = AP - 42 * mm - (i // 2) * 54 * mm; Y = texto(t, X, Y0, col, 'B', 12.5, esp=1.6)
        for q in qs: Y = texto(q, X, Y, col, tam=10.5, esp=1.4) - 4
        assert Y > Y0 - 52 * mm, (t, Y)
    c.showPage(); c.save()
import gruta
N1 = gruta.deslizes(None, (47, 46), [(41, 27), (42, 27)], gruta.PEDRAS)[0]; N2 = gruta.deslizes(None, (22, 35), [(12, 50), (13, 50)], gruta.PEDRAS)[0]
SOFRASE = 2 + 4 + 1 + 3 + 1 + 4 + 1 + 1 + 7                     # Rota 9, Aveiro, Rota 10 (estacao), Viseu, Rota 11, Guarda, serra (Torre), Rota 12, Coimbra
if __name__ == '__main__': main(sys.argv[1])
