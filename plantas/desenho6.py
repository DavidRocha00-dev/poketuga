"""Verifica e desenha as plantas do resto do Ato 1 (Rotas 5 a 8, Miranda do Douro, Peso da Regua e Porto), com o mapa geral. uso: desenho6.py saida.pdf"""
import sys, importlib
from reportlab.pdfgen import canvas
from reportlab.lib.utils import ImageReader
from reportlab.pdfbase import pdfmetrics
from PIL import Image, ImageDraw
import desenho2 as D, folha2
mm = 72 / 25.4; LP, AP = 297 * mm, 210 * mm; M = 9 * mm; LC = LP - 2 * M
# celulas na matriz do jogo: (coluna, linha, largura, altura); estado: 1 no jogo, 2 planta enviada antes, 3 nova
MUNDO = [('Entre-os-Rios', None, 21, 12, 2, 1, 1), ('Rota 1', 'rota1', 21, 8, 2, 4, 1), ('Guimarães', None, 21, 6, 1, 2, 1), ('Rota 2', 'rota2', 19, 6, 2, 2, 1), ('Braga', 'braga', 18, 3, 3, 3, 1), ('Rota 3', 'rota3', 21, 3, 3, 2, 1),
         ('Vila Real', 'vreal', 24, 3, 2, 2, 2), ('Rota 4', 'rota4', 24, 1, 4, 2, 2), ('Bragança', 'braganca', 28, 1, 2, 2, 2), ('Rota 5', 'rota5', 28, 3, 2, 4, 3), ('Miranda do Douro', 'miranda', 29, 7, 2, 2, 3), ('Rota 6', 'rota6', 25, 8, 4, 2, 3),
         ('Peso da Régua', 'regua', 26, 10, 2, 2, 3), ('Rota 7', 'rota7', 23, 11, 3, 2, 3), ('Rota 8', 'rota8', 18, 12, 3, 2, 3), ('Porto', 'porto', 14, 11, 4, 3, 3)]
def ver(P):
    im, vis, g, arv = D.desenhar(P)
    for q in P.ITENS: assert q in vis, ('item onde nao se chega', q)
    if hasattr(P, 'altura'):
        for (x, y) in vis:
            if P.altura(x, y) is None: assert g[y][x] == 'escada', (x, y)
            for n in ((x + 1, y), (x, y + 1)):
                if n in vis: a, b = P.altura(x, y), P.altura(*n); assert a is None or b is None or a == b, ('degrau', x, y)
    return im, vis
def mini(nome, lado):
    if nome is None: return None
    P = importlib.import_module(nome)
    try: im = D.desenhar(P)[0]
    except (AssertionError, KeyError, AttributeError, IndexError):                                                # Braga ja no jogo tem predios a cavalo nos blocos: so as cores
        g = P.grelha(); im = Image.new('RGB', (P.W, P.H)); im.putdata([D.C[g[y][x]] for y in range(P.H) for x in range(P.W)]); d = ImageDraw.Draw(im)
        for p in P.PREDIOS: d.rectangle([p['x'], p['y'], p['x'] + p['w'] - 1, p['y'] + p['h'] - 1], fill=(206, 92, 62))
    return im.resize((P.W // 32 * lado, P.H // 32 * lado), Image.LANCZOS if im.width > 200 else Image.NEAREST)
def main(saida):
    c = canvas.Canvas(saida, pagesize=(LP, AP)); c.setTitle('Ato 1 até ao Porto - plantas propostas')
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
        im, vis = ver(P); k = L / P.W; A = P.H * k; c.drawImage(ImageReader(im), X0, Y0, L, A); c.setStrokeColorRGB(1, 1, 1); c.setLineWidth(.6); c.setDash(4, 4)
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
    # 1: mapa geral
    y = texto('O Ato 1 no mapa do jogo', M, AP - 14 * mm, LC, 'B', 18, esp=1.1); texto('De Entre-os-Rios ao Porto, tudo à mesma escala. Os números das rotas seguem a ordem da viagem.', M, y - 1, LC, tam=10)
    C0, R0, NC, NR = 14, 1, 17, 13; k = min(LC / NC, 172 * mm / NR); X0 = M; Y1 = AP - 27 * mm; c.setFillColorRGB(.17, .36, .19); c.rect(X0, Y1 - NR * k, NC * k, NR * k, fill=1, stroke=0); usado = {}
    CORES = {1: (.72, .74, .78), 2: (1, .86, .5), 3: (.62, .92, .66)}
    for (n, m, cx, cy, w, h, e) in MUNDO:
        for i in range(w):
            for j in range(h): assert (cx + i, cy + j) not in usado, (n, usado[(cx + i, cy + j)]); usado[(cx + i, cy + j)] = n
        X, Y = X0 + (cx - C0) * k, Y1 - (cy - R0 + h) * k; im = mini(m, 160)
        if im: c.drawImage(ImageReader(im), X, Y, w * k, h * k)
        else: c.setFillColorRGB(.86, .84, .78); c.rect(X, Y, w * k, h * k, fill=1, stroke=0)
        c.setStrokeColorRGB(*CORES[e]); c.setLineWidth(1.6); c.rect(X, Y, w * k, h * k, fill=0, stroke=1)
    for (n, m, cx, cy, w, h, e) in MUNDO:
        t = 7.5; lw = pdfmetrics.stringWidth(n, 'B', t) + 8; etiqueta(n, X0 + (cx - C0 + w / 2) * k - lw / 2, Y1 - (cy - R0 + h / 2) * k - 3, CORES[e], t)
    x = X0 + NC * k + 6 * mm; larg = LP - x - 6 * mm; y = Y1 - 6 * mm
    if larg > 30 * mm:
        for e, t in ((1, 'Já no jogo'), (2, 'Plantas por aprovar, já enviadas'), (3, 'Plantas novas, nesta folha')): c.setFillColorRGB(*CORES[e]); c.rect(x, y - 2, 4 * mm, 4 * mm, fill=1, stroke=0); y = texto(t, x + 6 * mm, y, larg - 6 * mm) - 6
        y = texto('O caminho fecha em círculo: sobe pelo Minho, atravessa Trás-os-Montes e desce o Douro até Entre-os-Rios. Só depois abre a estrada do Porto.', x, y - 4, larg)
    c.showPage()
    import rota5, miranda, rota6, regua, rota7, rota8, porto
    ps = lambda P: D.preparar(P)[2][P.SAIDA]
    lado(rota5, 'Rota 5', 'De Bragança a Miranda do Douro: %d passos.' % ps(rota5), [('↑ Bragança', 31, 3), ('↓ Miranda do Douro', 33, 125.5), ('Rio Sabor', 3, 61)],
         ['Uma rota aberta, de planalto, para contrastar com a Rota 4: prados grandes, pombais brancos e poucos penhascos.', 'O vale do Sabor corta o caminho a meio: a parte de Bragança fica mais alta, e desce-se por escadas até à ponte.', 'As sete manchas de erva de cada lado deixam apanhar Pokémon diferentes no alto e no vale.'][:2])
    lado(miranda, 'Miranda do Douro', 'Uma cidade pequena, à beira da escarpa. Do outro lado do rio é Espanha.', [('↑ Rota 5, Bragança', 17, 3), ('← Rota 6', .4, 50), ('Rio Douro', 45.8, 20), ('Espanha', 56.5, 30)],
         ['Só com frase, para a tua lista: o castelo, o museu, a Câmara e a concatedral. O resto abre.', 'Na vida real o castelo está mesmo em ruínas. A concatedral fica virada a sul só por causa do jogo.'])
    larga(rota6, 'Rota 6', 'De Miranda do Douro ao Peso da Régua: %d passos. O planalto acaba no vale do Douro, já com vinhas.' % ps(rota6), [('Miranda →', 128, 17.5), ('↓ Peso da Régua', 63, 62.2), ('Planalto', 119, 21.5), ('Rio Douro', 104, 48.5)],
          ['As gravuras do Côa e Freixo estão mais juntas do que na realidade, e o Côa ficou na margem norte.', 'A linha do comboio fecha o vale: só se atravessa a oeste, na passagem de nível, por isso o caminho dá a volta às vinhas.'], 246 * mm)
    lado(regua, 'Peso da Régua', 'A cidade do vinho, encaixada entre as vinhas em socalcos e o Douro.', [('↑ Rota 6', 33, 2), ('← Rota 7', .4, 50.6), ('Rio Douro', 2, 59)],
         ['Só com frase, para a tua lista: o Museu do Douro, a Casa do Douro e a igreja. A estação abre, mas os comboios ainda não andam.', 'Daqui a Vila Real é perto na vida real, mas deixei-as sem ligação para não se saltar Bragança.'])
    larga(rota7, 'Rota 7', 'Do Peso da Régua a Entre-os-Rios: %d passos, sempre com o Douro ao lado. É a chegada a casa, com dois crachás.' % ps(rota7), [('Peso da Régua →', 96, 10.3), ('← Entre-os-Rios', .4, 49), ('Rio Douro', 68, 26)],
          ['Mais curta e fácil do que as anteriores, porque aqui já só se quer voltar.', 'O rio e a estrada batem certo com os de Entre-os-Rios e do Peso da Régua.'], 192 * mm)
    larga(rota8, 'Rota 8', 'De Entre-os-Rios ao Porto: %d passos. Abre quando o nevoeiro levantar, depois do segundo crachá.' % ps(rota8), [('Entre-os-Rios →', 96, 9.3), ('← Porto', .4, 10.5), ('Rio Douro', 44, 29)],
          ['A serra de Valongo chega ao rio e tapa a margem norte: passa-se para sul na ponte e volta-se pela barragem.', 'No fim sobe-se à serra, e é por cima que se entra na parte alta do Porto.'], 192 * mm)
    lado(porto, 'Porto', 'A maior cidade até agora: um terço maior do que Braga, em duas alturas.', [('Rota 8 →', 128, 32), ('↓ Rota 9, Aveiro', 89, 94.6), ('Rio Douro', 90, 60.6), ('Gaia', 48, 87), ('Mar', 2, 78)],
         [], 145 * mm, 2.2, 8)
    NOTAS = (('Porto: como se anda', ['A cidade alta e a Serra do Pilar estão à mesma altura, e a ponte Luís I liga-as por cima. A Ribeira, a Foz e o cais de Gaia ficam em baixo, com escadas.',
                                    'O tabuleiro de baixo da ponte vê-se, mas não se usa: o jogo não deixa andar em dois pisos no mesmo sítio.']),
             ('Porto: ginásio 3 (Aço)', ['É a ponte de ferro em obras da Engenheira Ferreira, como na história, na escarpa a leste. Na vida real não há lá nenhuma ponte por acabar.']),
             ('Entrar nos edifícios', ['No Porto abrem o Centro, a loja, o ginásio, São Bento, o Bolhão, a Lello, o Majestic, uma cave de Gaia, uma casa da Ribeira e cinco casas.',
                                       'Os outros têm só frase. São onze monumentos só no Porto, e por isso é a cidade que mais aumenta a tua lista.']),
             ('Mudei de propósito', ['Todas as fachadas estão viradas a sul. A Casa da Música, o Dragão e a Foz estão muito mais perto do centro do que na realidade.',
                                    'Os edifícios serão desenhados por mim, no estilo do jogo, sem emblemas nem marcas.']),
             ('Tamanho e memória', ['O Porto tem edifícios a mais para carregar de uma vez. Vai ter de ser dividido em zonas (Baixa, Ribeira, Gaia), como já fiz para Braga. É a parte mais difícil desta folha, e ainda não a experimentei.']),
             ('Por experimentar no jogo', ['Andar numa ponte por cima de outra zona, os barcos rabelos, a linha do comboio, a barragem e o mar da Foz.',
                                          'O desenho é um esquema. A água será a do HeartGold, e os edifícios terão volume e bordas redondas.']))
    m = 20 * mm; col = (LP - 2 * m - 14 * mm) / 2; texto('O que preciso que aproves', m, AP - 24 * mm, LP, 'B', 20)
    for i, (t, qs) in enumerate(NOTAS):
        X = m + (i % 2) * (col + 14 * mm); Y0 = AP - 42 * mm - (i // 2) * 54 * mm; Y = texto(t, X, Y0, col, 'B', 12.5, esp=1.6)
        for q in qs: Y = texto(q, X, Y, col, tam=10.5, esp=1.4) - 4
        assert Y > Y0 - 52 * mm, (t, Y)
    c.showPage(); c.save()
if __name__ == '__main__': main(sys.argv[1])
