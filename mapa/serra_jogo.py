"""Serra da Estrela e gruta de gelo. Plantas: plantas/serra.py e plantas/gruta.py.
Quatro cabecalhos na mesma terra, porque o tempo e por cabecalho e cada bloco escolhe o seu (Zona.CABS): 41 planalto (neve forte), 45 travessia (branco total), 47 Torre (po de diamante), 39 vale (ceu limpo). Guioes 240, textos 387.
Gruta: cabecalho 237, matriz propria. Casas: 310 abrigo, 311 cabana do pastor, 312 lanificio. Casas de passagem: 286 (Guarda, em guarda_jogo.py) e 313 (Rota 12, fechada por agora)."""
import struct, sys, os, types
sys.path.insert(0, '/home/claude/plantas')
import serra as PS, gruta as PG, genmapa as G, volume as V, rota1_jogo as R1, rota3_jogo as R3, rota4_jogo as R4, zona_jogo as ZJ, vreal_jogo as VR, guiao as GU, zona_tex as ZT, rota3_tex, beira_edificios as BE, serra_edificios as SE, estrela_edificios as EE, neve_tex as NT, rota9_jogo as R9, rota11_jogo as R11
from zona_jogo import N, S, O, L, B, ROCHA, SLOT1, SLOT2, SLOT3
CAB, CAB_PLAN, CAB_TRAV, CAB_TORRE, CAB_GRUTA = 39, 41, 45, 47, 237; CX, CY, AREA, AREA_GRUTA, GUI, TXT = 15, 107, 124, 125, 240, 387; CAB_GUARDA, CAB_R12 = 286, 313
TEMPO = {CAB: 0, CAB_PLAN: 6, CAB_TRAV: 9, CAB_TORRE: 8}                         # 5 e 6 neve, 8 po de diamante, 9 e 10 nevoeiro cerrado, 11 e 12 escuro
ABRIGO, TORRE, CABANA, BUREL = [p['nome'] for p in PS.PREDIOS if p['tipo'] != 'passagem']
CASAS = {ABRIGO: 310, CABANA: 311, BUREL: 312}; EV = {CAB: 36, CAB_PLAN: 38, CAB_TRAV: 42, CAB_TORRE: 44, CAB_GRUTA: 223, 310: 25, 311: 26, 312: 27, CAB_R12: 28}
CABS = {(0, 0): CAB_TORRE, (1, 0): CAB_PLAN, (2, 0): CAB_PLAN, (0, 1): CAB_TRAV, (1, 1): CAB_TRAV}
BOCAS = PS.BOCAS; ALTO = 46.5                                                    # acima desta linha ha neve
def grelha():
    g = PS.grelha()
    for y in range(PS.H):
        for x in range(PS.W):
            if g[y][x] == 'terra': g[y][x] = 'calcada'
            if y < ALTO and g[y][x] == 'erva': g[y][x] = 'neve'
    for a, b, c, d in MATAS:
        for y in range(b, d + 1):
            for x in range(a, c + 1):
                if g[y][x] in ('erva', 'neve'): g[y][x] = 'arvore'
    return g
MATAS = [(50, 20, 53, 31), (64, 20, 67, 21), (86, 24, 87, 25), (86, 30, 87, 31), (58, 40, 61, 41), (64, 38, 65, 41), (8, 40, 11, 43), (44, 42, 45, 43), (8, 20, 9, 23), (8, 28, 9, 29), (40, 12, 43, 15), (56, 76, 57, 77), (26, 84, 27, 87), (36, 88, 39, 91), (48, 92, 51, 92), (6, 68, 7, 71), (32, 76, 33, 77)]
MATAS = [q for q in MATAS if q not in ((56, 76, 57, 77), (32, 76, 33, 77), (48, 92, 51, 92))]
MONTES = [(70, 5), (73, 9), (76, 21), (58, 18), (60, 30), (55, 27), (42, 36), (36, 37), (15, 36), (10, 36), (48, 43), (37, 42), (90, 35), (59, 36), (17, 17), (34, 16), (38, 20), (9, 9), (13, 12), (43, 9), (27, 29), (72, 18), (63, 9), (48, 34)]
PENE = [(74, 48), (65, 55), (84, 65), (55, 79), (62, 84), (38, 79), (31, 84), (22, 90), (46, 78), (46, 64), (39, 66), (12, 65), (18, 69), (47, 84), (89, 62)]
GIEST = [(76, 64), (83, 62), (56, 69), (70, 68), (54, 84), (26, 79), (31, 66), (22, 66), (12, 78), (36, 84), (46, 65), (65, 62)]
OVELHAS = [(x, y) for n, x, y in PS.FIGURAS if n == 'ovelha']
ZJ.FIGURAS.update(marco=EE.marco, espuma_queda=EE.espuma, **{'ramola%d' % k: EE.ramola(k) for k in range(4)}, **{'gelofino%d' % k: EE.gelo_fino(k) for k in range(3)}, boaestrela=EE.boaestrela, cristal_=EE.cristais, muralha_gelo=EE.muralha_gelo, **{'barroconeve%d' % k: EE.barroco_neve(k) for k in range(3)}); ZJ.TAMANHO.update(espuma_queda=(4, 1), **{'ramola%d' % k: (3, 1) for k in range(4)}, boaestrela=(3, 2), muralha_gelo=(2, 1), **{'barroconeve%d' % k: (2, 2) for k in range(3)})
def _figuras():
    f, k = [], 0
    for n, x, y in PS.FIGURAS:
        if (x, y) == (67, 19): x, y = 72, 20
        if n == 'barroco': n = ('barroconeve%d' if y < ALTO else 'barroco%d') % (k % 3); k += 1
        f.append((n, x, y))
    f += [('marco', 33, 8), ('barroconeve1', 13, 7), ('barroconeve2', 36, 11), ('espuma_queda', 68, 48)] + [('ramola%d' % (k % 4), x, y) for k, (x, y) in enumerate(((28, 87), (32, 87), (30, 90), (33, 90)))] + [('gelofino%d' % (k % 3), x, y) for k, (x, y) in enumerate(((63, 26), (65, 27), (64, 34), (66, 33), (83, 25), (82, 34), (80, 33), (70, 26), (76, 27)))]
    return f + [('neve%d' % (k % 2), x, y) for k, (x, y) in enumerate(MONTES)] + [('penedo%d' % (k % 3), x, y) for k, (x, y) in enumerate(PENE)] + [('giesta', x, y) for x, y in GIEST] + [('banco', 78, 46 + 18), ('banco', 27, 81), ('candeeiro', 37, 84), ('candeeiro', 30, 81)]
P = ZJ.planta(PS, grelha=grelha, REFAZ=[(0, -1), (-1, 0), (-1, -1)], CHAO_PASSAGEM='calcada', CHAO_PREDIO=lambda x, y: 'terra' if y < ALTO else 'erva', NEVA=lambda x, y: y < ALTO, TROCA=NT.TROCA, MOLDE=lambda m: NT.molde(m, True, 'pasted__tree01'), ERVA_MAT='pasted__tree01', ERVA_NEVE=NT.erva_neve, FIGURAS=_figuras())
PLACAS = {1: (73, 3), 2: (69, 17), 3: (63, 37), 4: (54, 42), 5: (11, 35), 6: (36, 35), 7: (26, 19), 8: (79, 49), 9: (65, 54), 10: (71, 65), 11: (34, 84), 12: (12, 74), 13: (51, 69)}
def extra(s, F, c, r, aqui):
    if aqui(68, 47): F.agua(68, 46.9, 72, 48.1, -.5)                            # agua por baixo da espuma da queda
    for k, (x, y) in enumerate(BOCAS):
        if aqui(x, y):
            with ZJ.Solto(F, 'boca gelo', x + 1, y + .5, 'boca de gelo', V.BRAGA, h=s.nivel(x, y + 1)): EE.boca(F, x, y)
            with ZJ.Solto(F, 'fragas', x + 1, y + .5, 'fragas da boca', V.ROTA3, h=s.nivel(x, y + 1)): R3.fraga(F, x - .9, y + .4, .6, .6, 2.0, 2, n=7); R3.fraga(F, x + 2.9, y + .4, .6, .6, 1.8, 5, n=7)
    h = R3._h                                                                    # beiral de neve sobre as fragas: la em cima ha sempre neve
    for y, x0, x1, n in ((31, 7, 46, 2), (45, 0, 96, 1)):
        for x in range(x0, x1):
            if not aqui(x, y) or s.tipo(x, y) != 'penhasco': continue
            z = [y + .3 + .5 * h(x + i, y, 2) for i in (0, 1)]; u = x % 2 * 256
            R3.face(F, 'cliff01', [(x, B * n + .1, y - .1), (x + 1, B * n + .1, y - .1), (x + 1, B * n + .02, z[1]), (x, B * n + .02, z[0])], [(u, 0), (u + 256, 0), (u + 256, 200), (u, 200)]); R3.face(F, 'cliff01', [(x, B * n + .02, z[0]), (x + 1, B * n + .02, z[1]), (x + 1, B * n - .3, z[1] + .12), (x, B * n - .3, z[0] + .12)], [(u, 200), (u + 256, 200), (u + 256, 256), (u, 256)], luz=3)
    for k, x in enumerate(range(8, 46, 5)):
        if aqui(x, 34) and x not in (13, 38) and not 35 < x < 41: R3.fraga(F, x + .5, 34.1, .5, .4, .5 + .2 * (k % 3), k % 5, base=B, n=5)
    for k, x in enumerate(range(66, 92, 4)):
        if aqui(x, 48) and not 67 <= x <= 73 and not 78 <= x <= 83: R3.fraga(F, x + .5, 48.1, .55, .42, .6 + .2 * (k % 3), k % 5, n=5)
def mais(s, t, poe, fecha, predio, res):
    ZJ.fecha_figuras(P, fecha)
    for (x, y) in BOCAS:
        for k in range(-1, 3): res[(x + k, y)] = 0x8000
        for k in (0, 1): poe(x + k, y, 'terra' if y < 40 else 'erva'); res[(x + k, y)] = ZJ.VIRADA['N']
        for k in (-2, -1, 2, 3): fecha(x + k, y + 1, x + k, y + 1)
    for q in P.PREDIOS:
        if q['tipo'] != 'passagem': fecha(q['x'], q['y'] - 1, q['x'] + q['w'] - 1, q['y'] - 1)
    (x0, y0, _, _), = PS.QUEDA; b = (x0 // 32, y0 // 32); r = bytearray(48); f = lambda v: int(round(v * 4096))      # a queda de agua do HeartGold, da Lagoa para o Poco do Inferno
    struct.pack_into('<I3i3i3i', r, 0, 319, f((x0 + 2 - 32 * b[0] - 16) * 16), f((1 - .17) * 16), f((y0 - 32 * b[1] - 16 + .02) * 16), 0, 0, 0, f(.412), f(.61), f(1)); s.pred[b] = s.pred.get(b, b'') + bytes(r)
Z = ZJ.Zona('serra', P, CX, CY, CAB, AREA, None, entram=CASAS, placas=PLACAS, passagens=[(74, 0, 'N'), (75, 0, 'N')], chao={'neve': 'terra'}, mais=mais, desenhos={ABRIGO: EE.abrigo, TORRE: EE.torre, CABANA: EE.cabana, BUREL: EE.lanificio, 'extra': extra}); Z.CABS = CABS
# ---------- a gruta ----------
D_ = 32; W_, H_ = PG.W + 2 * D_, PG.H + 2 * D_; _g = PG.grelha(); gm = [[_g[y - D_][x - D_] if D_ <= x < D_ + PG.W and D_ <= y < D_ + PG.H else 'parede' for x in range(W_)] for y in range(H_)]
SALA = (8, 8, 17, 15); SAIDA_SALA = [(12, 16), (13, 16)]                          # sala do carneiro ferido: no canto da margem, longe de tudo; entra-se pela racha (missoes_jogo.py)
for _y in range(SALA[1], SALA[3] + 1):
    for _x in range(SALA[0], SALA[2] + 1):
        if (_x, _y) not in ((8, 8), (9, 8), (8, 9), (17, 8), (17, 9), (8, 15), (17, 15), (16, 15)): gm[_y][_x] = 'chao'
for _x, _y in SAIDA_SALA: gm[_y][_x] = 'chao'
d_ = lambda q: (q[0] + D_, q[1] + D_); duro = lambda x, y: not (0 <= x < W_ and 0 <= y < H_) or gm[y][x] == 'parede'
Q = types.SimpleNamespace(W=W_, H=H_, PREDIOS=[], grelha=lambda: [['penhasco' if v == 'parede' else 'erva' if v in ('chao', 'gelo') else v for v in l] for l in gm], altura=lambda x, y: 0, FIGURAS=[('cristal_', x + D_, y + D_) for _, x, y in PG.FIGURAS] + [('muralha_gelo', *d_(PG.PEDREGULHO[0])), ('racha', 38, 51), ('cristal_', 10, 9), ('cristal_', 16, 10), ('cristal_', 9, 13)])
def paredes(s, F, c, r, aqui):
    """paredes de rocha gelada, como nas minas de Tresminas, com o chao dos tanques em gelo liso e pingentes nos beirais virados a sul."""
    x0, y0 = 32 * c, 32 * r; alto = lambda x, y: min(2.1, next((d for d in range(6) if not duro(x, y - 1 - d)), 6) * 1.0 + .05); dur = [(x, y) for y in range(y0, y0 + 32) for x in range(x0, x0 + 32) if duro(x, y)]
    def placas(cs, h, mat=SLOT1):
        for a, b, a1, b1 in G.retangulos([(x - x0, y - y0) for x, y in cs]):
            for z in range(b, b1, 8):
                for x in range(a, a1, 8): u, v = min(x + 8, a1), min(z + 8, b1); F.tampo(mat, x + x0, z + y0, u + x0, v + y0, h, uv=(x % 2 * 256, x % 2 * 256 + (u - x) * 256, z % 2 * 256, z % 2 * 256 + (v - z) * 256))
    placas(dur, .03)
    for h in sorted(set(alto(*q) for q in dur)): placas([q for q in dur if alto(*q) == h], h)
    gelo = [(x, y) for y in range(y0, y0 + 32) for x in range(x0, x0 + 32) if gm[y][x] == 'gelo']; placas(gelo, .05, SLOT2)
    for (x, y) in gelo:                                                          # rebordo claro onde o gelo encontra o chao firme
        for a, b, q in ((0, -1, (x, y, x + 1, y + .18)), (0, 1, (x, y + .82, x + 1, y + 1)), (-1, 0, (x, y, x + .18, y + 1)), (1, 0, (x + .82, y, x + 1, y + 1))):
            if gm[y + b][x + a] == 'chao': F.tampo(SLOT3, *q, .07, uv=(0, int((q[2] - q[0]) * 256), 0, int((q[3] - q[1]) * 256)))
    for (x, y) in dur:                                                            # a sul do chao: lomba de rocha com geada, para o gelo nao acabar a direito no escuro
        if duro(x, y - 1): continue
        j = lambda k: .1 * R3._h(k, y, 9); m = x % 2 * 256; a, b = .26 + j(x), .26 + j(x + 1); R3.face(F, SLOT3, [(x, .3, y + .02), (x + 1, .3, y + .02), (x + 1, .34, y + b), (x, .34, y + a)], [(m, 0), (m + 256, 0), (m + 256, 80), (m, 80)], luz=3); R3.face(F, ROCHA, [(x, .34, y + a), (x + 1, .34, y + b), (x + 1, .05, y + .5 + b), (x, .05, y + .5 + a)], [(m, 0), (m + 256, 0), (m + 256, 150), (m, 150)], luz=1)
    for (a, b) in PORTAS_G[::2]:                                                  # luz do dia nas duas saidas
        x, y = d_((a, b))
        if aqui(x, y):
            for k in range(3): F.tampo(SLOT3, x + .25 * k, y - 2.0 + .7 * k, x + 2 - .25 * k, y + 1, .04 + .01 * k, uv=(0, 400, 0, 500))
    for (x, y) in dur:
        H = alto(x, y)
        if not duro(x, y + 1):
            m = x % 2 * 256; j = lambda k: (R3._h(k, y, 5) - .5) * .12 if k % 32 and duro(k - 1, y) and duro(k, y) and not duro(k - 1, y + 1) and not duro(k, y + 1) else 0
            q = [(x, H, y + 1), (x + 1, H, y + 1), (x + 1, H * .5, y + 1.12 + j(x + 1)), (x, H * .5, y + 1.12 + j(x))]; R3.face(F, ROCHA, q, [(m, 0), (m + 256, 0), (m + 256, 240), (m, 240)]); q = [q[3], q[2], (x + 1, -.06, y + 1.26), (x, -.06, y + 1.26)]; R3.face(F, ROCHA, q, [(m, 240), (m + 256, 240), (m + 256, 480), (m, 480)])
            for k in (0, 1): u = x + .28 + .44 * k; l = .35 + .55 * R3._h(x, y, 7 + k); R3.face(F, SLOT3, [(u - .13, H + .02, y + 1.14), (u + .13, H + .02, y + 1.14), (u, H - l, y + 1.2), (u, H - l, y + 1.2)], [(0, 0), (64, 0), (32, 200), (32, 200)])
        for e in (-1, 1):
            if duro(x + e, y): continue
            X = x + (e > 0); q = [(X, H, y), (X, H, y + 1), (X + e * .16, -.06, y + 1), (X + e * .16, -.06, y)]; q = q if e > 0 else q[::-1]; m = y % 2 * 256
            F.junta(ROCHA, (330 * e, 390, 0), [(F.X(a), F.Y(h), F.Z(w), int((w - y) * 256) + m, int((H - h) * 250)) for a, h, w in q], (e, .2, 0))
PORTAS_G = [(47, 62), (48, 62), (12, 62), (13, 62)]
def mais_gruta(s, t, poe, fecha, predio, res):
    for y in range(H_):
        for x in range(W_):
            if gm[y][x] == 'gelo': res[(x, y)] = 0x20
            elif gm[y][x] == 'chao' and D_ <= y < D_ + 59: res[(x, y)] = 8                # chao de gruta: ha Pokemon selvagens
    for q in PORTAS_G: x, y = d_(q); res[(x, y)] = ZJ.VIRADA['S']; fecha(x, y + 1, x, y + 1)
    for x, y in SAIDA_SALA: res[(x, y)] = ZJ.VIRADA['S']; fecha(x, y + 1, x, y + 1)
    for (n, x, y) in Q.FIGURAS: fecha(x, y, x + (n == 'muralha_gelo'), y)
M = ZJ.Zona('gelo', Q, 0, 0, CAB_GRUTA, AREA_GRUTA, None, desenhos={'extra': paredes}, mais=mais_gruta); M.escarpas = lambda F, c, r: None; M.VIZ = []
ZONAS = [Z, M]
# ---------- texturas ----------
PAL_TRILHO = [(150, 134, 116), (140, 124, 107), (162, 147, 129), (126, 111, 96), (176, 163, 147), (108, 95, 84), (92, 82, 76), (214, 216, 220), (190, 184, 176)] + [(0, 0, 0)] * 7
def trilho():
    """caminho de serra: terra pisada com pedras miudas e restos de geada. 32x32, repete."""
    h = R3._h; g = [[(0, 0, 1, 0, 2, 0)[int(h(x // 2, y // 2, 3) * 6) % 6] for x in range(32)] for y in range(32)]
    for k in range(22): x, y = int(h(k, 1, 2) * 32), int(h(k, 2, 5) * 32); [g[(y + j) % 32].__setitem__((x + i) % 32, c) for i, j, c in ((0, 0, 4), (1, 0, 2), (0, 1, 3), (1, 1, 5))]
    for k in range(12): x, y = int(h(k, 9, 2) * 32), int(h(k, 5, 9) * 32); g[y][x] = 7; g[y][(x + 1) % 32] = 8
    return g
def novas(pk):
    er, ec = NT.erva_gelada(pk); t = ZT.tons(pk, .42, (.92, 1.0, .9), alvo=(146, 198, 132), mais={'road01_r': lambda c: c}); g_, c, tr = t[('road01_r', 'road01_r')]; t[('road01_r', 'road01_r')] = (g_, ZT.bordo(PAL_TRILHO)(c), tr)
    return {**t, **ZT.erva_seca(pk, (1.06, 1.1, .96), 8), ('road01', 'road01'): (trilho, PAL_TRILHO, 0), ('slope', 'slope_pl'): (rota3_tex.rocha, ZT.molha(rota3_tex.PAL_ROCHA, (.9, .92, .99)), 0), **NT.texturas(pk), **NT.chao(), ('tree01gs', 'tree01'): (lambda: er, ec, 1)}
PAL_CHAO = [(176, 192, 214), (166, 182, 206), (188, 203, 223), (150, 167, 194), (206, 219, 235)] + [(0, 0, 0)] * 11
PAL_TOPO = [(74, 92, 130), (66, 83, 120), (84, 103, 142), (57, 73, 108)]; PAL_BEIRA = [(222, 236, 248), (238, 246, 253), (202, 221, 240)]
PAL_GELO = [(142, 202, 236), (152, 210, 241), (132, 193, 229), (190, 229, 249), (226, 245, 254)] + [(0, 0, 0)] * 11
def gelo():
    """gelo liso com riscos de luz em diagonal. 32x32, repete."""
    g = [[(0, 0, 0, 1)[int(R3._h(x // 4, y // 4, 3) * 4) % 4] for x in range(32)] for y in range(32)]
    for k, (d, a, b, c) in enumerate(((3, 2, 13, 3), (4, 2, 13, 4), (5, 3, 12, 3), (19, 14, 29, 3), (20, 15, 28, 3), (12, 20, 27, 2), (28, 4, 11, 2))): [g[(d + i) % 32].__setitem__((i * -1 + d * 2 + a) % 32, c) for i in range(a, b)]
    return g
def novas_gruta(pk):
    R_ = [(112, 140, 184), (98, 125, 170), (130, 159, 200), (168, 197, 228), (84, 108, 152), (70, 92, 134), (58, 78, 116), (214, 232, 247), (120, 166, 206), (104, 150, 194)] + [(0, 0, 0)] * 6; m = PAL_TOPO + PAL_BEIRA + [(0, 0, 0)] * 9; mg = R4.margem(pk)
    return {('slope', 'slope_pl'): (rota3_tex.rocha, R_, 0), ('grass01gs', 'grass01'): (R4.chao_mina, PAL_CHAO, 0), ('beach_sub', 'beach_sub_pl'): (R4.topo_mina, m, 0), ('pond_edge', 'pond_edge'): (gelo, PAL_GELO, 0), ('cliff01gs', 'cliff01'): (NT.neve, NT.PAL_NEVE, 0), ('pond_un', 'beach_sub_pl'): (lambda: [[v + 4 for v in l] for l in R4.luz()], m, 0), **{k: (a, [q if q[0] > 200 and q[1] < 60 else tuple(int(a + (c_ - a) * min(1, sum(q) / 480)) for a, c_ in zip((58, 78, 116), (206, 224, 242))) for q in b], c) for k, (a, b, c) in mg.items()}}
TEXTURAS = [novas, novas_gruta]
# ---------- textos ----------
g = GU.Guiao(GUI, TXT, 'serra', 'Serra da Estrela: planalto, Torre, vale, gruta e casas'); f = g.fala
PL = {1: g.placa('Serra da Estrela\\nGuarda, a norte'), 2: g.placa('Abrigo de montanha\\nEntre antes de gelar'), 3: g.placa('Lagoa Comprida\\nNão pisar o gelo fino'), 4: g.placa('Senhora da Boa Estrela\\nEsculpida na rocha'), 5: g.placa('Torre\\nSubida à direita'), 6: g.placa('Gruta de gelo\\nÚnica descida para o vale'), 7: g.placa('Torre\\nO ponto mais alto do continente'), 8: g.placa('Gruta de gelo\\nSubida para o planalto'), 9: g.placa('Poço do Inferno\\nÁgua a sério, apesar do nome'),
      10: g.placa('Cabana do pastor\\nBater com força'), 11: g.placa('Manteigas\\nLanifício do burel'), 12: g.placa('Rota 12, a oeste\\nPela casa de passagem'), 13: g.placa('Vale do Zêzere\\nFeito por um glaciar')}
T_TORRE = f('As cúpulas da Torre. Eram radares, hoje guardam neve.|A porta está presa com gelo por dentro.'); T_MARCO = f('O ponto mais alto de Portugal continental fica a 1993 metros.|Fizeram uma torre de pedra para chegar aos dois mil.'); T_SRA = f('A Senhora da Boa Estrela, esculpida na rocha.|Os pastores pedem-lhe que traga o rebanho de volta.'); T_BAR = f('Um penedo com um chapéu de neve.|Visto daqui, parece que está a dormir.'); T_OV = f('Uma ovelha com um chocalho azul.|Está a olhar para a gruta e não come.'); T_BON = f('Um boneco de neve com uns esquis.|Foi o único que não caiu hoje.')
T_MUR = f('Uma parede de gelo azul. Nem com fogo derrete!|Do outro lado ouve-se um chocalho, muito ao longe.'); T_LAGO = f('O lago está gelado só na beira.|Lá em baixo mexe-se qualquer coisa.'); T_CRI = f('Cristais de gelo. São frios e nem sequer pingam.')
GN = {'neve': f('Com esta neve ainda se anda. O pior é mais à frente, a caminho da gruta.|Lá fica tudo branco. Segue o caminho e não olhes para os lados.'), 'lagoa': f('Pesco aqui há trinta anos e nunca vi a lagoa assim.|O nevoeiro não desce do céu. Sai da gruta!'), 'trav': f('Quem está aí? Ah, és gente.|Perdi-me a dez passos do abrigo. Com este branco não vejo os meus esquis!'), 'pastor': f('Andamos à procura do Tomé, o pastor. Saiu atrás do rebanho e não voltou.|As pegadas entram na gruta. Não há pegadas a sair.'),
      'torre': f('Chega-se cá acima e o nevoeiro fica todo lá em baixo.|Isto que brilha no ar é pó de diamante. É só gelo, não vale a pena encher os bolsos!'), 'torre2': f('Dantes vigiava-se o céu daqui, com os radares.|Ontem à noite vigiei eu. Vi três luzes azuis a entrar na serra.'), 'poco': f('Chama-se Poço do Inferno e está sempre gelado.|Quem lhe deu o nome nunca cá meteu os pés.'), 'vale': f('Saíste da gruta inteiro? Muitos saem sentados.|Aqui em baixo há sol. Aproveita, que dura pouco.'), 'vale2': f('Este vale tem a forma de um U. Foi um glaciar que o fez.|Demorou milhares de anos. As obras cá são todas assim.'), 'mant': f('O burel é lã batida em água até ficar dura.|Não passa vento nem chuva. Nem o meu cotovelo, quando encolhe.')}
CASA = {ABRIGO: [g.cura('Entra, entra, que está um frio de rachar!|Tenho chá de cidreira e uma lareira só para Pokémon.|Queres descansar um bocado?', 'Já estão quentinhos! Não lhes digas que lá fora ainda neva.', 'Como queiras. A lareira não foge.'), f('Estou aqui desde terça à espera que pare de nevar.|Já li o livro de visitas quatro vezes. Acaba mal.')],
        CABANA: [f('O Tomé é o meu marido. Saiu há cinco noites com trinta ovelhas.|Viu uma luz azul na serra e disse: volto para a ceia.|Três ovelhas voltaram sozinhas. Traziam gelo na lã, e o gelo não derrete.|Se o ouvires lá dentro, diz-lhe que a sopa ainda está ao lume.'), f('O avô diz que há uma ave de gelo no fundo da gruta.|A avó diz que o avô bebe.')],
        BUREL: [g.da('ITEM_BLACK_BELT', 'FLAG_GOT_TM85_FROM_VIRIDIAN_CITY_MAN', 'Aqui fazemos burel desde o tempo do meu bisavô. Veste-se, pendura-se e dura para sempre!|Fiz um cinto preto para mim e saiu-me curto. Leva-o tu.', 'Um Pokémon de Luta com esse cinto bate com mais força. E bem agasalhado!'), f('Aquele rolo azul está encomendado há um mês por uns senhores de capuz.|Pagaram adiantado e nunca disseram o nome.')]}
PASS = [f('Boa viagem!'), f('A estrada para Coimbra está cortada. Andam a tirar pedras da curva.|Abre em breve. Até lá, respira este ar, que é de graça!')]
TREINAM = {80: ('Vicente', 'BOARDER', [('SNEASEL', 31), ('SNOVER', 31)], 'Sai da pista! Ou melhor, fica!|Há dias que não passa aqui ninguém para combater.', 'Caí. Mas com estilo.', 'Para a gruta é sempre em frente. Quando não vires nada, é lá.'),
           81: ('Leopoldina', 'SKIER', [('DELIBIRD', 31), ('SNORUNT', 32), ('JYNX', 32)], 'Este branco não me mete medo!|Mete-me frio, que é diferente.', 'Agora estou gelada e vencida.', 'Ouvi um chocalho há bocado. Vinha de baixo do chão.'),
           83: ('Ramiro', 'HIKER', [('GOLEM', 32), ('PILOSWINE', 33)], 'Venho a pé de Manteigas e já gastei as botas!|Os meus Pokémon ainda estão como novos.', 'Afinal também estavam gastos.', 'O vale é comprido. Leva merenda.'),
           85: ('Etelvina', 'PICNICKER', [('FLAAFFY', 32), ('BELLOSSOM', 32), ('GRANBULL', 33)], 'Estendi a manta mesmo no meio do vale.|Quem passa paga com um combate!', 'Fica para a próxima. Queres broa?', 'A broa está dura. É para os Pokémon de Pedra.'),
           86: ('Honorato', 'BIRD_KEEPER_GS', [('FEAROW', 32), ('SKARMORY', 33), ('NOCTOWL', 32)], 'As águias do vale só descem quando gostam de alguém.|Vamos ver se gostam de ti!', 'Gostaram mais de ti do que de mim.', 'Elas não voam por cima da gruta. Dão a volta, todas.'),
           90: ('Dinis', 'BOARDER', [('DEWGONG', 33), ('GLALIE', 32)], 'Aqui não preciso de neve. É só escorregar!|E tu, sabes travar?', 'Travei eu.', 'Olha para os cristais antes de dares o passo. São eles que te param.'),
           91: ('Umbelina', 'SKIER', [('JYNX', 33), ('SNEASEL', 33)], 'Esta sala brilha tanto que até me esqueço do frio!|Combates comigo à luz do gelo?', 'Apagaste-me o brilho.', 'Atrás daquela parede azul há mais gruta. E há alguém.'),
           92: ('Belchior', 'HIKER', [('ONIX', 32), ('GRAVELER', 33), ('PILOSWINE', 34)], 'Cheira a sol! A saída é já aqui.|Mas primeiro passas por mim.', 'Vai, vai. Bem mereces o sol.', 'Uns de capuz entraram antes de ti. Não usavam casaco, e não tremiam.')}
def dados():
    g.gravar(); GU.treinadores(TREINAM); GU.nomes({'Route 35': 'Serra da Estrela'})
    a = [(31, 34, 'SEEL'), (31, 34, 'GOLDEEN'), (32, 35, 'SEAKING'), (32, 35, 'SEEL'), (33, 36, 'DEWGONG')], [(14, 18, 'MAGIKARP'), (14, 18, 'GOLDEEN'), (15, 18, 'BARBOACH'), (15, 18, 'GOLDEEN'), (16, 19, 'SEEL')], [(26, 29, 'GOLDEEN'), (26, 29, 'BARBOACH'), (26, 29, 'SEEL'), (27, 30, 'SEAKING'), (27, 30, 'SEEL')], [(36, 41, 'SEAKING'), (36, 41, 'WHISCASH'), (36, 41, 'DEWGONG'), (38, 41, 'GYARADOS'), (40, 41, 'DEWGONG')]
    m = 'SWINUB SNORUNT SNEASEL SNOVER STANTLER SWINUB SNORUNT DELIBIRD SNOVER PILOSWINE DELIBIRD PILOSWINE'.split(); n = 'SNORUNT SNEASEL SWINUB SNOVER NOCTOWL SNEASEL SNORUNT MISDREAVUS SNOVER PILOSWINE MISDREAVUS ABSOL'.split()
    GU.selvagens('ENCDATA_R37_ROUTE_37', (30, 30, 30, 31, 31, 31, 30, 32, 31, 32, 32, 33), m, m, n, *a, taxa=25)
    m = 'SNOVER SNEASEL SWINUB CLEFAIRY SNORUNT SNEASEL CLEFAIRY PILOSWINE ABSOL PILOSWINE ABSOL GLALIE'.split(); GU.selvagens('ENCDATA_R45_ROUTE_45', (31, 31, 31, 31, 32, 32, 31, 32, 32, 33, 33, 34), m, m, 'CLEFAIRY SNEASEL SNORUNT CLEFAIRY SNEASEL NOCTOWL CLEFAIRY PILOSWINE ABSOL PILOSWINE ABSOL GLALIE'.split(), *a, taxa=25)
    m = 'FLAAFFY PIDGEOTTO GLOOM GRAVELER MILTANK STANTLER FLAAFFY GRANBULL TAUROS GRANBULL SKARMORY TAUROS'.split(); GU.selvagens('ENCDATA_R35_ROUTE_35', (31, 31, 31, 32, 32, 32, 31, 33, 32, 33, 33, 34), m, m, 'NOCTOWL FLAAFFY GLOOM GRAVELER MIGHTYENA STANTLER NOCTOWL GRANBULL MIGHTYENA HOUNDOUR HOUNDOUR ABSOL'.split(),
        [(31, 34, 'MARILL'), (31, 34, 'GOLDUCK'), (32, 35, 'POLIWHIRL'), (32, 35, 'GOLDUCK'), (33, 36, 'AZUMARILL')], a[1], [(26, 29, 'GOLDEEN'), (26, 29, 'POLIWHIRL'), (26, 29, 'BARBOACH'), (27, 30, 'SEAKING'), (27, 30, 'CORPHISH')], [(36, 41, 'SEAKING'), (36, 41, 'POLIWHIRL'), (36, 41, 'CRAWDAUNT'), (38, 41, 'GYARADOS'), (40, 41, 'MILOTIC')], taxa=25)
    m = 'SWINUB GOLBAT SNORUNT JYNX SWINUB SNEASEL GOLBAT PILOSWINE DELIBIRD GLALIE PILOSWINE GLALIE'.split(); GU.selvagens('ENCDATA_D39R0102_ICE_PATH_B1F', (31, 31, 31, 32, 32, 32, 32, 33, 32, 33, 34, 34), m, m, m, *a)
# ---------- eventos ----------
_m = R11.marcas(); ITENS = [_m(n) for n in (7173, 7080, 7082, 7247, 7179, 7177, 7128, 7209, 7202)]; ITENS_G = [_m(n) for n in (7154, 7123, 7251, 7234)]
def eventos():
    q = Z.g_; pessoa, porta, placa = R1.pessoa, R1.porta, R1.placa; ev = {c: ([], [], []) for c in TEMPO}; onde = lambda p: ev[CABS.get((p[0] // 32, p[1] // 32), CAB)]; p_ = {p['nome']: VR.porta_tile(p) for p in P.PREDIOS if p['tipo'] != 'passagem'}
    def pl(t, *ps): [onde(p)[0].append(placa(t, *q(p))) for p in ps]
    def pe(fig, t, p, v, **k): l = onde(p)[1]; l.append(pessoa(len(l), fig, t, *q(p), v, **k))
    def po(p, c, n): onde(p)[2].append(porta(*q(p), c, n))
    for k, p in PLACAS.items(): pl(PL[k], p)
    pl(T_TORRE, p_[TORRE]); pl(T_MARCO, (22, 17), (28, 17))
    for n, x, y in P.FIGURAS:
        t = T_SRA if n == 'boaestrela' else T_BAR if n[:7] == 'barroco' else T_OV if n == 'ovelha' else T_BON if n == 'boneco' else None; w, h = ZJ.TAMANHO.get(n, (1, 1))
        if t: pl(t, *[(x + a, y + b) for a in range(w) for b in range(h)])
    for fig, t, p, v in ((333, 'neve', (72, 12), L), (347, 'lagoa', (61, 30), L), (331, 'trav', (60, 37), O), (34, 'pastor', (41, 36), O), (332, 'torre', (28, 20), N), (330, 'torre2', (16, 20), N), (326, 'poco', (68, 55), N), (328, 'vale', (78, 49), L), (317, 'vale2', (50, 78), L), (331, 'mant', (39, 81), S)): pe(fig, GN[t], p, v)
    tr = lambda n, fig, p, v, vi: pe(fig, 3000 + n - 1, p, v, treinador=1, vista=vi)
    tr(80, BO, (76, 6), O, 2); tr(81, SK, (58, 28), O, 2); tr(83, 333, (54, 72), O, 2); tr(85, 346, (60, 68), N, 2); tr(86, 323, (26, 74), O, 2)
    for (n, b), p in zip(ITENS, PS.ITENS): l = onde(p)[1]; l.append(GU.item(len(l), n, b, *q(p), R1))
    for p in ((74, 0), (75, 0)): po(p, CAB_GUARDA, 1)
    for n in (ABRIGO, CABANA, BUREL):
        if n == ABRIGO: po(p_[n], CASAS[n], 0)
    for k, (x, y) in enumerate(BOCAS):
        for i in (0, 1): po((x + i, y), CAB_GRUTA, 2 * k + i)
    for n in (CABANA, BUREL): po(p_[n], CASAS[n], 0)
    for p in ((6, 75), (6, 76)): po(p, CAB_R12, 1)
    sai = {EV[c]: R1.ficheiro(a, b, d, []) for c, (a, b, d) in ev.items()}
    for n, (F1, F2), (cab, k) in ((ABRIGO, (333, 332), (CAB_PLAN, 2)), (CABANA, (331, 319), (CAB, 2)), (BUREL, (329, 317), (CAB, 3))): sai[EV[CASAS[n]]] = R1.ficheiro([], [pessoa(0, F1, CASA[n][0], 5, 5, S), pessoa(1, F2, CASA[n][1], 2, 6, L)], [porta(4, 8, cab, k)], [])
    sai[EV[CAB_R12]] = R1.ficheiro([], [pessoa(0, 0x149, PASS[0], 6, 4, S), pessoa(1, 34, PASS[1], 2, 7, L), pessoa(2, 34, PASS[1], 2, 8, L)], [porta(1, 7, CAB, 4), porta(10, 7, CAB, 4)], [])
    l = []; gp = lambda fig, t, p, v, **k: l.append(pessoa(len(l), fig, t, *d_(p), v, **k)); gp(BO, 3089, (38, 24), S, treinador=1, vista=2); gp(SK, 3090, (25, 27), O, treinador=1, vista=2); gp(333, 3091, (9, 57), L, treinador=1, vista=4)
    for (n, b), p in zip(ITENS_G, PG.ITENS): l.append(GU.item(len(l), n, b, *d_(p), R1))
    sai[EV[CAB_GRUTA]] = R1.ficheiro([placa(T_MUR, *d_(p)) for p in PG.PEDREGULHO] + [placa(T_LAGO, *d_((x, 55))) for x in range(42, 46)], l, [porta(*d_(p), CAB_TRAV if k < 2 else CAB, k if k < 2 else k - 2) for k, p in enumerate(PORTAS_G)], []); return sai
BO, SK = 225, 33
def cabecalhos(arm9, matrizes):
    orig = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'orig', 'arm9.bin'), 'rb').read(); h = lambda k: 0xF6BE0 + 24 * k; pp = lambda k, o, v: struct.pack_into('<H', arm9, h(k) + o, v); sec = orig[h(CAB) + 18]
    for c in (CAB_PLAN, CAB_TRAV, CAB_TORRE): e = orig[h({CAB_TRAV: CAB_PLAN}.get(c, c))]; arm9[h(c):h(c) + 24] = orig[h(CAB):h(CAB) + 24]; arm9[h(c)] = e; arm9[h(c) + 1] = AREA; pp(c, 6, GUI); pp(c, 8, 471); pp(c, 10, TXT); pp(c, 16, EV[c])
    ZJ.cabecalho_zona(arm9, CAB, AREA, GUI, TXT, EV, CASAS.values(), [(CAB_R12, 'EO')])
    for c, t in TEMPO.items(): arm9[h(c) + 20] = t << 1
    for c in (CAB_PLAN, CAB_TRAV, CAB_TORRE): v = struct.unpack_from('<I', arm9, h(c) + 20)[0]; struct.pack_into('<I', arm9, h(c) + 20, v & ~(31 << 20) | 5 << 20)      # fundo dos combates: neve (bits 20 a 24)
    arm9[h(CAB_GRUTA):h(CAB_GRUTA) + 24] = orig[h(CAB_GRUTA):h(CAB_GRUTA) + 24]; arm9[h(CAB_GRUTA) + 1] = AREA_GRUTA; pp(CAB_GRUTA, 6, GUI); pp(CAB_GRUTA, 8, 471); pp(CAB_GRUTA, 10, TXT); pp(CAB_GRUTA, 16, EV[CAB_GRUTA]); arm9[h(CAB_GRUTA) + 18] = sec
    for c in (CAB_PLAN, CAB_TRAV, CAB_TORRE, CAB): R9.no_centro(arm9, matrizes, [c] + ([*CASAS.values(), CAB_R12, CAB_GRUTA] if c == CAB else []), *NO_MAPA)
    pp(CAB_GRUTA, 4, matrizes['gelo'])
NO_MAPA = (23, 17)
