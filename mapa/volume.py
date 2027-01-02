"""Edificios com volume (pedido do dono, 31/12/2026): cada edificio e um modelo proprio, como as casas do HeartGold, com vaos encastrados, molduras salientes e sombra no chao.
Uso: with volume.Solto(F, nome, cx, cz): ... tudo o que F desenhar ali dentro sai do modelo do chao e vai para um modelo solto centrado no mosaico (cx, cz).
Com F.solto ligado, as pecas de sempre (painel, vao, chamine, telhado) saem com relevo. SOLTA=0 no ambiente volta as formas antigas."""
import math, os, struct
import genmapa as G, solto, braga_tex as T, redondo, formas
from formas import Forma
from redondo import uni, i511
LIGA = os.environ.get('SOLTA', '1') != '0'
PAR, PED, LAJE, TEL, FOL, POR, JAN, VA, VB, FLO, GRA, MOI, OLI, DEN, SOM = 'v_par', 'v_ped', 'v_laje', 'v_tel', 'v_fol', 'v_por', 'v_jan', 'v_va', 'v_vb', 'v_flo', 'v_gra', 'v_moi', 'v_oli', 'h_dentro', 'h_kage'
AZU, VID, ROC, MET, TER, OUT, FLA, ARD = 'v_azu', 'v_vid', 'v_roc', 'v_met', 'v_ter', 'v_out', 'v_fla', 'v_ard'; COR = 'v_cor'
REP = lambda n, r=1: (n, n, n + '_pl', 31, r)
MATS = [REP(PAR), REP(PED), REP(LAJE), REP(TEL), REP(FOL), REP(POR), REP(JAN), REP(AZU), REP(VID), REP(ROC), REP(MET), REP(TER), REP(MOI), REP(OLI), REP(VA, 0), REP(VB, 0), REP(FLO), REP(GRA), REP(OUT), REP(FLA), REP(ARD), REP(COR), (DEN, 'h_kage', 'h_kage_pl', 16, 1), (SOM, 'h_kage', 'h_kage_pl', 9, 1)]
COMUNS = {'wall01_g': PED, 'wall01_d': LAJE, 'sea_rock': TEL, 'sea_line02': FOL, 'bridge_b': POR, 'bridge_c': JAN, 'cliff01': TER}
BRAGA = dict(COMUNS, slope=PAR, egrass_u=AZU, egrass=VID, egrass_ri=VA, egrass_ro=VB); del BRAGA['cliff01']
ROTA3 = dict(COMUNS, slope=ROC, road01_r=MET)
AGUA = ('sea_un', 'sea_on')
# ---------- texturas novas ----------
PAL_F = [(255, 0, 255), (40, 96, 52), (62, 138, 66), (98, 180, 86), (232, 62, 84), (176, 34, 62), (255, 150, 160), (252, 208, 72), (222, 154, 36), (250, 250, 252), (204, 204, 222), (186, 100, 216), (134, 62, 168), (228, 168, 246), (28, 70, 40), (255, 240, 160)]
def flores():
    """quatro filas de flores vistas de frente, uma cor por fila (32x64, repete ao longo da fila)."""
    g = [[0] * 32 for _ in range(64)]; h = T._h
    for f, (a, b, c, m) in enumerate(((4, 5, 6, 7), (7, 8, 15, 5), (9, 10, 9, 7), (11, 12, 13, 7))):
        o = 16 * f
        for x in range(32):
            alt = 9 + (0, 1, 1, 0, -1, 0, 1, 0)[(x + 3 * f) % 8]
            for y in range(16 - alt, 16): g[o + y][x] = 14 if y > 13 else 1 if y > 11 or h(x, y, 5 + f) % 3 else 2
            g[o + 16 - alt][x] = 3
        for k in range(4):
            cx, cy = 4 + 8 * k, 4 + (k + f) % 2 * 3
            for dy, r in enumerate(('.cca.', 'caaab', 'aamab', 'aaabb', '.bbb.')):
                for dx, p in enumerate(r):
                    if p != '.': g[o + cy + dy - 2][(cx + dx - 2) % 32] = dict(a=a, b=b, c=c, m=m)[p]
    return g
PAL_G = [(255, 0, 255), (52, 56, 66), (92, 98, 112), (32, 34, 42)] + [(0, 0, 0)] * 12
def grade():
    d = ['2222222222222222', '3333333333333333', '.1......1......1', '.1..11..1..11...', '.1.1..1.1.1..1..', '.1.1..1.1.1..1..', '.1..11..1..11...', '.1...1..1...1...', '.1...1..1...1...', '.1..11..1..11...', '.1.1..1.1.1..1..', '.1.1..1.1.1..1..', '.1..11..1..11...', '2222222222222222', '3333333333333333', '................']
    return [[0 if c == '.' else int(c) for c in r] for r in d]
PAL_MOI = [(46, 104, 54), (66, 138, 66), (96, 170, 80), (34, 80, 46), (132, 196, 100)] + [(0, 0, 0)] * 11
PAL_OUT = [(196, 122, 44), (222, 154, 58), (240, 190, 86), (150, 84, 36), (250, 218, 124)] + [(0, 0, 0)] * 11      # folhagem de outono (castanheiros)
PAL_FLA = [(244, 190, 208), (250, 214, 226), (255, 236, 242), (218, 142, 170), (255, 248, 250)] + [(0, 0, 0)] * 11      # amendoeiras em flor
PAL_OLI = [(92, 112, 66), (116, 136, 80), (146, 164, 104), (66, 84, 50), (176, 188, 134)] + [(0, 0, 0)] * 11
def folhas():
    """folhagem em tufos (16x16, repete): cada tufo com luz em cima e sombra em baixo."""
    g = [[0] * 16 for _ in range(16)]
    for j in range(4):
        for i in range(4):
            x, y = i * 4 + (j % 2) * 2, j * 4
            for dx, dy, c in ((0, 0, 1), (1, 0, 4), (2, 0, 2), (3, 0, 1), (0, 1, 1), (1, 1, 2), (2, 1, 1), (3, 1, 0), (0, 2, 0), (1, 2, 1), (2, 2, 0), (3, 2, 3), (0, 3, 3), (1, 3, 0), (2, 3, 3), (3, 3, 3)): g[y + dy][(x + dx) % 16] = c
    return g
PAL_ARD = [(74, 80, 98), (90, 98, 118), (108, 118, 138), (52, 56, 72), (134, 146, 164), (40, 42, 56)] + [(0, 0, 0)] * 10
def escamas():
    """telhado de ardosia: escamas redondas em fiadas desencontradas, com luz em cima e sombra na junta. 32x32, repete."""
    g = [[0] * 32 for _ in range(32)]
    for y in range(32):
        f, dy = y // 8, y % 8
        for x in range(32):
            X = (x + 4 * (f % 2)) % 32; k, dx = X // 8, X % 8; t = (k * 5 + f * 3 + k * f) % 4; borda = dy == 7 or dx == 7 or dy == 6 and dx in (0, 6)
            g[y][x] = (5 if dy == 7 else 3) if borda else 4 if dy == 0 and 1 <= dx <= 5 and t == 2 else (0, 1, 2, 1)[t] if dy < 5 else (3 if t == 0 and dy == 5 and dx > 4 else 0)
    return g
PAL_COR = [(250, 250, 248), (44, 104, 190), (206, 52, 46), (44, 146, 96), (250, 206, 66), (34, 36, 44), (242, 216, 196), (126, 190, 176), (236, 244, 250), (198, 214, 230), (206, 160, 104), (150, 104, 62), (58, 126, 178), (40, 96, 144), (110, 160, 178), (250, 240, 214)]
def tintas():
    """dezasseis cores lisas e vivas, em quadrados de 8 x 8 (barcos, riscas da Costa Nova, sal)."""
    return [[x // 8 + 4 * (y // 8) for x in range(32)] for y in range(32)]
def tinta(i): return (i % 4 * 128 + 24, i % 4 * 128 + 104, i // 4 * 128 + 24, i // 4 * 128 + 104)
def texturas(p2, p106):
    """p2, p106: pacotes de mapa ja com as cores de Portugal."""
    d = lambda p, a, n, c: solto.do_pacote(p, a, n, c)
    import rota3_tex as R3T
    return [solto.desenho(PAR, T.paredes(), T.PAL_PAREDES, 0), solto.desenho(VA, T.vaos_a(), T.PAL_VAOS, 1), solto.desenho(VB, T.vaos_b(), T.PAL_VAOS, 1), solto.desenho(AZU, T.azulejo(), T.PAL_AZUL, 0), solto.desenho(VID, T.vidro(), T.PAL_VIDRO, 0),
            solto.desenho(FLO, flores(), PAL_F, 1), solto.desenho(GRA, grade(), PAL_G, 1), solto.desenho(MOI, folhas(), PAL_MOI, 0), solto.desenho(OLI, folhas(), PAL_OLI, 0), solto.desenho(OUT, folhas(), PAL_OUT, 0), solto.desenho(FLA, folhas(), PAL_FLA, 0), solto.desenho(ARD, escamas(), PAL_ARD, 0), solto.desenho(COR, tintas(), PAL_COR, 0),
            solto.desenho(ROC, R3T.rocha(), R3T.PAL_ROCHA, 0), solto.desenho(MET, R3T.metal(), R3T.PAL_METAL + [(0, 0, 0)] * (16 - len(R3T.PAL_METAL)), 0), d(p2, 'wall01_g', PED, 'wall01_g'), d(p2, 'wall01_d', LAJE, 'wall01_d'),
            d(p2, 'cliff01gs', TER, 'cliff01'), d(p2, 'beach_sub', TEL, 'beach_sub_pl'), d(p2, 'r_climb', FOL, 'r_climb_pl'), d(p2, 'pond_edge', POR, 'pond_edge'), d(p2, 'pond_un', JAN, 'beach_sub_pl')]
# ---------- modelos soltos ----------
LISAS = {'porto'}; PRIMEIRO = 340; MODELOS, NOMES, CHAVES, NO = [], [], {}, [None]
# O jogo tem tabelas por numero de modelo com perto de 550 lugares: acima disso estraga a luz e as texturas do chao. A partir do 195.o, os nossos ocupam numeros de predios do HeartGold que nenhuma terra nossa usa.
NOVOS, LIVRES = 195, [i for i in range(140, 318) if i not in (248, 271)] + list(range(139, 89, -1))      # esgotados esses, de 139 para baixo (a montagem falha se alguma terra nossa usar um deles)
def numero(k): return PRIMEIRO + k if k < NOVOS else LIVRES[k - NOVOS]
def nosso(i): return i >= PRIMEIRO or i in LIVRES[:max(0, len(MODELOS) - NOVOS)]
ZONA = ['sul']; USO = {}; TEXS = {}                                # zona que se esta a gerar; modelo -> zonas que o usam. O jogo carrega de uma vez todos os predios do conjunto da zona: cada conjunto tem de ficar abaixo de ~420 KB (o maior do jogo original)
def no_():
    if NO[0] is None: d = G.narc_ler(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'orig', '040'), 'rb').read())[22]; NO[0] = d[0x48 + 64:0x48 + 108]
    return NO[0]
class Solto:
    def __init__(s, F, nome, cx, cz, chave=None, mapa=COMUNS, h=0): s.F, s.nome, s.c, s.chave, s.mapa, s.h = F, nome, (cx, cz), chave, mapa, h      # chave: os iguais partilham o modelo; h: altura do chao no sitio
    def __enter__(s):
        s.liga = LIGA and not getattr(s.F, 'solto', False)
        if s.chave and ZONA[0] in LISAS: s.chave = '%s@%s' % (s.chave, ZONA[0])
        if s.liga: s.q = s.F.q; s.F.q = {}; s.F.solto = True; s.plano = getattr(s.F, 'plano', False); s.F.plano = False
        return s.F
    def __exit__(s, *a):
        if not s.liga or a[0]: return
        F = s.F; q, F.q = F.q, s.q; F.solto = False; F.plano = s.plano; r = {}
        for m, l in q.items():
            if m in AGUA: F.q.setdefault(m, []).extend(l)
            else: r.setdefault(s.mapa.get(m, m), []).extend(l)
        if not r: return
        assert not set(r) - set(m[0] for m in MATS), (s.nome, set(r) - set(m[0] for m in MATS)); esc = F.esc, F.ox, F.oz; F.escala(); cx, cz = F.X(s.c[0]), F.Z(s.c[1]); F.escala(*esc)
        if ZONA[0] in LISAS and r.get(MET):                                   # cidades grandes: metal, vidro e cal em cor lisa (menos bytes por face)
            r[MET] = [(n, [tuple(v[:3]) + (int(sum(w[3] for w in vs) / 4), int(sum(w[4] for w in vs) / 4)) + tuple(v[5:]) for v in vs]) for n, vs in r[MET]]
        if s.chave and s.chave in CHAVES: i = CHAVES[s.chave]
        else:
            m, info = solto.modelo('pt_' + s.nome[:12], MATS, solto.relativo(r, cx, cz, s.h), no_()); i = numero(len(MODELOS)); MODELOS.append(m); TEXS[i] = set(x[1] for x in MATS if r.get(x[0])); NOMES.append((s.nome, info['quads'], info['bytes']))
            if s.chave: CHAVES[s.chave] = i
        USO.setdefault(i, set()).add(ZONA[0]); F.q.setdefault('__regs__', []).append(solto.registo(i, cx, cz, s.h))
CORES = [(246, 248, 250), (184, 192, 202), (204, 62, 54), (24, 22, 28), (112, 166, 148), (82, 102, 134), (232, 186, 80), (92, 98, 112)]      # branco, cinza, vermelho, preto, cobre, ferro, amarelo, ardosia
_G = [None]
def cores_lisas(): return [[8 + x // 8 + 4 * (y // 16) for x in range(32)] for y in range(32)]
def cor_lisa(u, v):
    """coordenada na textura de metal -> o mesmo tom em cores_lisas()."""
    import rota3_tex as R3T
    if _G[0] is None: _G[0] = R3T.metal()
    g = _G[0]; c = R3T.PAL_METAL[g[int(v / 16) % len(g)][int(u / 16) % len(g[0])]]; k = min(range(8), key=lambda i: sum((a - b) ** 2 for a, b in zip(c, CORES[i]))); return (k % 4 * 128 + 64, k // 4 * 256 + 128)
class NoChao(Solto):
    """peca desenhada no modelo do chao, para nao gastar a memoria dos predios. So metal liso, granito e laje; a zona tem de ligar a textura cores_lisas() a pond_un, com as cores CORES do 9.o lugar da paleta em diante. Sem sombra."""
    CHAO = {MET: 'bridge_c', PED: 'wall01_g', PAR: 'wall01_g', LAJE: 'wall01_d'}
    def __enter__(s): s.liga, s.q, s.h0, s.plano = LIGA, s.F.q, getattr(s.F, "h0", 0), getattr(s.F, 'plano', False); s.F.q = {}; s.F.solto = True; s.F.h0 = s.h; s.F.plano = False; return s.F
    def __exit__(s, *a):
        F = s.F; q, F.q = F.q, s.q; F.solto = False; F.plano = s.plano; F.h0 = s.h0
        if a[0]: return
        for m, l in q.items():
            if m == SOM: continue
            if m == MET: l = [(n, [tuple(v[:3]) + cor_lisa(sum(w[3] for w in vs) / 4, sum(w[4] for w in vs) / 4) + tuple(v[5:]) for v in vs]) for n, vs in l]
            F.q.setdefault(s.CHAO.get(m, m), []).extend(l)
def tira_registos(extra): return b''.join(extra.pop('__regs__', [])) if extra else b''
# ---------- pecas ----------
LUZ, FRENTE, LESTE, OESTE, ESC, MEIA = (0, .8, .6), (0, .35, .94), (.8, .5, .3), (-.8, .5, .3), (0, -.9, .1), (0, -.1, .9)
def f(F, mat, pts, uv, ns, fora):
    ns = ns if isinstance(ns, list) else [ns] * 4
    F.q.setdefault(mat, []).append((i511(ns[0]), G.orientar([(F.X(x), F.Y(h), F.Z(z), int(u), int(v), i511(uni(n))) for (x, h, z), (u, v), n in zip(pts, uv, ns)], fora)))
def pano(F, faixa, x0, x1, z, h0, h1, n=LUZ, n_cima=None):
    e = F.esc; a = h0
    while a < h1 - 1e-6:
        b = min(h1, a + 1 / e); u = int(x0 * e * 256) % 512; w = int((x1 - x0) * e * 256); v = faixa * 256; c = n_cima if n_cima and b > h1 - 1e-6 else n
        f(F, PAR, [(x0, b, z), (x1, b, z), (x1, a, z), (x0, a, z)], [(u, v + 6), (u + w, v + 6), (u + w, v + 6 + (b - a) * e * 244), (u, v + 6 + (b - a) * e * 244)], [c, c, n, n], (0, 0, 1)); a = b
def pano1(F, faixa, x0, x1, z, h0, h1, n=LUZ, n_baixo=None):
    """uma so face (pecas estreitas de cantaria)."""
    e = F.esc; w = int((x1 - x0) * e * 256); v = faixa * 256 + 8; t = min(236, int((h1 - h0) * e * 244)); b = n_baixo or n
    f(F, PAR, [(x0, h1, z), (x1, h1, z), (x1, h0, z), (x0, h0, z)], [(30, v), (30 + w, v), (30 + w, v + t), (30, v + t)], [n, n, b, b], (0, 0, 1))
def lado1(F, faixa, x, z0, z1, h0, h1, l, n=None):
    v = faixa * 256 + 20; f(F, PAR, [(x, h1, z0), (x, h1, z1), (x, h0, z1), (x, h0, z0)], [(30, v), (60, v), (60, v + 60), (30, v + 60)], n or (LESTE if l else OESTE), (1 if l else -1, 0, 0))
def faixa_lado(F, faixa, x, z0, z1, h0, h1, l, n=None):
    e = F.esc; w = int((z1 - z0) * e * 256); v = faixa * 256 + 6; a = h0; n = n or (LESTE if l else OESTE)
    while a < h1 - 1e-6:
        b = min(h1, a + 1 / e); t = (b - a) * e * 244; f(F, PAR, [(x, b, z0), (x, b, z1), (x, a, z1), (x, a, z0)], [(0, v), (w, v), (w, v + t), (0, v + t)], n, (1 if l else -1, 0, 0)); a = b
def tampa(F, faixa, x0, x1, z0, z1, h, n=(0, 1, 0)):
    w = int((x1 - x0) * F.esc * 256); v = faixa * 256; f(F, PAR, [(x0, h, z0), (x1, h, z0), (x1, h, z1), (x0, h, z1)], [(0, v + 20), (w, v + 20), (w, v + 70), (0, v + 70)], n, (0, 1, 0))
def bloco3(F, faixa, x0, x1, z0, z1, h0, h1, lados=True):
    pano1(F, faixa, x0, x1, z1, h0, h1, LUZ, MEIA); tampa(F, faixa, x0, x1, z0, z1, h1)
    if lados: lado1(F, faixa, x1, z0, z1, h0, h1, True); lado1(F, faixa, x0, z0, z1, h0, h1, False)
def moldura(F, x0, x1, z, h0, h1, o):
    """cornija boleada."""
    L = int((x1 - x0) * F.esc * 256); d = h1 - h0; v = 3 * 256; pr = ((h1, 0, (0, 1, .1)), (h1 - .1 * d, o, (0, .8, .6)), (h1 - .55 * d, o, (0, .1, 1)), (h0, 0, (0, -.9, .3)))
    for (ha, oa, na), (hb, ob, nb) in zip(pr, pr[1:]): f(F, PAR, [(x0, ha, z + oa), (x1, ha, z + oa), (x1, hb, z + ob), (x0, hb, z + ob)], [(0, v + 20), (L, v + 20), (L, v + 60), (0, v + 60)], [na, na, nb, nb], (0, .1, 1))
def coluna(F, x, z, r, h0, h1, n=3):
    C = redondo.arco(x, z, r, 180, 0, n); v = 3 * 256 + 20
    for p, q in zip(C, C[1:]): f(F, PAR, [(p[0], h1, p[1]), (q[0], h1, q[1]), (q[0], h0, q[1]), (p[0], h0, p[1])], [(30, v), (60, v), (60, v + 80), (30, v + 80)], [(p[2], .6, p[3]), (q[2], .6, q[3]), (q[2], .4, q[3]), (p[2], .4, p[3])], (p[2] + q[2], 0, p[3] + q[3]))
    for a, b in ((h0, h0 + .1), (h1 - .1, h1)): bloco3(F, 3, x - r * 1.35, x + r * 1.35, z - r * 1.35, z + r * 1.35, a, b, lados=False)
def anel(F, cx, cy, rx, ry, esp, z, o, a0=0, a1=180, n=6, faixa=3):
    """aro de cantaria saliente (arquivolta, rosacea, relogio): face da frente e espessura de fora."""
    v = faixa * 256 + 20; e = F.esc; A = [math.radians(a0 + (a1 - a0) * i / n) for i in range(n + 1)]; P = lambda t, k: (cx + (rx + k) * math.cos(t), cy + (ry + k) * math.sin(t))
    for t, s in zip(A, A[1:]):
        (xa, ha), (xb, hb), (xc, hc), (xd, hd) = P(t, 0), P(s, 0), P(s, esp), P(t, esp); nf = lambda k: (.5 * math.cos(k), .45 + .35 * math.sin(k), .6)
        f(F, PAR, [(xd, hd, z + o), (xc, hc, z + o), (xb, hb, z + o), (xa, ha, z + o)], [(20, v), (60, v), (60, v + 40), (20, v + 40)], [nf(t), nf(s), FRENTE, FRENTE], (0, 0, 1))
        m = (t + s) / 2
        if math.sin(m) > .15: f(F, PAR, [(xd, hd, z - .02), (xc, hc, z - .02), (xc, hc, z + o), (xd, hd, z + o)], [(20, v), (60, v), (60, v + 20), (20, v + 20)], (math.cos(m) * .6, 1, .1), (math.cos(m), math.sin(m), 0))
def vidraca(F, mat, uvpx, a, b, z, h0, h1, topo='verga', grade=False, k=.07, o=.09, faixa=3):
    """janela: vidro no fundo, ombreiras, verga e peitoril de pedra salientes."""
    e = F.esc; k, o = k / e ** .5, o / e ** .5; u0, v0, u1, v1 = [q * 16 for q in uvpx]
    f(F, mat, [(a, h1, z + .045), (b, h1, z + .045), (b, h0, z + .045), (a, h0, z + .045)], [(u0, v0), (u1, v0), (u1, v1), (u0, v1)], [(0, .3, .8), (0, .3, .8), LUZ, LUZ], (0, 0, 1))
    for c, d, l in ((a - k, a, False), (b, b + k, True)):
        pano1(F, faixa, c, d, z + o, h0, h1); lado1(F, faixa, c if l else d, z, z + o, h0, h1, not l, (.9 if not l else -.9, .1, .1))
    bloco3(F, faixa, a - k * 1.4, b + k * 1.4, z, z + o * 1.35, h1, h1 + .09 / e ** .5, lados=False); bloco3(F, faixa, a - k * 1.6, b + k * 1.6, z, z + o * 1.6, h0 - .09 / e ** .5, h0, lados=False)
    if topo == 'frontao':
        m = (a + b) / 2; y = h1 + .09 / e ** .5; g = .2 / e ** .5; pts = [(a - k, y), (a + (m - a) * .45, y + g * .8), (b - (b - m) * .45, y + g * .8), (b + k, y)]
        f(F, PAR, [(pts[1][0], pts[1][1], z + o), (pts[2][0], pts[2][1], z + o), (pts[3][0], pts[3][1], z + o), (pts[0][0], pts[0][1], z + o)], [(60, 780), (120, 780), (160, 830), (20, 830)], LUZ, (0, 0, 1))
        f(F, PAR, [(pts[1][0], pts[1][1], z), (pts[2][0], pts[2][1], z), (pts[2][0], pts[2][1], z + o), (pts[1][0], pts[1][1], z + o)], [(60, 780), (120, 780), (120, 800), (60, 800)], (0, 1, 0), (0, 1, 0))
    if grade: varanda(F, a - k * 2, b + k * 2, z, h0 - .02)
def seteira(F, x, z, h, a=.55, l=.13):
    """fresta escura com verga e peitoril."""
    f(F, DEN, [(x - l / 2, h + a, z + .06), (x + l / 2, h + a, z + .06), (x + l / 2, h, z + .06), (x - l / 2, h, z + .06)], [(30, 30), (60, 30), (60, 60), (30, 60)], (0, 1, 0), (0, 0, 1)); f(F, VA, [(x - l / 2, h + a, z + .04), (x + l / 2, h + a, z + .04), (x + l / 2, h, z + .04), (x - l / 2, h, z + .04)], [(41 * 16, 7 * 16), (43 * 16, 7 * 16), (43 * 16, 9 * 16), (41 * 16, 9 * 16)], LUZ, (0, 0, 1))
    bloco3(F, 3, x - l, x + l, z, z + .1, h - .08, h, lados=False); pano1(F, 3, x - l, x + l, z + .06, h + a, h + a + .1)
def ameia(F, x0, x1, z0, z1, h, alt=.36):
    """dente de muralha: frente de granito, topo de laje clara e lado."""
    e = F.esc; w = (x1 - x0) * e * 256; f(F, PED, [(x0, h + alt, z1), (x1, h + alt, z1), (x1, h, z1), (x0, h, z1)], [(20, 6), (20 + w, 6), (20 + w, 60), (20, 60)], (0, .15, 1), (0, 0, 1)); f(F, PAR, [(x0 - .03, h + alt, z0), (x1 + .03, h + alt, z0), (x1 + .03, h + alt, z1 + .04), (x0 - .03, h + alt, z1 + .04)], [(20, 790), (90, 790), (90, 830), (20, 830)], (0, 1, 0), (0, 1, 0))
    f(F, PAR, [(x0 - .03, h + alt, z1 + .04), (x1 + .03, h + alt, z1 + .04), (x1 + .03, h + alt - .07, z1 + .04), (x0 - .03, h + alt - .07, z1 + .04)], [(20, 790), (90, 790), (90, 805), (20, 805)], LUZ, (0, 0, 1))
    for x, l in ((x1, 1), (x0, -1)): f(F, PED, [(x, h + alt, z0), (x, h + alt, z1), (x, h, z1), (x, h, z0)], [(20, 6), (60, 6), (60, 60), (20, 60)], (l, 0, 0), (l, 0, 0))
def adarve(F, x0, x1, z0, z1, h):
    """sombra no topo do muro, atras e entre as ameias."""
    f(F, DEN, [(x0, h + .05, z0), (x1, h + .05, z0), (x1, h + .05, z1), (x0, h + .05, z1)], [(0, 0), (120, 0), (120, 120), (0, 120)], (0, 1, 0), (0, 1, 0))
def porta_casa(F, m, z):
    """ombreiras, verga grossa e sombra a volta da porta verde das casas (a porta e do jogo: abre e fecha)."""
    k = 1 / F.esc
    for a, b, l in ((m - .8 * k, m - .63 * k, False), (m + .63 * k, m + .8 * k, True)): pano1(F, 3, a, b, z + .2 * k, 0, 1.68 * k); lado1(F, 3, a if l else b, z, z + .2 * k, 0, 1.68 * k, not l, (.9 if not l else -.9, .1, .1))
    bloco3(F, 3, m - .9 * k, m + .9 * k, z, z + .3 * k, 1.68 * k, 1.86 * k, lados=False); f(F, DEN, [(m - .63 * k, 1.7 * k, z + .17 * k), (m + .63 * k, 1.7 * k, z + .17 * k), (m + .63 * k, 1.52 * k, z + .17 * k), (m - .63 * k, 1.52 * k, z + .17 * k)], [(0, 0), (120, 0), (120, 120), (0, 120)], (0, 1, 0), (0, 0, 1))
def varanda(F, a, b, z, h, s=.3):
    """varanda de ferro sobre uma laje de pedra."""
    e = F.esc; s = s / e ** .5; bloco3(F, 3, a, b, z, z + s, h - .1 / e ** .5, h); t = .34 / e ** .5; L = (b - a) * e * 256 / max(1, e ** .5)
    f(F, GRA, [(a, h + t, z + s * .92), (b, h + t, z + s * .92), (b, h, z + s * .92), (a, h, z + s * .92)], [(0, 0), (L, 0), (L, 250), (0, 250)], LUZ, (0, 0, 1))
    for x, l in (): f(F, GRA, [(x, h + t, z), (x, h + t, z + s * .92), (x, h, z + s * .92), (x, h, z)], [(0, 0), (90, 0), (90, 250), (0, 250)], LUZ, (1 if l else -1, 0, 0))
def portal(F, mat, uvpx, x0, x1, z, h0, h1, sp, esp=.1, o=.1, arco=False, n=6):
    """vao em arco: folha pintada no fundo, arquivolta e ombreiras salientes. sp: fracao da altura onde nasce o arco."""
    e = F.esc; esp, o = esp / e ** .5, o / e ** .5; u0, v0, u1, v1 = [q * 16 for q in uvpx]; hs = h0 + (h1 - h0) * sp; m = (x0 + x1) / 2; rx, ry = (x1 - x0) / 2 - esp, h1 - hs - esp
    if arco:                                                           # fundo recortado em arco: um rectangulo deixava cantos pretos por fora da pedra
        d = esp * .5; uc = (u0 + u1) / 2; f(F, mat, [(m - rx * .72, hs + ry * .7, z + .03), (m + rx * .72, hs + ry * .7, z + .03), (m + rx * .72, hs - .02, z + .03), (m - rx * .72, hs - .02, z + .03)], [(uc - 4, v0 + 14), (uc + 4, v0 + 14), (uc + 4, v0 + 18), (uc - 4, v0 + 18)], LUZ, (0, 0, 1))      # por tras das fatias, para nao se verem as juntas
        f(F, mat, [(x0 + d, hs, z + .045), (x1 - d, hs, z + .045), (x1 - d, h0, z + .045), (x0 + d, h0, z + .045)], [(u0, v0), (u1, v0), (u1, v1), (u0, v1)], LUZ, (0, 0, 1)); A = [math.pi * i / 6 for i in range(7)]; P = lambda t: (m + (rx + esp * .5) * math.cos(t), hs + (ry + esp * .5) * math.sin(t), z + .045)
        for i in (0, 2, 4): f(F, mat, [(m, hs, z + .045), P(A[i]), P(A[i + 1]), P(A[i + 2])], [(uc - 4, v0 + 14), (uc + 4, v0 + 14), (uc + 4, v0 + 18), (uc - 4, v0 + 18)], LUZ, (0, 0, 1))
    else: f(F, mat, [(x0, h1, z + .045), (x1, h1, z + .045), (x1, h0, z + .045), (x0, h0, z + .045)], [(u0, v0), (u1, v0), (u1, v1), (u0, v1)], [(0, .2, .8), (0, .2, .8), LUZ, LUZ], (0, 0, 1))
    anel(F, m, hs, rx, ry, esp, z, o, n=n); bloco3(F, 3, m - .07 / e ** .5, m + .07 / e ** .5, z, z + o * 1.5, hs + ry - .02, hs + ry + esp * 1.4, lados=False)
    for c, d, l in ((x0, x0 + esp, False), (x1 - esp, x1, True)):
        pano1(F, 3, c, d, z + o, h0, hs); lado1(F, 3, c if l else d, z, z + o, h0, hs, not l, (.9 if not l else -.9, .1, .1))
        bloco3(F, 3, c - .03, d + .03, z, z + o * 1.35, hs - .06 / e ** .5, hs + .03 / e ** .5, lados=False)
def sino(F, m, z, h, r, alt):
    """sino de bronze em relevo, pendurado numa trave, com o badalo."""
    mad = [(8 * 16, 50 * 16), (14 * 16, 50 * 16), (14 * 16, 58 * 16), (8 * 16, 58 * 16)]; f(F, VB, [(m - r * 1.75, h + alt * 1.16, z + .04), (m + r * 1.75, h + alt * 1.16, z + .04), (m + r * 1.75, h + alt * .98, z + .04), (m - r * 1.75, h + alt * .98, z + .04)], mad, LUZ, (0, 0, 1)); f(F, VB, [(m - r * .16, h, z + r * .7), (m + r * .16, h, z + r * .7), (m + r * .16, h - alt * .16, z + r * .7), (m - r * .16, h - alt * .16, z + r * .7)], mad, MEIA, (0, 0, 1))
    P = ((.25, 1), (.62, .72), (.72, .3), (1, 0))
    for (r0, a0), (r1, a1) in zip(P, P[1:]):
        C = [math.radians(180 - 45 * i) for i in range(5)]
        for t, s in zip(C, C[1:]): f(F, VA, [(m + r * r0 * math.cos(t), h + alt * a0, z + r * r0 * math.sin(t) * .7), (m + r * r0 * math.cos(s), h + alt * a0, z + r * r0 * math.sin(s) * .7), (m + r * r1 * math.cos(s), h + alt * a1, z + r * r1 * math.sin(s) * .7), (m + r * r1 * math.cos(t), h + alt * a1, z + r * r1 * math.sin(t) * .7)],
              [(44 * 16, 20 * 16), (46 * 16, 20 * 16), (46 * 16, 22 * 16), (44 * 16, 22 * 16)], [(math.cos(k), .7, math.sin(k)) for k in (t, s, s, t)], (math.cos((t + s) / 2), .2, math.sin((t + s) / 2)))
def sombra(F, x0, z0, x1, z1, s=.28, l=.8, h=None):
    """sombra no chao, como a das casas do HeartGold: uma tira a frente e a mancha a leste."""
    if h is None: h = .15 if ZONA[0] in LISAS else .045                        # no Porto as lajes estao a .08: a sombra passa por cima
    q = lambda p: f(F, SOM, [(x, h, z) for x, z in p], [(0, 0), (120, 0), (120, 120), (0, 120)], (0, 1, 0), (0, 1, 0))
    q([(x0 + .1, z1 - .05), (x1, z1 - .05), (x1 + l * .5, z1 + s), (x0 + .4 * min(1, l), z1 + s)]); q([(x1, z0 + l * .8), (x1 + l, z0 + l * 1.5), (x1 + l * .5 + .001, z1 + s), (x1, z1 - .05)])
def dentro(F, x0, x1, z0, z1, h0, h1):
    """escuro dentro de uma galeria."""
    q = [(0, 0), (120, 0), (120, 120), (0, 120)]; f(F, DEN, [(x0, h0, z0), (x1, h0, z0), (x1, h0, z1), (x0, h0, z1)], q, (0, 1, 0), (0, 1, 0)); f(F, DEN, [(x0, h1, z0), (x1, h1, z0), (x1, h0, z0), (x0, h0, z0)], q, (0, 1, 0), (0, 0, 1))
def moita(F, cx, cz, rx, rz, h, base=0, mat=MOI, n=8, aneis=((1, .0), (.98, .45), (.62, .86)), p=1.0):
    """almofada de folhagem redonda. p < 1: mais quadrada (sebes)."""
    A = list(aneis) + [(0, 1)]; e = F.esc; q = lambda v: math.copysign(abs(v) ** p, v)
    for (r0, a0), (r1, a1) in zip(A, A[1:]):
        for i in range(n):
            t, s = 2 * math.pi * i / n, 2 * math.pi * (i + 1) / n; m = (t + s) / 2
            if math.sin(m) < -.5 and a1 < .9: continue
            P = lambda k, r, a: (cx + rx * r * q(math.cos(k)), base + h * a, cz + rz * r * q(math.sin(k))); N = lambda k, r, a: (math.cos(k) * (1 - a * .8), .25 + a, math.sin(k) * (1 - a * .8)); L = int(2 * math.pi * max(rx, rz) / n * e * 256); u = i * L % 256; va, vb = int(h * e * 256 * (1 - a1)), int(h * e * 256 * (1 - a0)) + 60
            f(F, mat, [P(t, r1, a1), P(s, r1, a1), P(s, r0, a0), P(t, r0, a0)], [(u, va), (u + L, va), (u + L, vb), (u, vb)], [N(t, r1, a1), N(s, r1, a1), N(s, r0, a0), N(t, r0, a0)], (math.cos(m), .5, math.sin(m)))
def torno(F, cx, cz, perfil, mat=PED, n=8, uv=None, topo=None, tras=False):
    """peca redonda torneada. perfil: [(raio, altura)] de baixo para cima."""
    e = F.esc
    for (r0, a0), (r1, a1) in zip(perfil, perfil[1:]):
        d = (r0 - r1) / max(.02, a1 - a0)
        for i in range(n):
            t, s = 2 * math.pi * i / n, 2 * math.pi * (i + 1) / n; m = (t + s) / 2
            if math.sin(m) < -.6 and a1 > a0 + .02 and not tras: continue
            P = lambda k, r, a: (cx + r * math.cos(k), a, cz + r * math.sin(k)); N = lambda k: (math.cos(k), .35 + min(2, d), math.sin(k)); L = int(2 * math.pi * max(r0, r1) / n * e * 256); u = i * L % 512; V = max(16, int((a1 - a0) * e * 256))
            f(F, mat, [P(t, r1, a1), P(s, r1, a1), P(s, r0, a0), P(t, r0, a0)], uv or [(u, 20), (u + L, 20), (u + L, 20 + V), (u, 20 + V)], [N(t), N(s), N(s), N(t)], (math.cos(m), .4 + min(2, d), math.sin(m)))
    if topo: disco(F, cx, cz, perfil[-1][0], perfil[-1][1], topo, n + n % 2)
def disco(F, cx, cz, r, h, mat, n=8, uv=((20, 20), (60, 20), (60, 60), (20, 60))):
    for i in range(0, n, 2): P = lambda k: (cx + r * math.cos(2 * math.pi * k / n), h, cz + r * math.sin(2 * math.pi * k / n)); f(F, mat, [(cx, h, cz), P(i), P(i + 1), P(i + 2)], list(uv), (0, 1, 0), (0, 1, 0))
def filas(F, xa, xb, za, zb, base, alt=.62, passo=.55, cor0=0):
    """filas de flores em pe, inclinadas para a camara como as arvores do jogo."""
    n = max(1, int(round((zb - za) / passo))); P = (zb - za) / n; L = (xb - xa) * 256
    for i in range(n):
        z = za + P * (i + .95); s = (i % 2) * 64; k = (cor0 + i * 3 + i // 4) % 4 * 256
        f(F, FLO, [(xa, base + alt, z - .25), (xb, base + alt, z - .25), (xb, base, z), (xa, base, z)], [(s, k + 4), (s + L, k + 4), (s + L, k + 252), (s, k + 252)], [(0, 1, .3), (0, 1, .3), (0, .1, .4), (0, .1, .4)], (0, 1, 1))
def canteiro(F, a, b, a1, b1):
    x0, z0, x1, z1 = a + .08, b + .1, a1 + .92, b1 + .94; t = .16; F.caixa(x0, z0, x1, z1, .26, topo=False)
    for p in ((x0, z0, x1, z0 + t), (x0, z1 - t, x1, z1), (x0, z0 + t, x0 + t, z1 - t), (x1 - t, z0 + t, x1, z1 - t)): F.tampo('wall01_d', *p, .26)
    f(F, MOI, [(x0 + t, .2, z0 + t), (x1 - t, .2, z0 + t), (x1 - t, .2, z1 - t), (x0 + t, .2, z1 - t)], [(0, 0), ((x1 - x0) * 256, 0), ((x1 - x0) * 256, (z1 - z0) * 256), (0, (z1 - z0) * 256)], (0, .1, 0), (0, 1, 0))
    filas(F, x0 + t, x1 - t, z0 + t, z1 - t, .18, cor0=(a + b) % 4); sombra(F, x0, z0, x1, z1, .12, .16)
# ---------- as pecas de sempre, com relevo quando F.solto ----------
def aplica():
    P0 = {k: getattr(Forma, k) for k in ('painel', 'chamine', 'telhado_ew', 'telhado_ns', 'casa', 'floreira', 'oliveira', 'estatua', 'padrao')}
    liga = lambda F: getattr(F, 'solto', False)
    def painel(F, mat, x0, x1, z, h0, h1):
        if not liga(F): return P0['painel'](F, mat, x0, x1, z, h0, h1)
        w, h = x1 - x0, h1 - h0
        if mat == formas.JANELA: vidraca(F, VB, (52, 37, 60, 44), x0 + .17 * w, x1 - .17 * w, z, h0 + .1 * h, h1 - .12 * h)      # caixilho claro em cruz: com a pedra ao meio pareciam entaipadas
        else: portal(F, POR, (2, 1, 14, 16), x0, x1, z, h0, h1, .62)
    def chamine(F, x, z, h0, h1, l=.5):
        if not liga(F): return P0['chamine'](F, x, z, h0, h1, l)
        a = l / 2; F.sul(formas.G, x - a, x + a, z + a, h0, h1); F.lado(formas.G, x + a, z - a, z + a, h0, h1, True); F.lado(formas.G, x - a, z - a, z + a, h0, h1, False); k = .09
        for b, c, m in ((h1 - .12, h1, k), (h1 - .26, h1 - .19, k * .7)): bloco3(F, 3, x - a - m, x + a + m, z - a - m, z + a + m, b, c)
        f(F, DEN, [(x - a * .6, h1 + .02, z - a * .6), (x + a * .6, h1 + .02, z - a * .6), (x + a * .6, h1 + .02, z + a * .6), (x - a * .6, h1 + .02, z + a * .6)], [(0, 0), (120, 0), (120, 120), (0, 120)], (0, 1, 0), (0, 1, 0))
    def cume(F, x0, z0, x1, z1, h1, eixo):
        e = F.esc; y = h1 + .1 / e; r = .13 / e; pr = ((-r, -.05 / e, (0, .3, -1)), (-r * .5, .06 / e, (0, 1, -.4)), (r * .5, .06 / e, (0, 1, .4)), (r, -.05 / e, (0, .3, 1)))
        a, b, m = (x0, x1, (z0 + z1) / 2) if eixo == 'x' else (z0, z1, (x0 + x1) / 2); a += .3 / e; b -= .3 / e; L = (b - a) * e * 256
        for (oa, ha, na), (ob, hb, nb) in zip(pr, pr[1:]):
            P = lambda s, o, h: (s, y + h, m + o) if eixo == 'x' else (m + o, y + h, s); N = lambda n: n if eixo == 'x' else (n[2], n[1], n[0]); f(F, TEL, [P(a, oa, ha), P(b, oa, ha), P(b, ob, hb), P(a, ob, hb)], [(0, 10), (L, 10), (L, 110), (0, 110)], [N(na), N(na), N(nb), N(nb)], (0, 1, 0))
    def telhado_ew(F, x0, z0, x1, z1, h0, h1, empenas=True):
        P0['telhado_ew'](F, x0, z0, x1, z1, h0, h1, empenas)
        if liga(F): cume(F, x0, z0, x1, z1, h1, 'x')
    def telhado_ns(F, x0, z0, x1, z1, h0, h1, empena=True):
        P0['telhado_ns'](F, x0, z0, x1, z1, h0, h1, empena)
        if liga(F): cume(F, x0, z0, x1, z1, h1, 'z')
    def casa(F, x, y, cumeeira='ew', parede=None, janela=None, chamine=3.9):
        P0['casa'](F, x, y, cumeeira, parede, janela, chamine)
        if liga(F):
            zf = y + 4.18; porta_casa(F, x + 2.5, zf); bloco3(F, 3, x + 1.62, x + 3.38, zf, zf + .5, 0, .1); moita(F, x + 1.05, zf + .22, .3, .2, .34, n=6); moita(F, x + 3.95, zf + .22, .3, .2, .34, n=6)      # degrau da porta e dois buxos
            sombra(F, x + .05, y + 1.0, x + 4.95, zf + .1)
    def floreira(F, x, y):
        if not liga(F): return P0['floreira'](F, x, y)
        F.caixa(x + .1, y + .2, x + .9, y + .85, .36); moita(F, x + .5, y + .52, .36, .27, .5, .3); filas(F, x + .14, x + .86, y + .5, y + .84, .34, .42, .4); sombra(F, x + .1, y + .2, x + .9, y + .85, .1, .2)
    def oliveira(F, x, z, l=3):
        if not liga(F): return P0['oliveira'](F, x, z, l)
        cx, cz = x + l / 2, z + l / 2 + .25; cas = [(60, 80), (180, 80), (180, 210), (60, 210)]
        torno(F, cx, cz, [(.62, 0), (.4, .35), (.34, .9), (.42, 1.5), (.3, 2.1)], POR, 7, cas)
        for a, b, ha, hb in ((-.75, -.05, 1.35, 2.2), (.8, .02, 1.45, 2.25)):                                     # pernadas
            for s in (-.12, .12): f(F, POR, [(cx + a - .1, hb, cz + b), (cx + a + .12, hb, cz + b), (cx + a * .2 + .12, ha, cz + .22), (cx + a * .2 - .12, ha, cz + .22)], cas, [(s, .6, .7)] * 4, (0, .3, 1))
        for a, b, r, s, h, y in ((-1.0, -.1, .85, .68, .95, 1.95), (1.02, -.12, .84, .66, .9, 2.0), (0, -.55, 1.05, .7, 1.1, 2.25), (.1, .12, .8, .5, .8, 2.1), (-.42, -.5, .7, .55, .75, 2.85), (.55, -.6, .62, .5, .7, 2.9)): moita(F, cx + a, cz + b, r, s, h, y, OLI, 8, ((.55, 0), (1, .38), (.7, .8)))
        disco(F, cx, cz - .22, 1.55, 2.38, OLI, 8)                                                                  # miolo da copa: tapa as frinchas entre almofadas
        sombra(F, cx - 1.1, cz - 1.0, cx + 1.3, cz + .75, .1, .3, .05)
    def estatua(F, x, z):
        if not liga(F): return P0['estatua'](F, x, z)
        cx, cz = x + .5, z + .5; F.caixa(cx - .5, cz - .48, cx + .5, cz + .48, .16); F.caixa(cx - .38, cz - .36, cx + .38, cz + .36, .72, base=.16); bloco3(F, 3, cx - .44, cx + .44, cz - .42, cz + .42, .86, .98)
        torno(F, cx, cz, [(.3, .98), (.24, 1.35), (.2, 1.6), (.27, 1.95), (.14, 2.12)], PED, 7); torno(F, cx, cz, [(.1, 2.1), (.17, 2.2), (.17, 2.36), (.1, 2.52), (.02, 2.62)], LAJE, 7)      # manto, ombros e cabeca com elmo
        bloco3(F, 3, cx + .3, cx + .38, cz + .1, cz + .18, .98, 2.35); bloco3(F, 3, cx + .18, cx + .5, cz + .08, cz + .2, 1.78, 1.86); anel(F, cx - .24, 1.45, .02, .02, .22, cz + .26, .05, 0, 360, 8)      # espada e escudo
        sombra(F, cx - .45, cz - .45, cx + .45, cz + .45, .08, .35)
    def padrao(F, x, z):
        if not liga(F): return P0['padrao'](F, x, z)
        F.caixa(x + .04, z + .04, x + 1.96, z + 1.96, .16); t = 1.82
        for a in (.27, 1.73):
            for b in (.27, 1.73): torno(F, x + a, z + b, [(.2, .16), (.2, .28), (.14, .32), (.14, 1.32), (.21, 1.42), (.21, 1.52)], PED, 6)
        zf = z + 1.87; x0, x1 = x + .13, x + 1.87; A = [math.pi - math.pi * i / 6 for i in range(7)]; pt = lambda k: (x + 1 + .52 * math.cos(k), 1.1 + .5 * math.sin(k)); us = [x0, x + .48, x + 1.52, x1]
        for p, q in zip(A, A[1:]): (xa, ha), (xb, hb) = pt(p), pt(q); f(F, PED, [(xa, t, zf), (xb, t, zf), (xb, hb, zf), (xa, ha, zf)], [(xa * 256 % 512, 0), (xa * 256 % 512 + (xb - xa) * 256, 0), (xa * 256 % 512 + (xb - xa) * 256, (t - hb) * 256), (xa * 256 % 512, (t - ha) * 256)], FRENTE, (0, 0, 1))
        for a, b in ((x0, x + .48), (x + 1.52, x1)): f(F, PED, [(a, t, zf), (b, t, zf), (b, 1.42, zf), (a, 1.42, zf)], [(0, 0), (90, 0), (90, 100), (0, 100)], FRENTE, (0, 0, 1))
        for X_, l in ((x1, 1), (x0, -1)): f(F, PED, [(X_, t, z + .13), (X_, t, zf), (X_, 1.42, zf), (X_, 1.42, z + .13)], [(0, 0), (440, 0), (440, 100), (0, 100)], (l, .3, 0), (l, 0, 0))
        anel(F, x + 1, 1.1, .5, .5, .1, zf, .06); moldura(F, x0 - .05, x1 + .05, zf, t - .04, t + .1, .1); F.tampo(formas.D, x0, z + .1, x1, zf, t + .08)
        F.piramide(x + .1, z + .1, x + 1.9, z + 1.9, t + .08, 3.0)
        for a in (.2, 1.8): F.piramide(x + a - .14, zf - .22, x + a + .14, zf + .06, t + .06, t + .6)
        F.caixa(x + .93, z + .93, x + 1.07, z + 1.07, 1.1, base=.16); F.caixa(x + .7, z + .95, x + 1.3, z + 1.05, .13, base=.9); sombra(F, x + .04, z + .04, x + 1.96, z + 1.96, .1, .5)
    for k, v in dict(painel=painel, chamine=chamine, telhado_ew=telhado_ew, telhado_ns=telhado_ns, casa=casa, floreira=floreira, oliveira=oliveira, estatua=estatua, padrao=padrao).items(): setattr(Forma, k, v)
def aplica_braga(FB):
    velho = FB.vao
    def vao(F, d, x0, x1, z, h0, h1, f_=.06):
        if not getattr(F, 'solto', False): return velho(F, d, x0, x1, z, h0, h1, f_)
        m, i, j, l = d; w, h = x1 - x0, h1 - h0; k = (VA if m == 'egrass_ri' else VB, i, j, l)
        if k == (VA, 0, 0, 24): vidraca(F, VA, (4, 8, 20, 20), x0 + .16 * w, x1 - .16 * w, z, h0 + .1 * h, h0 + .72 * h, 'frontao')
        elif k == (VB, 48, 32, 16): vidraca(F, VB, (52, 37, 60, 44), x0 + .16 * w, x1 - .16 * w, z, h0 + .1 * h, h0 + .84 * h)
        elif k == (VA, 32, 0, 32):
            portal(F, VA, (40, 7, 56, 9), x0, x1, z, h0, h1, .5, .12, arco=True); sino(F, (x0 + x1) / 2, z + .08, h0 + .26 * h, w * .22, h * .42)
        elif k == (VA, 32, 32, 24): portal(F, VA, (38, 45, 50, 55), x0, x1, z, h0, h1, .5, .11, .13, arco=True)
        elif l == 32 and k[0] == VB: portal(F, VB, (i + 1, j, i + 31, j + 32), x0, x1, z, h0, h1, .68, .11, .13)
        else:                                                          # rosacea e relogios: disco com aro
            velho(F, d, x0, x1, z, h0, h1, .045 * F.esc); r = w / 2; anel(F, (x0 + x1) / 2, (h0 + h1) / 2, r * .9, h / 2 * .9, .1 / F.esc ** .5, z, .1 / F.esc ** .5, 0, 360, 10)
    FB.vao = vao
# ---------- ficheiros do jogo ----------
CONJ = {'sul': 0, 'braga': 104, 'rota3': 105, 'vreal': 106, 'rota4': 107, 'mina': 108, 'braganca': 109, 'miranda': 110, 'rota5': 111, 'rota6': 112, 'regua': 113, 'rota7': 114, 'rota8': 115, **({'porto': 116, 'entre': 117, 'rota9': 118, 'aveiro': 119, 'rota10': 120, 'viseu': 121, 'rota11': 122, 'guarda': 123, 'serra': 124, 'gelo': 125, 'clareira': 126, 'castelo': 127, 'coca': 128} if __import__('os').environ.get('PORTO', '1') else {'entre': 116})}; VIZINHOS = {36: ('braga', 'vreal'), 40: ('rota3',), 15: ('rota3',)}; PERTO = {}      # predios de blocos vizinhos que se veem da outra zona (a casa de passagem da Rota 3 ve-se de Braga); se faltarem, o jogo desenha lixo
def escreve(RAIZ, ORIG, usados, tl, p2):
    """acrescenta os modelos ao arquivo de predios e as tabelas que dependem do numero: conjunto da zona (so com os predios que as nossas terras usam), animacoes, materiais e texturas."""
    import nsbtx_junta; L = lambda n: G.narc_ler(open(ORIG + n, 'rb').read()); g = lambda n, o, l: open(RAIZ + n, 'wb').write(G.narc_escrever(open(ORIG + o, 'rb').read(), l)); n = len(MODELOS) if LIGA else 0
    pr = L('040'); assert len(pr) == PRIMEIRO; todos = pr + (MODELOS[:NOVOS] if LIGA else []); rep = {numero(k): MODELOS[k] for k in range(NOVOS, len(MODELOS))} if LIGA else {}; assert not set(rep) & set(i for u in usados.values() for i in u if i < PRIMEIRO and not nosso(i)); todos = [rep.get(i, m) for i, m in enumerate(todos)]; g('0/4/0', '040', todos)
    cj = L('043'); v = list(struct.unpack('<%dH' % (len(cj[0]) // 2), cj[0])); assert v[0] == len(v) - 1; ids = v[1:] + [319]
    todas = sorted(set().union(*usados.values())); ids = [i for i in ids if i in todas] if LIGA else ids
    pk = lambda l: struct.pack('<%dH' % (len(l) + 1), len(l), *l); cj[0] = pk(ids)
    if LIGA:
        assert len(cj) == CONJ['braga']; da = {z: sorted((set(usados[z]) | set(i for i, zs in VIZINHOS.items() if not nosso(i) and z in zs)) & set(i for i in ids if not nosso(i))) + sorted(i for i, zs in USO.items() if z in zs) for z in CONJ}; da = {z: sorted(set(da[z]) | set(i for i in PERTO.get(z, ()) if i in ids or nosso(i))) or ([50] if z in ('mina', 'gelo') else [15]) for z in CONJ}; cj[0] = pk(da['sul']); cj += [pk(da[z]) for z in list(CONJ)[1:]]
    g('0/4/3', '043', cj)
    tx = L('070'); tx[0] = nsbtx_junta.juntar(tx[0], pr[319])
    if LIGA:
        assert len(tx) == CONJ['braga']; tudo = texturas(p2, tl[106]); ESP = lambda z, s: set(f'wfall_{l}.{k}{s}' for l in 'cd' for k in range(1, 9)) if 319 in da[z] else set(); import nsbmd; M = {i: nsbmd.Modelo(pr[i]) for i in ids if not nosso(i)}; so = lambda z: nsbtx_junta.filtrar(tx[0], set(t for i in da[z] if i in M for t in M[i].tex.values()) | {'h_kage'} | ESP(z, ''), set(t for i in da[z] if i in M for t in M[i].pal.values()) | {'h_kage_pl'} | ESP(z, '_pl')); junta_ = lambda b_, l_: nsbtx_junta.juntar(b_, solto.btx(l_)) if l_ else b_; junto = {z: junta_(so(z), [t for t in tudo if any(t[0] in TEXS[i] for i in da[z] if nosso(i))]) for z in CONJ}; tx[0] = junto['sul']; tx += [junto[z] for z in list(CONJ)[1:]]
    g('0/7/0', '070', tx); an = L('107'); g('1/0/7', '107', [an[0] if i in rep else a for i, a in enumerate(an)] + [an[0]] * min(n, NOVOS)); open(RAIZ + '../fielddata/build_model/bm_field_matshp.dat', 'wb').write(solto.matshp(open(ORIG + 'bm_field_matshp.dat', 'rb').read(), min(n, NOVOS), rep))
    print('conjunto de predios:', [(len(c) // 2 - 1, sum(len(todos[i]) for i in struct.unpack('<%dH' % (len(c) // 2), c)[1:])) for c in [cj[0]] + cj[104:]], 'bytes; texturas', [len(tx[k]) for k in CONJ.values()] if LIGA else len(tx[0]), '+ mapa', [len(tl[k]) for k in (2, 3, 106, 107)])
    for x in NOMES: print('  solto', *x)
if LIGA: aplica()
