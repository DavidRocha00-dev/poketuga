"""Rota 4 (Vila Real - Braganca) e minas romanas de Tresminas. Plantas: plantas/rota4.py e plantas/tresminas.py. Rota: cabecalho 40 (eventos 37, guioes 243, textos 390). Mina: cabecalho 132 (eventos 128), matriz propria.
Casas: 232 arqueologos, 235 Murca, 289 Mirandela, 290 Careto, 291 Podence. Casa de passagem para Braganca: 104 (eventos 101)."""
import struct, sys, os, math
sys.path.insert(0, '/home/claude/plantas')
import rota4 as P4, tresminas as PM, genmapa as G, volume as V, rota1_jogo as R1, rota3_jogo as R3, zona_jogo as ZJ, vreal_jogo as VR, guiao as GU, braga_jogo as BR, vreal_tex, rota3_tex
from zona_jogo import N, S, O, L, ROCHA, SLOT1, SLOT2, SLOT3, B
CAB, CAB_MINA, CAB_PASS = 40, 132, 104; CASAS = {'Casa dos arqueólogos: cura a equipa': 232, 'Casa de Murça': 235, 'Casa de Mirandela': 289, 'Casa do Careto, em Podence': 290, 'Podence': 291}
EV = {CAB: 37, CAB_MINA: 128, CAB_PASS: 101, 232: 218, 235: 221, 289: 260, 290: 261, 291: 262}; GUI, TXT = 243, 390; CX, CY = 24, 1; AREA, AREA_MINA = 108, 109
def altura(x, y):
    """como na planta, com o alto da serra (so para se ver) um patamar acima do planalto."""
    if x < 70 and y <= 25 and not (32 <= x <= 69 and 14 <= y <= 25): return 2
    return 1 if 32 <= x <= 69 and 14 <= y <= 25 else 0
class Planta4:
    pass
P = Planta4(); P.__dict__.update({k: getattr(P4, k) for k in dir(P4) if not k.startswith('__')}); P.altura = altura; P.ESCADA = P4.ESCADA; P.PREDIOS = P4.PREDIOS
P.CASTANHEIROS = [q for q in P4.CASTANHEIROS if q != (116, 54)]; P.MUROS = P4.MUROS + [(48, 46, 48, 50), (48, 57, 48, 57)]; P.ITENS = [(9, 61), (31, 47), (33, 25), (69, 24), (59, 55), (79, 54), (113, 25), (120, 53)]
BOCAS = [(28, 28), (46, 13)]
PLACAS = {1: (12, 61), 2: (31, 30), 3: (66, 43), 4: (79, 42), 5: (96, 43), 6: (119, 42), 7: (92, 26), 8: (61, 18)}
# ---------- desenhos ----------
def boca(F, x, y):
    """galeria romana: moldura de granito encostada a rocha, com a entrada escura."""
    z = y + .75; F.caixa(x - .3, z - 1.6, x + 2.3, z, 2.15)
    F.sul(V.MET, x + .3, x + 1.7, z + .05, 0, 1.6, uv=(160, 240, 170, 240))
    for a in (x - .02, x + 1.7): V.bloco3(F, BR.SILHAR, a, a + .32, z, z + .2, 0, 1.6)
    V.bloco3(F, BR.SILHAR, x - .1, x + 2.1, z, z + .26, 1.6, 1.95)
def casa_careto(F, q): BR.casa(F, q, 0); x, z = q['x'], q['y'] + 4.25; [F.caixa_de(V.TEL, (0, 80, 0, 80), a, z, a + .3, z + .1, .4, base=1.15) for a in (x + .25, x + 4.45)]
def solar(F, q): VR.solar_pedra(F, dict(q, w=7)) if q['w'] >= 7 else BR.casa(F, q, 1)
def extra(s, F, c, r, aqui):
    for (x, y) in BOCAS:
        if aqui(x, y):
            with ZJ.Solto(F, 'boca', x + 1, y + .5, 'boca romana', V.BRAGA, h=s.nivel(x, y + 1)): boca(F, x, y)
            with ZJ.Solto(F, 'fragas', x + 1, y + .5, 'fragas da boca', V.ROTA3, h=s.nivel(x, y + 1)): R3.fraga(F, x - .5, y + .5, .6, .6, 1.8, 2, n=7); R3.fraga(F, x + 2.5, y + .5, .6, .6, 1.6, 5, n=7)
    for (a, b, a1, b1) in P4.CORTA:                                      # cratera romana: degraus de rocha a descer para o escuro
        if aqui(a, b):
            h = s.nivel(a, b); cx, cz = (a + a1 + 1) / 2 - .4, (b + b1 + 1) / 2 + .1; W, D = 2.95, 1.8; n = 20
            with ZJ.Solto(F, 'corta', cx, cz, None, V.BRAGA, h=h):
                p = lambda k, r_, h_: (cx + W * r_ * math.cos(2 * math.pi * k / n), h_, cz + D * r_ * math.sin(2 * math.pi * k / n))
                for (r0, h0, r1, h1, mat, dentro) in ((1.0, 0, .97, .5, V.ROC, 0), (.97, .5, .86, .5, V.ROC, 2), (.86, .5, .74, .1, V.ROC, 1), (.74, .1, .6, .1, V.ROC, 2), (.6, .1, .56, .07, V.MET, 2), (.56, .07, .42, .07, V.ROC, 2)):
                    for k in range(n):
                        m = 2 * math.pi * (k + .5) / n; d = -1 if dentro == 1 else 1; nm = (0, 1, 0) if dentro == 2 else (math.cos(m) * d, .7, math.sin(m) * d)
                        if (dentro == 0 and math.sin(m) < -.4) or (dentro == 1 and math.sin(m) > .5): continue
                        uv = [(180, 190), (220, 190), (220, 230), (180, 230)] if mat == V.MET else [(k * 90 % 512, 0), (k * 90 % 512 + 90, 0), (k * 90 % 512 + 90, 110), (k * 90 % 512, 110)]
                        V.f(F, mat, [p(k, r1, h1), p(k + 1, r1, h1), p(k + 1, r0, h0), p(k, r0, h0)], uv, [nm] * 4, nm)
                for r_, h_, mat in ((.43, .075, V.MET),):
                    for k in range(0, n, 2): V.f(F, mat, [(cx, h_, cz), p(k, r_, h_), p(k + 1, r_, h_), p(k + 2, r_, h_)], [(200, 210)] * 4, (0, 1, 0), (0, 1, 0))
def mais(s, t, poe, fecha, predio, res):
    for (x, y) in BOCAS:
        for k in range(-1, 3): poe(x + k, y, 'erva'); res[(x + k, y)] = 0x8000
        for k in (0, 1): res[(x + k, y)] = ZJ.VIRADA['N']
        s.boca_cel = getattr(s, 'boca_cel', set()) | set((x + k, y) for k in range(-1, 3))
    for q in P4.CORTA: fecha(*q)
    for (_, x, y) in P4.FIGURAS: fecha(x, y, x, y)
    for (x, y) in P.CASTANHEIROS: fecha(x, y, x + 1, y + 1)
Z = ZJ.Zona('rota4', P, CX, CY, CAB, AREA, None, desenhos={'Casa do Careto, em Podence': casa_careto, 'solar': solar, 'extra': extra}, entram=CASAS, placas=PLACAS, passagens=[(13, 63, 'S'), (14, 63, 'S')], mais=mais)
# ---------- a mina ----------
class PlantaMina: pass
import types
_o = PM; PM = types.SimpleNamespace(W=128, H=96); D_ = 32                  # a mina fica no meio de um mapa maior, para nao se ver o vazio a volta
PM.LUZ = [tuple(v + D_ for v in q) for q in _o.LUZ]; PM.FIGURAS = [(n, x + D_, y + D_) for n, x, y in _o.FIGURAS]; PM.PEDREGULHO = [(x + D_, y + D_) for x, y in _o.PEDREGULHO]; PM.ITENS = [(x + D_, y + D_) for x, y in _o.ITENS]; _g = _o.grelha()
PM.grelha = lambda: [[_g[y - D_][x - D_] if D_ <= x < D_ + _o.W and D_ <= y < D_ + _o.H else 'parede' for x in range(PM.W)] for y in range(PM.H)]
Q = PlantaMina(); Q.W, Q.H = PM.W, PM.H; gm = PM.grelha(); Q.PREDIOS = []; Q.grelha = lambda: [['penhasco' if v == 'parede' else 'erva' if v == 'chao' else v for v in l] for l in gm]; Q.altura = lambda x, y: 0
def _dura(x, y): return not (0 <= x < PM.W and 0 <= y < PM.H) or gm[y][x] == 'parede'
def paredes(s, F, c, r, aqui):
    """paredes de rocha com 1,9 de altura: topo escuro, faces viradas a sul, leste e oeste. So onde ha chao por perto."""
    x0, y0 = 32 * c, 32 * r
    def alto(x, y): return min(1.9, next((d for d in range(6) if not _dura(x, y - 1 - d)), 6) * .95 + .05)      # logo a sul do chao a parede e rasa, para nao tapar quem passa
    dur = [(x, y) for y in range(y0, y0 + 32) for x in range(x0, x0 + 32) if _dura(x, y)]
    def placas(cs, h_):
        for a, b, a1, b1 in G.retangulos([(x - x0, y - y0) for x, y in cs]):
            for z in range(b, b1, 8):
                for x in range(a, a1, 8): u, v = min(x + 8, a1), min(z + 8, b1); F.tampo(SLOT1, x + x0, z + y0, u + x0, v + y0, h_, uv=(x % 2 * 256, x % 2 * 256 + (u - x) * 256, z % 2 * 256, z % 2 * 256 + (v - z) * 256))
    placas(dur, .03)
    for h_ in sorted(set(alto(*q) for q in dur)):
        placas([q for q in dur if alto(*q) == h_], h_)
    for (x, y) in dur:
            H_ = alto(x, y)
            if not _dura(x, y + 1):
                m = x % 2 * 256; j = lambda k: (R3._h(k, y, 5) - .5) * .12 if k % 32 and _dura(k - 1, y) and _dura(k, y) and not _dura(k - 1, y + 1) and not _dura(k, y + 1) else 0
                P_ = [(x, H_, y + 1), (x + 1, H_, y + 1), (x + 1, H_ * .5, y + 1.12 + j(x + 1)), (x, H_ * .5, y + 1.12 + j(x))]; R3.face(F, ROCHA, P_, [(m, 0), (m + 256, 0), (m + 256, 240), (m, 240)])
                P_ = [P_[3], P_[2], (x + 1, -.06, y + 1.26), (x, -.06, y + 1.26)]; R3.face(F, ROCHA, P_, [(m, 240), (m + 256, 240), (m + 256, 480), (m, 480)])
            for d in (-1, 1):
                if _dura(x + d, y): continue
                X = x + (d > 0); q = [(X, H_, y), (X, H_, y + 1), (X + d * .16, -.06, y + 1), (X + d * .16, -.06, y)]; q = q if d > 0 else q[::-1]; m = y % 2 * 256
                F.junta(ROCHA, (330 * d, 390, 0), [(F.X(a), F.Y(h), F.Z(w), int((w - y) * 256) + m, int((H_ - h) * 250)) for a, h, w in q], (d, .2, 0))
    for (a, b, a1, b1) in PM.LUZ:                                         # mancha de luz arredondada, com orla de meia-luz
        if aqui(a, b):
            a, b, a1, b1 = a - .2, b - .1, a1 + 1.2, b1 + 1.1
            for mat, g_, h_ in ((SLOT3, 0, .035), (SLOT2, .45, .05)):
                for u, v in ((0, 1.1), (.35, .55), (.75, .2), (1.3, 0)): F.tampo(mat, a + g_ + u, b + g_ + v, a1 - g_ - u, b1 - g_ - v, h_ + u * .004, uv=(0, int((a1 - a - 2 * g_ - 2 * u) * 256), 0, int((b1 - b - 2 * g_ - 2 * v) * 256)))
    for (n, x, y) in PM.FIGURAS:
        if aqui(x, y):
            if n == 'pilar':
                if (n, x - 1, y) not in PM.FIGURAS: F.caixa(x, y + .1, x + 2, y + .95, 2.1); F.caixa(x - .12, y, x + 2.12, y + 1.08, .3); F.caixa(x - .1, y + .02, x + 2.1, y + 1.05, .24, base=1.95)
            else: R3.fraga(F, x + .5, y + .5, .5, .42, .8, x % 7, n=7)
def mais_mina(s, t, poe, fecha, predio, res):
    for y in range(D_, D_ + 32):
        for x in range(D_, D_ + 64):
            if gm[y][x] == 'chao' and not (x <= 46 and y >= 54) and not any(a - 1 <= x <= a1 + 1 and b - 1 <= y <= b1 + 1 for a, b, a1, b1 in PM.LUZ): res[(x, y)] = 8      # chao de gruta: ha Pokemon selvagens
    for x in (40, 41, 86, 87): res[(x, 62)] = ZJ.VIRADA['S']
    for (_, x, y) in PM.FIGURAS: fecha(x, y, x, y)
    for (x, y) in PM.PEDREGULHO: fecha(x, y, x, y)
M = ZJ.Zona('mina', Q, 0, 0, CAB_MINA, AREA_MINA, None, desenhos={'extra': paredes}, mais=mais_mina); M.escarpas = lambda F, c, r: None; M.VIZ = []
# ---------- texturas ----------
PAL_CHAO = [(134, 116, 98), (124, 106, 90), (146, 128, 108), (110, 94, 80), (160, 142, 120)] + [(0, 0, 0)] * 11
def chao_mina():
    h = R3._h; g = [[(0, 0, 0, 1, 0, 2)[h(x, y, 3) % 6] if h(x // 2, y // 2, 9) > .55 else 0 for x in range(32)] for y in range(32)] if False else [[0] * 32 for _ in range(32)]
    for k in range(46): x, y = int(h(k, 1, 2) * 32), int(h(k, 2, 5) * 32); c = 1 + k % 4; [g[(y + j) % 32].__setitem__((x + i) % 32, c) for i, j in ((0, 0), (1, 0), (0, 1))[:1 + k % 3]]
    for k in range(5): x, y = int(h(k, 7, 2) * 32), int(h(k, 8, 5) * 32); [g[(y + j) % 32].__setitem__((x + i) % 32, c) for i, j, c in ((0, 0, 4), (1, 0, 2), (2, 0, 2), (0, 1, 2), (1, 1, 1), (2, 1, 3), (1, 2, 3))]
    return g
PAL_TOPO = [(70, 62, 60), (62, 54, 54), (80, 70, 66), (52, 46, 48)] + [(0, 0, 0)] * 12
def topo_mina(): return [[(0, 0, 0, 1, 0, 2, 0, 3)[int(R3._h(x // 2, y // 2, 4) * 8) % 8] for x in range(32)] for y in range(32)]
PAL_LUZ = [(206, 190, 152), (220, 206, 168), (190, 172, 136)] + [(0, 0, 0)] * 13
PAL_MEIA = [(168, 150, 122), (176, 158, 130), (158, 140, 114)] + [(0, 0, 0)] * 13
def luz(): return [[(0, 0, 1, 0, 2)[int(R3._h(x // 2, y // 2, 6) * 5) % 5] for x in range(32)] for y in range(32)]
def novas(pk): return {('slope', 'slope_pl'): (rota3_tex.rocha, rota3_tex.PAL_ROCHA, 0)}
def margem(pk):
    import aplicar
    t, tex, pal = aplicar.ler(pk, 0, 'pond_line', 'pond_line'); gr = aplicar.ler_grelha(pk, t, tex); c = [tuple(int(v * k) for v, k in zip(q, (.72, .74, .8))) for q in t.colors(pal, 16)]; return {('pond_line', 'pond_line'): (lambda: gr, c, 1)}
def novas_mina(pk): return {('slope', 'slope_pl'): (rota3_tex.rocha, [tuple(int(v * .82) for v in c) for c in rota3_tex.PAL_ROCHA], 0), ('grass01gs', 'grass01'): (chao_mina, PAL_CHAO, 0), ('beach_sub', 'beach_sub_pl'): (topo_mina, PAL_TOPO[:4] + PAL_MEIA[:3] + [(0, 0, 0)] * 9, 0), ('pond_edge', 'pond_edge'): (luz, PAL_LUZ, 0), ('pond_un', 'beach_sub_pl'): (lambda: [[v + 4 for v in l] for l in luz()], PAL_TOPO[:4] + PAL_MEIA[:3] + [(0, 0, 0)] * 9, 0), **margem(pk)}
# ---------- guioes, textos, treinadores ----------
g = GU.Guiao(GUI, TXT, 'rota4', 'Rota 4, minas de Tresminas e casas')
PL = {1: g.placa('Rota 4\\nVila Real - Bragança'), 2: g.placa('Minas de Tresminas\\nEntrada da galeria romana'), 3: g.placa('Murça\\nTerra da Porca'), 4: g.placa('Mirandela\\nPonte Velha, sobre o Tua'), 5: g.placa('Podence\\nTerra dos caretos'), 6: g.placa('Bragança\\nPela casa de passagem'), 7: g.placa('Albufeira do Azibo\\nPraia fluvial'), 8: g.placa('Tresminas\\nEscadas para o vale')}
T_PORCA = g.fala('A Porca de Murça. É de pedra e tem mais de dois mil anos.|Ninguém sabe ao certo se é porca, ursa ou outra coisa.'); T_CARETO = g.fala('Um careto de Podence, com franjas de lã e chocalhos à cintura.|Por baixo da máscara não se vê nada.')
T_CORTA = g.fala('A Corta de Covas. Foram os romanos que abriram este buraco, à procura de ouro.|Lá em baixo está tudo às escuras.')
GN = [g.fala('As castanhas estão quase boas!|Pica-se sempre alguém nos ouriços.'), g.fala('Este rio é o Tua.|Dantes havia um comboio a andar ao lado dele.'), g.fala('No Entrudo, os caretos correm atrás de toda a gente com os chocalhos!|Eu escondo-me sempre em casa.'), g.fala('O atalho junto ao rio só serve para voltar para trás.|O muro salta-se para oeste.'), g.fala('Em Bragança, o ginásio é na cidadela.|Dizem que o Mestre lá do sítio nunca tira a máscara.')]
CASA = {232: g.cura('Andamos a escavar há três verões. Senta-te um bocado!|Queres que tratemos dos teus Pokémon?', 'Pronto, estão como novos!|Cuidado com os buracos.', 'Como queiras. A porta está sempre aberta.'),
        235: g.fala('Há aqui azeite, vinho e a Porca lá fora.|Mais não é preciso.'), 289: g.da('ITEM_BERRY_JUICE', 'FLAG_GOT_TM10_FROM_LAKE_OF_RAGE_MAN', 'Em Mirandela ninguém sai sem levar alheiras!|Tu não comes? Então leva antes este sumo.', 'As alheiras não levam porco. É uma história antiga...'),
        290: g.da('ITEM_FOCUS_BAND', 'FLAG_GOT_TM36_FROM_ROUTE_43_GUARD', 'Esta máscara era do meu avô. Os chocalhos também, e esses não os dou!|Mas fica com esta fita. Atava-a à testa para correr.', 'No Entrudo de Podence, quem tem chocalho é careto.'), 291: g.fala('O meu irmão foi careto trinta anos.|Agora dói-lhe tudo quando chove.')}
MINEIRO = g.da('ITEM_ESCAPE_ROPE', 'FLAG_GOT_TM11_FROM_RADIO_TOWER_WOMAN', 'Isto é uma galeria romana. Tiravam daqui ouro, há quase dois mil anos.|Vai sempre em frente e sobes ao planalto. Leva isto, para o caso de te perderes.', 'A direito é a Galeria do Pilar. O resto são desvios.')
T_PEDRA = g.fala('Um pedregulho enorme tapa a passagem.|Só com muita força é que saía daqui.'); PASS = [g.fala('Boa viagem!'), g.fala('Do lado de lá fica Bragança.|Lá em cima faz mais frio do que aqui!')]
T_LUZ = g.fala('A luz entra por um poço aberto pelos romanos.|Lá em cima vê-se um bocadinho de céu.')
TREINAM = {52: ('Baltasar', 'SAGE', [('HOOTHOOT', 14), ('NATU', 15)], 'O souto é meu. As castanhas também.|Mas um combate pode ser dos dois!', 'Lá se foram as castanhas...', 'Assa-as com sal grosso. Não há melhor.'),
           53: ('Zulmira', 'PICNICKER', [('SKIPLOOM', 15), ('MARILL', 15)], 'Do planalto vê-se tudo.|Vi-te logo a subir!', 'Isto não vi eu chegar.', 'As escadas para o vale são a leste.'),
           54: ('Adérito', 'HIKER', [('GEODUDE', 15), ('MACHOP', 16)], 'Fiz a Ponte Velha a pé, ida e volta, dez vezes.|Ainda tenho pernas para ti!', 'As pernas aguentaram. Os Pokémon é que não.', 'A ponte tem mais arcos do que eu tenho dentes.'),
           58: ('Celeste', 'SWIMMER_F', [('GOLDEEN', 16), ('MARILL', 16)], 'A água do Azibo é a mais limpa do norte.|Vens nadar ou vens combater?', 'Ai, que frio!', 'No verão isto enche-se de gente.'),
           126: ('Gaspar', 'FISHERMAN', [('MAGIKARP', 12), ('MAGIKARP', 12), ('GOLDEEN', 17)], 'Estou aqui desde as seis da manhã.|E só apanhei Magikarp!', 'Nem Magikarp me valem.', 'Se vires um Gyarados, diz-lhe que é meu.'),
           43: ('Irene', 'RUIN_MANIAC', [('SANDSHREW', 15), ('ONIX', 15)], 'Chiu! Estou a ouvir as pedras.|Dizem que tens Pokémon fortes.', 'As pedras enganaram-se.', 'O lago fica já ali. Não caias.'),
           55: ('Matias', 'RUIN_MANIAC', [('ZUBAT', 14), ('GEODUDE', 15), ('CUBONE', 16)], 'Os romanos levaram o ouro todo.|A mim basta-me um combate!', 'Também me levaste tudo.', 'A saída é a seguir. Já se sente o vento.')}
def dados():
    g.gravar(); GU.treinadores(TREINAM); GU.nomes({'Route 36': 'Rota 4'})
    GU.selvagens('ENCDATA_R36_ROUTE_36', (13, 14, 13, 14, 14, 15, 14, 15, 16, 14, 16, 15), 'LEDYBA PIDGEOTTO NIDORAN_M NIDORAN_F SENTRET GROWLITHE HOPPIP LEDYBA PIDGEOTTO STANTLER GROWLITHE STANTLER'.split(), 'PIDGEOTTO NIDORAN_M NIDORAN_F SENTRET HOPPIP GROWLITHE SUNKERN PIDGEOTTO FURRET STANTLER GROWLITHE STANTLER'.split(), 'HOOTHOOT SPINARAK NIDORAN_M NIDORAN_F HOOTHOOT VULPIX SPINARAK MURKROW HOOTHOOT STANTLER MURKROW STANTLER'.split(),
        [(14, 18, 'GOLDEEN'), (14, 18, 'MARILL'), (15, 18, 'PSYDUCK'), (16, 19, 'GOLDEEN'), (17, 20, 'GOLDUCK')], [(10, 13, 'MAGIKARP'), (10, 13, 'MAGIKARP'), (11, 14, 'GOLDEEN'), (11, 14, 'MAGIKARP'), (12, 15, 'POLIWAG')], [(18, 20, 'GOLDEEN'), (18, 20, 'MAGIKARP'), (18, 20, 'POLIWAG'), (20, 20, 'POLIWAG'), (20, 20, 'CORPHISH')], [(35, 40, 'SEAKING'), (35, 40, 'GOLDEEN'), (35, 40, 'POLIWHIRL'), (38, 40, 'GYARADOS'), (40, 40, 'CRAWDAUNT')])
    m = 'ZUBAT GEODUDE SANDSHREW ZUBAT GEODUDE CUBONE SANDSHREW ZUBAT ONIX SABLEYE ONIX SABLEYE'.split()
    GU.selvagens('ENCDATA_D25R0101_UNION_CAVE_1F', (12, 13, 13, 13, 14, 14, 12, 14, 14, 14, 15, 15), m, m, m, [(12, 16, 'ZUBAT'), (12, 16, 'GOLDEEN'), (13, 17, 'PSYDUCK'), (14, 17, 'ZUBAT'), (15, 18, 'GOLDUCK')], [(10, 13, 'MAGIKARP'), (10, 13, 'GOLDEEN'), (11, 14, 'MAGIKARP'), (11, 14, 'GOLDEEN'), (12, 15, 'BARBOACH')], [(18, 20, 'GOLDEEN'), (18, 20, 'MAGIKARP'), (18, 20, 'BARBOACH'), (20, 20, 'BARBOACH'), (20, 20, 'BARBOACH')], [(35, 40, 'SEAKING'), (35, 40, 'GOLDEEN'), (35, 40, 'BARBOACH'), (38, 40, 'WHISCASH'), (40, 40, 'WHISCASH')])
# ---------- eventos ----------
def eventos():
    q = Z.g_; pessoa, porta, placa = R1.pessoa, R1.porta, R1.placa; tr = lambda i, fig, n, x, y, v, vi: pessoa(i, fig, 3000 + n - 1, *q((x, y)), v, treinador=1, vista=vi); it = lambda i, n, b, p: GU.item(i, n, b, *q(p), R1)
    pl = [placa(PL[k], *q(p)) for k, p in PLACAS.items()] + [placa(T_PORCA, *q((67, 46))), placa(T_CARETO, *q((102, 44)))] + [placa(T_CORTA, *q((x, 17))) for x in range(63, 70)]
    pe = [pessoa(0, 330, GN[0], *q((20, 57)), O), pessoa(1, 347, GN[1], *q((79, 50)), O), pessoa(2, 317, GN[2], *q((99, 44)), S, mov=3, rx=2, rz=0), pessoa(3, 328, GN[3], *q((64, 47)), L), pessoa(4, 326, GN[4], *q((116, 39)), S),
          tr(5, 332, 52, 17, 47, S, 2), tr(6, 346, 53, 50, 21, S, 3), tr(7, 333, 54, 87, 36, L, 3), tr(8, 0x55 if False else 326, 58, 97, 25, S, 2), tr(9, 347, 126, 103, 25, N, 2)]
    LI = [(7050, 1079), (7052, 1090), (7051, 1094), (7059, 1200), (7060, 1089), (7062, 1275), (7053 + 1, 1092), (7069, 1074)]
    pe += [it(10 + i, n, b, P.ITENS[i]) for i, (n, b) in enumerate(LI)]
    po = [porta(*q((13, 63)), VR.CAB_NORTE, 1), porta(*q((14, 63)), VR.CAB_NORTE, 1), porta(*q((28, 28)), CAB_MINA, 0), porta(*q((29, 28)), CAB_MINA, 1), porta(*q((46, 13)), CAB_MINA, 2), porta(*q((47, 13)), CAB_MINA, 3), porta(*q((121, 40)), CAB_PASS, 0), porta(*q((121, 41)), CAB_PASS, 0)]
    ent = [p for p in P.PREDIOS if p['nome'] in CASAS]; po += [porta(*q(VR.porta_tile(p)), CASAS[p['nome']], 0) for p in ent]
    ev = {EV[CAB]: R1.ficheiro(pl, pe, po, [])}
    F_ = {232: 332, 235: 331, 289: 37, 290: 330, 291: 319}
    for k, p in enumerate(ent): c = CASAS[p['nome']]; ev[EV[c]] = R1.ficheiro([], [pessoa(0, F_[c], CASA[c], 5, 5, S)], [porta(4, 8, CAB, 8 + k)], [])
    mt = lambda i, fig, n, x, y, v, vi: pessoa(i, fig, 3000 + n - 1, x, y, v, treinador=1, vista=vi); mi = lambda i, n, b, p: GU.item(i, n, b, *p, R1)
    MI = [(7043 + 1, 1084), (7063, 1144), (7065, 1286), (7070, 1148), (7073, 1151), (7072, 1150)]
    ev[EV[CAB_MINA]] = R1.ficheiro([placa(T_PEDRA, 53, 45), placa(T_PEDRA, 54, 45), placa(T_LUZ, 61, 39), placa(T_LUZ, 62, 39)], [pessoa(0, 333, MINEIRO, 39, 56, L), mt(1, 332, 43, 69, 39, S, 2), mt(2, 333, 55, 81, 57, N, 2)] + [mi(3 + i, n, b, PM.ITENS[i]) for i, (n, b) in enumerate(MI)],
                                   [porta(40, 62, CAB, 2), porta(41, 62, CAB, 3), porta(86, 62, CAB, 4), porta(87, 62, CAB, 5)], [])
    ev[EV[CAB_PASS]] = R1.ficheiro([], [pessoa(0, 0x149, PASS[0], 6, 4, S), pessoa(1, 319, PASS[1], 3, 6, L)], [porta(1, 7, CAB, 6), porta(10, 7, 78, 0)], [])
    return ev
ZONAS, TEXTURAS = [Z, M], [novas, novas_mina]
def cabecalhos(arm9, matrizes):
    h = lambda k: 0xF6BE0 + 24 * k; pp = lambda k, o, v: struct.pack_into('<H', arm9, h(k) + o, v); sec = arm9[h(CAB) + 18]
    arm9[h(CAB) + 1] = AREA; pp(CAB, 6, GUI); pp(CAB, 8, 471); pp(CAB, 10, TXT)
    casa = bytes(arm9[h(160):h(160) + 24]); pas = bytes(arm9[h(98):h(98) + 24]); gru = bytes(arm9[h(99):h(99) + 24])
    for c in list(CASAS.values()) + [CAB_PASS, CAB_MINA]:
        arm9[h(c):h(c) + 24] = pas if c == CAB_PASS else gru if c == CAB_MINA else casa; pp(c, 6, GUI); pp(c, 8, 471); pp(c, 10, TXT); pp(c, 16, EV[c]); arm9[h(c) + 18] = sec
    for c in CASAS.values(): pp(c, 4, 96)
    arm9[h(CAB_MINA) + 1] = AREA_MINA; pp(CAB_MINA, 4, matrizes['mina']); arm9[h(CAB_MINA)] = 14
