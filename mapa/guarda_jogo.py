"""Guarda: a cidade mais alta. Em cima, com neve, a Se, a Praca Velha, as duas torres, a Antiga Camara e a judiaria; em baixo o ginasio de Gelo, o sanatorio, o Centro e a loja. Planta: plantas/guarda.py.
Cabecalho 88 (eventos 85, guioes 938, textos 626), a nevar. Centro 428 (textos 470), loja 287 (copia da 227), ginasio 397 > 306 (copia da 396, que e a estacao da Regua) > 140 (guioes 934 e 932, textos 623 e 622). Casas 288, 297, 299 a 305. Casas de passagem: 285 (Rota 11) e 286 para a Serra da Estrela."""
import struct, sys, os
sys.path.insert(0, '/home/claude/plantas')
import guarda as PG, volume as V, rota1_jogo as R1, zona_jogo as ZJ, vreal_jogo as VR, guiao as GU, zona_tex as ZT, rota3_jogo as R3, rota3_tex, edificios as ED, beira_edificios as BE, serra_edificios as SE, neve_tex as NT, rota9_jogo as R9, rota11_jogo as R11
from braga_jogo import PMAD
from zona_jogo import N, S, O, L, B
CAB, CX, CY, AREA, GUI, TXT = 88, 16, 104, 123, 938, 626; CAB_CENTRO, CAB_LOJA, CAB_OESTE, CAB_SUL = 428, 287, 285, 286; GIN1, GIN2, GIN3 = 397, 306, 140; NEVAR = 5 << 1                  # octeto 20 do cabecalho: bit 0 = Kanto, bits 1 a 7 = tempo (1 chuva, 5 neve, 6 nevao, 7 areia, 9 nevoeiro)
GIN, CAMARA, JUD, CAES = 'Ginásio da Guarda (Gelo): curral de gelo', 'Antiga Câmara', 'Casas da judiaria', 'Criadora de cães da serra'; SE_, MEN, FER, SAN = 'Sé da Guarda', 'Torre de Menagem', 'Torre dos Ferreiros', 'Sanatório dos bons ares'
CASAS = dict(zip([CAMARA, JUD, 'b', 'c', 'd', 'e', 'f', CAES, 'g'], [288, 297, 299, 300, 301, 302, 303, 304, 305])); INT = {CAMARA: (233, (5, 9))}
EV = {CAB: 85, CAB_CENTRO: 383, CAB_LOJA: 258, CAB_OESTE: 256, CAB_SUL: 257, GIN1: 354, GIN2: 277, GIN3: 136, 288: 259, 297: 268, **{c: c - 29 for c in range(299, 306)}}
PRACA = lambda x, y: 4 <= x <= 61 and 53 <= y <= 56 or 8 <= x <= 57 and 23 <= y <= 24
SEBES = [(x, 30) for x in range(10, 28, 2)] + [(x, 30) for x in range(36, 55, 2)]
JARD = [(14, 59, 23, 60), (35, 59, 44, 60)]
def grelha():
    g = PG.grelha()
    for y in range(41):
        for x in range(64):
            if g[y][x] in ('erva', 'jardim'): g[y][x] = 'neve'
    for y in range(41, PG.H):
        for x in range(64):
            if g[y][x] == 'jardim': g[y][x] = 'erva'
            if g[y][x] == 'erva' and PRACA(x, y): g[y][x] = 'calcada'
    for y in (57, 58):
        for x in range(58, 64): g[y][x] = 'calcada'                              # a estrada de Castelo Branco segue para la da cancela
    for a, b, c, d in JARD:
        for y in range(b, d + 1):
            for x in range(a, c + 1): g[y][x] = 'jardim'
    for a, b, c, d in MATAS:
        for y in range(b, d + 1):
            for x in range(a, c + 1):
                if g[y][x] in ('erva', 'neve'): g[y][x] = 'arvore'
    return g
MATAS = [(2, 62, 5, 65), (26, 64, 29, 67), (52, 68, 55, 69), (34, 82, 37, 83), (14, 8, 27, 11), (32, 8, 35, 11), (52, 10, 55, 11), (4, 24, 5, 27)] + [(4, 22, 5, 23)]
CAND = [(10, 23), (19, 30 - 1), (34, 23), (42, 23), (48, 23), (57, 29), (8, 29), (28, 29), (36, 29), (30, 34), (33, 34), (7, 36), (22, 36), (42, 36), (50, 36), (30, 46), (33, 46), (12, 56), (21, 56), (49, 57 + 2), (4, 59), (30, 60), (33, 68), (9, 74), (26, 74), (37, 74), (44, 74), (41, 80), (44, 80), (44, 16)]
BANC = [(12, 29), (22, 23 - 0), (38, 29), (50, 29), (24, 56), (29, 52), (34, 52), (47, 61), (28, 69), (51, 39 + 0), (54, 36), (36, 77)]
BANC = [(12, 29), (24, 29), (38, 29), (50, 29), (22, 56), (27, 60), (47, 59), (34, 70), (53, 36)]
MONTES = [(9, 23), (41, 24), (47, 9), (43, 13), (57, 23), (6, 30), (59, 30), (14, 36), (35, 36), (58, 39), (7, 39), (36, 39), (30, 15), (51, 12), (13, 21), (14, 12), (17, 12), (20, 12), (23, 12), (27, 12)]
ZJ.FIGURAS.update(sancho=SE.sancho, cancela_n=SE.cancela_n, pedra_a=SE.barroco(0), pedra_b=SE.barroco(1), boneco=SE.boneco, sebe_neve=SE.sebe_neve, neve0=SE.monte_neve(0), neve1=SE.monte_neve(1)); ZJ.TAMANHO.update(cancela_n=(1, 2), pedra_a=(2, 2), pedra_b=(2, 2), sancho=(2, 2), sebe_neve=(2, 1))
P = ZJ.planta(PG, grelha=grelha, ENCHE_RUA=True, CHAO_PASSAGEM='calcada', CHAO_PREDIO=lambda x, y: 'terra' if y <= 40 and not PRACA(x, y) else 'calcada' if PRACA(x, y) else 'erva', JARDINS=JARD, NEVA=lambda x, y: y < 41.5 or y > 91.5, TROCA=NT.TROCA, MOLDE=lambda m: NT.molde(m, True), ERVA_NEVE=NT.erva_neve,
    FIGURAS=[('sancho', 29, 26), ('cancela_n', 61, 57), ('pedra_a', 62, 57), ('pedra_b', 62, 55), ('penedo1', 61, 59), ('boneco', 29, 35), ('boneco', 52, 15), ('ovelha', 38, 63), ('ovelha', 41, 64), ('ovelha', 36, 65), ('cao_serra', 29, 73), ('cao_serra', 18, 77)] + [('sebe_neve', x, y) for x, y in SEBES] + [('candeeiro', x, y) for x, y in CAND] + [('banco', x, y) for x, y in BANC] + [('neve%d' % (k % 2), x, y) for k, (x, y) in enumerate(MONTES)] + [('giesta', x, y) for x, y in ((3, 69), (57, 61), (45, 82), (8, 83), (26, 87), (45, 88))] + [('penedo%d' % (k % 3), x, y) for k, (x, y) in enumerate(((60, 52), (3, 50), (25, 45), (54, 88), (40, 83), (9, 91 - 1)))])
PLACAS = {1: (7, 74), 2: (29, 24), 3: (36, 24), 4: (48, 14), 5: (55, 24), 6: (11, 36), 7: (43, 58 + 1), 8: (57, 59), 9: (59, 56), 10: (24, 77), 11: (45, 84), 12: (54, 39), 13: (27, 24)}
PLACAS = {1: (8, 74), 2: (28, 25), 3: (33, 24), 4: (48, 14), 5: (47, 24), 6: (6, 36), 7: (34, 57 - 1), 8: (50, 56), 9: (58, 59), 10: (19, 74), 11: (44, 82), 12: (52, 39)}
def torre(F, q): (SE.menagem if q['nome'] == MEN else SE.ferreiros)(F, q)
def pedra(F, q): ED.casa_pedra(F, q, q['nome'] in ('b', 'd', 'g'))
pedra.chave = lambda q: 'casa pedra %d' % (q['nome'] in ('b', 'd', 'g'))
def judiaria(F, q):
    """casa da judiaria: porta larga e estreita lado a lado e uma cruz gravada na ombreira."""
    ED.casa_pedra(F, q, 0); x, zf = q['x'], q['y'] + q['h'] - .82
    F.caixa(x + .28, zf, x + 1.56, zf + .17, 1.62); F.vao(PMAD, x + .4, x + 1.44, zf + .16, 0, 1.5)
    for z in (.2,): SE.cx(F, SE.CREM, x + 3.47, zf + .02, x + 3.57, zf + .12, .62, base=.72); SE.cx(F, SE.CREM, x + 3.3, zf + .02, x + 3.74, zf + .12, .11, base=1.08)
def extra(s, F, c, r, aqui):
    """murete de granito com neve na beira da cidade alta, beiral de neve sobre a fraga e pedras no sope."""
    for a, a1 in [(x, min(x + 6, x1)) for x0, x1 in ((0, 30.6), (33.4, 64)) for x in [x0 + 6 * k for k in range(6)] if x < min(x0 + 31, x1) - .2]:
        if aqui(int(a), 40): a1 = min(a1, 32) if a < 32 else a1; F.caixa(a, 40.62, a1, 40.95, .36, base=B); F.tampo('cliff01', a, 40.58, a1, 41.0, B + .44)
    for x in range(64):
        if aqui(x, 41) and x not in (30, 31, 32, 33):
            h = R3._h; z0, z1 = 41.25 + .4 * h(x, 1, 2), 41.25 + .4 * h(x + 1, 1, 2)
            R3.face(F, 'cliff01', [(x, B + .1, 40.9), (x + 1, B + .1, 40.9), (x + 1, B - .12, z1), (x, B - .12, z0)], [(x % 2 * 256, 0), (x % 2 * 256 + 256, 0), (x % 2 * 256 + 256, 200), (x % 2 * 256, 200)])
    for y in range(44, 64, 4):                                                   # a oeste o planalto da Rota 11 fica mais alto: parede de rocha na divisao
        if aqui(0, y):
            y1 = min(y + 4, 62); F.lado('slope', .03, y, y1, -.1, B + .06, leste=True, uv=(0, 256 * (y1 - y), 0, 680))
            for k in (0, 2): R3.fraga(F, .1, y + .8 + k, .42, .7, .9 + .5 * (k > 0), (y + k) % 5, n=5)
    for k, x in enumerate(range(3, 63, 6)):
        if aqui(x, 44) and not 28 <= x <= 35: R3.fraga(F, x + .5, 44.1, .5, .4, .5 + .2 * (k % 3), k % 5, n=5)
def mais(s, t, poe, fecha, predio, res):
    ZJ.fecha_figuras(P, fecha); fecha(15, 12, 27, 12); fecha(0, 40, 30, 40); fecha(33, 40, 63, 40)
    for q in P.PREDIOS:
        if q['tipo'] not in ('passagem', 'centro', 'loja'): fecha(q['x'], q['y'] - 1, q['x'] + q['w'] - 1, q['y'] - 1)
Z = ZJ.Zona('guarda', P, CX, CY, CAB, AREA, None, entram=list(CASAS) + [GIN], placas=PLACAS, mais=mais, chao={'neve': 'terra'}, fechados=[(61, 53, 61, 58), (62, 57, 63, 58)],
    desenhos={'extra': extra, 'segotica': SE.nevado(SE.se_guarda), 'torre': torre, CAMARA: SE.nevado(SE.camara_velha), SAN: SE.sanatorio, 'gelo': SE.curral, JUD: SE.nevado(judiaria), 'b': SE.nevado(judiaria), **{n: SE.nevado(pedra) for n in 'cde'}, 'f': pedra, 'g': pedra, CAES: pedra})
ZONAS = [Z]
def novas(pk):
    er, ec = NT.erva_gelada(pk)
    t = ZT.tons(pk, .3, (.98, .99, 1.0), alvo=(164, 190, 146), mais={'road01_r': lambda c: c}); g_, c, tr = t[('road01_r', 'road01_r')]; t[('road01_r', 'road01_r')] = (g_, ZT.bordo(NT.PAL_GEL)(c), tr)
    return {**t, **ZT.erva_seca(pk, (1.12, 1.08, 1.1), 14), ('road01', 'road01'): (NT.calcada, NT.PAL_GEL, 0), ('slope', 'slope_pl'): (rota3_tex.rocha, ZT.molha(rota3_tex.PAL_ROCHA, (.84, .88, .96)), 0), **NT.texturas(pk), **NT.chao(), ('pond_line', 'pond_line'): (lambda: er, ec, 1)}
TEXTURAS = [novas]
# ---------- textos ----------
g = GU.Guiao(GUI, TXT, 'guarda', 'Guarda: ruas, casas, Leonor e casas de passagem'); f = g.fala
PL = {1: g.placa('Guarda\\nA cidade mais alta de Portugal'), 2: g.placa('Sé da Guarda\\nLevou 150 anos a fazer'), 3: g.placa('Torre dos Ferreiros\\nPorta da muralha'), 4: g.placa('Torre de Menagem'), 5: g.placa('Antiga Câmara'), 6: g.placa('Judiaria'), 7: g.placa('Ginásio da Guarda\\nMestra: Estrela'), 8: g.placa('Sanatório\\nAqui o ar faz bem'), 9: g.placa('Castelo Branco, a leste\\nEstrada cortada'), 10: g.placa('Cães da Serra da Estrela\\nCuidado: lambem'), 11: g.placa('Serra da Estrela, a sul'), 12: g.placa('Miradouro\\nVê-se Espanha em dias limpos')}
T = {SE_: f('A Sé da Guarda parece uma fortaleza com vitrais.|Está fechada. As gárgulas ficaram cá fora, ao frio.'), MEN: f('A Torre de Menagem, no ponto mais alto da cidade.|Uma tabuleta diz: fechada por causa do gelo nas escadas.'), FER: f('A Torre dos Ferreiros. Por aqui entrava quem vinha de longe.|Hoje entra só o vento.'), SAN: f('O Sanatório. Vinha gente de todo o país respirar este ar.|Está fechado. Respira-se de graça cá fora.')}
T_SAN = f('D. Sancho I, o rei que fundou a cidade.|Tem neve na coroa. Não se queixa.'); T_OV = f('Uma ovelha da Estrela. Tem um chocalho com o número do ginásio.'); T_BON = f('Um boneco de neve com um tacho na cabeça.|Parece que te segue com os olhos. São carvões.'); T_CAO = f('Um cachorro da serra. Já pesa mais do que a tua mochila.')
GN = [f('Forte, farta, fria, fiel e formosa. São os cinco efes da Guarda!|O sexto é de fogareiro. Não saias sem um.'), f('Diz-se que uma das gárgulas da Sé está virada para Espanha de propósito.|E não é com a cara.'), f('Aqui neva quando quer. Este ano quis mais cedo.|E de noite vem uma névoa que gela as fontes.'), f('Vim cá pelos bons ares.|Estou tão bem que já não sinto o nariz.'), f('A Estrela é a pastora mais nova da serra e fala muito pouco.|O cão dela fala ainda menos. Mas percebe-se melhor.'), f('Para Castelo Branco não se passa: caíram pedras na estrada.|Já empurrei uma. Ela não ligou.'), f('Anda uma senhora de capa no miradouro.|Está ali desde manhã a olhar para a raia, sem casaco!'), f('Golpes de Fogo, Luta, Pedra e Aço partem o gelo num instante.|Eu perdi cinco vezes antes de perceber isto.')]
CASA = {CAMARA: f('Isto já foi a Câmara e já foi cadeia. Às vezes na mesma semana!|Hoje guardamos aqui os papéis da cidade. Estão todos congelados, mas guardados.'), JUD: g.da('ITEM_NEVER_MELT_ICE', 'FLAG_GOT_BLACK_BELT_FROM_WESLEY', 'Vês a cruz na porta? Há muitas nesta rua, cada uma com a sua história.|Apanhei este gelo no quintal, no verão. Nunca derreteu! Leva-o, que me arrefece a sopa.', 'Os Pokémon de Gelo dão-se bem com isso. Eu prefiro uma manta.'),
        'b': f('Nesta rua as portas vêm aos pares: uma larga para a loja e outra estreita para a casa.|Entraste pela estreita. Estás em família!'), 'c': f('O meu avô dizia que a neve faz barulho a cair.|Eu só ouço os dentes dele a bater.'), 'd': f('Os teus sapatos! Limpa a neve!|Pronto, obrigada. Entra, entra.'), 'e': g.da('ITEM_MAX_ETHER', 'FLAG_GOT_LUCKY_PUNCH_FROM_ROUTE_14_WOMAN', 'Do meu quarto vê-se o miradouro. Passo lá horas.|Ontem vi luzes na serra, dentro da névoa. Três, em fila! Toma isto, para o caminho.', 'Se vires as luzes, conta-me.'),
        'f': f('Moro à entrada da cidade e faço caldo de grão para quem chega gelado.|Já acabou. Chegou muita gente gelada.'), CAES: g.da('ITEM_SOOTHE_BELL', 'FLAG_GOT_NUGGET_FROM_ROUTE_2_MAN', 'Crio cães da serra há quarenta anos. Dormem ao relento e sonham com ovelhas.|Este chocalho era do primeiro. Põe-no num Pokémon de que gostes.', 'Quem ouve esse chocalho todos os dias ganha-te amizade.'), 'g': f('O meu filho foi ao ginásio e veio a escorregar até casa.|Nunca chegou tão depressa para o jantar!')}
VIS = f('Procuro a certidão de nascimento do meu bisavô.|Diz só: nasceu num dia de neve. Nesta terra não ajuda muito.'); F_CACH = f('Auu! Auu!'); F_FIM = f('')
PASS = [f('Boa viagem!'), f('Na serra está um nevão que não deixa ver os pés.|A estrada está aberta, mas é por tua conta. Se vires só branco, continua em frente!'), f('Andam à procura de um pastor lá em cima.|Saiu atrás do rebanho e ainda não voltou.')]
def leonor():
    """Comendadora Leonor, da Ordem: fala, propoe uma prova e da um premio a quem ganha."""
    m = [g.m(t) for t in (GU.fala('Alto. Não te conheço, e na raia conheço toda a gente.|Sou a Comendadora Leonor, da Ordem dos Templários. Guardo os castelos da fronteira.|O nevoeiro não sobe montanhas. Este sobe, e vem com gente lá dentro.|Preciso de saber de que lado estás. E eu só acredito no que vejo em combate.|Aceitas a minha prova?', '') + GU.SN, 'Prudente. Mas a névoa não espera por ninguém.|Estarei aqui.', 'Muito bem. Lutas de cara destapada, e isso diz-me o que eu queria saber.|Leva isto. Na Ordem não se fazem discursos, dão-se coisas úteis.', 'Há um arquivista nosso em Coimbra, o Irmão Anselmo.|Se fores para esses lados, diz-lhe que a raia ainda está de pé.', 'Tens a mochila cheia. Arruma-a e volta. Eu espero.')]
    return g.novo('\tplay_se SEQ_SE_DP_SELECT\n\tlockall\n\tfaceplayer\n\tgoto_if_set FLAG_GOT_NUGGET_FROM_ACE_TRAINER_M_KEVIN, @depois\n\tgoto_if_defeated %d, @premio\n\tnpc_msg %d\n\ttouchscreen_menu_hide\n\tgetmenuchoice VAR_SPECIAL_RESULT\n\ttouchscreen_menu_show\n\tcompare VAR_SPECIAL_RESULT, 0\n\tgoto_if_ne @nao\n\tclosemsg\n\ttrainer_battle %d, 0, 0, 0\n\tcheck_battle_won VAR_SPECIAL_RESULT\n\tcompare VAR_SPECIAL_RESULT, 0\n\tgoto_if_eq @perdeu\n\tsettrainerflag %d\n@premio:\n\tnpc_msg %d\n\tgoto_if_no_item_space ITEM_SCOPE_LENS, 1, @cheio\n\tcallstd std_give_item_verbose\n\tsetflag FLAG_GOT_NUGGET_FROM_ACE_TRAINER_M_KEVIN\n@depois:\n\tnpc_msg %d\n' % (LEONOR, m[0], LEONOR, LEONOR, m[2], m[3]) + GU.FIM + '@nao:\n\tnpc_msg %d\n' % m[1] + GU.FIM + '@cheio:\n\tnpc_msg %d\n' % m[4] + GU.FIM + '@perdeu:\n\twhite_out\n\treleaseall\n\tend\n')
LEONOR = 71; G_LEO = leonor()
# ---------- ginasio ----------
g1 = GU.Guiao(934, 623, 'gin5a', 'Ginasio da Guarda, primeira sala'); gg = GU.Guiao(932, 622, 'gin5', 'Ginasio da Guarda, sala da mestra')
g1.novo('\tplay_se SEQ_SE_DP_SELECT\n\tlockall\n\tfaceplayer\n\tcheck_badge BADGE_GLACIER, VAR_SPECIAL_RESULT\n\tcompare VAR_SPECIAL_RESULT, 1\n\tgoto_if_eq @ja\n\tnpc_msg %d\n' % g1.m('Bem-vindo ao curral de gelo! São três cercados, um atrás do outro.|No gelo só paras quando bates em alguma coisa. Se um bloco estorvar, empurra-o.|A Estrela usa Pokémon de Gelo. Fogo, Luta, Pedra e Aço são os teus amigos!') + GU.FIM + '@ja:\n\tnpc_msg %d\n' % g1.m('Ganhaste à Estrela! Ela sorriu e tudo.|Eu vi. Foi só de um lado, mas sorriu!') + GU.FIM)
g1.placa('Ginásio da Guarda\\nMestra: Estrela')
m_ = [gg.m(t) for t in ('...|...Passaste os três cercados. As ovelhas também passam, mas demoram mais.|Sou a Estrela. Guardo o rebanho na serra, e o inverno guarda-me a mim.|Não falo muito. O gelo fala por mim.', '...Derreteste-me.|Está bem. É teu. Nem o inverno ganha todos os anos.', GU.N + ' recebeu o crachá da Estrela!', 'Com cinco crachás, os Pokémon até ao nível 60 obedecem-te.|...E leva isto também. Cabe no bolso.', 'É a Avalancha. Quem apanha primeiro bate depois com o dobro da força.|Na serra aprende-se a esperar.', 'Tens a mochila cheia. Até as minhas ovelhas andam mais leves. Volta depois.', 'Falta um pastor lá em cima, e o rebanho com ele. Não foi a neve que os levou.|A neve eu conheço. Aquilo era outra coisa.')]
gg.novo('\tplay_se SEQ_SE_DP_SELECT\n\tlockall\n\tfaceplayer\n\tcheck_badge BADGE_GLACIER, VAR_SPECIAL_RESULT\n\tcompare VAR_SPECIAL_RESULT, 1\n\tgoto_if_eq @ja\n\tnpc_msg %d\n\tclosemsg\n\ttrainer_battle 32, 0, 0, 0\n\tcheck_battle_won VAR_SPECIAL_RESULT\n\tcompare VAR_SPECIAL_RESULT, 0\n\tgoto_if_eq @perdeu\n\tgive_badge BADGE_GLACIER\n\tadd_special_game_stat 22\n' % m_[0] + ''.join('\tsettrainerflag %d\n' % k for k in (480, 481, 482, 483, 484)) + '\tnpc_msg %d\n\tbuffer_players_name 0\n\tnpc_msg %d\n\tplay_fanfare SEQ_ME_BADGE\n\twait_fanfare\n\tnpc_msg %d\n\tgoto @tm\n@ja:\n\tgoto_if_set FLAG_GOT_TM07_FROM_PRYCE, @depois\n@tm:\n\tgoto_if_no_item_space ITEM_TM072, 1, @cheio\n\tcallstd std_give_item_verbose\n\tsetflag FLAG_GOT_TM07_FROM_PRYCE\n\tnpc_msg %d\n\tgoto @fim\n@cheio:\n\tnpc_msg %d\n\tgoto @fim\n@depois:\n\tnpc_msg %d\n@fim:\n' % tuple(m_[1:]) + GU.FIM + '@perdeu:\n\twhite_out\n\treleaseall\n\tend\n')
gg.novo('\tend\n')      # corre ao entrar (guiao de nivel do jogo original): la escondia o mestre; aqui a mestra esta sempre
TREINAM = {32: ('Estrela', 'LEADER_CLAIR', [('SNEASEL', 31, ['ICY_WIND', 'FEINT_ATTACK', 'QUICK_ATTACK', 'FURY_SWIPES']), ('GLALIE', 32, ['ICE_FANG', 'CRUNCH', 'PROTECT', 'HEADBUTT']), ('PILOSWINE', 34, ['ICE_FANG', 'MUD_BOMB', 'HAIL', 'TAKE_DOWN'])], '...Vem daí o frio.', '...Derreteste-me.', 'A neve volta sempre.', ['ITEM_HYPER_POTION', 'ITEM_SUPER_POTION']),
           482: ('Matias', 'BOARDER', [('SWINUB', 29), ('DELIBIRD', 29)], 'Aqui travar é de fracos!|Aí vou euuu!', 'Travei. Com a cara.', 'O truque é olhar para onde vais parar.'), 480: ('Jacinta', 'SKIER', [('SNORUNT', 29), ('JYNX', 30)], 'A Estrela só recebe quem chega de pé.|E eu trato de que ninguém chegue!', 'Chegaste de pé. Que chatice.', 'Ela começa com um Pokémon muito rápido.'),
           483: ('Salvador', 'BOARDER', [('SEEL', 29), ('SNEASEL', 30)], 'Dou três voltas ao cercado sem cair!|Queres ver? Ah, queres combater.', 'Agora caí.', 'Vou contar as ovelhas. Já me perdi na quinta.'), 481: ('Graça', 'SKIER', [('SNOVER', 30), ('GLALIE', 30)], 'Tosquio ovelhas de manhã e treinadores à tarde!', 'Saí eu tosquiada.', 'Não lhe digas que perdi em três minutos.'),
           484: ('Zacarias', 'BOARDER', [('PILOSWINE', 31)], 'Sou o último antes da mestra!|O que eu perder, ela ganha.', 'Ficou por conta dela.', 'O Piloswine dela é maior do que o meu. Muito maior.'),
           LEONOR: ('Leonor', 'ACE_TRAINER_F_GS', [('SKARMORY', 31, ['STEEL_WING', 'AIR_CUTTER', 'SWIFT', 'SAND_ATTACK']), ('ABSOL', 32, ['NIGHT_SLASH', 'QUICK_ATTACK', 'SWORDS_DANCE', 'BITE']), ('METANG', 32, ['METAL_CLAW', 'CONFUSION', 'PURSUIT', 'TAKE_DOWN'])], 'Pela raia!', 'Chega. Já vi o que queria.', 'A raia ainda está de pé.', ['ITEM_SUPER_POTION'])}
def dados():
    g.gravar(); g1.gravar(); gg.gravar(); GU.treinadores(TREINAM); GU.nomes({'Lake of Rage': 'Guarda'})
    m = 'SWINUB SNORUNT FLAAFFY SNEASEL STANTLER SNOVER SWINUB DELIBIRD FLAAFFY SNOVER STANTLER DELIBIRD'.split()
    GU.selvagens('ENCDATA_UNUSED_047_UNKNOWN_047', (29, 29, 29, 30, 30, 30, 29, 31, 30, 31, 31, 32), m, m, 'SWINUB SNORUNT NOCTOWL SNEASEL HOUNDOUR SNOVER SWINUB SNORUNT NOCTOWL SNEASEL HOUNDOUR ABSOL'.split(), taxa=25)
    GU.traduz(470, {1: 'Prefiro combater com os Pokémon que criei desde pequenos.|São mais fracos do que os apanhados ontem, mas conhecem-me o assobio.', 2: 'Dantes vinha cá gente de comboio só para respirar.|Agora vem gente a pé só para escorregar no ginásio.'})
# ---------- eventos ----------
ITENS = [R11.marcas()(n) for n in (7153, 7174, 7196, 7152, 7022)]
def eventos():
    q = Z.g_; pessoa, porta, placa = R1.pessoa, R1.porta, R1.placa; p_ = {p['nome']: VR.porta_tile(p) for p in P.PREDIOS if p['tipo'] != 'passagem'}; it = lambda i, n, b, p: GU.item(i, n, b, *q(p), R1); SU = 5 + len(CASAS)
    pl = [placa(PL[k], *q(p)) for k, p in PLACAS.items()] + [placa(t, *q(p_[n])) for n, t in T.items()] + [placa(T_SAN, *q((29 + i, 26 + j))) for i in (0, 1) for j in (0, 1)] + [placa(T_OV if n == 'ovelha' else T_CAO, *q((x, y))) for n, x, y in P.FIGURAS if n in ('ovelha', 'cao_serra')] + [placa(T_BON, *q((x, y))) for n, x, y in P.FIGURAS if n == 'boneco']
    pe = [pessoa(0, 34, GN[0], *q((11, 77)), N), pessoa(1, 331, GN[1], *q((20, 27)), N), pessoa(2, 330, GN[2], *q((45, 26)), S), pessoa(3, 341, GN[3], *q((52, 59)), N), pessoa(4, 319, GN[4], *q((46, 57)), O), pessoa(5, 34, GN[5], *q((60, 57)), O), pessoa(6, 317, GN[6], *q((44, 39)), L), pessoa(7, 332, GN[7], *q((33, 48)), O), pessoa(8, 427, G_LEO, *q((55, 38)), L), pessoa(9, 34, GN[5], *q((60, 58)), O)]
    pe += [it(10 + i, n, b, p) for i, ((n, b), p) in enumerate(zip(ITENS, PG.ITENS))]
    po = [porta(*q((6, 75)), CAB_OESTE, 1), porta(*q((6, 76)), CAB_OESTE, 1), porta(*q(p_['Centro Pokémon']), CAB_CENTRO, 0), porta(*q(p_['Loja']), CAB_LOJA, 0), porta(*q(p_[GIN]), GIN1, 0)] + [porta(*q(p_[n]), c, 0) for n, c in CASAS.items()] + [porta(*q((42, 86)), CAB_SUL, 0), porta(*q((43, 86)), CAB_SUL, 0)]
    ev = {EV[CAB]: R1.ficheiro(pl, pe, po, [])}; F_ = dict(zip(CASAS, (341, 331, 325, 330, 331, 319, 329, 325, 326)))
    for k, (n, c) in enumerate(CASAS.items()):
        gente = {CAMARA: [pessoa(0, 341, CASA[n], 5, 5, S), pessoa(1, 328, VIS, 9, 7, N)]}.get(n) or [pessoa(0, F_[n], CASA[n], 5, 5, S)]
        ev[EV[c]] = R1.ficheiro([], gente, [porta(*INT.get(n, (0, (4, 8)))[1], CAB, 5 + k)], [])
    ev[EV[CAB_OESTE]] = R1.ficheiro([], [pessoa(0, 0x149, R11.PASS[0], 6, 4, S), pessoa(1, 331, R11.PASS[1], 8, 6, O)], [porta(1, 7, 38, 3), porta(10, 7, CAB, 0)], [])
    ev[EV[CAB_SUL]] = R1.ficheiro([], [pessoa(0, 0x18a, PASS[0], 1, 8, L, mov=17), pessoa(1, 34, PASS[1], 7, 10, O), pessoa(2, 328, PASS[2], 7, 6, O)], [porta(5, 2, CAB, SU), porta(5, 12, 41, 0)], [])
    ev[EV[CAB_LOJA]] = R1.ficheiro([], [pessoa(0, 334, 1, 2, 6, L, mov=0), pessoa(1, 334, 4, 2, 4, L, mov=0)], [porta(4, 11, CAB, 3)], [])
    return ev
def interiores(evs):
    sai = {}; a = struct.pack('<2H', 52, 1); e = evs[EV[CAB_CENTRO]]; p = 4 + 20 * struct.unpack_from('<I', e, 0)[0]; p += 4 + 32 * struct.unpack_from('<I', e, p)[0]; n = struct.unpack_from('<I', e, p)[0]; e = bytearray(e); fora = [p + 4 + 12 * i for i in range(n) if struct.unpack_from('<H', e, p + 8 + 12 * i)[0] == 52]; assert len(fora) == 1, (n, [struct.unpack_from('<4H', e, p + 4 + 12 * i) for i in range(n)]); struct.pack_into('<2H', e, fora[0] + 4, CAB, 2); sai[EV[CAB_CENTRO]] = bytes(e)
    for k in (GIN1, GIN2, GIN3):
        e = bytearray(evs[353 if k == GIN2 else EV[k]].replace(struct.pack('<2H', 396, 1), struct.pack('<2H', GIN2, 1)).replace(struct.pack('<2H', 396, 0), struct.pack('<2H', GIN2, 0))); p = 4 + 20 * struct.unpack_from('<I', e, 0)[0] + 4; n = struct.unpack_from('<I', e, p - 4)[0]
        for i in range(n):
            o = p + 32 * i; fig, sc = struct.unpack_from('<H', e, o + 2)[0], struct.unpack_from('<H', e, o + 10)[0]
            if fig == 358: struct.pack_into('<H', e, o + 2, 359); struct.pack_into('<H', e, o + 8, 0)      # a mestra, sempre a vista
            if sc >= 3000 and os.environ.get('SEM_VISTA'): struct.pack_into('<H', e, o + 14, 0)
        sai[EV[k]] = bytes(e)
    a = struct.pack('<2H', 87, 2); assert sai[EV[GIN1]].count(a) == 1; sai[EV[GIN1]] = sai[EV[GIN1]].replace(a, struct.pack('<2H', CAB, 4)); return sai
REGRESSO = (9, CAB_CENTRO, CAB, (Z.GX + 16, Z.GY + 58), 88)                       # o lago original acordava no proprio lago: passa a acordar no Centro da Guarda
def cabecalhos(arm9, matrizes):
    orig = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'orig', 'arm9.bin'), 'rb').read(); h = lambda k: 0xF6BE0 + 24 * k; pp = lambda k, o, v: struct.pack_into('<H', arm9, h(k) + o, v); sec = orig[h(CAB) + 18]
    arm9[h(CAB):h(CAB) + 24] = orig[h(76):h(76) + 24]; arm9[h(CAB) + 18] = sec; pp(CAB, 16, EV[CAB]); arm9[h(CAB)] = 47
    ZJ.cabecalho_zona(arm9, CAB, AREA, GUI, TXT, EV, CASAS.values(), [(CAB_OESTE, 'EO'), (CAB_SUL, 'NS')]); arm9[h(CAB) + 20] = NEVAR
    for n, (o, _) in INT.items(): c = CASAS[n]; arm9[h(c):h(c) + 24] = orig[h(o):h(o) + 24]; pp(c, 6, GUI); pp(c, 8, 471); pp(c, 10, TXT); pp(c, 16, EV[c]); arm9[h(c)] = 255; arm9[h(c) + 18] = sec
    arm9[h(CAB_LOJA):h(CAB_LOJA) + 24] = orig[h(227):h(227) + 24]; pp(CAB_LOJA, 16, EV[CAB_LOJA]); arm9[h(CAB_LOJA) + 18] = sec
    arm9[h(CAB_CENTRO):h(CAB_CENTRO) + 24] = orig[h(185):h(185) + 24]; pp(CAB_CENTRO, 6, 761); pp(CAB_CENTRO, 10, 470); pp(CAB_CENTRO, 16, EV[CAB_CENTRO]); arm9[h(CAB_CENTRO) + 18] = sec; pp(CAB_CENTRO, 8, 643)
    arm9[h(GIN2):h(GIN2) + 24] = orig[h(396):h(396) + 24]; pp(GIN2, 16, EV[GIN2])
    for k in (GIN1, GIN2, GIN3): arm9[h(k) + 18] = sec
    R9.no_centro(arm9, matrizes, [CAB, CAB_CENTRO, CAB_LOJA, CAB_OESTE, CAB_SUL, GIN1, GIN2, GIN3, *CASAS.values()], 23, 16)
