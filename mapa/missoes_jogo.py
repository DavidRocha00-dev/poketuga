"""Missoes do Ato 1 e 2 (documento "Onde se apanha cada Pokemon"): castelo de Guimaraes (urso e lince), estatua da Citania, grifo do Penedo Durao, caravela da Barra, lobo do fojo, carneiro da gruta de gelo e o dragao minhoto com o Lance.
Mapas novos: castelo (cabecalho 332, eventos 303) e clareira da Coca (333, eventos 304). Tudo o resto entra em terras ja feitas: gente, placas e figuras juntam-se em liga(), sem mexer nos ficheiros delas.
Marcas proprias: 2522 a 2545, que o jogo original nao usa."""
import struct, types, os, re, math
import zona_jogo as ZJ, volume as V, formas, rota1_jogo as R1, guiao as GU, zona_tex as ZT, rota3_jogo as R3, rota8_jogo as R8, rota6_jogo as R6, serra_jogo as SJ, aveiro_jogo as AV, grottos_jogo as GR
from zona_jogo import N, S, O, L
from braga_jogo import FB
from formas import G as GRANITO, D as TOPO
from grottos_jogo import UVT, LEVE, marca, especie
CAB = CAB_CAST = 332; EV_CAST, GUI_C, TXT_C = 303, 93, 116; CAB_COCA, EV_COCA = 333, 304
M_ = {n: 2522 + k for k, n in enumerate('ESTATUA_VISTA COLAR_DADO ESTATUA ESTATUA_APANHADA PROVA URSO LINCE LINCE_APANHADO GRIFO GRIFO_CRIA CARAVELA_HOJE_NAO LOBO_SOLTO LOBO LOBO_APANHADO LOBO_ESCONDE CARNEIRO LANCE COCA DRATINI GUARDIAO'.split())}
DIA = 2730                                                            # marca diaria (apaga-se a meia-noite): a caravela ja foi enfrentada hoje
MAFALDA, GIL, BENTO, IRM1, IRM2, LANCE = 223, 224, 227, 228, 499, 675
PERDEU = '@perdeu:\n\twhite_out\n\treleaseall\n\tend\n'; INICIO = '\tplay_se SEQ_SE_DP_SELECT\n\tlockall\n\tfaceplayer\n'; PLACA = '\tplay_se SEQ_SE_DP_SELECT\n\tlockall\n'
SIMNAO = '\ttouchscreen_menu_hide\n\tgetmenuchoice VAR_SPECIAL_RESULT\n\ttouchscreen_menu_show\n\tcompare VAR_SPECIAL_RESULT, 0\n\tgoto_if_ne @nao\n'; ESCURO = '\tclosemsg\n\tfade_screen 6, 1, 0, RGB_BLACK\n\twait_fade\n'; CLARO = '\tfade_screen 6, 1, 1, RGB_BLACK\n\twait_fade\n'
ganhou = '\tcheck_battle_won VAR_SPECIAL_RESULT\n\tcompare VAR_SPECIAL_RESULT, 0\n\tgoto_if_eq @perdeu\n'
NV = lambda n: 3 if os.environ.get('SEM_VISTA') else n      # nas copias de teste os combates unicos sao faceis
def msg(g, t, extra=''): return '\tnpc_msg %d\n' % (g.m(GU.fala(t, '') + GU.SN) if extra == '?' else g.m(t))
def luta(esp, nivel, visto, apanhado, quem):
    """combate unico: depois dele o Pokemon desaparece; fica escrito se foi apanhado, para voltar depois da Liga se nao foi."""
    return '\tplay_cry SPECIES_%s, 0\n\twait_cry\n\tclosemsg\n\tsetflag FLAG_ENGAGING_STATIC_POKEMON\n\twild_battle SPECIES_%s, %d, 0\n\tclearflag FLAG_ENGAGING_STATIC_POKEMON\n\tsetflag %d\n' % (esp, esp, NV(nivel), visto) + ganhou + ('\tget_static_encounter_outcome VAR_TEMP_x4001\n\tcompare VAR_TEMP_x4001, 4\n\tgoto_if_ne @foi\n\tsetflag %d\n@foi:\n' % apanhado if apanhado else '') + '\thide_person %d\n\treleaseall\n\tend\n' % quem + PERDEU
def oferece(g, esp, nivel, flag, depois, cheia, quem=None, sai=None):
    """da um Pokemon se houver lugar na equipa."""
    return '\tget_party_count VAR_SPECIAL_RESULT\n\tcompare VAR_SPECIAL_RESULT, 6\n\tgoto_if_ge @cheia\n\tgive_mon SPECIES_%s, %d, 0, 0, 0, VAR_SPECIAL_RESULT\n\tsetflag %d\n' % (esp, nivel, flag) + ('\thide_person %d\n' % quem if quem is not None else '') + '\tbuffer_players_name 0\n\tplay_fanfare SEQ_ME_POKEGET\n' + msg(g, depois[0]) + '\twait_fanfare\n' + ''.join(msg(g, t) for t in depois[1:]) + (GU.FIM if sai is None else '\twait_button\n' + ESCURO + '\thide_person %d\n' % sai + CLARO + '\treleaseall\n\tend\n') + '@cheia:\n' + msg(g, cheia) + GU.FIM
class Anexo(GU.Guiao):
    """acrescenta guioes e falas a um ficheiro que ja existe (numeros a seguir aos que la estao)."""
    def __init__(s, num, texto, nome, fich):
        super().__init__(num, texto, nome, ''); s.fich = 'scr_seq_%05d_%s.s' % (num, fich); s.base = open(GU.S_ + s.fich, encoding='utf-8').read(); s.n0 = s.n = len(re.findall(r'^\s*scrdef ', s.base, re.M)); s.t0 = open(GU.HG + 'text/custom/%d.txt' % texto, encoding='utf-8', newline='').read(); l = s.t0.split('\r\n'); s.p0 = len(l) - (l[-1] == '')
    def m(s, t): return super().m(t) + s.p0
    def gravar(s):
        k = s.base.index('scrdef_end'); c = s.base.rstrip(); c = c[:-len('.balign 4')].rstrip() + '\n' if c.endswith('.balign 4') else c + '\n'
        t = c[:k] + ''.join('scrdef scr_%s_%d\n' % (s.nome, i + 1) for i in range(s.n0, s.n)) + c[k:] + ''.join(s.corpo) + '\t.balign 4\n'; open(GU.HG + 'scr_seq/' + s.fich, 'w', encoding='utf-8').write(t)
        t0 = s.t0 if s.t0.endswith('\r\n') else s.t0 + '\r\n'; open(GU.HG + 'text/custom/%d.txt' % s.texto, 'w', encoding='utf-8', newline='').write(t0 + '\r\n'.join(s.msgs) + '\r\n')
        for x in s.msgs:
            for p in re.split(r'\\[nrf]', x.replace(GU.SN, '')):
                if len(re.sub(r'\{[^}]*\}', '', p)) > 38: print('LINHA COMPRIDA', s.nome, len(p), p)
# ========== figuras ==========
Q4 = [(0, 0), (120, 0), (120, 120), (0, 120)]
def chapa(F, cor, x0, z0, x1, z1, h): V.f(F, V.COR, [(x0, h, z0), (x1, h, z0), (x1, h, z1), (x0, h, z1)], UVT(cor), (0, 1, 0), (0, 1, 0))
def pata(F, cx, cz, r, cor=None, h=.04):
    """uma pegada: almofada e quatro dedos."""
    def oval(a, b, ra, rb):
        p = [(a + ra * math.cos(math.pi * k / 3), h, b + rb * math.sin(math.pi * k / 3)) for k in range(6)]
        for i in (0, 2, 4): q = [(a, h, b), p[i], p[i + 1], p[(i + 2) % 6]]; V.f(F, V.DEN if cor is None else V.COR, q, Q4 if cor is None else UVT(cor), (0, 1, 0), (0, 1, 0))
    oval(cx, cz + r * .25, r * .55, r * .5)
    for a, b in ((-.7, -.35), (-.25, -.75), (.25, -.75), (.7, -.35)): oval(cx + a * r, cz + b * r, r * .22, r * .26)
def pegadas(r, passos, cor=None):
    def f(F, x, y):
        for a, b in passos: pata(F, x + a, y + b, r, cor)
    return f
def queimada(F, x, y):
    """tronco queimado, partido a meia altura, com cinza a volta e brasas."""
    cx, cz = x + .55, y + .6; C5, C8 = UVT(5), UVT(9)
    V.disco(F, cx, cz, .62, .035, V.DEN, 10, Q4); V.disco(F, cx, cz + .04, .4, .045, V.DEN, 8, Q4)
    V.torno(F, cx, cz, [(.34, 0), (.25, .2), (.21, .9), (.25, 1.15), (.12, 1.5), (.02, 1.75)], V.COR, 8, C5); V.torno(F, cx - .12, cz - .05, [(.1, 1.0), (.03, 1.55)], V.COR, 5, C5)
    V.f(F, V.COR, [(cx + .15, .95, cz + .05), (cx + .62, 1.45, cz), (cx + .58, 1.5, cz), (cx + .15, 1.12, cz + .05)], C5, (0, .5, .8), (0, 0, 1)); V.f(F, V.COR, [(cx - .15, .6, cz + .05), (cx - .6, .98, cz), (cx - .56, 1.04, cz), (cx - .15, .76, cz + .05)], C5, (0, .5, .8), (0, 0, 1))
    for a, h in ((-.07, .3), (.09, .55), (.0, .8)): V.f(F, V.COR, [(cx + a - .035, h, cz + .3 - h * .07), (cx + a + .035, h + .05, cz + .3 - h * .07), (cx + a + .03, h + .2, cz + .28 - h * .07), (cx + a - .02, h + .16, cz + .28 - h * .07)], UVT(2), (0, 1, .6), (0, 0, 1))
    for a, b, c in ((-.42, .2, 2), (.4, .28, 4), (.1, .46, 2), (-.2, .42, 4)): V.torno(F, cx + a, cz + b, [(.06, .03), (.05, .09), (.01, .12)], V.COR, 5, UVT(c))
    V.sombra(F, x + .2, y + .3, x + .95, y + .95, .1, .25)
def lareira_(F, x, y): queimada(F, x, y)
def ninho(F, x, y):
    """ninho grande de ramos sobre pedras, aberto em cima: a cria fica la dentro. 1 x 1."""
    cx, cz = x + .5, y + .5
    for k in range(9): t = 2 * math.pi * k / 9; V.torno(F, cx + .98 * math.cos(t), cz + .78 * math.sin(t), [(.24, 0), (.22, .1), (.06, .2)], V.PED, 6)
    for k in range(18):
        t = 2 * math.pi * k / 18; a = .84 + .07 * (k % 3); c, s = math.cos(t), math.sin(t); d = .34 if k % 2 else -.3; h = .1 + .06 * (k % 3)
        V.f(F, V.COR, [(cx + a * c, h, cz + a * s * .86), (cx + a * c - s * d, h + .1, cz + (a * s + c * d) * .86), (cx + a * c * .95 - s * d, h + .2, cz + (a * s + c * d) * .84), (cx + a * c * .95, h + .12, cz + a * s * .84)], UVT((11, 10, 11)[k % 3]), (c, .6, s), (c, .5, s))
    V.disco(F, cx, cz, .8, .06, V.COR, 10, UVT(10)); V.sombra(F, x - .45, y - .2, x + 1.45, y + 1.3, .1, .2)
def pedestal(F, x, y):
    """base redonda de granito com musgo: a estatua da Citania esta em cima."""
    cx, cz = x + .5, y + .52; V.torno(F, cx, cz, [(.72, 0), (.7, .1), (.58, .14)], V.PED, 12, topo=V.LAJE); V.anel_ = None
    for a, b in ((-.62, .22), (.58, .3), (-.1, .62)): V.moita(F, cx + a, cz + b, .15, .1, .12, 0, n=6, aneis=LEVE)
    V.sombra(F, x - .2, y, x + 1.2, y + 1.1, .1, .2)
def mastro(F, x, y):
    """posto do banheiro: mastro com a bandeira enrolada, boia e quadro dos avisos."""
    F.caixa_de(V.COR, V.tinta(0), x + .1, y + .4, x + .2, y + .5, 1.5); F.caixa_de(V.COR, V.tinta(0), x + 1.1, y + .4, x + 1.2, y + .5, 1.5); F.caixa_de(V.COR, V.tinta(1), x + .02, y + .42, x + 1.28, y + .52, .78, base=.62)
    V.f(F, V.COR, [(x + .12, 1.32, y + .54), (x + .8, 1.32, y + .54), (x + .8, .7, y + .54), (x + .12, .7, y + .54)], UVT(15), (0, .5, .8), (0, 0, 1))
    for h in (1.2, 1.06, .92): V.f(F, V.COR, [(x + .2, h, y + .55), (x + .7, h, y + .55), (x + .7, h - .05, y + .55), (x + .2, h - .05, y + .55)], UVT(5), (0, .5, .8), (0, 0, 1))
    for k in range(10):
        t, s = 2 * math.pi * k / 10, 2 * math.pi * (k + 1) / 10; P = lambda a, r: (x + 1.02 + r * math.cos(a), 1.02 + r * math.sin(a), y + .56); V.f(F, V.COR, [P(t, .2), P(s, .2), P(s, .1), P(t, .1)], UVT(2 if k % 4 < 2 else 0), (0, .5, .8), (0, 0, 1))
    V.torno(F, x + 1.6, y + .5, [(.12, 0), (.05, .12), (.05, 2.7), (.09, 2.74), (.02, 2.86)], V.COR, 7, UVT(0)); V.torno(F, x + 1.6, y + .55, [(.05, 1.7), (.13, 1.8), (.12, 2.45), (.03, 2.55)], V.COR, 7, UVT(1)); V.sombra(F, x + .05, y + .35, x + 1.3, y + .6, .1, .2)
def racha(F, x, y):
    """parede de gelo mais fina: uma racha comprida que se abre em ramos, com lascas claras dos lados. Encosta a face sul do mosaico."""
    Z = lambda h: y + 1.33 - .15 * h; n, fo = (0, .5, .8), (0, 0, 1)
    def risco(P, l, c, d=0):
        for (a, h), (b, k) in zip(P, P[1:]): V.f(F, V.COR, [(x + a - l, h, Z(h) + d), (x + a + l, h, Z(h) + d), (x + b + l, k, Z(k) + d), (x + b - l, k, Z(k) + d)], UVT(c), n, fo)
    for k, c, d in ((1.0, 8, 0), (.72, 13, .02), (.4, 5, .04)):      # fenda em cunha, aberta em baixo: gelo claro no rebordo, azul fundo e escuro ao meio
        E = [(.58, 1.5), (.3, .9), (.4, .72), (.1, .0)]; D = [(.58, 1.5), (.68, 1.0), (.58, .8), (.92, .0)]; m = .52; q = lambda a, h: (x + m + (a - m) * k, h * (.55 + .45 * k), Z(h) + d)
        for a, b, e, g_ in zip(E, E[1:], D, D[1:]): V.f(F, V.COR, [q(*a), q(*e), q(*g_), q(*b)], UVT(c), n, fo)
def espantalho(F, x, y):
    """boneco de treino: poste, travessa, saco de palha com alvo."""
    cx, cz = x + .5, y + .55; V.torno(F, cx, cz, [(.2, 0), (.09, .08), (.08, 1.0)], V.COR, 6, UVT(11)); F.caixa_de(V.COR, V.tinta(11), cx - .5, cz - .05, cx + .5, cz + .05, .1, base=.86); V.torno(F, cx, cz, [(.16, .36), (.3, .5), (.3, .9), (.16, 1.04)], V.COR, 9, UVT(10)); V.torno(F, cx, cz, [(.1, 1.06), (.19, 1.14), (.19, 1.36), (.05, 1.48)], V.COR, 8, UVT(15))
    for r, c, d in ((.2, 0, .32), (.13, 2, .335), (.06, 0, .35)): V.f(F, V.COR, [(cx - r, .7, cz + d), (cx, .7 + r, cz + d), (cx + r, .7, cz + d), (cx, .7 - r, cz + d)], UVT(c), (0, .5, .8), (0, 0, 1))
    V.sombra(F, x + .15, y + .3, x + .85, y + .9, .1, .2)
def tocha(F, x, y):
    """braseiro de ferro com lume."""
    cx, cz = x + .5, y + .55
    for t in (.5, 2.6, 4.7): a, b = .26 * math.cos(t), .2 * math.sin(t); V.f(F, V.COR, [(cx + a - .03, 0, cz + b), (cx + a + .03, 0, cz + b), (cx + a * .4 + .03, .7, cz + b * .4), (cx + a * .4 - .03, .7, cz + b * .4)], UVT(5), (0, .6, .8), (0, 0, 1))
    V.torno(F, cx, cz, [(.1, .62), (.28, .78), (.3, .92)], V.COR, 9, UVT(5)); V.disco(F, cx, cz, .27, .9, V.COR, 8, UVT(11)); V.torno(F, cx, cz, [(.2, .9), (.22, 1.02), (.1, 1.28), (.01, 1.48)], V.COR, 7, UVT(2)); V.torno(F, cx + .02, cz + .09, [(.12, .9), (.14, 1.0), (.06, 1.2), (.01, 1.32)], V.COR, 6, UVT(4)); V.sombra(F, x + .2, y + .35, x + .8, y + .85, .1, .2)
def brasao(F, cx, z, h, k=1.0):
    """escudo de Portugal velho: campo de prata com cinco escudetes azuis em cruz."""
    def esc(a, b, r, c, d): V.f(F, V.COR, [(a - r, b + r, z + d), (a + r, b + r, z + d), (a + r, b - r * .3, z + d), (a - r, b - r * .3, z + d)], UVT(c), (0, .5, .8), (0, 0, 1)); V.f(F, V.COR, [(a - r, b - r * .3, z + d), (a + r, b - r * .3, z + d), (a + .02 * k, b - r * 1.25, z + d), (a - .02 * k, b - r * 1.25, z + d)], UVT(c), (0, .5, .8), (0, 0, 1))
    esc(cx, h, .56 * k, 10, .04); esc(cx, h, .5 * k, 0, .1)
    for a, b in ((0, .3), (-.29, .02), (0, .02), (.29, .02), (0, -.26)): esc(cx + a * k, h + b * k, .125 * k, 1, .17)
def escudo_chao(F, x, y):
    """escudete azul embutido no lajedo."""
    V.f(F, V.COR, [(x + .18, .06, y + .15), (x + .82, .06, y + .15), (x + .82, .06, y + .6), (x + .18, .06, y + .6)], UVT(1), (0, 1, 0), (0, 1, 0)); V.f(F, V.COR, [(x + .18, .06, y + .6), (x + .82, .06, y + .6), (x + .52, .06, y + .95), (x + .48, .06, y + .95)], UVT(1), (0, 1, 0), (0, 1, 0))
    for a, b in ((.36, .3), (.64, .3), (.5, .45), (.36, .58), (.64, .58)): V.disco(F, x + a, y + b, .055, .075, V.COR, 6, UVT(0))
def trono(F, x, y):
    """trono de pedra vazio, com a espada espetada a frente. 3 x 1."""
    m = x + 1.5; z = y + .9; F.caixa(m - 1.5, y, m + 1.5, z + .1, .18); F.caixa(m - .8, y + .05, m + .8, z - .1, .5, base=.18); F.caixa(m - .8, y - .05, m + .8, y + .28, 1.9, base=.18)
    for s in (-1, 1): F.caixa(m + s * .68 - .16, y + .1, m + s * .68 + .16, z, .86, base=.18); V.torno(F, m + s * .68, y + .12, [(.14, 2.06), (.18, 2.2), (.02, 2.45)], V.PED, 7)
    V.f(F, V.COR, [(m - .48, .69, y + .3), (m + .48, .69, y + .3), (m + .48, .69, z - .1), (m - .48, .69, z - .1)], UVT(2), (0, 1, 0), (0, 1, 0)); V.f(F, V.COR, [(m - .48, 1.75, y + .3), (m + .48, 1.75, y + .3), (m + .48, .69, y + .3), (m - .48, .69, y + .3)], UVT(2), (0, .5, .8), (0, 0, 1)); brasao(F, m, y + .32, 1.35, .5); V.sombra(F, m - 1.5, y, m + 1.5, z + .1, .15, .3)
def pano(F, cx, z, h0, h1, c, d, w=.42):
    """estandarte pendurado com cruz."""
    V.f(F, V.COR, [(cx - w, h1, z + .1), (cx + w, h1, z + .1), (cx + w, h0 + .2, z + .12), (cx - w, h0 + .2, z + .12)], UVT(c), (0, .5, .8), (0, 0, 1)); V.f(F, V.COR, [(cx - w, h0 + .2, z + .12), (cx + w, h0 + .2, z + .12), (cx + .02, h0 - .12, z + .12), (cx - .02, h0 - .12, z + .12)], UVT(c), (0, .5, .8), (0, 0, 1)); m = (h0 + h1) / 2 + .1
    for a, b, a1, b1 in ((-.07, -.42, .07, .42), (-.28, .02, .28, .16)): V.f(F, V.COR, [(cx + a, m + b1, z + .14), (cx + a1, m + b1, z + .14), (cx + a1, m + b, z + .14), (cx + a, m + b, z + .14)], UVT(d), (0, .5, .8), (0, 0, 1))
    F.caixa_de(V.COR, V.tinta(11), cx - w - .1, z, cx + w + .1, z + .14, .09, base=h1)
PASSOS = ((.25, .8), (.68, .45)); ZJ.FIGURAS.update(patas_neve=pegadas(.2, PASSOS), patas_neve2=pegadas(.2, ((.3, .3), (.72, .75))), patas_coca=pegadas(.42, ((.3, .72), (.74, .2))), queimada=queimada, espantalho=espantalho, tocha=tocha, trono=trono, escudo_chao=escudo_chao, racha=racha); ZJ.TAMANHO.update(patas_neve=(0, 0), patas_neve2=(0, 0), patas_coca=(0, 0), trono=(3, 1), escudo_chao=(0, 0), racha=(1, 1))
# ========== castelo ==========
X0, X1, Y0, Y1 = 6, 25, 9, 23; K0, K1, KY0, KY1 = 42, 53, 9, 18          # patio de armas e sala escondida (segundo bloco)
FIG_C = [('espantalho', 7, 12), ('espantalho', 7, 15), ('espantalho', 7, 18), ('poco', 22, 19), ('tocha', 13, 9), ('tocha', 18, 9), ('banco', 23, 13), ('trono', 47, 9), ('tocha', 43, 10), ('tocha', 52, 10), ('tocha', 43, 16), ('tocha', 52, 16)] + [('escudo_chao', x, y) for x, y in ((48, 12), (47, 13), (48, 13), (49, 13), (48, 14))]
def grelha_c():
    g = [['arvore'] * 64 for _ in range(32)]
    for y in range(32):
        for x in range(64):
            if 2 <= x <= 29 and 2 <= y <= 27 or 36 <= x <= 63: g[y][x] = 'calcada'
    for a, b, c, d in ((6, 10, 9, 21), (20, 17, 25, 23), (21, 11, 25, 15)):       # relva gasta nos cantos do patio
        for y in range(b, d + 1):
            for x in range(a, c + 1): g[y][x] = 'erva'
    return g
def torreao(F, cx, cz, h):
    V.torno(F, cx, cz, [(1.5, 0), (1.4, .4), (1.36, h - .5), (1.52, h - .35), (1.52, h)], V.PED, 14)
    for r, m, dh in ((1.5, V.LAJE, 0), ):                              # topo lajeado: as lajes seguem as do adarve
        P = lambda k: (cx + r * math.cos(math.pi * k / 7), cz + r * math.sin(math.pi * k / 7)); uv = lambda a, b: (int((a - cx + 1.5) * 256), int((b - cz + 1.5) * 256))
        for k in range(0, 14, 2): q = [(cx, cz), P(k), P(k + 1), P(k + 2)]; V.f(F, m, [(a, h + dh, b) for a, b in q], [uv(a, b) for a, b in q], (0, 1, 0), (0, 1, 0))
    V.f(F, V.DEN, [(cx - 1.2, h + .03, cz + .62), (cx + 1.2, h + .03, cz + .62), (cx + .8, h + .03, cz + 1.2), (cx - .8, h + .03, cz + 1.2)], Q4, (0, 1, 0), (0, 1, 0))
    for i in range(8): t = math.pi * (i - .5) / 7; F.caixa(cx + 1.32 * math.cos(t) - .2, cz + 1.32 * math.sin(t) - .16, cx + 1.32 * math.cos(t) + .2, cz + 1.32 * math.sin(t) + .14, .42, base=h)
    V.seteira(F, cx, cz + 1.4, h * .45)
def muralha_n(F, a, b, zf, h, e=2.4):
    """pano de muralha visto de dentro: soco, cordao, adarve e ameias."""
    F.caixa(a, zf - e, b, zf, h); V.moldura(F, a, b, zf, h - .34, h - .1, .12); V.moldura(F, a, b, zf, .0, .22, .1); u = a + .2
    while u < b - .5: V.ameia(F, u, u + .6, zf - .34, zf, h); u += 1.05
def extra_c(s, F, c, r, aqui):
    if (c, r) == (0, 0):
        for a, b in ((2, 13), (19, 30)):
            with s.solto('muro norte', (a + b) / 2, 8): muralha_n(F, a, b, 9, 3.0)
        with s.solto('menagem', 16, 8):
            t0, t1, z = 12.6, 19.4, 9.02; F.caixa(t0, 3.4, t1, z, 6.4); V.moldura(F, t0, t1, z, 5.9, 6.2, .16)
            for h in (2.3, 4.1): V.moldura(F, t0, t1, z, h, h + .16, .09)
            for k in range(7): u = t0 + .18 + k * .96; V.ameia(F, u, u + .62, z - .36, z, 6.4, .46)
            V.portal(F, V.VB, (1, 32, 31, 64), 15.1, 16.9, z, 0, 2.15, .62, .16, .14)
            for u in (13.7, 18.3): V.seteira(F, u, z, 2.75); pano(F, u, z, .9, 2.1, 0, 2, .36)
            V.seteira(F, 16, z, 4.6); brasao(F, 16, z + .04, 3.25, .9); V.sombra(F, t0, 3.4, t1, z + .1, .3, .9)
        with s.solto('brasao solto', 22.5, 8.5):                          # a pedra solta: brasao num nicho, com o chao gasto a frente
            z = 9.04; F.caixa(21.75, z - .1, 23.25, z + .12, .22, base=.3); F.caixa(21.75, z - .1, 21.95, z + .12, 1.5, base=.5); F.caixa(23.05, z - .1, 23.25, z + .12, 1.5, base=.5); F.caixa(21.65, z - .1, 23.35, z + .16, .2, base=1.95); brasao(F, 22.5, z + .02, 1.3, 1.0)
            V.f(F, V.DEN, [(21.9, .05, z + .08), (23.1, .05, z + .08), (22.9, .05, z + .5), (22.1, .05, z + .5)], Q4, (0, 1, 0), (0, 1, 0))
        for x, l in ((2.6, 1), (27.0, 0)):
            with s.solto('muro lado', x + 1.2, 16.5, 'muro lado %d' % l): F.caixa(x, 10.05, x + 2.9 if l else x + 2.4, 24, 3.0); [F.caixa(x + (2.5 if l else 0), 10.4 + 1.2 * k, x + (2.9 if l else .4), 11.1 + 1.2 * k, .4, base=3.0) for k in range(11)]
        for a, b in ((2.6, 14.6), (17.4, 29.4)):
            with s.solto('muro sul', (a + b) / 2, 25): F.caixa(a, 24.1, b, 26.4, 1.5); [V.ameia(F, a + .2 + 1.05 * k, a + .8 + 1.05 * k, 26.1, 26.4, 1.5) for k in range(11)]; [V.ameia(F, a + .2 + 1.05 * k, a + .8 + 1.05 * k, 24.1, 24.4, 1.5) for k in range(11)]
        for k, (x, z) in enumerate(((4.3, 8.6), (27.7, 8.6))):
            with s.solto('torreao', x, z, 'torreao'): torreao(F, x, z, 4.4)
        with s.solto('soleira', 16, 24.5): F.tampo(GRANITO, 14.6, 24, 17.4, 27.4, .05)
    else:
        for a, b in ((38, 46.5), (50.5, 58)):
            with s.solto('parede sala', (a + b) / 2, 8): F.caixa(a, 7.4, b, 9, 2.7); V.moldura(F, a, b, 9, 2.3, 2.52, .12); V.moldura(F, a, b, 9, 0, .22, .1)
        with s.solto('fundo sala', 48.5, 8):
            F.caixa(46.5, 7.4, 50.5, 8.9, 3.3); V.moldura(F, 46.5, 50.5, 8.9, 2.95, 3.2, .14); V.anel(F, 48.5, 1.5, 1.5, 1.3, .18, 8.92, .12)
            for u in (46.75, 50.25): V.coluna(F, u, 9.05, .17, .2, 1.9, 4)
        for u, c in ((44.4, 1), (53.0 - .4, 1)):
            with s.solto('pano sala', u, 8.8): pano(F, u, 9.02, .8, 2.1, 0, 2, .4)
        for x, l in ((38, 1), (54, 0)):
            with s.solto('lado sala', x + 2, 14, 'lado sala %d' % l): F.caixa(x + (3.2 if l else 0), 9, x + (4 if l else .8), 20.2, 2.7)
        for a, b in ((42, 47), (50, 54)):
            with s.solto('sul sala', (a + b) / 2, 20): F.caixa(a, 19.1, b, 20.2, 1.7)
        with s.solto('escuro sala', 48.5, 14):                          # a sala fica dentro da muralha: a volta dela so se ve o escuro da pedra
            for q in ((35.4, 0, 64, 7.4, 2.75), (35.4, 7.4, 41.2, 32, 2.74), (54.8, 7.4, 64, 32, 2.74), ): chapa(F, 5, *q)
            for q in ((38, 20.2, 47.06, 32, 1.76), (49.94, 20.2, 58, 32, 1.76), (46.9, 21.2, 50.1, 32, .6)): F.caixa_de(V.COR, V.tinta(5), *q)
        with s.solto('soleira sala', 48.5, 20): F.tampo(GRANITO, 47, 19, 50, 21.4, .05)
PC = types.SimpleNamespace(W=64, H=32, PREDIOS=[], grelha=grelha_c, altura=lambda x, y: 0, FIGURAS=FIG_C)
def mais_c(s, t, poe, fecha, predio, res):
    ZJ.fecha_figuras(PC, fecha); fecha(2, 2, 29, Y0 - 1); fecha(2, Y0, X0 - 1, 27); fecha(X1 + 1, Y0, 29, 27); fecha(X0, Y1 + 1, X1, 27); fecha(36, 0, 63, KY0 - 1); fecha(36, KY0, K0 - 1, 31); fecha(K1 + 1, KY0, 63, 31); fecha(K0, KY1 + 1, K1, 31); fecha(12, 9, 12, 9); fecha(19, 9, 19, 9)
    for x, y in ((15, 24), (16, 24), (48, 19), (49, 19)): res[(x, y)] = ZJ.VIRADA['S']
ZC = ZJ.Zona('castelo', PC, 0, 0, CAB_CAST, 127, None, desenhos={'extra': extra_c}, mais=mais_c); ZC.VIZ = []
# ========== clareira da Coca ==========
LARG = {6: (12, 19), 8: (10, 21), 10: (8, 23), 12: (8, 23), 14: (8, 23), 16: (10, 21), 18: (12, 19)}
FIG_K = [('queimada', 9, 11), ('queimada', 22, 10), ('queimada', 11, 8), ('queimada', 20, 15), ('queimada', 9, 15), ('queimada', 21, 8), ('patas_coca', 13, 12), ('patas_coca', 18, 14), ('patas_coca', 12, 16), ('patas_coca', 15, 20), ('patas_coca', 16, 22), ('penedo1', 18, 7), ('cepo', 20, 17), ('cogu_a', 11, 17), ('patas_coca', 16, 8)]
def grelha_k():
    g = [['arvore'] * 32 for _ in range(32)]
    for y in range(6, 32):
        a, b = LARG.get(y // 2 * 2, (14, 17))
        for x in range(a, b + 1): g[y][x] = 'terra' if (y >= 13 and 15 <= x <= 16) or ((x - 15.5) / 5.2) ** 2 + ((y - 11) / 3.4) ** 2 < 1 else 'erva'
    return g
PK = types.SimpleNamespace(W=32, H=32, PREDIOS=[], grelha=grelha_k, altura=lambda x, y: 0, FIGURAS=FIG_K)
def mais_k(s, t, poe, fecha, predio, res):
    ZJ.fecha_figuras(PK, fecha)
    for x in (15, 16): res[(x, 23)] = ZJ.VIRADA['S']; fecha(x, 24, x, 31)
    for x in (14, 17): fecha(x, 20, x, 31)
ZK = ZJ.Zona('coca', PK, 0, 0, CAB_COCA, 128, None, mais=mais_k); ZK.VIZ = []
ZONAS = [ZC, ZK]; EV = {CAB_CAST: EV_CAST, CAB_COCA: EV_COCA}
def novas_c(pk):
    t = ZT.tons(pk, .5, (.9, .86, .78), mais={'road01_r': lambda c: c}); g_, c, tr = t[('road01_r', 'road01_r')]; t[('road01_r', 'road01_r')] = (g_, ZT.bordo(ZT.PAL_GASTA)(c), tr); return {**t, ('road01', 'road01'): (ZT.pedra_gasta, ZT.PAL_GASTA, 0)}
def novas_k(pk): return {**ZT.tons(pk, .42, (.62, .56, .5), alvo=(104, 128, 78))}
TEXTURAS = [novas_c, novas_k]
# ========== falas e guioes ==========
g = GU.Guiao(GUI_C, TXT_C, 'missoes', 'Castelo de Guimaraes e clareira da Coca'); F_ = M_
# --- Guimaraes ---
gg = Anexo(850, 550, 'guimis', 'guimaraes'); CAB_GUIM = 67
TRANSPORTE = '\tplay_se SEQ_SE_DP_KAIDAN2\n' + ESCURO.replace('\tclosemsg\n', '') + '\twarp %d, 0, %d, %d, 0\n' + CLARO + '\treleaseall\n\tend\n'
G_PORTAO = gg.novo(PLACA + '\tgoto_if_set %d, @abre\n' % F_['PROVA'] + msg(gg, 'O portão do castelo de Guimarães. Está fechado por dentro.|O homem da capa branca não tira os olhos de ti.') + GU.FIM + '@abre:\n' + TRANSPORTE % (CAB_CAST, 15, 22))
G_BENTO = gg.novo(INICIO + msg(gg, 'Alto! Este portão só abre a quem a Ordem chamar.|Sou o Sargento Bento, da Ordem dos Templários. Foi aqui que Portugal começou, e há quem ande a rondar o que cá ficou.|A Ordem precisa de gente nova com coragem. Queres fazer a prova?', '?') + SIMNAO + msg(gg, 'Assim é que se fala! São dois escudeiros e depois eu.|Entra, que o portão abre-se para ti.') + '\twait_button\n\tclosemsg\n\tsetflag %d\n\tplay_se SEQ_SE_DP_KAIDAN2\n' % F_['PROVA'] + ESCURO.replace('\tclosemsg\n', '') + '\twarp %d, 0, 15, 22, 0\n' % CAB_CAST + CLARO + '\treleaseall\n\tend\n@nao:\n' + msg(gg, 'Pensa bem. O castelo está cá há mil anos, pode esperar mais um dia.') + GU.FIM)
G_BENTO2 = g.novo(INICIO + '\tgoto_if_set %d, @fim\n\tgoto_if_defeated %d, @premio\n\tgoto_if_not_defeated %d, @falta\n\tgoto_if_not_defeated %d, @falta\n' % (F_['URSO'], BENTO, MAFALDA, GIL) + msg(g, 'Venceste a Mafalda e o Gil. Muito bem!|Agora sou eu. E eu não facilito nem ao meu pai.|Em guarda!') + '\tclosemsg\n\ttrainer_battle %d, 0, 0, 0\n' % BENTO + ganhou + '\tsettrainerflag %d\n@premio:\n' % BENTO + msg(g, 'Passaste a prova! Há anos que não via ninguém lutar assim neste pátio.|Este ursinho nasceu dentro destas muralhas. Diz-se que descende do urso do primeiro rei.|Precisa de quem o leve a ver o reino. Fica contigo!') + oferece(g, 'SKIDDO', 10, F_['URSO'], [GU.N + ' recebeu um Cubsquire!', 'Trata-o bem. Quando crescer, vai querer uma espada. Mas isso é outra história.'], 'Ah! Já tens seis Pokémon contigo.|Deixa um no Centro e volta cá. O ursinho espera.')
    + '@falta:\n' + msg(g, 'Calma! Primeiro os dois escudeiros: a Mafalda e o Gil.|Só depois é que falas comigo.') + GU.FIM + '@fim:\n' + msg(g, 'O portão fica aberto para ti. És da casa.|Há quem jure que o brasão da parede tem uma pedra solta. Eu cá nunca ouvi falar de nada. Percebes?') + GU.FIM + PERDEU)
G_BRASAO = g.novo(PLACA + msg(g, 'O brasão do primeiro rei: cinco escudos azuis em cruz.|As lajes aqui à frente estão gastas, como se houvesse uma porta. A pedra do meio abana!|Empurras?', '?') + SIMNAO + '\tclosemsg\n\tplay_se SEQ_SE_GS_KI_UGOKU\n\tscreen_shake 2, 0, 6, 2\n\twait 20, VAR_SPECIAL_RESULT\n' + TRANSPORTE % (CAB_CAST, 48, 18) + '@nao:\n\tclosemsg\n\treleaseall\n\tend\n')
G_LINCE = g.novo(INICIO + msg(g, 'Um lince dourado guarda o trono vazio.|Tem uma coroa na cabeça e não se desvia um passo!') + luta('RABOOT', 10, F_['LINCE'], F_['LINCE_APANHADO'], 3))
G_TRONO = g.placa('Um trono de pedra, vazio.\\nEm baixo lê-se: PARA QUEM VOLTAR'); G_POCO = g.fala('O poço do castelo. Lá no fundo brilha uma moeda.|Ou um olho. É melhor não perguntar.'); G_BONECO = g.fala('Um boneco de treino cheio de palha.|Está mais cansado do que os escudeiros.')
# --- Citania e ourives ---
g2 = Anexo(227, 375, 'r2mis', 'rota2')
G_EST = g2.novo(PLACA + '\thasitem ITEM_RED_CHAIN, 1, VAR_SPECIAL_RESULT\n\tcompare VAR_SPECIAL_RESULT, 1\n\tgoto_if_eq @tem\n\tsetflag %d\n' % F_['ESTATUA_VISTA'] + ('\tgiveitem ITEM_RED_CHAIN, 1, VAR_SPECIAL_RESULT\n' if os.environ.get('SEM_VISTA') else '') + msg(g2, 'Um guerreiro pequenino de granito, com escudo redondo.|Tem dois mil anos e o pescoço gasto. Dantes usava ali um colar!|Um ourives era capaz de fazer outro igual.') + GU.FIM + '@tem:\n' + msg(g2, 'O guerreiro de granito continua sem colar.|Pões-lhe o colar de filigrana ao pescoço?', '?') + SIMNAO + '\ttakeitem ITEM_RED_CHAIN, 1, VAR_SPECIAL_RESULT\n' + msg(g2, 'O fio de ouro brilha... A pedra estala!|O guerreiro abriu os olhos!') + luta('SCATTERBUG', 22, F_['ESTATUA'], F_['ESTATUA_APANHADA'], 7) + '@nao:\n\tclosemsg\n\treleaseall\n\tend\n')
G_OURO = R8.CASA[374]; _c = R8.g.corpo[G_OURO - 1]; assert _c.count('\tfaceplayer\n') == 1; _a = '_rota8%d_' % G_OURO
R8.g.corpo[G_OURO - 1] = _c.replace('\tfaceplayer\n', '\tfaceplayer\n\tgoto_if_unset %d, %ssegue\n\tgoto_if_set %d, %ssegue\n' % (F_['ESTATUA_VISTA'], _a, F_['COLAR_DADO'], _a) + msg(R8.g, 'Uma estátua da Citânia sem colar? Conta, conta!|O meu avô tinha um desenho disso. Um torque, chamavam-lhe. Os guerreiros nunca o tiravam.|Dá-me um instante... Fio de ouro, duas voltas, e as pontas em botão. Cá está! Leva-lho, e não me deves nada.') + '\tgoto_if_no_item_space ITEM_RED_CHAIN, 1, %scheio\n\tcallstd std_give_item_verbose\n\tsetflag %d\n' % (_a, F_['COLAR_DADO']) + msg(R8.g, 'Põe-lho ao pescoço e vê o que acontece.|Eu cá não queria estar à frente dele!') + GU.FIM + '%ssegue:\n' % _a)
# --- Penedo Durao ---
G_GRIFO = R6.g.novo(INICIO + msg(R6.g, 'Um grifo enorme vigia o rio de asas abertas.|Os barcos lá em baixo não passam, e tu também não!|Está a proteger o ninho. Fazes-lhe frente?', '?') + SIMNAO + '\tplay_cry SPECIES_SLURPUFF, 0\n\twait_cry\n\tclosemsg\n\tsetflag %d\n\tsetflag FLAG_ENGAGING_STATIC_POKEMON\n\twild_battle SPECIES_SLURPUFF, %d, 0\n\tclearflag FLAG_ENGAGING_STATIC_POKEMON\n\tclearflag %d\n' % (F_['GUARDIAO'], NV(24), F_['GUARDIAO']) + ganhou + '\tget_static_encounter_outcome VAR_TEMP_x4001\n\tcompare VAR_TEMP_x4001, 1\n\tgoto_if_ne @ficou\n\tsetflag %d\n' % F_['GRIFO'] + msg(R6.g, 'O grifo baixou a cabeça. Olhou para o ninho e depois para ti.|Confia em ti! Levantou voo por cima do Douro.') + '\twait_button\n' + ESCURO + '\thide_person 20\n' + CLARO + '\treleaseall\n\tend\n@ficou:\n' + msg(R6.g, 'O grifo voltou ao seu posto.') + GU.FIM + '@nao:\n\tclosemsg\n\treleaseall\n\tend\n' + PERDEU)
G_CRIA = R6.g.novo(INICIO + '\tgoto_if_set %d, @livre\n' % F_['GRIFO'] + msg(R6.g, 'Há uma cria no ninho! Espreita-te por cima dos ramos.|O grifo adulto não te deixa chegar mais perto.') + GU.FIM + '@livre:\n' + msg(R6.g, 'A cria de grifo saltou do ninho e veio cheirar-te as mãos.|Levas a cria contigo?', '?') + SIMNAO + oferece(R6.g, 'SWIRLIX', 18, F_['GRIFO_CRIA'], [GU.N + ' ficou com o Gryphlet!', 'Lá no alto ouviu-se um grito comprido. Parecia um adeus.'], 'Já levas seis Pokémon. Não há lugar para a cria.|Ela encolheu-se no ninho, à tua espera.', 21) + '@nao:\n' + msg(R6.g, 'A cria voltou para o ninho. Não tira os olhos de ti.') + GU.FIM)
# --- Praia da Barra ---
G_CARAV = AV.g.novo(INICIO + msg(AV.g, 'Uma caravela-portuguesa deu à costa! A vela roxa ainda mexe.|Não toques nos fios! Ah... Ela é que te tocou a ti!') + luta('GOOMY', 26, DIA, None, 20).replace('\thide_person', '\tsetflag %d\n\thide_person' % F_['CARAVELA_HOJE_NAO']))
G_POSTO = AV.g.novo(PLACA + '\tget_weekday VAR_TEMP_x4001\n\tcompare VAR_TEMP_x4001, 2\n\tgoto_if_eq @roxa\n\tcompare VAR_TEMP_x4001, 6\n\tgoto_if_eq @roxa\n' + msg(AV.g, 'Aviso do banheiro: hoje o mar está calmo e a areia está limpa.|Às terças e sábados a maré traz caravelas. Cuidado com os pés!') + GU.FIM + '@roxa:\n' + msg(AV.g, 'Aviso do banheiro: hoje há caravelas na areia!|Não mexer, não pisar e não fazer festas.') + GU.FIM)
G_AVINI = AV.g.novo('\tsetflag %d\n\tgoto_if_set %d, @fim\n\tget_weekday VAR_TEMP_x4001\n\tcompare VAR_TEMP_x4001, 2\n\tgoto_if_eq @roxa\n\tcompare VAR_TEMP_x4001, 6\n\tgoto_if_ne @fim\n@roxa:\n\tclearflag %d\n@fim:\n\tend\n' % (F_['CARAVELA_HOJE_NAO'], DIA, F_['CARAVELA_HOJE_NAO']))
# --- Fojo e Torre ---
g3 = Anexo(230, 378, 'r3mis', 'rota3'); HORAS = '\tGetHour VAR_SPECIAL_x8000\n\tcompare VAR_SPECIAL_x8000, 20\n\tgoto_if_ge @noite\n\tcompare VAR_SPECIAL_x8000, 4\n\tgoto_if_lt @noite\n'
G_FOJO = g3.novo(INICIO + HORAS + msg(g3, 'Uma cria de lobo está presa no fundo do fojo!|Está a dormir toda encolhida. De dia não há maneira de a acordar.|Talvez de noite...') + GU.FIM + '@noite:\n' + msg(g3, 'A cria de lobo está acordada. Uiva baixinho e raspa nas pedras.|Afastas as pedras para ela sair?', '?') + SIMNAO + '\tclosemsg\n\tplay_se SEQ_SE_GS_KI_UGOKU\n\twait 20, VAR_SPECIAL_RESULT\n\tplay_cry SPECIES_TREVENANT, 0\n\twait_cry\n\tfade_screen 6, 1, 0, RGB_BLACK\n\twait_fade\n\tsetflag %d\n\thide_person 11\n' % F_['LOBO_SOLTO'] + CLARO + msg(g3, 'A cria saltou por cima de ti e desapareceu no escuro!|Parou uma vez, lá longe, a olhar para trás. Ia na direção da serra mais alta do país.') + GU.FIM + '@nao:\n\tclosemsg\n\treleaseall\n\tend\n')
G_LOBO = SJ.g.novo(INICIO + msg(SJ.g, 'É a cria do fojo! Cresceu, e já não foge de ninguém.|Reconheceu-te. Quer saber se és tão forte como ela!') + luta('TREVENANT', 29, F_['LOBO'], F_['LOBO_APANHADO'], 20).replace('\thide_person', '\tsetflag %d\n\thide_person' % F_['LOBO_ESCONDE']))
G_PATAS = SJ.g.novo(PLACA + '\tgoto_if_set %d, @conhece\n' % F_['LOBO_SOLTO'] + msg(SJ.g, 'Pegadas de lobo na neve. São frescas!') + GU.FIM + '@conhece:\n' + msg(SJ.g, 'Pegadas de um lobo pequeno. Uma das patas falha um bocadinho.|É a cria do fojo! Vão na direção da Torre.') + GU.FIM)
G_TOINI = SJ.g.novo('\tsetflag %d\n\tgoto_if_unset %d, @fim\n\tgoto_if_set %d, @fim\n\tclearflag %d\n@fim:\n\tend\n' % (F_['LOBO_ESCONDE'], F_['LOBO_SOLTO'], F_['LOBO'], F_['LOBO_ESCONDE']))
# --- Gruta de gelo ---
VIDA = 'POTION FRESH_WATER SUPER_POTION SODA_POP LEMONADE HYPER_POTION REVIVE MAX_POTION FULL_RESTORE MAX_REVIVE'.split()
SALA_G = (8, 8, 17, 15)                                                 # sala escondida: no canto da margem da gruta, longe de tudo (coordenadas da matriz)
G_RACHA = SJ.g.novo(PLACA + msg(SJ.g, 'Nesta parede o gelo é mais fino e tem uma racha.|Do outro lado alguém respira devagarinho!|Empurras o gelo?', '?') + SIMNAO + '\tclosemsg\n\tplay_se SEQ_SE_GS_KI_UGOKU\n\tscreen_shake 2, 0, 6, 2\n\twait 20, VAR_SPECIAL_RESULT\n' + TRANSPORTE % (SJ.CAB_GRUTA, 12, 14) + '@nao:\n\tclosemsg\n\treleaseall\n\tend\n')
G_CARN = SJ.g.novo(INICIO + msg(SJ.g, 'Um carneiro pequeno está deitado no gelo. Tem uma pata ferida.|Dás-lhe alguma coisa que o cure?', '?') + SIMNAO + '\tget_party_count VAR_SPECIAL_RESULT\n\tcompare VAR_SPECIAL_RESULT, 6\n\tgoto_if_ge @cheia\n' + ''.join('\thasitem ITEM_%s, 1, VAR_SPECIAL_RESULT\n\tcompare VAR_SPECIAL_RESULT, 1\n\tgoto_if_eq @d%d\n' % (v, k) for k, v in enumerate(VIDA)) + msg(SJ.g, 'Não tens nada que lhe cure a pata.|Uma Poção servia. Ou qualquer coisa que dê vida.') + GU.FIM + ''.join('@d%d:\n\ttakeitem ITEM_%s, 1, VAR_SPECIAL_RESULT\n\tgoto @cura\n' % (k, v) for k, v in enumerate(VIDA)) + '@cura:\n\tclosemsg\n\tplay_se SEQ_SE_DP_KAIFUKU\n\tplay_cry SPECIES_DARTRIX, 0\n\twait_cry\n' + msg(SJ.g, 'O carneiro levantou-se e deu três saltos à tua volta!|Não te larga. Quer ir contigo!') + oferece(SJ.g, 'DARTRIX', 32, F_['CARNEIRO'], [GU.N + ' ficou com o Snowlamb!'], 'Já levas seis Pokémon. Não há lugar para ele.|Volta quando tiveres um lugar livre.', 20) + '@nao:\n' + msg(SJ.g, 'O carneiro fechou os olhos outra vez.') + GU.FIM)
# --- o dragao minhoto ---
gb = Anexo(857, 556, 'bragmis', 'braga')
CRACHA = '\tcount_badges VAR_SPECIAL_RESULT\n\tcompare VAR_SPECIAL_RESULT, %d\n\tgoto_if_lt @cedo\n' % (0 if os.environ.get('SEM_VISTA') else 1)
G_LANCE = gb.novo(INICIO + '\tgoto_if_set %d, @ja\n' % F_['LANCE'] + CRACHA + msg(gb, 'Viste alguma coisa grande e verde passar por aqui?|Sou o Lance. Treino dragões. Ando atrás da Coca, o dragão das histórias de Monção.|Todos os anos descia à vila, dava um susto às pessoas e ia dormir. Este ano não foi dormir. Alguém a está a enervar.|As pegadas e as árvores queimadas vão dar à mata, ali a oeste. Ajudas-me?', '?') + SIMNAO + '\tsetflag %d\n' % F_['LANCE'] + msg(gb, 'Obrigado. Segue as pegadas até à mata, por cima das casas.|Eu vou pelo outro lado, para ela não fugir. Encontramo-nos lá dentro!') + GU.FIM + '@ja:\n' + msg(gb, 'Segue as pegadas para oeste, por cima das casas.|As árvores queimadas mostram a entrada.') + GU.FIM + '@cedo:\n' + msg(gb, 'Ando à procura de um dragão, e dos grandes.|Não é para quem está a começar. Ganha o crachá do ginásio daqui e volta a falar comigo.') + GU.FIM + '@nao:\n' + msg(gb, 'Compreendo. Um dragão zangado mete respeito.|Se mudares de ideias, estou aqui.') + GU.FIM)
G_PCOCA = gb.fala('Uma pegada enorme, com garras. A erva está chamuscada à volta.'); G_QUEIM = gb.fala('Um tronco queimado de alto a baixo. Ainda está morno!|Isto não foi uma fogueira.')
G_LANCE2 = g.novo(INICIO + '\tgoto_if_set %d, @premio\n' % F_['COCA'] + CRACHA + msg(g, 'Chegaste! Fala baixo. Olha para eles.|São da Irmandade do Nevoeiro. Estão a deitar névoa para cima da Coca, para ela perder a cabeça.|Um dragão não é uma arma. Vamos a eles, lado a lado! Estás a postos?', '?') + SIMNAO + '\tclosemsg\n\tmulti_battle %d, %d, %d, 1\n' % (LANCE, IRM1, IRM2) + ganhou + '\tsetflag %d\n' % F_['COCA'] + msg(g, 'Irmandade: O Arauto vai saber disto! O nevoeiro volta sempre!') + '\twait_button\n' + ESCURO + '\thide_person 1\n\thide_person 2\n' + CLARO + '\tplay_cry SPECIES_FLYGON, 0\n\twait_cry\n' + msg(g, 'Lance: Calma, calma. Já passou. Ninguém te faz mal.|Vês? Ela só queria dormir. Vai para casa, velhota. Monção espera por ti para o ano.') + '\twait_button\n' + ESCURO + '\thide_person 0\n' + CLARO + '@premio:\n' + msg(g, 'Lutaste ao meu lado sem recuar. Isso não se ensina.|Este Dratini nasceu no rio Minho, na água onde a Coca dorme. Gostava que ficasse contigo.') + oferece(g, 'DRATINI', 15, F_['DRATINI'], [GU.N + ' recebeu um Dratini!', 'Cresce devagar, mas chega longe. Como os bons treinadores.|Se vires gente de capuz e nevoeiro fora de sítio, desconfia. Até um dia!'], 'Já tens seis Pokémon contigo. Arranja um lugar e volta.|Eu fico aqui a guardar a clareira.', sai=3)
    + '@cedo:\n' + msg(g, 'Sai daqui! Isto é perigoso de mais para ti.|Volta quando tiveres o crachá de Braga.') + GU.FIM + '@nao:\n' + msg(g, 'Está bem. Mas não demores. Ela está cada vez mais zangada.') + GU.FIM + PERDEU)
G_COCA = g.fala('A Coca respira fumo. Os olhos dela não veem ninguém.|É melhor não chegares mais perto!'); G_IRM = [g.fala('Mais névoa! Ela há de obedecer.|Tu aí! Isto não é contigo. Desanda!'), g.fala('O dragão das lendas vai abrir caminho ao nosso rei.|Ninguém te vai acreditar, se contares.')]
TREINAM = {MAFALDA: ('Mafalda', 'ACE_TRAINER_F_GS', [('PIDGEY', 9), ('GROWLITHE', 9)], 'Sou a Mafalda, escudeira da Ordem!|O Sargento diz que tens coragem. Mostra lá!', 'Tens, sim senhora.', 'O Gil é pior do que eu. Não lhe digas que eu disse.'), GIL: ('Gil', 'ACE_TRAINER_M_GS', [('GEODUDE', 9), ('MACHOP', 10)], 'Passaste pela Mafalda? Ela deve estar distraída.|Comigo não passas!', 'Afinal não era ela.', 'Agora é com o Sargento. Boa sorte. Vais precisar.'),
           BENTO: ('Bento', 'BLACK_BELT', [('MACHOP', 11, ['LOW_KICK', 'LEER', 'FOCUS_ENERGY']), ('ARON', 12, ['METAL_CLAW', 'HEADBUTT', 'HARDEN'])], 'Por Guimarães!', 'O pátio é teu!', 'Aqui nasceu Portugal.', ['ITEM_POTION']),
           IRM1: ('Irmandade', 'PSYCHIC_M', [('GASTLY', 15), ('KOFFING', 15)], 'Ninguém para o nevoeiro!', 'A névoa... está a abrir!', 'Ele volta.'), IRM2: ('Irmandade', 'PSYCHIC_M', [('MISDREAVUS', 15), ('DROWZEE', 15)], 'O nosso rei está à espera!', 'Recuar! Recuar!', 'Ele volta.'),
           LANCE: ('Lance', 'PKMN_TRAINER_LANCE', [('DRAGONAIR', 24, ['DRAGON_RAGE', 'THUNDER_WAVE', 'SLAM', 'TWISTER'])], 'Vamos a isto!', 'Não pode ser...', 'Até um dia.')}
def nome_item(num, a, pl, des):
    """nome e descricao de um item (arquivos 222, 831 a 833 e 221)."""
    for f, t in (('222', a), ('831', 'um {COLOR 255}%s{COLOR 0}' % a), ('832', '{COLOR 255}%s{COLOR 0}' % pl), ('833', 'um {COLOR 255}%s{COLOR 0}' % a), ('221', des)):
        for p in (GU.HG + 'text/%s.txt' % f, GU.HG + 'text/custom/%s.txt' % f):
            if not os.path.exists(p): continue
            s = open(p, encoding='utf-8', newline='').read(); q = '\r\n' if '\r\n' in s else '\n'; l = s.split(q)
            if num < len(l): l[num] = t; open(p, 'w', encoding='utf-8', newline='').write(q.join(l))
HDR = {}                                                             # cabecalho -> (ficheiro de nivel, guiao a correr ao entrar)
def dados():
    for x in (g, gg, g2, g3, gb): x.gravar()
    for x in (R8.g, R6.g, AV.g, SJ.g): x.gravar()
    GU.treinadores(TREINAM); GU.nomes({'Bell Tower': 'Castelo de Guimarães'}); nome_item(441, 'Colar de Filigrana', 'Colares de Filigrana', 'Um colar de fio de ouro feito por um\\nourives de Gondomar. É igual ao que\\nos guerreiros antigos usavam.')
    orig = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'orig', 'arm9.bin'), 'rb').read(); cab = open(GU.S_ + 'scr_seq_00230_rota3.s', encoding='utf-8').read().split('// Rota 3')[0]
    for c, gu in ((AV.CAB, G_AVINI), (SJ.CAB_TORRE, G_TOINI)):
        n = struct.unpack_from('<H', orig, 0xF6BE0 + 24 * c + 8)[0]; HDR[c] = n; open(GU.HG + 'scr_seq/scr_seq_%05d_entrada%d.s' % (n, c), 'w', encoding='utf-8').write(cab + '// corre ao entrar na terra (cabecalho %d). Feito por mapa/missoes_jogo.py.\n.data\n\n\t.byte 2\n\t.hword %d, 0\n\t.byte 0\n\n\t.balign 4\n' % (c, gu))
ANC = {}
def eventos():
    p = lambda i, fig, gu, x, y, v, **k: R1.pessoa(i, fig, gu, x, y, v, **k); tr = lambda i, fig, n, x, y, v, vi: p(i, fig, 3000 + n - 1, x, y, v, treinador=1, vista=vi)
    c = ([R1.placa(G_BRASAO, 22, 8), R1.placa(G_TRONO, 47, 9), R1.placa(G_TRONO, 48, 9), R1.placa(G_TRONO, 49, 9), R1.placa(G_POCO, 22, 19)] + [R1.placa(G_BONECO, 7, y) for y in (12, 15, 18)], [p(0, 344, G_BENTO2, 16, 11, S), tr(1, 327, MAFALDA, 12, 20, L, 3), tr(2, 324, GIL, 20, 16, O, 4), p(3, 2500 + especie('RABOOT'), G_LINCE, 48, 11, S, bandeira=F_['LINCE'])])
    k = ([], [p(0, 2500 + especie('FLYGON'), G_COCA, 15, 9, S, bandeira=F_['COCA']), p(1, 351, G_IRM[0], 13, 11, N, bandeira=F_['COCA']), p(2, 351, G_IRM[1], 18, 11, N, bandeira=F_['COCA']), p(3, 364, G_LANCE2, 14, 14, N, bandeira=F_['DRATINI'])])
    EVS['c'], EVS['k'] = c, k; return {EV_CAST: R1.ficheiro([], [], [], []), EV_COCA: R1.ficheiro([], [], [], [])}
EVS = {}
def cabecalhos(arm9, matrizes):
    orig = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'orig', 'arm9.bin'), 'rb').read(); h = lambda k: 0xF6BE0 + 24 * k; pp = lambda c, o, v: struct.pack_into('<H', arm9, h(c) + o, v)
    for c, area, m, tempo, loc, molde in ((CAB_CAST, 127, 'castelo', 0, orig[h(111) + 18], 67), (CAB_COCA, 128, 'coca', 9, arm9[h(GR.CAB) + 18], 117)):
        arm9[h(c):h(c) + 24] = orig[h(molde):h(molde) + 24]; arm9[h(c)] = 255; arm9[h(c) + 1] = area; pp(c, 4, matrizes[m]); pp(c, 6, GUI_C); pp(c, 8, 471); pp(c, 10, TXT_C); pp(c, 16, EV[c]); arm9[h(c) + 18] = loc; arm9[h(c) + 20] = tempo << 1 | arm9[h(c) + 20] & 1
    for c, n in HDR.items(): pp(c, 8, n)
def partes(m): a, b, *r = struct.unpack_from('<4I', m, 0); i = 16 + (4 + struct.unpack_from('<H', m, 18)[0] if struct.unpack_from('<H', m, 16)[0] == 0x1234 else 0); return a, b, r, i
def liga(terras, cels, mapas2, eventos2):
    """figuras, gente e placas nas terras ja feitas. terras como em grottos_jogo.liga()."""
    def onde(t, x, y): X, Y = terras[t][:2]; c, l = (X + x) // 32, (Y % 3200 + y) // 32; return cels[(c, l + (Y // 3200) * 100)][0], (X + x) % 32, (Y + y) % 32
    def livre(t, x, y): f, lx, ly = onde(t, x, y); a, b, r, i = partes(mapas2[f]); return not struct.unpack_from('<H', mapas2[f], i + 2 * (ly * 32 + lx))[0] & 0x8000
    def chao(t, x, y, v): f, lx, ly = onde(t, x, y); a, b, r, i = partes(mapas2[f]); m = bytearray(mapas2[f]); struct.pack_into('<H', m, i + 2 * (ly * 32 + lx), v); mapas2[f] = bytes(m)
    def figura(t, x, y, nome, fn, fecha=True, chave=None, cx=.5, cy=.5):
        f, lx, ly = onde(t, x, y); a, b, r, i = partes(mapas2[f]); V.ZONA[0] = 'sul' if t in ('entre', 'guim', 'rota2', 'rota3') else t; F = FB(0, 0); F.h0 = 0; w, h = ZJ.TAMANHO.get(nome, (1, 1))
        with ZJ.Solto(F, nome, lx + cx, ly + cy, chave or 'fig ' + nome, V.BRAGA, h=terras[t][4](x, y)): fn(F, lx, ly)
        reg = V.tira_registos(F.q); assert len(reg) == 48, (nome, len(reg)); mapas2[f] = struct.pack('<4I', a, b + 48, *r) + mapas2[f][16:i + a + b] + reg + mapas2[f][i + a + b:]; assert (b + 48) // 48 <= 32 or print('MUITOS PREDIOS', t, f, (b + 48) // 48) is None
        if fecha: [chao(t, x + j, y + k, 0x8000) for j in range(w) for k in range(h)]
    def junta(ev, placas=(), pessoas=(), portas=()):
        q = eventos2[ev]; o = 0; L_ = []
        for tam in (20, 32, 12, 16): n = struct.unpack_from('<I', q, o)[0]; L_.append([q[o + 4 + tam * k:o + 4 + tam * (k + 1)] for k in range(n)]); o += 4 + tam * n
        ids = [struct.unpack_from('<H', r, 0)[0] for r in L_[1]]; assert not set(ids) & set(struct.unpack_from('<H', r, 0)[0] for r in pessoas), ('numero de pessoa repetido', ev, ids); np = len(L_[2]); L_[0] += placas; L_[1] += pessoas; L_[2] += portas; eventos2[ev] = R1.ficheiro(*L_); assert len(eventos2[ev]) < 2048, ('eventos a mais', ev, len(eventos2[ev])); print('missoes: eventos', ev, [len(l) for l in L_], len(eventos2[ev])); return np
    w = lambda t, x, y: (terras[t][0] + x, terras[t][1] % 3200 + y); ps = lambda i, fig, gu, t, q, v, **k: R1.pessoa(i, fig, gu, *w(t, *q), v, **k); pk = lambda n: 2500 + especie(n)
    def gente(t, *qs):
        for q in qs: assert livre(t, *q), ('mosaico fechado', t, q)
    # Guimaraes: portao e Bento; a placa antiga do portao (guiao 23) passa a ser a nossa
    ev = terras['guim'][3]; q = bytearray(eventos2[ev]); n = struct.unpack_from('<I', q, 0)[0]; tr = 0
    for k in range(n):
        if struct.unpack_from('<H', q, 4 + 20 * k)[0] == 23: struct.pack_into('<H', q, 4 + 20 * k, G_PORTAO); tr += 1
    assert tr == 2; eventos2[ev] = bytes(q); gente('guim', (17, 14), (15, 14), (16, 14)); a1 = junta(ev, [], [ps(20, 344, G_BENTO, 'guim', (17, 14), S, bandeira=F_['PROVA'])], [R1.porta(*w('guim', 15 + d, 14), CAB_CAST, d) for d in (0, 1)])
    c, k_ = EVS['c'], EVS['k']; eventos2[EV_CAST] = R1.ficheiro(c[0], c[1], [R1.porta(15, 24, CAB_GUIM, a1), R1.porta(16, 24, CAB_GUIM, a1 + 1), R1.porta(48, 19, CAB_CAST, 4), R1.porta(49, 19, CAB_CAST, 4), R1.porta(22, 9, CAB_CAST, 2)], [])
    # Citania
    figura('rota2', *ESTATUA, 'pedestal', pedestal); junta(terras['rota2'][3], [], [ps(7, pk('SCATTERBUG'), G_EST, 'rota2', ESTATUA, S, bandeira=F_['ESTATUA'])])
    # Penedo Durao
    gente('rota6', GRIFO_Q); figura('rota6', *NINHO, 'ninho', ninho); junta(terras['rota6'][3], [], [ps(20, pk('SLURPUFF'), G_GRIFO, 'rota6', GRIFO_Q, O, bandeira=F_['GRIFO']), ps(21, pk('SWIRLIX'), G_CRIA, 'rota6', NINHO, S, bandeira=F_['GRIFO_CRIA'])])
    # Praia da Barra
    gente('aveiro', CARAV, POSTO); figura('aveiro', *POSTO, 'mastro', mastro, cx=1); chao('aveiro', POSTO[0] + 1, POSTO[1], 0x8000); junta(terras['aveiro'][3], [R1.placa(G_POSTO, *w('aveiro', POSTO[0] + d, POSTO[1])) for d in (0, 1)], [ps(20, pk('GOOMY'), G_CARAV, 'aveiro', CARAV, S, bandeira=F_['CARAVELA_HOJE_NAO'])])
    # Fojo
    gente('rota3', FOJO); junta(terras['rota3'][3], [], [ps(11, pk('TREVENANT'), G_FOJO, 'rota3', FOJO, O, bandeira=F_['LOBO_SOLTO'])])
    # Serra: pegadas ate a Torre, lobo e racha da gruta
    PATAS[:] = [q for q in PATAS if livre('serra', *q)]; assert len(PATAS) >= 4, PATAS      # os montes de neve ficam fora
    for i, (x, y) in enumerate(PATAS): figura('serra', x, y, 'patas_neve%s' % ('2' if i % 2 else ''), ZJ.FIGURAS['patas_neve%s' % ('2' if i % 2 else '')], fecha=False)
    gente('serra', LOBO, *PATAS); pl = {}
    for p in PATAS: pl.setdefault(SJ.CABS.get((p[0] // 32, p[1] // 32), SJ.CAB), []).append(R1.placa(G_PATAS, *w('serra', *p)))
    for c_ in {**pl, SJ.CAB_TORRE: 0}: junta(SJ.EV[c_], pl.get(c_, []), [ps(20, pk('TREVENANT'), G_LOBO, 'serra', LOBO, S, bandeira=F_['LOBO_ESCONDE'])] if c_ == SJ.CAB_TORRE else [])
    rx, ry = RACHA; n = junta(SJ.EV[SJ.CAB_GRUTA], [R1.placa(G_RACHA, rx, ry)], [R1.pessoa(20, pk('DARTRIX'), G_CARN, 12, 11, S, bandeira=F_['CARNEIRO'])], [R1.porta(12, 16, SJ.CAB_GRUTA, N_G), R1.porta(13, 16, SJ.CAB_GRUTA, N_G), R1.porta(rx, ry + 1, SJ.CAB_GRUTA, N_G - 2)]); assert n == N_G - 2, n
    # Braga: Lance, pegadas, troncos queimados e a entrada da mata
    for x, y in COCA_P: figura('braga', x, y, 'patas_coca', ZJ.FIGURAS['patas_coca'], fecha=False)
    for x, y in COCA_Q: gente('braga', (x, y)); figura('braga', x, y, 'queimada', queimada)
    gente('braga', LANCE_Q, *COCA_P); x, y = COCA_E; f, lx, ly = onde('braga', x, y); assert livre('braga', x, y) and livre('braga', x + 1, y) and not livre('braga', x, y - 1) and not livre('braga', x + 1, y - 1)
    for d in (0, 1): chao('braga', x + d, y, ZJ.VIRADA['N'])
    figura('braga', x, y, 'toca', GR.toca, fecha=False, cx=1)
    b = junta(terras['braga'][3], [R1.placa(G_PCOCA, *w('braga', *p)) for p in COCA_P] + [R1.placa(G_QUEIM, *w('braga', *p)) for p in COCA_Q], [ps(20, 364, G_LANCE, 'braga', LANCE_Q, S, bandeira=F_['COCA'])], [R1.porta(*w('braga', x + d, y), CAB_COCA, d) for d in (0, 1)])
    eventos2[EV_COCA] = R1.ficheiro(k_[0], k_[1], [R1.porta(15 + d, 23, terras['braga'][2], b + d) for d in (0, 1)], [])
ESTATUA, NINHO, GRIFO_Q, CARAV, POSTO, FOJO, LOBO, RACHA = (53, 15), (121, 26), (118, 25), (7, 76), (9, 70), (89, 11), (31, 12), (38, 51)
PATAS = [(45, 34), (43, 34)][:0] + [(38, 21), (37, 19), (36, 17), (35, 16), (33, 16), (32, 15), (31, 14)]; LANCE_Q, COCA_E = (38, 50), (21, 46); COCA_P, COCA_Q = [(30, 50), (26, 50), (22, 48)], [(28, 46), (24, 46)]; N_G = 6
