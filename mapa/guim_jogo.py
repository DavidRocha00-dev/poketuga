import mapa_regiao
import os
"""Guimaraes e a Rota 1 no jogo. Constroi TUDO (Entre-os-Rios incluida, via entre_jogo) e escreve em base/root.
A planta vem da app: /home/claude/plantas/guim.py (a mesma que foi aprovada).
  Rota 1          celula (21,11), cabecalho 33 (antiga Rota 29), ficheiro de mapa 678
  Guimaraes sul   celula (21,10), cabecalho 67 (antiga Cherrygrove), ficheiro 679
  Guimaraes norte celula (21,9),  cabecalho 67, ficheiro 680
uso: guim_jogo.py [--so-ver]"""
import sys, struct, os, shutil
sys.path.insert(0, '/home/claude/hg/calcada'); sys.path.insert(0, '/home/claude/hg/portugal/mapa'); sys.path.insert(0, '/home/claude/plantas')
import genmapa as G
from genmapa import chao, arvores
import entre_jogo as E
import guim as P
import formas, volume
from formas import PORTA, JANELA

RAIZ = E.RAIZ; ORIG = E.ORIG; BASE = '/home/claude/hg/hg-engine/base/'
for n_, o_ in (('0/4/0', '040'), ('0/7/0', '070'), ('0/4/3', '043'), ('1/0/7', '107')):
    if not os.path.exists(ORIG + o_): shutil.copy(RAIZ + n_, ORIG + o_)
if not os.path.exists(ORIG + 'bm_field_matshp.dat'): shutil.copy(RAIZ + '../fielddata/build_model/bm_field_matshp.dat', ORIG + 'bm_field_matshp.dat')
mapas, eventos = E.mapas, E.eventos
MODELO_BASE = E.mapas[0]
CX, CY = 21, 6                                   # celula do bloco norte de Guimaraes (subiu 3 celulas para caber a Rota 1 nova)
# ---------- Rota 1 nova: planta aprovada (plantas/rota1.py), 2 colunas x 4 linhas de blocos, celulas (21..22, 8..11) ----------
import rota1_jogo as R1
RT, rtperm, RTARV, ROTA_PRED, ROTA_PLACAS = R1.preparar(mapas); RW, RH = R1.RW, R1.RH
ROTA_TOPO_ARV = set(x for (bx, by) in RTARV if by == 0 for x in (bx, bx + 1) if bx < 32)
GX, GY = CX * 32, CY * 32

# ---------- mapa 5 original (Cherrygrove): de la vem os predios e as colisoes das casas ----------
o5 = mapas[5]; tp, tb, tm, th = struct.unpack_from('<4I', o5, 0); p5 = 16
if struct.unpack_from('<H', o5, 16)[0] == 0x1234: p5 = 20 + struct.unpack_from('<H', o5, 18)[0]
perm5 = o5[p5:p5 + tp]; pred5 = o5[p5 + tp:p5 + tp + tb]
po5 = lambda x, y: struct.unpack_from('<H', perm5, 2 * (y * 32 + x))[0]
reg5 = lambda k: pred5[48 * k:48 * k + 48]

# ---------- planta aprovada ----------
v = P.vila; g, arvset = P.grelha(v); W, H = v['W'], v['H']
T = [[{'flores': 'erva', 'caminho': 'terra'}.get(t, t) for t in r] for r in g]
ARV = [(bx, by) for by in range(0, H, 2) for bx in range(0, W, 2) if all((bx + i, by + j) in arvset for i in (0, 1) for j in (0, 1))]
# ---------- ajustes da 1.a vistoria (a planta da app e atualizada no fim, para ficar igual ao jogo) ----------
def poe(t, x0, y0, x1, y1):
    for y in range(y0, y1 + 1):
        for x in range(x0, x1 + 1): T[y][x] = t
poe('erva', 30, 53, 31, 54)                                       # a estrada da Penha acaba na barreira; a de Braga segue para a Rota 2
poe('calcada', 11, 22, 14, 22); poe('calcada', 5, 23, 14, 23)     # o caminho da capela passa a calcada (acabam os encontros de tres chaos)
poe('erva', 20, 58, 26, 59); poe('erva', 17, 59, 19, 59)          # tanques de Couros: saem do lago...
poe('tanque', 20, 57, 26, 58)                                     # ...e passam a tanques de granito encostados ao Toural
poe('calcada', 25, 26, 26, 27)                                    # o adro do Paco fica centrado na porta (mosaico 24)
poe('calcada', 11, 18, 14, 18)                                    # o largo da estatua encosta ao terreiro (acabou a tira de erva de 2 pixeis)
calc = lambda x, y: 0 <= x < W and 0 <= y < H and T[y][x] == 'calcada'
ARV = [(bx, by) for (bx, by) in ARV if not any(calc(bx + i + dx, by + j + dy) for i in (0, 1) for j in (0, 1) for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1)))]      # nenhuma arvore encostada a calcada: fica uma faixa de erva com rebordo
ARV += [(0, 30), (2, 30)]                                             # a muralha sai da mata: a ponta via-se solta a partir da Rota 2
ARV += [(30, 52), (30, 54), (30, 56)]      # atras das vedacoes de Braga e da Penha a mata fecha ate ao limite (sem faixa de erva entre a cidade e a mata vizinha)
perm = [[0] * W for _ in range(H)]
CAIXAS = []                                       # (x0, z0, x1, z1, altura, base): muros e torres, em coordenadas da planta
def caixa(x0, z0, x1, z1, h, base=0): CAIXAS.append((x0, z0, x1, z1, h, base))
def fechar(x0, y0, x1, y1):
    for y in range(y0, y1 + 1):
        for x in range(x0, x1 + 1): perm[y][x] = 0x8000
def terra(x0, y0, x1, y1):
    for y in range(y0, y1 + 1):
        for x in range(x0, x1 + 1): T[y][x] = 'terra'
pr = {p['n']: dict(p) for p in v['predios']}
for n_, x_ in ((11, 4), (12, 10), (16, 5)): pr[n_].update(x=x_, w=5, px=2)      # casas com a largura da loja (pedido do dono), porta ao centro
FLOREIRAS = [(9, 38), (10, 61)]                                   # sao obstaculo: uma ao lado de cada casa onde ha lugar

# castelo: muros entre torres, oito torres, torre de menagem (tudo fechado; a porta ainda nao abre)
c = pr[1]; x0, y0, x1, y1 = c['x'], c['y'], c['x'] + c['w'], c['y'] + c['h']           # 9,4 .. 23,14
fechar(x0, y0, x1 - 1, y1 - 1)                                                          # por baixo do castelo fica erva (a terra dava uma franja ao longo dos flancos)
pg = c['x'] + c['px']                                                                   # coluna da porta (15); a porta tem 2 mosaicos
TORRES = [(x0, y0), (x1 - 2, y0), (x0, y1 - 2), (x1 - 2, y1 - 2), (x0, y0 + 4), (x1 - 2, y0 + 4), (pg - 2, y1 - 2), (pg + 2, y1 - 2)]
HM, HT, HK = 3.1, 4.2, 6.5                                                              # alturas: muros, torres, torre de menagem
alt_torre = lambda k: HT + (.5 if k >= 6 else 0)                                        # as duas torres da porta sao mais altas
for k, (tx, ty) in enumerate(TORRES): caixa(tx, ty, tx + 2, ty + 2, alt_torre(k))
caixa(x0 + 2, y0, x1 - 2, y0 + 1, HM)                                                   # muro norte
caixa(x0 + 2, y1 - 1, pg - 2, y1, HM); caixa(pg + 4, y1 - 1, x1 - 2, y1, HM)            # muro sul, dos dois lados da porta
caixa(pg, y1 - 1, pg + 2, y1, HM)              # parede inteira atras do portao (com lintel solto via-se um fio de erva pela junta)
#                                            # lintel por cima do portao (2 de altura)
for xm in (x0, x1 - 1):
    caixa(xm, y0 + 2, xm + 1, y0 + 4, HM); caixa(xm, y0 + 6, xm + 1, y1 - 2, HM)        # muros oeste e leste
caixa(x0 + 1, y0 + 1, x1 - 1, y1 - 1, .2, HM - .8)                                      # adarve: o interior e um terraco de pedra (nao se ve patio de terra)
caixa(x0 + 5, y0 + 2, x0 + 9, y0 + 6, HK)                                               # torre de menagem
# capela, Paco e igreja: formas novas feitas no terreno (ver edificios()); o chao por baixo e de terra e fica fechado
for n in (4, 6, 8):
    p = pr[n]; a0, b0, a1, b1 = p['x'], p['y'], p['x'] + p['w'] + 1, p['y'] + p['h']      # um mosaico mais largos do que na planta: largura impar, porta centrada num mosaico
    fechar(a0, b0, a1 - 1, b1 - 1)
CANTEIROS = [(5, 26, 7, 27), (11, 26, 13, 27), (18, 34, 20, 35)]; BANCOS = [(8, 25), (18, 36)]
for (a0, b0, a1, b1) in CANTEIROS: fechar(a0, b0, a1 - 1, b1 - 1)
for (a0, b0) in BANCOS: fechar(a0, b0, a0 + 1, b0)
def edificios_v(yo):
    """Guimaraes com volume: um modelo solto por edificio (volume.py)."""
    V = volume; F = formas.Forma(yo); G_, D_ = formas.G, formas.D; aqui = lambda b: yo <= b < yo + 32
    def torre_v(x, z, x_, z_, h, n=2):                              # torre com cordao, matacaes, ameias e seteiras
        F.caixa(x, z, x_, z_, h); V.moldura(F, x + .3, x_ - .3, z_, h - .42, h - .14, .13); F.ameias(x - .04, z - .04, x_ + .04, z_ + .04, h, n=n, l=.52, alt=.4); m = (x + x_) / 2
        for a in (h * .42, h * .68)[:2 if h > 3.5 else 1]: V.seteira(F, m, z_, a)
        F.tampo(G_, x - .04, z_, x_ + .04, z_ + .2, .07, uv=(0, 256, 0, 52))
    muralha = lambda b0: b0 in (30, 51)
    if yo == 0:
        with V.Solto(F, 'castelo', x0 + 7.5, y0 + 5.5):
            F.tampo(G_, x0, y1 - 2.2, x1, y1, .03)
            for (a0, b0, a1, b1, h, base) in CAIXAS:
                if b0 >= y1 or (a1 - a0 == 2 and h >= HT) or h == HK: continue
                F.plano = True; F.caixa(a0, b0, a1, b1, h, base); F.plano = False
                if base == 0 and b1 == y1:                          # ameias e cordao dos muros da frente; soco
                    F.tampo(G_, a0, b1, a1, b1 + .2, .07, uv=(0, 512, 0, 52)); V.moldura(F, a0, a1, b1, h - .3, h - .08, .1)
                    V.adarve(F, a0, a1, b1 - .78, b1, h)
                    for i in range(int(a1 - a0)): V.ameia(F, a0 + .2 + i, a0 + .8 + i, b1 - .3, b1, h)
            torre_v(x0 + 5, y0 + 2, x0 + 9, y0 + 6, HK, n=4)
            V.portal(F, V.VB, (1, 32, 31, 64), pg + .05, pg + 1.95, y1, 0, 2.75, .66, .16, .16); V.bloco3(F, 3, pg + .55, pg + 1.45, y1, y1 + .1, 2.8, 3.02)      # portao de madeira em arco
            for a in (pg + .2, pg + 1.68): V.bloco3(F, 3, a, a + .12, y1, y1 + .26, 2.62, 2.8)
            V.sombra(F, x0, y0, x1, y1 + .1, .35, 1.2)
        for k, (tx, ty) in enumerate(TORRES):
            with V.Solto(F, 'torre castelo', tx + 1, ty + 1, 'torre castelo %s' % alt_torre(k)): torre_v(tx, ty, tx + 2, ty + 2, alt_torre(k))
        with V.Solto(F, 'muralha norte', 16, 30.5): muralha_v(F, 0)
        cunhais_v(F, 0)
        with V.Solto(F, 'capela', 6.5, 21):
            F.caixa(4, 20, 9, 23, 2.3, topo=False); F.telhado_ns(4, 20, 9, 23, 2.3, 3.3); F.painel(PORTA, 5.75, 7.25, 23, 0, 1.95); F.painel(JANELA, 6.1, 6.9, 23, 2.05, 2.75)
            F.caixa(6.42, 22.8, 6.58, 22.96, .62, base=3.4); F.caixa(6.22, 22.8, 6.78, 22.96, .13, base=3.7); F.tampo(G_, 4, 23, 9, 23.22, .07, uv=(0, 256, 0, 52))
            for a in (4.02, 8.76): V.bloco3(F, 3, a, a + .22, 23, 23.12, 0, 1.9)
            V.bloco3(F, 3, 5.7, 7.3, 23, 23.45, 0, .1); V.sombra(F, 4, 20, 9, 23.1)
        with V.Solto(F, 'paco', 24.5, 23): paco_v(F)
        with V.Solto(F, 'estatua', 12.5, 20.5): F.estatua(12, 20)
    else:
        with V.Solto(F, 'muralha sul', 16, 51.5): muralha_v(F, 1)
        cunhais_v(F, 1)
        with V.Solto(F, 'igreja', 24.5, 37): igreja_v(F)
        with V.Solto(F, 'padrao', 25, 43): F.padrao(24, 42)
        with V.Solto(F, 'chafariz', 11, 55, 'chafariz'): F.chafariz(10, 54); V.sombra(F, 10.06, 54.06, 11.94, 55.94, .1, .22)
        with V.Solto(F, 'oliveira', 19.5, 41.5):
            F.oliveira(18, 40, 3)
            for (x, z, l) in ((18, 40, 3),):
                for (a0, b0, a1, b1) in ((x - .02, z - .02, x + l + .02, z + .22), (x - .02, z + l - .2, x + l + .02, z + l + .02), (x - .02, z + .22, x + .2, z + l - .2), (x + l - .2, z + .22, x + l + .02, z + l - .2)): F.caixa(a0, b0, a1, b1, .3)
        with V.Solto(F, 'tanques', 23.5, 58): F.tanques(20, 57, 27, 59); V.sombra(F, 20, 57, 27, 59, .12, .25)
    for n, tipo in ((11, 'ns'), (12, 'ew'), (16, 'ns')):
        p = pr[n]; x, y = p['x'], p['y']
        if aqui(y):
            with V.Solto(F, 'casa granito', x + 2.5, y + 2.5, 'granito ' + tipo): F.casa(x, y, tipo)
    with V.Solto(F, 'mobiliario %d' % yo, 16, yo + 16):
        for (a0, b0) in FLOREIRAS:
            if aqui(b0): F.floreira(a0, b0)
        for (a0, b0, a1, b1) in CANTEIROS:                          # sebe de buxo aparada, com flores a frente
            if aqui(b0): F.caixa(a0 + .08, b0 + .12, a1 - .08, b1 - .08, .3); V.moita(F, (a0 + a1) / 2, (b0 + b1) / 2 - .06, (a1 - a0) / 2 - .24, .26, .52, .26, n=12, p=.55); V.filas(F, a0 + .16, a1 - .16, b0 + .6, b1 - .12, .28, .4, .4, a0); V.sombra(F, a0 + .08, b0 + .12, a1 - .08, b1 - .08, .1, .25)
        for (a0, b0) in BANCOS:                                     # bancos corridos de granito, com encosto
            if aqui(b0):
                for a in (.14, 1.56): F.caixa(a0 + a, b0 + .34, a0 + a + .3, b0 + .84, .3)
                F.caixa(a0 + .04, b0 + .3, a0 + 1.96, b0 + .88, .13, base=.3); F.caixa(a0 + .04, b0 + .22, a0 + 1.96, b0 + .36, .42, base=.4); V.sombra(F, a0 + .04, b0 + .3, a0 + 1.96, b0 + .88, .08, .2)
    return F.q
def muralha_v(F, sul):
    """muralha com cordao, ameias a serio e a porta entre dois cunhais."""
    V = volume; b1 = 52 if sul else 31
    for (a0, z0, a1, z1, h, base) in CAIXAS:
        if z1 != b1: continue
        F.plano = True; F.caixa(a0, z0, a1, z1, h, base); F.plano = False; F.tampo(formas.G, a0, z1, a1, z1 + .2, .07, uv=(0, 256 * (a1 - a0), 0, 52)); V.moldura(F, a0, a1, z1, h - .3, h - .1, .09)
        V.adarve(F, a0, a1, z1 - .78, z1, h)
        for i in range(int(a1 - a0)): V.ameia(F, a0 + .2 + i, a0 + .8 + i, z1 - .3, z1, h)
        V.sombra(F, a0, z0, a1, z1 + .05, .3, .3)
    if sul:
        F.caixa(10.45, 51, 11.02, 52, 2.0)
        for lx in (11, 12, 13, 18, 19): F.sul(formas.TIJOLO, lx, lx + 1, 52.05, .62, 1.52, uv=(0, 256, 128, 256))
        for a, b in ((11, 14 - .1), (18.1, 20)): V.bloco3(F, 3, a, b, 52, 52.12, 1.52, 1.62, lados=False); V.bloco3(F, 3, a, b, 52, 52.12, .52, .62, lados=False)      # moldura da inscricao
def cunhais_v(F, sul):
    """torreoes da porta e marcos: iguais entre si, um so modelo."""
    V = volume; b1 = 52 if sul else 31
    for cx in ((14, 17) if sul else (13, 18)):
        with V.Solto(F, 'cunhal', cx + .5, b1 - .5, 'cunhal'): F.caixa(cx - .08, b1 - 1.08, cx + 1.08, b1 + .08, 2.8); V.moldura(F, cx + .2, cx + .8, b1 + .08, 2.42, 2.66, .12); F.ameias(cx - .12, b1 - 1.12, cx + 1.12, b1 + .12, 2.8, n=2, l=.42, alt=.34); V.seteira(F, cx + .5, b1 + .08, 1.1)
    if sul:
        for cx in (14, 17):
            with V.Solto(F, 'marco', cx + .5, 63.5, 'marco'): V.torno(F, cx + .5, 63.5, [(.4, 0), (.4, .16), (.28, .22), (.26, 1.0), (.34, 1.06), (.34, 1.16)], n=7); F.piramide(cx + .2, 63.2, cx + .8, 63.8, 1.16, 1.6); V.sombra(F, cx + .15, 63.15, cx + .85, 63.85, .08, .3)
def paco_v(F):
    """Paco dos Duques: telhado alto, torreoes, janelas de pedra e as chamines redondas de tijolo."""
    V = volume; F.caixa(19.2, 21, 29.8, 25.6, 2.2, topo=False); F.telhado_ew(19.2, 21, 29.8, 25.6, 2.2, 3.5)
    for tx in (19, 28): F.caixa(tx, 24, tx + 2, 26, 3.45); V.moldura(F, tx + .3, tx + 1.7, 26, 3.02, 3.28, .12); F.ameias(tx - .04, 23.96, tx + 2.04, 26.04, 3.45, n=3, l=.36, alt=.32); F.painel(JANELA, tx + .45, tx + 1.55, 26, 1.7, 2.75); V.seteira(F, tx + 1, 26, .65)
    F.painel(PORTA, 23.7, 25.3, 25.6, 0, 2.05); V.bloco3(F, 3, 23.6, 25.4, 25.6, 26, 0, .1); F.tampo(formas.G, 19, 26, 30, 26.22, .07, uv=(0, 256, 0, 52)); F.tampo(formas.G, 21, 25.6, 28, 26, .05, uv=(0, 1792, 60, 160))
    for wx in (21.75, 22.95, 26.05, 27.25): F.painel(JANELA, wx - .5, wx + .5, 25.6, .75, 1.85)
    tij = [(4, 4), (250, 4), (250, 250), (4, 250)]
    for cx, cz, h in ((20.6, 23.3, 5.0), (22.2, 23.0, 5.3), (23.6, 23.3, 5.0), (25.4, 23.3, 5.0), (26.8, 23.0, 5.3), (28.4, 23.3, 5.0)): V.torno(F, cx, cz, [(.27, 2.9), (.25, h - .42), (.33, h - .38), (.33, h - .18), (.25, h - .14), (.25, h)], formas.TELHA, 8, tij, V.LAJE); V.disco(F, cx, cz, .16, h + .03, V.DEN)
    V.sombra(F, 19, 21, 30, 26.1, .3, .9)
def igreja_v(F):
    """Igreja da Oliveira: portal em arco, janelao gotico, torre sineira com sino e coruchéu."""
    V = volume; G_ = formas.G; F.sul(G_, 23, 28, 39, 0, 2.6); F.lado(G_, 28, 35, 39, 0, 2.6, True); F.lado(G_, 23, 35, 37, 0, 2.6, False); F.telhado_ns(23, 35, 28, 39, 2.6, 3.9); F.sul(G_, 22.3, 23.02, 38.6, 0, 2.6); F.lado(G_, 23, 38.6, 39, 0, 2.6, False)
    F.caixa(21, 37, 23, 39, 4.6); F.plano = True; F.caixa(21, 35, 23, 37, 1.4, leste=False); F.plano = False
    V.portal(F, V.VB, (1, 32, 31, 64), 24.6, 26.4, 39, 0, 2.15, .66, .14, .16); V.bloco3(F, 3, 24.6, 26.4, 39, 39.45, 0, .1)
    V.f(F, V.VA, [(24.95, 3.35, 39.03), (26.05, 3.35, 39.03), (26.05, 2.3, 39.03), (24.95, 2.3, 39.03)], [(2, 514), (510, 514), (510, 1022), (2, 1022)], V.LUZ, (0, 0, 1)); V.anel(F, 25.5, 2.825, .5, .48, .11, 39, .12, 0, 360, 10)
    for a in (23.02, 27.76): V.bloco3(F, 3, a, a + .22, 39, 39.14, 0, 2.2)
    V.portal(F, V.VA, (40, 7, 56, 9), 21.45, 22.55, 39, 3.1, 4.3, .5, .11, .1, arco=True); V.sino(F, 22, 39.06, 3.4, .24, .48); V.seteira(F, 22, 39, 1.6)
    for h_ in (2.72, 4.3): V.moldura(F, 21.4, 22.6, 39, h_, h_ + .2, .1)
    F.ameias(20.96, 36.96, 23.04, 39.04, 4.6, n=2, l=.42, alt=.32); F.piramide(21.5, 37.5, 22.5, 38.5, 4.6, 5.7, mat=formas.TELHA); F.tampo(G_, 21, 39, 28, 39.22, .07, uv=(0, 256, 0, 52)); F.caixa(25.42, 38.8, 25.58, 38.96, .62, base=4.0); F.caixa(25.22, 38.8, 25.78, 38.96, .13, base=4.3)
    V.sombra(F, 21, 35, 28, 39.1, .28, .9)
def edificios(yo):
    """Os predios ficam encostados ao lado sul da sua pegada: as linhas de tras sao a zona que o telhado tapa (0,625 linhas por mosaico de altura)."""
    if volume.LIGA: return edificios_v(yo)
    F = formas.Forma(yo)
    for (a0, b0, a1, b1, h, base) in CAIXAS:      # soco de granito escuro ao pe de muros e torres (faz de sombra na base)
        if base == 0 and yo <= b0 < yo + 32: F.tampo(formas.G, a0 - .04, b1, a1 + .04, b1 + .2, .07, uv=(0, 256, 0, 52))
    if (os.environ.get('BORDAS', '1') != '0'):
        for (a0, b0, a1, b1, h, base) in CAIXAS:
            F.plano = h < HT                                              # panos de muralha: ficam a direito, so as torres boleiam
            if yo <= b0 < yo + 32: F.caixa(a0, b0, a1, b1, h, base)
    F.plano = False
    if (os.environ.get('BORDAS', '1') != '0') and yo == 0: F.tampo(formas.G, x0, y1 - 2.2, x1, y1, .03)      # pedra por baixo do castelo: entre as torres redondas via-se erva
    for n, tipo in ((11, 'ns'), (12, 'ew'), (16, 'ns')):          # casas de granito e telha, no desenho da capela de que o dono gostou
        p = pr[n]; x, y = p['x'], p['y']
        if not (yo <= y < yo + 32): continue
        F.casa(x, y, tipo)
        if n == 12: F.caixa_de(PORTA, F.MADEIRA, x + 3.35, y + 4.2, x + 4.65, y + 4.4, .12, base=.44)      # peitoril de madeira na casa do velho das quinas
    for (a0, b0) in FLOREIRAS:
        if yo <= b0 < yo + 32: F.floreira(a0, b0)
    for (a0, b0, a1, b1) in CANTEIROS:            # canteiros de granito com buxo, onde antes havia vinha
        if yo <= b0 < yo + 32: F.caixa(a0 + .08, b0 + .12, a1 - .08, b1 - .08, .34); F.caixa_de(formas.TIJOLO, (0, 256, 0, 92), a0 + .24, b0 + .28, a1 - .24, b1 - .24, .3, base=.34)
    for (a0, b0) in BANCOS:                       # bancos corridos de granito
        if yo <= b0 < yo + 32: F.caixa(a0 + .2, b0 + .4, a0 + .45, b0 + .8, .34); F.caixa(a0 + 1.55, b0 + .4, a0 + 1.8, b0 + .8, .34); F.caixa(a0 + .08, b0 + .32, a0 + 1.92, b0 + .86, .14, base=.34)
    if yo == 0:
        F.estatua(12, 20)
        for cx in (13, 18): F.caixa(cx - .08, 29.92, cx + 1.08, 31.08, 2.8); F.ameias(cx - .08, 29.92, cx + 1.08, 31.08, 2.8, n=2, l=.4, alt=.3)      # cunhais da porta da muralha norte
    else:
        F.padrao(24, 42); F.chafariz(10, 54); F.oliveira(18, 40, 3); F.tanques(20, 57, 27, 59)
        for (x, z, l) in ((18, 40, 3),):                # caldeira de granito a volta da oliveira
            for (a0, b0, a1, b1) in ((x - .02, z - .02, x + l + .02, z + .22), (x - .02, z + l - .2, x + l + .02, z + l + .02), (x - .02, z + .22, x + .2, z + l - .2), (x + l - .2, z + .22, x + l + .02, z + l - .2)): F.caixa(a0, b0, a1, b1, .3)
        pass      # vedacao das arvores de cima as de baixo: o que esta fechado ve-se fechado
        F.caixa(10.45, 51, 11.02, 52, 2.0)                    # a muralha encosta ao Centro
        for cx in (14, 17): F.caixa(cx - .08, 50.92, cx + 1.08, 52.08, 2.8); F.ameias(cx - .08, 50.92, cx + 1.08, 52.08, 2.8, n=2, l=.4, alt=.3)      # cunhais da porta da vila (Toural)
        for lx in (11, 12, 13, 18, 19): F.sul(formas.TIJOLO, lx, lx + 1, 52.07, .65, 1.6, uv=(0, 256, 128, 256))                                      # faixa com a inscricao na face da muralha
        for cx in (14, 17): F.caixa(cx + .15, 63.15, cx + .85, 63.85, 1.1); F.piramide(cx + .15, 63.15, cx + .85, 63.85, 1.1, 1.5)                   # marcos de granito da porta sul
        F.tampo(formas.G, 21, 39, 28, 39.22, .07, uv=(0, 256, 0, 52))                                                                                # soco da igreja
    if yo == 0:
        # castelo: portao de madeira recuado na passagem, e ameias nas torres e na torre de menagem
        F.sul(PORTA, pg + .1, pg + 1, y1 + .06, 0, 2.6, uv=(56, 184, 40, 216)); F.sul(PORTA, pg + 1, pg + 1.9, y1 + .06, 0, 2.6, uv=(184, 56, 40, 216))      # duas folhas juntas, sem pilar ao meio
        for k, (tx, ty) in enumerate(TORRES): F.ameias(tx, ty, tx + 2, ty + 2, alt_torre(k))
        F.ameias(x0 + 5, y0 + 2, x0 + 9, y0 + 6, HK, n=3)
        # Capela de Sao Miguel (pegada x4-7, y18-22): nave pequena com empena virada a sul
        F.caixa(4, 20, 9, 23, 2.3, topo=False); F.telhado_ns(4, 20, 9, 23, 2.3, 3.3); F.painel(PORTA, 5.8, 7.2, 23, 0, 1.95)
        F.painel(JANELA, 6.2, 6.8, 23, 2.12, 2.67); F.caixa(6.42, 22.8, 6.58, 22.96, .62, base=3.3); F.caixa(6.22, 22.8, 6.78, 22.96, .13, base=3.6)      # fresta e cruz de pedra na empena
        F.tampo(formas.G, 4, 23, 9, 23.22, .07, uv=(0, 256, 0, 52)); F.tampo(formas.G, 19, 26, 30, 26.22, .07, uv=(0, 256, 0, 52))                         # socos da capela e do Paco
        # Paco dos Duques (pegada x19-28, y18-25): corpo com telhado de duas aguas, dois torreoes a frente e chamines altas de tijolo
        F.caixa(19.2, 21, 29.8, 25.6, 2.2, topo=False); F.telhado_ew(19.2, 21, 29.8, 25.6, 2.2, 3.5)
        for tx in (19, 28): F.caixa(tx, 24, tx + 2, 26, 3.2 if os.environ.get('BORDAS', '1') == '0' else 3.45); F.painel(JANELA, tx + .5, tx + 1.5, 26, 1.7, 2.7)
        F.painel(PORTA, 23.8, 25.2, 25.6, 0, 2.05)
        for wx in (21.75, 22.95, 26.05, 27.25): F.painel(JANELA, wx - .5, wx + .5, 25.6, .8, 1.8)
        for cx in (20.6, 22.8, 26.2, 28.4): F.chamine(cx, 23.3, 3.0, 4.9)
    else:
        # Igreja da Oliveira (pegada x21-26, y32-38): nave com empena a sul, torre sineira a esquerda e corpo lateral baixo
        F.sul(formas.G, 23, 28, 39, 0, 2.6); F.lado(formas.G, 28, 35, 39, 0, 2.6, True); F.lado(formas.G, 23, 35, 37, 0, 2.6, False)
        F.telhado_ns(23, 35, 28, 39, 2.6, 3.9)
        if (os.environ.get('BORDAS', '1') != '0'): F.sul(formas.G, 22.3, 23.02, 38.6, 0, 2.6); F.lado(formas.G, 23, 38.6, 39, 0, 2.6, False)      # fecha a fresta entre a torre redonda e a igreja
        F.caixa(21, 37, 23, 39, 4.6); F.caixa(21, 35, 23, 37, 1.4, leste=False)
        F.painel(PORTA, 24.75, 26.25, 39, 0, 2.15); F.painel(JANELA, 25.05, 25.95, 39, 2.35, 3.25); F.painel(JANELA, 21.5, 22.5, 39, 3.3, 4.3)
        F.ameias(21, 37, 23, 39, 4.6, n=2, l=.42, alt=.32); F.piramide(21.5, 37.5, 22.5, 38.5, 4.6, 5.6, mat=formas.TELHA)      # torre sineira: ameias nos cantos e coruchéu de telha
    return F.q
# muralha e pedestais
muros = sorted(set((o['x'], o['y']) for o in v['objetos'] if o['tipo'] == 'muro' and not (o['y'] == 30 and o['x'] < 4)) | {(11, 51), (14, 51), (17, 51)})
while muros:
    x, y = muros.pop(0); xb = x
    while (xb + 1, y) in muros: muros.remove((xb + 1, y)); xb += 1
    caixa(x, y, xb + 1, y + 1, 2.0); fechar(x, y, xb, y)
fechar(12, 19, 12, 20); fechar(24, 42, 25, 43); fechar(10, 54, 11, 55); fechar(18, 40, 20, 42)      # estatua (e a linha atras dela), padrao 2x2, chafariz 2x2, oliveira 3x3
for (x_, y_) in FLOREIRAS: fechar(x_, y_, x_, y_)
fechar(14, 63, 14, 63); fechar(17, 63, 17, 63)                                                      # marcos da porta sul
fechar(30, 52, 31, 55)      # atras da barreira da Penha nao se passa (nem pelo lado)
for (a0, b0, a1, b1, h, base) in CAIXAS: assert b0 // 32 == (b1 - 1) // 32, ('caixa a cavalo nos dois blocos', a0, b0, a1, b1)

# predios do HeartGold: grupos do mapa 5 (registos de predios + colisoes) deslocados para a porta nova
def porta_de(n): p = pr[n]; return p['x'] + p['px'], p['y'] + p['h'] - 1
GRUPOS = {   # nome: registos do mapa 5, retangulo de colisoes original (ou None = reserva da planta), porta original, numero na planta
    'centro': dict(regs=[4, 5], col=None, porta=(20, 7), n=13),
    'loja':   dict(regs=[2, 3], col=None, porta=(11, 7), n=14),
    'casa_a': dict(regs=[6, 7, 12], col=(2, 11, 6, 15), porta=(3, 15), n=11),      # casa + porta + caixa do correio
    'casa_b': dict(regs=[8, 9, 13], col=(13, 13, 17, 17), porta=(14, 17), n=12),
    'casa_c': dict(regs=[10, 11, 14], col=(21, 17, 25, 21), porta=(23, 21), n=16),
}
PRED = {0: b'', 1: b''}
for nome, gr in GRUPOS.items():
    nx, ny = porta_de(gr['n']); ox, oy = gr['porta']; dx, dy = nx - ox, ny - oy; gr['d'] = (dx, dy); b = ny // 32; p = pr[gr['n']]
    if gr['col'] is None or nome.startswith('casa'): fechar(p['x'], p['y'], p['x'] + p['w'] - 1, p['y'] + p['h'] - 1); perm[ny][nx] = po5(ox, oy)
    else:
        c0, r0, c1, r1 = gr['col']
        for y in range(r0, r1 + 1):
            for x in range(c0, c1 + 1):
                val = po5(x, y)
                if val & 0x8000 or (val & 0xFF) in (0x69, 0x6d, 0x65):
                    assert T[y + dy][x + dx] in ('erva',), ('casa em cima de', T[y + dy][x + dx], nome, x + dx, y + dy); perm[y + dy][x + dx] = val
    for k in gr['regs']:
        if struct.unpack_from('<I', reg5(k), 0)[0] in (37, 38, 52): continue      # casas proprias (o dono gostou do granito com telha): das casas do HeartGold fica so a porta, que abre e leva ao interior
        PRED[b] += G.predio_bytes(reg5(k), dx, dy - 32 * b)
PLACA_CIDADE = (17, 61)
TABULETAS = {7: [PLACA_CIDADE], 12: [(8, 15)], 13: [(25, 26)], 14: [(3, 52)], 15: [(19, 57)], 24: [(28, 52)], 27: [(23, 16)]}      # guiao: mosaicos com tabuleta de madeira
INSCRICOES = {6: [(11, 51), (12, 51), (13, 51), (18, 51), (19, 51)], 16: [(12, 20)], 17: [(24, 43), (25, 43)], 18: [(18, 42), (19, 42), (20, 42), (18, 41), (20, 41), (18, 40), (19, 40), (20, 40)], 19: [(25, 38)], 20: [(6, 22)],
              25: [(24, 25)], 23: [(15, 13), (16, 13)], 26: [(10, 55), (11, 55), (10, 54), (11, 54)]}                                    # guiao: mosaicos fechados que se leem ao encostar
for lst in TABULETAS.values():
    for (sx, sy) in lst: b = sy // 32; PRED[b] += G.predio_bytes(reg5(0), sx - 10, (sy - 32 * b) - 12); perm[sy][sx] = 0x8000

for y in range(H):
    for x in range(W):
        if perm[y][x]: continue
        perm[y][x] = {'alta': 0x0002, 'agua': 0x0015, 'vinha': 0x8000, 'tanque': 0x8000}.get(T[y][x], 0)
for bx, by in ARV:
    for i in (0, 1):
        for j in (0, 1): perm[by + j][bx + i] = 0x8000; T[by + j][bx + i] = 'arvore'

# chao limpo que ficava fechado pela pegada dos predios e das vinhas (encontrado com ferramentas/fechados.py)
for x, y in [(x, 18) for x in range(19, 30)] + [(21, 32), (22, 32), (26, 32), (27, 32), (13, 36), (13, 37), (25, 49), (25, 50), (25, 51)]: perm[y][x] = 0

# topo da Rota 1: as colunas 0 e 31 ficavam sem arvore (a mata tem largura impar) e viam-se de Guimaraes. Arvores a meio passo, um pouco a frente das vizinhas para nao lutarem com elas.
REMATE = [(bx, by) for bx in (0, 30) for by in range(0, 12, 2)]
CIDADE = T
def gerar_bloco(T, perm, ARV, CAIXAS, yo, pred, Wt=32, extra=None, alta=None, sem=(), relevo=None, alturas=None, molde=None, sem_borda=(), claro=(), forro_rua=False, fora=None):
    """gera o ficheiro de mapa do bloco cujas linhas da planta sao yo..yo+31."""
    Hh = len(T); cidade = T is CIDADE; cel = lambda t: [(x, y) for y in range(Hh) for x in range(Wt) if T[y][x] == t]
    loc = lambda cs: [(x, y - yo) for x, y in cs if yo <= y < yo + 32]
    rua = set((x, y - yo) for x, y in cel('calcada'))
    viz_rua = set((x, y - yo) for x in (-1, Wt) for y in range(Hh) if fora(x, y) == 'calcada') if fora else set()      # a rua do bloco do lado: rebordo tambem na costura
    borda, usados, sem = G.rebordos(rua | viz_rua, [q for q in loc(cel('erva')) if q not in sem_borda])
    assert not sem, ('rebordos sem peca', sem)
    copas, chao_arv = arvores(loc(ARV)); agua = loc(cel('agua'))
    if Hh == 128 and yo == 0 and min(a[0] for a in ARV if a[1] == 0) == 1:
        copas = copas + [(n, [(v[0], v[1], v[2] + 256) + tuple(v[3:]) for v in q]) for n, q in arvores(REMATE)[0]]
    erva = [c for c in loc(cel('erva')) if c not in usados]
    topos, lados = [], []
    for (a0, b0, a1, b1, h, base) in CAIXAS:
        if not (yo <= b0 < yo + 32): continue
        topos += G.tampo(a0, b0 - yo, a1, b1 - yo, h, base); lados += G.faces(a0, b0 - yo, a1, b1 - yo, h, base)
    mat = {'grass01': chao(erva + loc(cel('alta')) + loc(cel('tanque'))), 'road01': chao([q for q in loc(cel('calcada')) if q not in G.SEM_RUA]), 'road01_r': borda, 'cliff01': chao(loc(cel('terra'))),
           'sea_un': chao(agua, y=448), 'sea_on': chao(agua, y=512), 'pond_line': G.margens(agua, W=32, x_off=0),
           'tree01_re': copas, 'tree01_un': chao_arv, 'wall01_d': topos, 'wall01_g': lados}
    franja, D16 = [], 1 / 16
    UVF = {(0, -1): 'NW NE SE SW', (1, 0): 'NE SE SW NW', (0, 1): 'SE SW NW NE', (-1, 0): 'SW NW NE SE'}      # para que lado fica a terra -> ordem dos cantos na textura
    for y in range(yo, yo + 32):
        for x in range(Wt):
            if T[y][x] not in ('erva', 'alta', 'arvore', 'vinha'): continue
            k = 0
            for (dx, dy), ordem in UVF.items():
                nx, ny = x + dx, y + dy
                if not (0 <= ny < Hh) or (T[ny][nx] if 0 <= nx < Wt else fora(nx, ny) if fora else None) != 'terra': continue
                ax, ay = x + dx * D16, y - yo + dy * D16      # a franja entra 1 texel pela terra dentro: como esta levantada, a direito deixava ver um fio de erva
                cant = {'NW': (ax, ay), 'NE': (ax + 1, ay), 'SE': (ax + 1, ay + 1), 'SW': (ax, ay + 1)}; uvs = [(0, 0), (256, 0), (256, 244), (0, 244)]
                vs = [(int(G.mx(cant[c][0])), 1024 + 56 + 16 * k, int(G.mx(cant[c][1])), u, w) for c, (u, w) in zip(ordem.split(), uvs)]
                franja.append((G.N_CIMA, G.orientar(vs, (0, 1, 0)))); k += 1
    mat['road01_sub'] = franja
    # lancil de granito onde a calcada toca na terra batida (e na saida sul, onde a Rota 1 continua em terra)
    def viz(x, y):
        if cidade and (y == 64 and x in (15, 16) or x == -1 and y in (53, 54)): return 'terra'
        return T[y][x] if 0 <= x < Wt and 0 <= y < Hh else None
    lancil = []
    for y in range(yo, yo + 32):
        for x in range(Wt):
            if T[y][x] != 'calcada': continue
            for (dx, dy) in ((0, -1), (0, 1), (-1, 0), (1, 0)):
                if viz(x + dx, y + dy) != 'terra': continue
                a0, b0, a1, b1 = x, y - yo, x + 1, y - yo + 1
                if dy == -1: b1 = b0 + .2
                elif dy == 1: b0 = b1 - .2
                elif dx == -1: a1 = a0 + .2
                else: a0 = a1 - .2
                vs = [(int(G.mx(a0)), 1088, int(G.mx(b0)), 0, 0), (int(G.mx(a1)), 1088, int(G.mx(b0)), 256 if dy else 52, 0), (int(G.mx(a1)), 1088, int(G.mx(b1)), 256 if dy else 52, 52 if dy else 256), (int(G.mx(a0)), 1088, int(G.mx(b1)), 0, 52 if dy else 256)]
                lancil.append((G.N_CIMA, G.orientar(vs, (0, 1, 0))))
    mat['wall01_d'] = mat.get('wall01_d', []) + lancil
    mat['slope'] = [(G.N_CIMA, [(G.mx(x), 1024, G.mx(y + 1), (x % 2) * 256, (y % 2) * 256 + 256), (G.mx(x + 1), 1024, G.mx(y + 1), (x % 2) * 256 + 256, (y % 2) * 256 + 256),
                                (G.mx(x + 1), 1024, G.mx(y), (x % 2) * 256 + 256, (y % 2) * 256), (G.mx(x), 1024, G.mx(y), (x % 2) * 256, (y % 2) * 256)]) for (x, y) in loc(cel('vinha'))]
    # forro por baixo de tudo (menos da agua, que fica mais funda), do material do chao de cima: as frinchas entre pecas deixam de se ver
    forro = {}
    for y in range(32):
        for x in range(Wt):
            t = T[y + yo][x]
            if t != 'agua': forro.setdefault({'calcada': 'road01', 'terra': 'cliff01', 'penhasco': 'cliff01'}.get(t, 'grass01'), []).append((x, y))
    for c, cs in forro.items(): mat[c] = mat.get(c, []) + chao(cs, y=G.FUNDO)      # o mesmo material e o mesmo desenho do chao de cima, bem mais abaixo
    if forro_rua:                                      # a calcada estende-se um pouco por baixo do rebordo: nas juntas ve-se pedra e nao relva
        for (x0, y0, x1, y1) in G.retangulos(loc(cel('calcada'))):
            for ya in range(y0, y1, 6):
                for xa in range(x0, x1, 6):
                    a0, b0, a1, b1 = xa - .18, ya - .18, min(xa + 6, x1) + .18, min(ya + 6, y1) + .18; a0, a1 = max(a0, 0), min(a1, 32); q4 = [(a0, b1), (a1, b1), (a1, b0), (a0, b0)]
                    mat['road01'] = mat.get('road01', []) + [(G.N_CIMA, [(int(G.mx(u)), G.FUNDO + 80, int(G.mx(w)), int((u - xa) * 256) + 256 * (xa % 2), int((w - ya) * 256) + 256 * (ya % 2)) for u, w in q4])]
    ra = alta if alta is not None else set(cel('alta'))
    for k, qs in G.erva_alta(set((x, y - yo) for (x, y) in ra), lambda x, y: 0 <= x < Wt and 0 <= y + yo < Hh and T[y + yo][x] in ('agua', 'arvore')).items(): mat[k] = mat.get(k, []) + qs
    # dentro da mata, o chao entre as copas passa a folhagem escura (viam-se pintas de erva clara)
    arv = set((x, y) for y in range(Hh) for x in range(Wt) if T[y][x] == 'arvore'); fora = lambda x, y: not (0 <= x < Wt and 0 <= y < Hh)
    def arv_a_sul(x, y):
        if Hh in (64, 96) and y == Hh and not cidade: return True
        if cidade and y == 64: return x in ROTA_TOPO_ARV     # a sul de Guimaraes, as arvores do topo da Rota 1
        if Hh == 32 and y >= 32: return True
        return (x, y) in arv
    # chao escuro so na linha sul de cada arvore que tem OUTRA arvore logo a sul: fica tapado pela copa da fila da frente (nao sai pela orla) e fecha os furos entre copas
    tapa = lambda x, y: all(not (0 <= k < Wt) or arv_a_sul(k, y) for k in (x - 1, x, x + 1))      # a copa da fila de baixo so tapa a coluna toda se tiver vizinhas dos dois lados
    dentro = [(x, y - yo) for (bx, by) in ARV for x in (bx, bx + 1) if tapa(x, by + 2) for y in (by, by + 1) if yo <= y < yo + 32]      # chao escuro (tom do contorno das copas) debaixo de cada arvore que tem outra arvore a sul; a fila da frente fica com o chao normal
    escuro = []
    MODO = os.environ.get('MATA_ORLA', 'b')          # a = chao escuro em toda a largura; b = sem a coluna de fora nas arvores da orla; c = coluna de fora recortada
    e_arv2 = lambda x, y: not (0 <= x < Wt) or (x, y + yo) in arv
    orla = [(x, y) for (x, y) in dentro if not e_arv2(x - 1, y) or not e_arv2(x + 1, y)]
    if cidade: orla = [(x, y) for (x, y) in orla if not (52 <= y + yo <= 57 and x >= 30)]      # atras das vedacoes o chao escuro fica: a vedacao tapa a borda
    if MODO in ('b', 'c'): dentro = [c for c in dentro if c not in orla]
    if MODO == 'b' and len(arv) == Wt * Hh: dentro = [c for c in dentro if c not in MATA_SEM]      # bloco de mata vizinho: as duas colunas encostadas a cidade tambem ficam sem chao escuro (a cidade pode ter erva ao lado)
    if MODO == 'c':
        for (x, y) in orla:
            oeste = not e_arv2(x - 1, y)                 # a relva fica a oeste: o chao escuro encosta ao lado leste do mosaico
            for k, larg in enumerate((.3, .62)):
                larg = larg if (y + k) % 2 == 0 else .85 - larg
                x0, x1 = (x + 1 - larg, x + 1) if oeste else (x, x + larg); z0, z1 = y + k * .5, y + k * .5 + .5
                escuro.append((G.N_CIMA, G.orientar([(int(G.mx(x0)), 1030, int(G.mx(z0)), 316, 700), (int(G.mx(x1)), 1030, int(G.mx(z0)), 356, 700), (int(G.mx(x1)), 1030, int(G.mx(z1)), 356, 740), (int(G.mx(x0)), 1030, int(G.mx(z1)), 316, 740)], (0, 1, 0))))
    dentro = [c for c in dentro if c not in sem and c not in claro]
    dentro_tudo = frozenset(dentro)
    if Hh == 128 and yo == 0 and min(a[0] for a in ARV if a[1] == 0) == 1: dentro += [(x, y) for x in (0, 31) for y in range(11)]
    for y in range(32):
        xs = sorted(x for (x, yy) in dentro if yy == y)
        while xs:
            x = xs.pop(0); x1 = x + 1
            while xs and xs[0] == x1: xs.pop(0); x1 += 1
            escuro.append((G.N_CIMA, G.orientar([(G.mx(x), 1024, G.mx(y), 316, 700), (G.mx(x1), 1024, G.mx(y), 356, 700), (G.mx(x1), 1024, G.mx(y + 1), 356, 740), (G.mx(x), 1024, G.mx(y + 1), 316, 740)], (0, 1, 0))))
    mat['tree01_re'] = mat.get('tree01_re', []) + escuro
    pe = lambda impar: chao([(bx + i, by + j - yo) for (bx, by) in ARV if yo <= by < yo + 32 and bx % 2 == impar for i in (0, 1) for j in (0, 1) if (bx + i, by + j - yo) not in dentro_tudo], partir=6)
    mat['tree01_un'] = pe(0) + [(n, [(v[0], v[1], v[2], v[3] + 256) + tuple(v[4:]) for v in q]) for n, q in pe(1)]      # arvores em colunas impares: o tronco desenhado no chao anda um mosaico com elas
    if relevo: mat = relevo(mat)
    pred = pred + volume.tira_registos(extra)
    for k, qs in (extra or {}).items(): mat[k] = mat.get(k, []) + qs
    modelo, info = G.novo_modelo(molde or E.molde_mdl, mat)
    pb = b''.join(struct.pack('<H', perm[y][x]) for y in range(yo, yo + 32) for x in range(Wt))
    return G.ficheiro_mapa(MODELO_BASE, pb, pred, modelo, alturas or G.alturas_planas(16.0)), info

guim_norte, i_n = gerar_bloco(T, perm, ARV, [] if (os.environ.get('BORDAS', '1') != '0') else CAIXAS, 0, PRED[0], extra=edificios(0), forro_rua=True)
guim_sul, i_s = gerar_bloco(T, perm, ARV, [] if (os.environ.get('BORDAS', '1') != '0') else CAIXAS, 32, PRED[1], extra=edificios(32), forro_rua=True)

# ---------- Rota 1: 8 blocos (2 colunas x 4 linhas), ver rota1_jogo.py ----------
for bx, by in RTARV:
    for i in (0, 1):
        for j in (0, 1): RT[by + j][bx + i] = 'arvore'
ROTA = {}
for c in (0, 1):
    Tc = [r[32 * c:32 * c + 32] for r in RT]; pc = [r[32 * c:32 * c + 32] for r in rtperm]; ac = [(bx - 32 * c, by) for (bx, by) in RTARV if 32 * c <= bx < 32 * c + 32]
    for r in range(4): ROTA[(c, r)], i_r = gerar_bloco(Tc, pc, ac, [], 32 * r, ROTA_PRED.get((c, r), b''), extra=R1.formas_do_bloco(c, r), alta=set((x - 32 * c, y) for y in range(RH) for x in range(32 * c - 1, 32 * c + 33) if 0 <= x < RW and RT[y][x] == 'alta'))
rota1 = ROTA[(0, 0)]                              # o lugar 678 (rota antiga, de um bloco) deixou de ser usado; fica preenchido para nao mudar os numeros seguintes
# ---------- Rota 2: 4 blocos (2 x 2), ver rota2_jogo.py ----------
import rota2_jogo as R2
R2T, r2perm, R2ARV, R2PRED = R2.preparar(mapas); ROTA2 = {}
for bx, by in R2ARV:
    for i in (0, 1):
        for j in (0, 1): R2T[by + j][bx + i] = 'arvore'
def junto_da_cidade(y0): return set((x, y) for y in range(32) for x in (30, 31) if T[y0 + y][0] != 'arvore' and (y0 + y + 1 >= H or T[y0 + y + 1][0] != 'arvore'))
for c in (0, 1):
    Tc = [r[32 * c:32 * c + 32] for r in R2T]; pc = [r[32 * c:32 * c + 32] for r in r2perm]; ac = [(bx - 32 * c, by) for (bx, by) in R2ARV if 32 * c <= bx < 32 * c + 32]
    for r in (0, 1): ROTA2[(c, r)], i_2 = gerar_bloco(Tc, pc, ac, [], 32 * r, R2PRED.get((c, r), b''), extra=R2.formas_do_bloco(c, r), alta=set((x - 32 * c, y) for y in range(64) for x in range(32 * c - 1, 32 * c + 33) if 0 <= x < 64 and R2T[y][x] == 'alta'), sem=junto_da_cidade(32 * r) if c else ()); print('rota 2', (c, r), i_2)
# ---------- Braga: 9 blocos (3 x 3), ver braga_jogo.py ----------
import braga_jogo as BR, braga_tex
volume.ZONA[0] = 'braga'
G.SEM_MARGEM.clear()                                                                         # a excecao do cais de Entre-os-Rios e em coordenadas do bloco: apagava a margem do rio Este
MATA_SEM = set()
BRT, brperm, BRARV, BRPRED = BR.preparar(mapas); BRAGA = {}; MOLDE_BRAGA = braga_tex.molde(E.molde_mdl); ORDEM_BRAGA = [(c, r) for r in range(3) for c in range(3)]
for bx, by in BRARV:
    for i in (0, 1):
        for j in (0, 1): BRT[by + j][bx + i] = 'arvore'
for (c, r) in ORDEM_BRAGA:
    Tc = [q[32 * c:32 * c + 32] for q in BRT]; pc = [q[32 * c:32 * c + 32] for q in brperm]; ac = [(bx - 32 * c, by) for (bx, by) in BRARV if 32 * c <= bx < 32 * c + 32]
    BRAGA[(c, r)], i_b = gerar_bloco(Tc, pc, ac, [], 32 * r, BRPRED.get((c, r), b''), extra=BR.formas_do_bloco(c, r), alta=set(), relevo=(lambda m: BR.relevar(m, 64, 0)) if (c, r) == (2, 0) else None, alturas=BR.alturas(c, r), molde=MOLDE_BRAGA,
                                     sem_borda=set((x - 32 * c, y - 32 * r) for (x, y) in BR.SEM_BORDA), claro=set((x - 32 * c, y - 32 * r) for (x, y) in BR.CLARO), forro_rua=True); print('braga', (c, r), i_b); assert i_b["bytes"] < 61440 + 9000 * bool(os.environ.get("MEDE")), 'modelo grande demais para o jogo'
# mata vizinha dos dois lados: as estradas e o rio Este seguem por ela dentro
def mt_():
    M_ = [['arvore'] * 32 for _ in range(96)]
    for y in range(96):
        for x in range(32):
            if y in (84, 85, 90, 91): M_[y][x] = 'erva'
            elif 86 <= y <= 89: M_[y][x] = 'agua'
    return M_
OESTE, LESTE = mt_(), mt_()
def estrada(M_, x0, x1, y):                                                                  # a estrada segue por entre a mata ate se perder de vista
    for x in range(x0, x1 + 1):
        for k in (-2, -1, 2, 3): M_[y + k][x] = 'erva'
        for k in (0, 1): M_[y + k][x] = 'calcada'
estrada(OESTE, 22, 31, 76); estrada(LESTE, 0, 9, 52)
for z in BR.MUROS_Z:
    for y in (z, z + 1): LESTE[y] = ['erva'] * 32                                            # ao pe dos muros da encosta nao ha arvores
def bloco_viz(M_, col, cols, y0):
    leste_n = col == 95 and y0 == 0; arv_ = [(bx, by) for by in range(0, 96, 2) for bx in range(0, 32, 2) if all(M_[by + j][bx + i] == 'arvore' for i in (0, 1) for j in (0, 1))]
    return gerar_bloco(M_, [[0x8000] * 32 for _ in range(96)], arv_, [], y0, b'', alta=set(), forro_rua=True, relevo=(lambda m: BR.relevar(m, 96, 0)) if leste_n else None, extra=BR.mata_leste() if leste_n else None,
                       claro=set((x, y) for y in BR.beira(BRT, col, y0) for x in cols) | (set((x, z - k) for x in range(32) for z in BR.MUROS_Z for k in (1, 2)) if leste_n else set()))[0]
VIZ_BRAGA = [bloco_viz(M_, col, cols, y0) for M_, col, cols in ((OESTE, 0, (30, 31)), (LESTE, 95, (0, 1))) for y0 in (0, 32, 64)]      # oeste e leste, de norte para sul
# ---------- Rota 3: 6 blocos (3 x 2) e 5 vizinhos, ver rota3_jogo.py ----------
import rota3_jogo as R3, rota3_tex, relevo
volume.ZONA[0] = 'rota3'
R3_NOVAS = {('slope', 'slope_pl'): (rota3_tex.rocha, rota3_tex.PAL_ROCHA, 0)}      # o metal das eolicas vai com os predios (volume.py)
def molde_r3():
    from nsbmd import Modelo
    m_ = Modelo(E.molde_mdl); d = bytearray(E.molde_mdl); o0, o = m_.mat_off[m_.mat_nomes.index('cliff01')], m_.mat_off[m_.mat_nomes.index('slope')]; d[o + 4:o + 44] = E.molde_mdl[o0 + 4:o0 + 44]; return bytes(d)
R3_MOLDE = molde_r3()
R3T, r3perm, R3ARV, R3PRED = R3.preparar(mapas); ROTA3 = {}
for bx, by in R3ARV:
    for i in (0, 1):
        for j in (0, 1): R3T[by + j + R3.OY][bx + i] = 'arvore'
for (c, r) in R3.BLOCOS + R3.VIZ:
    Tc = [q[32 * c:32 * c + 32] for q in R3T]; pc = [q[32 * c:32 * c + 32] for q in r3perm]; ac = [(bx - 32 * c, by + R3.OY) for (bx, by) in R3ARV if 32 * c <= bx < 32 * c + 32]; xo, yo = 32 * c, 32 * r
    G.SEM_MARGEM.clear(); G.SEM_MARGEM.update((x - xo, y - yo) for x in range(47, 51) for y in (17, 33))                 # a agua entra por baixo da queda: sem margem de terra
    G.SEM_MARGEM.update((x - xo, y - yo) for x in (46, 51) for y in (16, 18, 32, 34))
    ROTA3[(c, r)], i_3 = gerar_bloco(Tc, pc, ac, [], yo + R3.OY, R3PRED.get((c, r), b''), sem_borda=set((x, y) for x in range(5, 12) for y in (19, 20, 21, 22)) if (c, r) == (0, 1) else (), extra=R3.formas_do_bloco(c, r), relevo=lambda m: relevo.relevar(m, xo, yo, R3.nivel, R3.CORTES_X, R3.CORTES_Z), alturas=R3.alturas(c, r), molde=R3_MOLDE,
                                     alta=set((x - xo, y) for y in range(R3.EH) for x in range(xo - 1, xo + 33) if 0 <= x < R3.EW and R3T[y][x] == 'alta')); print('rota 3', (c, r), i_3); assert i_3['bytes'] < 61440, 'modelo grande demais para o jogo'
G.SEM_MARGEM.clear()
# ---------- Vila Real: 4 blocos (2 x 2) e 8 vizinhos, ver vreal_jogo.py ----------
import vreal_jogo as VR, vreal_tex
volume.ZONA[0] = 'vreal'; MOLDE_VR = braga_tex.molde(E.molde_mdl, ('sea_rock', 'bridge_b', 'bridge_c')); VRT, vrperm, VRARV, VRPRED, VREXT = VR.preparar(mapas); VREAL = {}
for bx, by in VRARV:
    for i in (0, 1):
        for j in (0, 1): VRT[by + j + VR.OY][bx + i] = 'arvore'
for (c, r) in VR.BLOCOS + VR.VIZ:
    Tc = [q[32 * c:32 * c + 32] for q in VRT]; pc = [q[32 * c:32 * c + 32] for q in vrperm]; ac = [(bx - 32 * c, by + VR.OY) for (bx, by) in VRARV if 32 * c <= bx < 32 * c + 32]; xo, yo = 32 * c, 32 * r
    G.SEM_MARGEM.clear(); G.SEM_MARGEM.update((x - xo, y - yo) for x in range(42, 48) for y in (13,)); G.SEM_MARGEM.update((x - xo, y - yo) for x in (41, 48) for y in (12, 14)); G.SEM_MARGEM.update((x - xo, y - yo) for x in (41, 48) for y in range(12, 64) if x == 48 or y < 36)      # a agua encosta as escarpas
    VREAL[(c, r)], i_v = gerar_bloco(Tc, pc, ac, [], yo + VR.OY, VRPRED.get((c, r), b''), extra=VR.formas_do_bloco(VRT, VREXT, c, r), relevo=lambda m: relevo.relevar(m, xo, yo, VR.nivel, VR.CORTES_X, VR.CORTES_Z), alturas=VR.alturas(c, r), molde=MOLDE_VR, forro_rua=True, fora=lambda x, y: VRT[y][x + xo] if 0 <= x + xo < VR.EW else None,
                                     alta=set((x - xo, y) for y in range(VR.EH) for x in range(xo - 1, xo + 33) if 0 <= x < VR.EW and VRT[y][x] == 'alta')); print('vila real', (c, r), i_v); assert i_v['bytes'] < 61440, 'modelo grande demais para o jogo'
G.SEM_MARGEM.clear()
# ---------- resto do Ato 1: uma zona por ficheiro, todas feitas pelo motor comum (zona_jogo.py); a lista esta em ato1.py ----------
import ato1
MOLDE_Z = braga_tex.molde(E.molde_mdl, ('sea_rock', 'bridge_b', 'bridge_c')); REAIS = {(z.CX + c, z.CY + r): z for md in ato1.MODULOS for z in md.ZONAS if z.VIZ for c, r in z.BLOCOS}; ATO = []      # ATO: (zona, bloco, ficheiro)
for q_ in ((R3.CX + c, R3.CY + r) for c, r in R3.BLOCOS): REAIS[q_] = None
for q_ in [(c, r) for c in (21, 22) for r in range(6, 14)]: REAIS[q_] = None      # Entre-os-Rios, Rota 1 e Guimaraes: as zonas do motor comum nao lhes tocam
for q_ in ((VR.CX + c, VR.CY + r) for c, r in VR.BLOCOS): REAIS[q_] = None
for q_ in ((BR.CX + c, BR.CY + r) for c in range(3) for r in range(3)): REAIS[q_] = None
VISTOS = set((R3.CX + c, R3.CY + r) for c, r in R3.VIZ) | set((VR.CX + c, VR.CY + r) for c, r in VR.VIZ); VISTOS -= set(REAIS)      # o que ja se via das zonas feitas antes fica
for md in ato1.MODULOS:
    for z in md.ZONAS:
        volume.ZONA[0] = z.nome; z.preparar(mapas); falta = lambda cx, cy, real, z=z: real or (cx - z.CX, cy - z.CY) in getattr(z.PV, 'REFAZ', ()) or ((cx, cy) not in REAIS and (cx, cy) not in VISTOS)
        for q_, m_ in z.blocos(gerar_bloco, MOLDE_Z, falta).items():
            ATO.append((z, q_, m_))
            if q_ not in z.BLOCOS: VISTOS.add((z.CX + q_[0], z.CY + q_[1]))
# mata nossa para os blocos vizinhos (a mata de enchimento do jogo deixava ver pintas de erva entre as copas)
MATA_SEM = set()
def bloco_de_mata(sem):
    """bloco so de arvores; 'sem' = mosaicos sem chao escuro (os que ficam encostados a erva da cidade, do outro lado da costura)."""
    global MATA_SEM
    MATA_SEM = sem
    return gerar_bloco([['arvore'] * 32 for _ in range(32)], [[0x8000] * 32 for _ in range(32)], [(bx, by) for by in range(0, 32, 2) for bx in range(0, 32, 2)], [], 0, b'')[0]
def encostados(col_cidade, cols_mata, y0):
    s = set()
    for y in range(32):
        if T[y0 + y][col_cidade] != 'arvore' and (y0 + y + 1 >= H or T[y0 + y + 1][col_cidade] != 'arvore'): s.update((x, y) for x in cols_mata)      # so onde a cidade tem erva nesta linha e na de baixo
    return s
MATAS = [bloco_de_mata(set()), bloco_de_mata(encostados(0, (30, 31), 0)), bloco_de_mata(encostados(0, (30, 31), 32)), bloco_de_mata(encostados(31, (0, 1), 0)), bloco_de_mata(encostados(31, (0, 1), 32))]      # norte; oeste (norte, sul); leste (norte, sul)

# ---------- matriz ----------
m0 = E.m0; mw, nl = E.mw, E.nl; p_cab = 5 + nl
AREA_ENTRE = max(z.AREA for md in ato1.MODULOS for z in md.ZONAS) + 1
ZONAS_PERTO = {'entre': 60, 'braga': BR.CAB, 'rota3': R3.CAB, 'vreal': VR.CAB, **{z.nome: z.CAB for md in ato1.MODULOS for z in md.ZONAS if z.VIZ}}      # zonas com o conjunto feito a medida do que se ve
N_R1 = len(mapas) + len(E.sul); N_GS, N_GN = N_R1 + 1, N_R1 + 2
CELS = {(21 + b_, 12): (E.FICHEIRO[b_], 60) for b_ in (0, 1)}      # Entre-os-Rios ja vem feita de entre_jogo.py
CENTRO_L, CENTRO_A = 20, 39; CENTRO = {}                # segundo mapa do jogo: do Centro para sul. O do Norte acaba na linha 16; nas nossas contas as linhas do Centro levam + 100
def cel_m(cx, cy, mapa, alt, cab):
    if cy >= 100: CELS[(cx, cy)] = (mapa, cab); CENTRO[(cx, cy - 100)] = (mapa, alt, cab); return
    CELS[(cx, cy)] = (mapa, cab); struct.pack_into('<H', m0, p_cab + 2 * (cy * mw + cx), cab); E.celula(cx, cy, mapa, alt)
cel_m(21, 7, N_GS, 0, 67); cel_m(21, 6, N_GN, 0, 67)
R3_CEL = N_GN + 33
for (cx, cy), k in {(20, 5): 0, (21, 5): 0, (22, 5): 0, (20, 6): 1, (20, 7): 2, (22, 6): 3, (22, 7): 4}.items(): cel_m(cx, cy, N_GN + 1 + k, 0, 0)       # a volta de Guimaraes: mata nossa
ORDEM_ROTA = [(c, r) for r in range(4) for c in (0, 1)]
for k, (c, r) in enumerate(ORDEM_ROTA): cel_m(21 + c, 8 + r, N_GN + 6 + k, 0, 33)                                                                        # Rota 1: cabecalho da antiga Rota 29
for cy in range(8, 12):
    for cx in (20, 23): cel_m(cx, cy, N_GN + 1, 0, 0)                                                                                                    # mata dos dois lados da rota

ORDEM_ROTA2 = [(c, r) for r in (0, 1) for c in (0, 1)]
for (cx, cy) in [(18, 6), (18, 7), (18, 8), (19, 8), (17, 6)] + [(x, 2) for x in range(17, 22)]: cel_m(cx, cy, N_GN + 1, 0, 0)                  # mata a volta da Rota 2 e de Braga
N_BR = N_GN + 18
for k, (c, r) in enumerate(ORDEM_BRAGA): cel_m(BR.CX + c, BR.CY + r, N_BR + k, 0, BR.CAB)
for k, (cx, cy) in enumerate([(17, 3), (17, 4), (17, 5), (21, 3), (21, 4), (21, 5)]): cel_m(cx, cy, N_BR + 9 + k, 0, 0)
for k, (c, r) in enumerate(R3.BLOCOS + R3.VIZ): cel_m(R3.CX + c, R3.CY + r, R3_CEL + k, 0, R3.CAB if (c, r) in R3.BLOCOS else 0)
for (cx, cy) in [(23, 5), (24, 5), (23, 6), (25, 2), (25, 3), (25, 4)]: cel_m(cx, cy, N_GN + 1, 0, 0)
VR_CEL = R3_CEL + len(R3.BLOCOS) + len(R3.VIZ)
for k, (c, r) in enumerate(VR.BLOCOS + VR.VIZ): cel_m(VR.CX + c, VR.CY + r, VR_CEL + k, 0, VR.CAB if (c, r) in VR.BLOCOS else 0)
ATO_CEL = VR_CEL + len(VR.BLOCOS) + len(VR.VIZ)
for k, (z, (c, r), _) in enumerate(ATO):
    if z.VIZ: cel_m(z.CX + c, z.CY + r, ATO_CEL + k, 0, getattr(z, 'CABS', {}).get((c, r), z.CAB) if (c, r) in z.BLOCOS else 0)
for k, (c, r) in enumerate(ORDEM_ROTA2): cel_m(R2.CX + c, R2.CY + r, N_GN + 14 + k, 0, R2.CAB_ROTA)
for cy in (12, 13):
    for cx in (20, 23):
        if (cx, cy) not in REAIS and (cx, cy) not in VISTOS: cel_m(cx, cy, N_GN + 1, 0, 0)      # mata dos dois lados de Entre-os-Rios (eram a Rota 29 e a Rota 27 antigas)

# ---------- eventos da cidade (ficheiro 64) nas posicoes novas ----------
ev = eventos[64]; q = 0; out = bytearray()
gl = lambda x, y: (GX + x, GY + y)
n = struct.unpack_from('<I', ev, q)[0]; q += 4; placas = [bytearray(ev[q + 20 * i:q + 20 * i + 20]) for i in range(n)]; q += 20 * n
molde_placa = bytes(placas[0]); antigas = placas[2:]          # as duas ultimas sao objetos escondidos do mapa antigo: ficam onde estavam
placas = []
for tab in (TABULETAS, INSCRICOES):
    for guiao, lst in tab.items():
        for (sx, sy) in lst:
            r = bytearray(molde_placa); struct.pack_into('<H', r, 0, guiao); struct.pack_into('<ii', r, 4, *gl(sx, sy)); placas.append(r)
placas += antigas
out += struct.pack('<I', len(placas)) + b''.join(placas)
n = struct.unpack_from('<I', ev, q)[0]; q += 4; pessoas = [bytearray(ev[q + 32 * i:q + 32 * i + 32]) for i in range(n)]; q += 32 * n
ONDE = {0: (2, 1), 4: (4, 1), 5: (6, 1),                       # o guia, o rival e o fotografo da cidade antiga ficam guardados debaixo das copas
        1: (6, 41), 2: (22, 43), 3: (22, 56)}                  # gente da Praca de Santiago e do Largo da Oliveira; pescador nos tanques, virado para a agua
for i, r in enumerate(pessoas): struct.pack_into('<HH', r, 24, *gl(*ONDE[i]))
for i in (1, 2, 3): struct.pack_into('<H', pessoas[i], 4, 15); struct.pack_into('<H', pessoas[i], 12, 1)      # parados, virados para sul (nao se atravessam no caminho)
def pessoa(ident, figura, guiao, x, y, virado):
    """clona a personagem 3 (parada, virada para um lado): virado 0 = norte, 1 = sul, 2 = oeste, 3 = leste."""
    r = bytearray(pessoas[3]); struct.pack_into('<3H', r, 0, ident, figura, 14 + virado); struct.pack_into('<H', r, 8, 0); struct.pack_into('<HH', r, 10, guiao, virado); struct.pack_into('<HH', r, 24, *gl(x, y)); return r
GUARDA = 34                                                    # figura do agente da autoridade (SPRITE_POLICEMAN)
pessoas += [pessoa(6, GUARDA, 21, 2, 55, 0), pessoa(7, GUARDA, 22, 29, 53, 2), pessoa(8, 17, 28, 20, 15, 1)]      # guardas das saidas para Braga e para a Penha; mestre do pau no campo de Sao Mamede
out += struct.pack('<I', len(pessoas)) + b''.join(pessoas)
n = struct.unpack_from('<I', ev, q)[0]; q += 4; portas = [bytearray(ev[q + 12 * i:q + 12 * i + 12]) for i in range(n)]; q += 12 * n
DEST = {69: 'centro', 68: 'loja', 70: 'casa_a', 71: 'casa_b', 72: 'casa_c'}
for r in portas: struct.pack_into('<HH', r, 0, *gl(*porta_de(GRUPOS[DEST[struct.unpack_from('<H', r, 4)[0]]]['n'])))
out += struct.pack('<I', n) + b''.join(portas)
n = struct.unpack_from('<I', ev, q)[0]; q += 4; gat = [bytearray(ev[q + 16 * i:q + 16 * i + 16]) for i in range(n)]; q += 16 * n
for r in gat: struct.pack_into('<4H', r, 2, GX, GY, 1, 1)      # cenas antigas da cidade: desligadas (num mosaico de mata, onde ninguem chega)
out += struct.pack('<I', n) + b''.join(gat); assert q == len(ev)

# ---------- pontos de regresso e de voo (tabela no programa do jogo) ----------
# zonas com mapa so delas (grutas): matriz propria
N_MATRIZES = len(E.matrizes); MATRIZ_DADOS = {}; MATRIZ_NOVA = {}
for z in [z for md in ato1.MODULOS for z in md.ZONAS if not z.VIZ]:
    d_ = {q_: ATO_CEL + k for k, (z2, q_, _) in enumerate(ATO) if z2 is z}; w_, h_ = z.W // 32, z.H // 32; MATRIZ_NOVA[z.nome] = N_MATRIZES + len(MATRIZ_DADOS); MATRIZ_DADOS[z.nome] = (w_, h_, [d_[(c, r)] for r in range(h_) for c in range(w_)])
MATRIZ_NOVA['centro'] = N_MATRIZES + len(MATRIZ_DADOS)
def regressos():
    p = BASE + 'arm9.bin'
    if not os.path.exists(ORIG + 'arm9.bin'): shutil.copy(p, ORIG + 'arm9.bin')
    d = bytearray(open(p, 'rb').read()); o = 0xf9e82
    casa = (E.X0G + 15, E.Y0G + 9); cx, cy = porta_de(13); centro = gl(cx, cy + 1)
    for k, (cab_in, cab_out, pos) in enumerate(((63, 60, casa), (69, 67, centro))):
        r = struct.unpack_from('<HBBHHHHHHH', d, o + 18 * k); assert r[0] == cab_in and r[3] == cab_out and r[6] == cab_out, r
        struct.pack_into('<HBBHHHHHHH', d, o + 18 * k, r[0], r[1], r[2], cab_out, pos[0], pos[1], cab_out, pos[0], pos[1], r[9])
    for (k, cab_in, cab_out, pos, *velho) in ((2, 158, 73, (BR.GX + 81, BR.GY + 70)), (3, 166, 74, (VR.GX + 2, VR.GY + 44)), *(md.REGRESSO for md in ato1.MODULOS if hasattr(md, 'REGRESSO'))):
        r = struct.unpack_from('<HBBHHHHHHH', d, o + 18 * k); assert r[0] in (cab_in, *velho) and r[3] == cab_out, r
        struct.pack_into('<HBBHHHHHHH', d, o + 18 * k, cab_in, r[1], r[2], cab_out, *pos, cab_out, *pos, r[9])
    d0 = open(ORIG + 'arm9.bin', 'rb').read()
    d[0xF6BE0:0xF6BE0 + 24 * 540] = d0[0xF6BE0:0xF6BE0 + 24 * 540]      # cabecalhos de origem: o ficheiro fica de uma montagem para a outra e guardava restos de numeros antigos
    R1.cabecalhos(d); R2.cabecalhos(d); BR.cabecalhos(d); R3.cabecalhos(d); VR.cabecalhos(d)
    for md in ato1.MODULOS: md.cabecalhos(d, MATRIZ_NOVA)
    d[0xF6BE0 + 24 * 60 + 1] = AREA_ENTRE
    CAMPO = int(os.environ.get('CAMPO', '0xD2000'), 0)                          # memoria do mapa (tabela em 0x020FC5D0; de origem 0xC4000; o Porto precisa de mais)
    for k_ in (0xFC5D0, 0xFC5D8, 0xFC5E0, 0xFC5E8, 0xFC5F8): struct.pack_into('<I', d, k_, CAMPO)
    if os.environ.get('SEM_VISTA'):
        for k_ in [30, 31, 32, 33, 35, 37, 74] + [k for md in ato1.MODULOS for z in md.ZONAS for k in {z.CAB, *getattr(z, 'CABS', {}).values()}]: d[0xF6BE0 + 24 * k_] = 255        # copia de teste: sem Pokemon selvagens
    assert d[0x2acb6:0x2acbe] in (bytes.fromhex('0f20814301200843'), bytes.fromhex('0f20814302200843')); d[0x2acba] = 2      # opcoes de origem: velocidade do texto 1 (media) -> 2 (rapida)
    open(p, 'wb').write(d); return casa, centro

if __name__ == '__main__':
    L = {'erva': '.', 'calcada': '#', 'terra': '-', 'alta': '"', 'agua': '~', 'arvore': 'T'}
    def ver(Tm, pm, titulo):
        print(titulo)
        for y, r in enumerate(Tm): print('%2d ' % y + ''.join(('D' if (pm[y][x] & 0xFF) in (0x69, 0x6d) else 'X') if pm[y][x] & 0x8000 and Tm[y][x] != 'arvore' else L.get(Tm[y][x], 'v') for x in range(32)))
    ver(T, perm, 'Guimaraes (X = fechado, D = porta)'); 
    print('blocos:', i_n, i_s, i_r, '| ficheiros', len(guim_norte), len(guim_sul), len(rota1), '| caixas', len(CAIXAS))
    if '--so-ver' not in sys.argv:
        mapas2 = list(mapas); mapas2[E.FICHEIRO[0]], mapas2[E.FICHEIRO[1]] = E.novos
        mapas2 += E.sul + [rota1, guim_sul, guim_norte] + MATAS + [ROTA[k] for k in ORDEM_ROTA] + [ROTA2[k] for k in ORDEM_ROTA2] + [BRAGA[k] for k in ORDEM_BRAGA] + VIZ_BRAGA + [ROTA3[k] for k in R3.BLOCOS + R3.VIZ]; assert len(mapas2) == N_GN + 33 + 11; mapas2 += [VREAL[k] for k in VR.BLOCOS + VR.VIZ]; assert len(mapas2) == ATO_CEL; mapas2 += [m_ for _, _, m_ in ATO]
        for md in ato1.MODULOS: md.dados()
        m_ = mapas2[621]; q_ = list(struct.unpack_from('<4I', m_, 0)); i_ = 16 + (4 + struct.unpack_from('<H', m_, 18)[0] if struct.unpack_from('<H', m_, 16)[0] == 0x1234 else 0)      # gruta das Fisgas: a sala original tinha um radio a meio
        pm_ = bytearray(m_[i_:i_ + q_[0]]); struct.pack_into('<H', pm_, 2 * (3 * 32 + 7), 0); mapas2[621] = struct.pack('<4I', q_[0], 0, q_[2], q_[3]) + m_[16:i_] + bytes(pm_) + m_[i_ + q_[0] + q_[1]:]
        eventos2 = list(eventos); eventos2[57] = bytes(E.out); eventos2[64] = bytes(out)
        for k, v_ in {**R1.eventos(ROTA_PLACAS), **R2.eventos(), **R3.eventos(), **BR.eventos(), **BR.interiores(eventos), **VR.eventos(), **VR.interiores(eventos), **{k: v for md in ato1.MODULOS for k, v in {**md.eventos(), **(md.interiores(eventos) if hasattr(md, 'interiores') else {})}.items()}}.items(): eventos2[k] = v_
        zer_ = lambda x, y: 0
        terras_ = {'entre': (672, 384, 60, 57, zer_), 'braga': (BR.GX, BR.GY, BR.CAB, 70, getattr(BR, 'nivel', zer_)), 'vreal': (VR.GX, VR.GY, VR.CAB, 71, lambda x, y: VR.nivel(x, y)), **{z.nome: (z.GX, z.GY + 3200 * (z.CY // 100), z.CAB, md.EV[z.CAB], z.nivel) for md in ato1.MODULOS for z in md.ZONAS if z.VIZ}}
        ato1.grottos_jogo.liga(terras_, CELS, mapas2, eventos2)
        ato1.missoes_jogo.liga({**terras_, 'guim': (GX, GY, 67, 64, zer_), 'rota2': (R2.GX, R2.GY, 34, 31, getattr(R2, 'nivel', zer_)), 'rota3': (R3.GX, R3.GY, R3.CAB, 32, getattr(R3, 'nivel', zer_))}, CELS, mapas2, eventos2)
        matrizes2 = list(E.matrizes)
        for cab_, cels_ in mapa_regiao.CELULAS.items():                       # terras do segundo mapa: o mapa da regiao procura-as nestas celulas livres do mapa principal
            for x_, y_ in cels_: struct.pack_into('<H', m0, 5 + m0[4] + 2 * (y_ * m0[0] + x_), cab_)
        matrizes2[0] = bytes(m0); assert len(matrizes2) == N_MATRIZES
        for nm_, (w_, h_, ms_) in MATRIZ_DADOS.items(): matrizes2.append(struct.pack('<5B', w_, h_, 0, 0, len(nm_)) + nm_.encode() + struct.pack('<%dH' % len(ms_), *ms_))
        cc_ = [CENTRO.get((x, y), (N_GN + 1, 0, 0)) for y in range(CENTRO_A) for x in range(CENTRO_L)]; assert len(matrizes2) == MATRIZ_NOVA['centro'] and len(cc_) <= 799
        matrizes2.append(struct.pack('<5B', CENTRO_L, CENTRO_A, 1, 1, 6) + b'centro' + struct.pack('<%dH' % len(cc_), *[q[2] for q in cc_]) + bytes(q[1] for q in cc_) + struct.pack('<%dH' % len(cc_), *[q[0] for q in cc_]))
        open(RAIZ + '0/6/5', 'wb').write(G.narc_escrever(E.MAPAS, mapas2)); open(RAIZ + '0/3/2', 'wb').write(G.narc_escrever(E.EVENTOS, eventos2)); open(RAIZ + '0/4/1', 'wb').write(G.narc_escrever(E.MATRIZES, matrizes2))
        # pacote de texturas de Braga (area 3): o mesmo que o das outras terras, ja com as cores de Portugal, mais as texturas proprias
        import entre_os_rios as EO, aplicar
        for q_ in ('0/4/2', '0/4/4'):
            if not os.path.exists(ORIG + q_.replace('/', '')): shutil.copy(RAIZ + q_, ORIG + q_.replace('/', ''))
        tx = open(ORIG + '044', 'rb').read(); tl = G.narc_ler(tx); [md.emblema(tl) for md in ato1.MODULOS if hasattr(md, 'emblema')]; pk = bytearray(tl[2]); aplicar.calcada_completa(pk, 0); EO.granito_e_terra(pk, 0); EO.telhas_e_pormenores(pk, 0); EO.remate_da_terra(pk, 0)
        tl[3] = braga_tex.pacote(pk); assert len(tl) == R3.AREA; tl.append(braga_tex.pacote(pk, R3_NOVAS, ())); assert len(tl) == VR.AREA; tl.append(braga_tex.pacote(pk, vreal_tex.novas(pk), ())); open(RAIZ + '0/4/4', 'wb').write(G.narc_escrever(tx, tl))
        ax = open(ORIG + '042', 'rb').read(); al = G.narc_ler(ax); al[3] = struct.pack('<4H', volume.CONJ['braga'] if volume.LIGA else 0, 3, 0, 257); assert len(al) == R3.AREA; al.append(struct.pack('<4H', volume.CONJ['rota3'] if volume.LIGA else 0, R3.AREA, 0, 257)); al.append(struct.pack('<4H', volume.CONJ['vreal'] if volume.LIGA else 0, VR.AREA, 0, 257)); open(RAIZ + '0/4/2', 'wb').write(G.narc_escrever(ax, al))
        # predios: a queda de agua do HeartGold (319) e os nossos edificios soltos (volume.py)
        def so_usadas(z, pacote):
            """cidades grandes: o pacote do chao fica so com as texturas que se usam (39 -> 13 KB). Ao entrar, o jogo tem de ter o pacote e os predios na memoria ao mesmo tempo."""
            if not getattr(z.PV, 'POUPA', False) or os.environ.get('SEMPOUPA'): return pacote
            import nsbmd, nsbtx_junta; a_, b_ = set('sea_on swave_p swave_un sea_rock sea_rock_m flower01 flower02'.split()), set('swave_p swave_un sea_rock sea_rock_m flower01 flower02'.split())      # as que o jogo anima (data/fldtanime.narc)
            for m_ in [m for y, q, m in ATO if y.nome in (z.nome, *z.PV.POUPA)] + MATAS: M_ = nsbmd.Modelo(m_[m_.find(b'BMD0'):]); a_ |= set(M_.tex.values()); b_ |= set(M_.pal.values())
            return nsbtx_junta.filtrar(pacote, a_, b_)
        for md in ato1.MODULOS:
            for z, novas_ in zip(md.ZONAS, md.TEXTURAS):
                assert len(tl) == z.AREA, (z.nome, len(tl)); tl.append(so_usadas(z, braga_tex.pacote(pk, novas_(pk), ()))); al.append(struct.pack('<4H', volume.CONJ[z.nome] if volume.LIGA else 0, z.AREA, 0, 257))
        assert len(al) == AREA_ENTRE; al.append(struct.pack('<4H', volume.CONJ['entre'] if volume.LIGA else 0, 2, 0, 257))      # Entre-os-Rios: as texturas de sempre, com um conjunto de predios so dela (ve as casas de passagem das Rotas 7 e 8)
        open(RAIZ + '0/4/4', 'wb').write(G.narc_escrever(tx, tl)); open(RAIZ + '0/4/2', 'wb').write(G.narc_escrever(ax, al))
        usados = {z: set() for z in volume.CONJ}; n_ = N_R1 - len(E.sul); ondeb = set(range(n_ + 3 + len(E.sul) + len(MATAS) + len(ROTA) + len(ROTA2), n_ + 3 + len(E.sul) + len(MATAS) + len(ROTA) + len(ROTA2) + len(BRAGA))); iniv = ATO_CEL - len(VR.BLOCOS) - len(VR.VIZ); ini3 = iniv - len(R3.BLOCOS) - len(R3.VIZ)
        for k0_ in list(range(n_, len(mapas2))) + list(E.FICHEIRO):
            m_ = mapas2[k0_]; z_ = ATO[k0_ - ATO_CEL][0].nome if k0_ >= ATO_CEL else 'vreal' if k0_ >= iniv else 'rota3' if k0_ >= ini3 else 'braga' if k0_ in ondeb else 'sul'
            q_ = struct.unpack_from('<4I', m_, 0); i_ = 16 + (4 + struct.unpack_from('<H', m_, 18)[0] if struct.unpack_from('<H', m_, 16)[0] == 0x1234 else 0) + q_[0]; usados[z_] |= set(struct.unpack_from('<I', m_, i_ + 48 * k_)[0] for k_ in range(q_[1] // 48))
        # predios das terras vizinhas que se veem de cada zona: sem eles no conjunto o jogo desenha lixo no lugar
        def partes(m_): q_ = struct.unpack_from('<4I', m_, 0); i_ = 16 + (4 + struct.unpack_from('<H', m_, 18)[0] if struct.unpack_from('<H', m_, 16)[0] == 0x1234 else 0); return m_[i_:i_ + q_[0]], m_[i_ + q_[0]:i_ + q_[0] + q_[1]]
        todos_ = [((cx * 32 + 16 + struct.unpack_from('<i', r_, k_ + 4)[0] / 65536, cy * 32 + 16 + struct.unpack_from('<i', r_, k_ + 12)[0] / 65536), struct.unpack_from('<I', r_, k_)[0]) for (cx, cy), (mp_, _) in CELS.items() if mp_ < len(mapas2) for r_ in [partes(mapas2[mp_])[1]] for k_ in range(0, len(r_), 48)]
        CABS_ = {z.CAB: set(z.CABS.values()) for md in ato1.MODULOS for z in md.ZONAS if hasattr(z, 'CABS')}      # terras com mais de um cabecalho (tempo diferente por bloco)
        for z_, cab_ in ZONAS_PERTO.items():
            pisa = set((cx * 32 + x, cy * 32 + y) for (cx, cy), (mp_, cb_) in CELS.items() if cb_ == cab_ or cb_ in CABS_.get(cab_, ()) for p_ in [partes(mapas2[mp_])[0]] for y in range(32) for x in range(32) if not struct.unpack_from('<H', p_, 2 * (y * 32 + x))[0] & 0x8000)
            ve = set(i for (x, y), i in todos_ if any((int(x) + dx, int(y) + dy) in pisa for dx in range(-14, 15) for dy in range(-10, 14))); volume.PERTO[z_] = ve; print('veem-se de', z_, sorted(ve - usados[z_]))
        print('predios usados', usados); volume.escreve(RAIZ, ORIG, usados, tl, pk)
        # objetos do chao e bagas: o nome sai sem o artigo ingles ("a Potion" -> "Potion"): comando 843 -> 194 nos guioes 141, 145 e 146
        gd = open(RAIZ + '0/1/2', 'rb').read(); gs = G.narc_ler(gd)
        for k in (141, 145, 146):
            for sl in (0, 1): gs[k] = gs[k].replace(struct.pack('<HB', 843, sl), struct.pack('<HB', 194, sl))
        gd = G.narc_escrever(gd, gs); open(RAIZ + '0/1/2', 'wb').write(gd)
        print('pontos de regresso (casa, Centro):', regressos()); print('escrito em base/root')
