"""Aveiro: salinas, canal com moliceiros, bairro da Beira-Mar, casas as riscas da Costa Nova e ginasio de Agua numa ilha. Planta: plantas/aveiro.py. Cabecalho 75 (eventos 72, guioes 875, textos 572).
Centro 236, loja 206 (copia da loja 227), ginasio 139 (guioes 877, textos 574). Casas de passagem: 102 para a Rota 9, 99 para a Rota 10 (fechada por agora). Casas 106 a 123."""
import struct, sys, os, math
sys.path.insert(0, '/home/claude/plantas')
import aveiro as PA, genmapa as G, volume as V, rota1_jogo as R1, zona_jogo as ZJ, vreal_jogo as VR, guiao as GU, zona_tex as ZT, rota3_tex, vreal_tex, edificios as ED, porto_edificios as PE, ria_edificios as RE, rota9_jogo as R9
from zona_jogo import N, S, O, L
from formas import G as GRANITO, D as TOPO
CAB, CX, CY, AREA, GUI, TXT, GUI_G, TXT_G = 75, 2, 106, 119, 875, 572, 877, 574; CAB_CENTRO, CAB_LOJA, CAB_GIN, CAB_NORTE, CAB_LESTE = 236, 206, 139, 102, 99
GIN, ARTE, OVOS, GONC, MERC, JOANA, COSTA = 'Ginásio de Aveiro (Água): estaleiro de moliceiros, numa ilha', 'Museu Arte Nova', 'Confeitaria dos ovos moles', 'Capela de São Gonçalinho', 'Mercado do peixe', 'Museu de Santa Joana', 'Casas às riscas da Costa Nova'
CASAS = {n: 106 + k for k, n in enumerate([ARTE, OVOS, GONC, MERC, JOANA, COSTA, 'b', 'c', 'd', 'e', 'f', 'g', 'h', 'i', 'j', 'k', 'l', 'm'])}
INT = {ARTE: (231, (5, 10)), MERC: (116, (5, 9)), JOANA: (233, (5, 9))}          # interiores do jogo original que se copiam; os outros sao a casa de sempre
EV = {CAB: 72, CAB_CENTRO: 222, CAB_LOJA: 199, CAB_GIN: 135, CAB_NORTE: 99, CAB_LESTE: 96, **{c: c - 3 for c in CASAS.values()}}
PRACA = lambda x, y: 32 <= x <= 79 and 35 <= y <= 41 or 40 <= x <= 77 and (50 <= y <= 60 or 72 <= y <= 77) or 38 <= x <= 75 and y == 78 or 47 <= x <= 62 and 90 <= y <= 93
def grelha():
    g = PA.grelha()
    for y in range(PA.H):
        for x in range(PA.W):
            if g[y][x] == 'erva' and PRACA(x, y): g[y][x] = 'calcada'
    for y in range(48, PA.H): g[y][31] = 'agua' if g[y][31] != 'ponte' else 'ponte'      # a margem nao pode cair na divisao entre blocos (x = 32 e 64)
    for y in range(82, 94): g[y][63] = 'agua'
    return g
CAND = [(x, 35 if x in (47, 72) else 41) for x in (35, 44, 50, 61, 66, 77)] + [(x, 48) for x in (40, 45, 51, 58, 66, 70, 76)] + [(61, 62), (64, 70), (80, 62), (38, 66), (50, 90), (59, 90), (33, 26), (56, 26), (70, 26), (82, 20), (82, 30), (14, 74), (30, 74), (14, 86)]
BANCOS = [(45, 41), (55, 41), (64, 41), (74, 41), (42, 48), (54, 48), (62, 48), (73, 48), (52, 26), (43, 26), (82, 63), (68, 66), (27, 74), (33 - 11, 86)]
CAIS_N, CAIS_S = (42, 78, 46, 78), (46, 90, 46, 92)                              # embarcadouros do moliceiro: o da cidade e o da ilha
P = ZJ.planta(PA, grelha=grelha, ENCHE_RUA=True, CHAO_PASSAGEM='calcada', PASSADICO=[q for q in PA.PASSADICO if q[0] != 16] + [(16, 12, 17, 39)] + [CAIS_N, CAIS_S], CHAO_PREDIO=lambda x, y: 'calcada' if PRACA(x, y) else 'erva',
    JARDINS=[q for q in PA.JARDINS if q[1] != 51] + [(38, 28, 44, 31), (41, 51, 47, 51), (49, 51, 58, 51), (20, 76, 28, 77), (82, 78, 89, 79)], FIGURAS=[(n, x, y) for n, x, y in PA.FIGURAS if (x, y) != (42, 85)] + [('moliceiro', 42, 80), ('moliceiro', 41, 91), ('moliceiro', 68, 80), ('moliceiro', 6, 44), ('barraca0', 7, 52), ('barraca1', 9, 54), ('barraca2', 7, 56), ('barraca0', 9, 66), ('barraca1', 7, 68), ('barco0', 7, 62), ('barco1', 7, 86), ('barco2', 6, 89)] + [('candeeiro', x, y) for x, y in CAND] + [('banco', x, y) for x, y in BANCOS])
PLACAS = {1: (79, 12), 2: (51, 92), 3: (38, 41), 4: (71, 41), 5: (49, 25), 6: (35, 25), 7: (40, 76), 8: (80, 60), 9: (13, 62), 10: (13, 75), 11: (18, 23), 12: (88, 36), 13: (47, 78), 14: (53, 60)}
PLACAS[11] = (30, 26); PLACAS[9] = (13, 59)
def casa_q(F, q): CORES[q['nome']](F, q)
CORES = {n: RE.casa_ria(c) for n, c in {OVOS: RE.AMAR, 'g': RE.AZ, 'h': RE.VERDE, 'i': RE.VERM, 'j': RE.AMAR, 'k': RE.AZ, 'l': RE.VERM, 'm': RE.VERDE}.items()}
casa_q.chave = lambda q: CORES[q['nome']].chave(q)
def camara(F, q): ED.solar(F, q, None, frontao=True, relogio=True)
def se(F, q): ED.igreja_cal(F, q, azul=True)
def estacao(F, q): ED.estacao(F, dict(q, y=q['y'] - .97), porta=True)
def farol(F, q): RE.farol_barra(F, q)
def extra(s, F, c, r, aqui):
    x0, y0 = 32 * c, 32 * r; VR.tabuleiro(F, s.extra.get('passadico', set()), x0, y0); RE.beira_mar(F, 'bridge_b', *s.mar, x0, y0)
    barro = lambda a, b, a1, b1, h=-.12: aqui(int(a + .3), int(b + .3)) and F.caixa_de('slope', (0, min(1000, int((a1 - a) * 200 + 60)), 0, min(500, int((b1 - b) * 200 + 60))), a, b, a1, b1, h + .8, base=-.8)
    for a, b, a1, b1 in PA.SALINA:                                                # marinhas de sal: tanques separados por muros baixos de barro
        for x in (a + 4, a + 8):
            for z in range(b, b1 + 1, 4): barro(x - .22, z, x + .22, min(z + 4, b1 + 1))
        for z in range(b + 4, b1 - 1, 4):
            for x in range(a, a1, 4): barro(x + .22, z - .2, x + 3.78, z + .2, -.14)
    for n, x, y in P.FIGURAS:
        if n == 'sal': barro(x - .25, y - .2, x + 2.25, y + 1.75, .0)
    def cais(a, b, a1, b1):                                                       # muro de granito com capeado, um pouco saido: o chao tem uma aba de um quinto de mosaico
        if not aqui(int(a + .5), int(b + .5)): return
        F.caixa(a, b, a1, b1, 1.06, base=-.9); e = .07; F.tampo(TOPO, a - e, b + .05 if a1 - a > 1 else b - e, a1 + e, b1 - .05 if a1 - a > 1 else b1 + e, .1, uv=(0, 256, 0, 256))      # forro continuo por dentro: as juntas entre trocos nao deixam ver atraves
        if a1 - a > 1: F.sul(GRANITO, a - e, a1 + e, b1 - .05, -.9, .1, uv=(0, int((a1 - a) * 256), 0, 256))
        else: F.lado(GRANITO, a + .05, b - e, b1 + e, -.9, .1, leste=False, uv=(0, int((b1 - b) * 256), 0, 256))
    for a, a1 in ((32, 40), (40, 46.9), (49.1, 56), (56, 64), (64, 71.9), (74.1, 80)): cais(a, 41.72, a1, 42.28)
    for a, a1 in ((40, 46.9), (49.1, 56), (56, 64), (64, 71.9), (74.1, 80)): cais(a, 47.72, a1, 48.28)
    cais(37.72, 47.72, 40, 48.28)
    for b, b1 in ((48.28, 56), (56, 64), (64, 71.9), (74.1, 78.7)): cais(37.72, b, 38.28, b1)
    cais(37.72, 78.7, 42, 79.28); cais(47, 78.7, 56, 79.28); cais(56, 78.7, 64, 79.28); cais(64, 78.7, 70, 79.28); cais(70, 78.7, 76.2, 79.28); cais(42, 78.95, 47, 79.28)
    for k, x in enumerate(range(3, 12, 2)):                                       # esporao de pedra que remata a praia a sul
        if aqui(x, 95): R9.R3.fraga(F, x + .9, 95.1, 1.15, .75, .8 + .3 * (k % 2), k % 5, base=-.5 if x < 5 else 0, n=6); R9.R3.fraga(F, x + 1.8, 95.6, .8, .5, .6, (k + 2) % 5, base=-.5 if x < 5 else 0, n=6)
    if aqui(47, 42):                                                              # ponte dos lacos: fitas de cores atadas as guardas
        with s.solto('fitas', 48, 45, 'fitas'):
            for X, l in ((46.98, -1), (49.02, 1)):
                for k in range(22): z = 42.3 + .26 * k; RE.cx(F, (RE.VERM, RE.AMAR, RE.AZ, RE.VERDE, RE.ROSA_, RE.BRANCO)[(k * 5 + (l > 0) * 2) % 6], X - .15, z, X + .15, z + .13, .1, base=.47); RE.cx(F, (RE.VERM, RE.AMAR, RE.AZ, RE.VERDE, RE.ROSA_, RE.BRANCO)[(k * 5 + (l > 0) * 2) % 6], X + l * .1 - .05, z + .02, X + l * .1 + .05, z + .11, .3 + .1 * (k % 3), base=.1)
def mais(s, t, poe, fecha, predio, res):
    ag = set((x, y) for y in range(41, s.H + 2) for x in range(-2, 12) if t(x, y) == 'agua'); s.mar = (ag, set((x, y) for y in range(47, s.H + 1) for x in range(5, 11) if t(x, y) != 'agua' and any(q in ag for q in ((x - 1, y), (x, y - 1)))))
    P.SEM_MARGEM = [(x, y, x, y) for x, y in s.mar[1]] + [(32, 41, 79, 41), (38, 78, 75, 78), (38, 48, 79, 48), (38, 48, 38, 78), CAIS_N, CAIS_S]; ZJ.fecha_figuras(P, fecha)
    for q in PA.SALINA: fecha(*q)
    fecha(3, 94, 12, 95)
    for q in P.PREDIOS:                                                           # atras dos predios altos a personagem desaparecia
        if q['tipo'] in ('passagem', 'centro', 'loja'): continue
        for y in (q['y'] - 1,):
            for x in range(q['x'], q['x'] + q['w']):
                if t(x, y) != 'agua': fecha(x, y, x, y)
Z = ZJ.Zona('aveiro', P, CX, CY, CAB, AREA, None, entram=list(CASAS) + [GIN], placas=PLACAS, mais=mais, chao={'salina': 'agua', 'passadico': 'terra'},
    desenhos={'extra': extra, 'estaleiro': RE.estaleiro, 'artenova': RE.arte_nova, 'azul': casa_q, 'casa': casa_q, 'capela': RE.goncalinho, MERC: RE.mercado, JOANA: RE.santa_joana, 'camara': camara, 'igreja': se, 'estacao': estacao, 'farolbarra': farol, 'palheiro': RE.palheiro(0), 'palheiro2': RE.palheiro(1), 'palheiro3': RE.palheiro(2)})
ZONAS = [Z]
PAL_ON = [(238, 236, 228), (226, 223, 214), (247, 246, 241), (210, 207, 200), (96, 128, 168), (112, 144, 182), (82, 112, 152), (192, 190, 186)] + [(0, 0, 0)] * 8
def ondas():
    """calcada de pedrinhas brancas com uma onda azul, como nos passeios da ria. 32x32, repete."""
    g = [[0] * 32 for _ in range(32)]; h = rota3_tex._h
    for y in range(32):
        for x in range(32):
            v = (y + 4 * math.sin(2 * math.pi * x / 32)) % 32; az = 9 <= v < 14 or 17 <= v < 19; k = h(x // 2, y // 2, 3) % 6; c = (4, 5, 4, 6, 4, 5)[k] if az else (0, 1, 2, 0, 1, 2)[k]
            if (x % 4 == 0 and (y // 4) % 2 == 0 or x % 4 == 2 and (y // 4) % 2) and not az: c = 7 if h(x, y, 1) % 3 == 0 else 3
            g[y][x] = c
    return g
PAL_TC = vreal_tex.PAL_TM[:7] + ZT.PAL_CARRIL[:4] + ZT.PAL_CARRIL[7:10] + [(0, 0, 0)] * 2      # tabuas e carris na mesma paleta
def carris(): m = {0: 7, 1: 8, 2: 9, 3: 10, 4: 4, 5: 3, 6: 6, 7: 11, 8: 12, 9: 13}; return [[m[v] for v in l] for l in ZT.carril()]
PAL_GR = ZT.molha(ZT.PAL_PARALELO, (1.0, .99, .96))
def novas(pk):
    t = ZT.tons(pk, .1, (1.0, .99, .95), alvo=(170, 206, 128), mais={'road01_r': lambda c: c}); g_, c, tr = t[('road01_r', 'road01_r')]; t[('road01_r', 'road01_r')] = (g_, ZT.bordo(PAL_GR)(c), tr)
    return {**t, ('road01', 'road01'): (ondas, PAL_ON, 0), ('beach_sub', 'beach_sub_pl'): (vreal_tex.tabuas, PAL_TC, 0), ('pond_un', 'beach_sub_pl'): (carris, PAL_TC, 0), ('pond_edge', 'pond_edge'): (RE.espuma, RE.pal_espuma(), 1), ('slope', 'slope_pl'): (rota3_tex.rocha, ZT.molha(rota3_tex.PAL_ROCHA, (1.16, 1.06, .92)), 0)}
TEXTURAS = [novas]
# ---------- textos ----------
g = GU.Guiao(GUI, TXT, 'aveiro', 'Aveiro: ruas, casas, barco e casas de passagem'); f = g.fala
PL = {1: g.placa('Aveiro\\nA cidade dos canais'), 2: g.placa('Ginásio de Aveiro\\nMestre: Arrais Salgado'), 3: g.placa('Canal Central\\nCais dos moliceiros'), 4: g.placa('Ponte dos Laços\\nAta uma fita a um amigo'), 5: g.placa('Bairro da Beira-Mar\\nCapela de São Gonçalinho'), 6: g.placa('Mercado do Peixe\\nFresco todos os dias'), 7: g.placa('Museu de Santa Joana'), 8: g.placa('Estação de Aveiro\\nAzulejos da ria'), 9: g.placa('Farol da Barra\\nO mais alto de Portugal'), 10: g.placa('Costa Nova\\nCasas às riscas'), 11: g.placa('Marinhas de sal\\nNão pisar os montes'), 12: g.placa('Rota 10\\nAveiro - Viseu'), 13: g.placa('Embarcadouro\\nMoliceiro para o ginásio'), 14: g.placa('Câmara Municipal\\nSé de Aveiro')}
T = {'Câmara Municipal': f('A Câmara Municipal, com o relógio virado para a praça.|Hoje já não atendem.'), 'Sé de Aveiro': f('A Sé de Aveiro. À frente tem um cruzeiro muito antigo.|A porta está fechada.'), 'Estação, com azulejos': f('A estação velha, toda forrada a azulejo.|Os comboios ainda não andam.'), 'Farol da Barra': f('O Farol da Barra. São quase trezentos degraus!|Está fechado. O faroleiro dorme de dia.')}
T_MOL = f('Um moliceiro! A proa vem pintada à mão.|Dantes apanhava moliço, que são as algas da ria.'); T_BAR = f('Uma barraca às riscas, como as casas da Costa Nova.'); T_SAL = f('Um monte de sal a secar ao sol.|Não lambas. Há uma placa a pedir isso.'); T_BCO = f('Um barco de pesca, virado para o mar.')
def barco(pergunta, nao, x, y, vira):
    """barqueiro: pergunta e leva o jogador para o outro embarcadouro."""
    a, b = g.m(GU.fala(pergunta, '') + GU.SN), g.m(nao)
    return g.novo('\tplay_se SEQ_SE_DP_SELECT\n\tlockall\n\tfaceplayer\n\tnpc_msg %d\n\ttouchscreen_menu_hide\n\tgetmenuchoice VAR_SPECIAL_RESULT\n\ttouchscreen_menu_show\n\tcompare VAR_SPECIAL_RESULT, 0\n\tgoto_if_ne @nao\n\tclosemsg\n\tfade_screen 6, 1, 0, RGB_BLACK\n\twait_fade\n\tplay_se SEQ_SE_DP_SHIP03\n\twarp MAP_T24, 0, %d, %d, %d\n\twait_se SEQ_SE_DP_SHIP03\n\tfade_screen 6, 1, 1, RGB_BLACK\n\twait_fade\n\treleaseall\n\tend\n@nao:\n\tnpc_msg %d\n' % (a, *Z.g_((x, y)), vira, b) + GU.FIM)
B_IDA = barco('Ó da ria! O ginásio fica naquela ilha, e só lá se chega de moliceiro.|Queres ir?', 'Então fica a ver os barcos. Também é bom.', 48, 92, L); B_VOLTA = barco('Já acabaste? O Arrais não facilita, pois não?|Voltamos para a cidade?', 'Sem pressa. A maré espera por nós.', 44, 77, N)
GN = [f('Bem-vindo a Aveiro! Aqui as ruas são de água.|Mas temos pontes, não te preocupes.'), f('Atei uma fita àquela ponte com o nome do meu melhor amigo.|O meu Marill também quis atar uma. Comeu-a.'), f('O sal faz-se com água, sol e paciência.|Sobretudo paciência!'), f('Nas festas de São Gonçalinho atiram cavacas do telhado da capela.|São doces e duras como pedras. Leva chapéu!'), f('Chama-se Costa Nova e as casas são às riscas.|Era assim que os pescadores as viam no nevoeiro.'),
      f('Esse nevoeiro anda esquisito, este ano.|Entra pela barra à noite e de manhã faltam Pokémon na ria.'), f('O Arrais Salgado constrói barcos na ilha e treina debaixo de uma comporta.|Diz que a água a cair lhe arruma as ideias.'), f('Os comboios voltam um dia destes.|Eu venho cá todos os dias, para não perder o primeiro.'), f('Uma bicicleta, uma cidade plana e uma ria.|Que mais se pode querer? Ovos moles, pronto.')]
CASA = {ARTE: f('Isto é Arte Nova: flores em ferro, janelas redondas e nenhuma linha direita!|Os ricos da época queriam uma casa que parecesse um jardim.'), OVOS: g.cura('Ovos moles acabadinhos de fazer, em barquinhos de hóstia!|São para ti e para os teus Pokémon.|Queres provar?', 'Só gemas e açúcar, e olha para eles! Prontos para outra.', 'Dieta? Em Aveiro? Boa sorte.'),
        GONC: g.da('ITEM_QUICK_CLAW', 'FLAG_GOT_QUICK_CLAW_FROM_NATIONAL_PARK_WOMAN', 'Apanhaste uma cavaca no ar? Que reflexos!|Nas festas, quem não é rápido vai para casa de mãos a abanar. Toma, isto é para gente como tu.', 'Com essa garra, às vezes o teu Pokémon ataca primeiro.'), MERC: g.da('ITEM_GOOD_ROD', 'FLAG_GOT_GOOD_ROD', 'Peixe fresco! Enguias, robalos, tudo da ria!|Ainda pescas com a cana velha? Nem penses! Leva esta Cana Boa.', 'Experimenta-a na praia da Barra. E em casa também!'),
        JOANA: g.da('ITEM_CLEANSE_TAG', 'FLAG_GOT_CLEANSE_TAG_FROM_ROUTE_5_GRANDMA', 'A Princesa Joana trocou um palácio por este convento.|Queria sossego. Leva esta fita, que afasta os Pokémon selvagens!', 'Põe a fita no teu primeiro Pokémon e anda descansado.'), COSTA: f('Dantes guardávamos aqui as redes. Agora guardamos os netos!|As riscas pintam-se todos os anos, por causa do sal.'), 'b': f('Azul e branco! A vizinha escolheu vermelho só para me contrariar.'), 'c': f('Ao fim da tarde, o sol põe-se no mar e acende a casa toda.|Não pagamos luz em agosto.'), 'd': f('O farol vê-se da minha cama.|Um, dois, três, quatro... e adormeço sempre ao quinto clarão.'), 'e': f('O meu Wingull sai de manhã e volta à noite.|Nunca me diz por onde andou.'),
        'f': f('Herdei esta casa da minha tia. Cada azulejo está torto de propósito!'), 'g': f('O meu marido pinta as proas dos moliceiros.|Faz sempre um desenho bonito e uma frase malandra.'), 'h': f('Os marnotos andam descalços no sal, de sol a sol.|Os meus pés já nem sentem pedras.'), 'i': f('Dizem que o Arrais venceu uma onda.|Ele diz que foi empate.'), 'j': f('Os Pokémon de Água dele são duros.|Golpes Elétricos e de Planta é que lhes doem!'), 'k': f('Para lá da ria começa a subida. Viseu, a Guarda, a serra...|Leva um casaco!'), 'l': f('Tenho uma caldeirada de enguias ao lume há três horas.|Só mais duas e está pronta.'), 'm': f('Moro ao pé da estação e nunca ouço comboios.|É o sítio mais sossegado de Aveiro!')}
VIS = [f('Já desenhei aquela porta sete vezes.|Sai-me sempre direita!'), f('O chá daqui vem em chávenas antigas.|Seguro-as com as duas mãos.'), f('Só quero um quilo de robalo.|Mas ele conta a história de cada peixe.'), f('Este convento tem um teto todo de ouro.|Fiquei com o pescoço torto.')]
PASS = [f('Boa viagem!'), f('Aveiro cheira a sal e a ovos moles.|Por esta ordem.'), f('A estrada de Viseu está cortada por causa de um desabamento.|Estamos a limpar as pedras. Abre em breve!')]
gg = GU.Guiao(GUI_G, TXT_G, 'gin4', 'Ginasio de Aveiro')
m_ = [gg.m(t) for t in ('Ah! Alguém me fechou a água... e logo agora que eu ia ganhar!|Sou o Arrais Salgado. Construo barcos, e um barco só presta depois de apanhar mar.|Com os treinadores é igual. Aguenta esta onda!', 'Homem ao mar! E o homem sou eu!|Nem a maré viva me deitou abaixo assim. Mereces isto!', GU.N + ' recebeu o crachá do Arrais Salgado!', 'Com quatro crachás, os Pokémon até ao nível 50 obedecem-te.|E toma também este golpe. Saiu da ria diretamente para a máquina!', 'É o Hidropulso. Às vezes o adversário fica tão baralhado que bate em si próprio!', 'Tens a mochila cheia como um barco de sal! Arranja espaço e volta cá.', 'Anda nevoeiro na ria, e não é dos meus.|Se fores para a serra, põe-te a pau. E leva um barco na cabeça!', 'O QUÊ? FALA MAIS ALTO!|COM ESTA ÁGUA NÃO OUÇO NADA! FECHA A COMPORTA LÁ EM CIMA!')]
W_ = (gg.m(GU.fala('É a manivela da comporta.|Queres rodá-la?', '') + GU.SN), gg.m(GU.N + ' rodou a manivela!|A água deixou de cair.'), gg.m('A comporta já está fechada.'), gg.m('Ginásio de Aveiro\\nMestre: Arrais Salgado'))
gg.novo('\tplay_se SEQ_SE_DP_SELECT\n\tlockall\n\tfaceplayer\n\tcompare VAR_TEMP_x4000, 0\n\tgoto_if_eq @agua\n\tcheck_badge BADGE_STORM, VAR_SPECIAL_RESULT\n\tcompare VAR_SPECIAL_RESULT, 1\n\tgoto_if_eq @ja\n\tnpc_msg %d\n\tclosemsg\n\ttrainer_battle 34, 0, 0, 0\n\tcheck_battle_won VAR_SPECIAL_RESULT\n\tcompare VAR_SPECIAL_RESULT, 0\n\tgoto_if_eq @perdeu\n\tgive_badge BADGE_STORM\n\tadd_special_game_stat 22\n\tsettrainerflag 156\n\tsettrainerflag 157\n\tsettrainerflag 251\n\tsettrainerflag 159\n\tnpc_msg %d\n\tbuffer_players_name 0\n\tnpc_msg %d\n\tplay_fanfare SEQ_ME_BADGE\n\twait_fanfare\n\tnpc_msg %d\n\tgoto @tm\n@ja:\n\tgoto_if_set FLAG_GOT_TM01_FROM_CHUCK, @depois\n@tm:\n\tgoto_if_no_item_space ITEM_TM003, 1, @cheio\n\tcallstd std_give_item_verbose\n\tsetflag FLAG_GOT_TM01_FROM_CHUCK\n\tnpc_msg %d\n\tgoto @fim\n@cheio:\n\tnpc_msg %d\n\tgoto @fim\n@depois:\n\tnpc_msg %d\n\tgoto @fim\n@agua:\n\tnpc_msg %d\n@fim:\n' % tuple(m_) + GU.FIM + '@perdeu:\n\twhite_out\n\treleaseall\n\tend\n')
gg.novo('\tcianwood_gym_init\n\tclearflag FLAG_SYS_CIANWOOD_WATERFALL_DISABLE\n\tend\n')      # corre ao entrar (guiao de nivel do jogo original)
gg.novo('\tplay_se SEQ_SE_DP_SELECT\n\tlockall\n\tfaceplayer\n\tcompare VAR_TEMP_x4000, 0\n\tgoto_if_ne @ja\n\tnpc_msg %d\n\ttouchscreen_menu_hide\n\tgetmenuchoice VAR_SPECIAL_RESULT\n\ttouchscreen_menu_show\n\tcompare VAR_SPECIAL_RESULT, 0\n\tgoto_if_ne @nao\n\tbuffer_players_name 0\n\tnpc_msg %d\n\tclosemsg\n\tsetflag FLAG_SYS_CIANWOOD_WATERFALL_DISABLE\n\tstop_se SEQ_SE_GS_N_TAKI\n\tplay_se SEQ_SE_DP_SHIP03\n\tplay_se SEQ_SE_GS_TAKI2\n\tcianwood_gym_turn_winch VAR_TEMP_x4000\n\treleaseall\n\tend\n@nao:\n\tclosemsg\n\treleaseall\n\tend\n@ja:\n\tnpc_msg %d\n' % W_[:3] + GU.FIM)
gg.novo('\tplaca_gin4 %d\n' % W_[3])
TREINAM = {34: ('Salgado', 'LEADER_CHUCK', [('QWILFISH', 27, ['POISON_STING', 'WATER_PULSE', 'PIN_MISSILE', 'MINIMIZE']), ('PELIPPER', 28, ['WING_ATTACK', 'WATER_PULSE', 'SUPERSONIC', 'PROTECT']), ('GYARADOS', 30, ['WATERFALL', 'BITE', 'LEER', 'TWISTER'])], 'Aguenta esta onda!', 'Homem ao mar! E sou eu!', 'Se fores para a serra, põe-te a pau.', ['ITEM_HYPER_POTION', 'ITEM_SUPER_POTION']),
           156: ('Tomé', 'SAILOR', [('KRABBY', 25), ('TENTACOOL', 26)], 'Aqui dentro só passa quem rema bem!', 'Remaste melhor do que eu.', 'A manivela da comporta está lá em cima.'), 157: ('Libânia', 'SWIMMER_F', [('STARYU', 26), ('SEAKING', 26)], 'Treino debaixo da queda de água. Ao lado dela, tu és um chuvisco!', 'Enganei-me. És uma tempestade!', 'O Arrais começa com um Pokémon que pica.'),
           251: ('Firmino', 'FISHERMAN', [('QWILFISH', 25), ('CORPHISH', 25), ('BARBOACH', 26)], 'Vim só consertar redes e acabei a dar luta!', 'Volto às redes, que elas não me batem.', 'O Gyarados do Arrais não gosta nada de trovoadas.'), 159: ('Baltasar', 'SAILOR', [('WINGULL', 26), ('WAILMER', 27)], 'A manivela é minha! Quero dizer, do Arrais!', 'Roda-a lá, pronto.', 'Cuidado, que a água pára de repente.'),
           18: ('Anselmo', 'FISHERMAN', [('KRABBY', 25), ('SHUCKLE', 26)], 'Alto! Quem pisa as marinhas de sal combate comigo!', 'Pronto, pisa devagarinho.', 'O sal mais fino é o que fica a boiar. Chama-se flor de sal.')}
def dados():
    g.gravar(); gg.gravar(); GU.treinadores(TREINAM); GU.nomes({'Cianwood City': 'Aveiro'})
    m = 'WINGULL PIDGEOTTO MARILL KRABBY FURRET WINGULL SUNKERN MARILL PELIPPER PSYDUCK WOOPER PSYDUCK'.split()
    GU.selvagens('ENCDATA_T24_CIANWOOD_CITY', (25, 25, 25, 26, 26, 26, 25, 27, 26, 27, 27, 28), m, m, 'HOOTHOOT WOOPER MARILL KRABBY NOCTOWL ZUBAT WOOPER MARILL NOCTOWL PSYDUCK QUAGSIRE PSYDUCK'.split(),
        [(24, 28, 'TENTACOOL'), (24, 28, 'WINGULL'), (25, 28, 'PSYDUCK'), (25, 28, 'PELIPPER'), (26, 30, 'TENTACRUEL')], [(10, 14, 'MAGIKARP'), (10, 14, 'GOLDEEN'), (12, 15, 'TENTACOOL'), (12, 15, 'KRABBY'), (13, 16, 'BARBOACH')], [(21, 24, 'GOLDEEN'), (21, 24, 'KRABBY'), (21, 24, 'BARBOACH'), (22, 25, 'CORPHISH'), (22, 25, 'CHINCHOU')], [(35, 40, 'SEAKING'), (35, 40, 'KINGLER'), (35, 40, 'WHISCASH'), (38, 40, 'GYARADOS'), (40, 40, 'LANTURN')], taxa=25)
    GU.traduz(575, {1: 'Já falaste com o barqueiro? É junto ao cais, no fim da rua.|Sem ele não se chega ao ginásio.', 2: 'O meu Pokémon adora nadar no canal.|O pior é tirá-lo de lá à hora de jantar!', 3: 'O Arrais Salgado só usa Pokémon de Água.|Com golpes Elétricos ou de Planta levas vantagem.|Mas cuidado, que alguns dos dele também voam!', 4: GU.N + '! Ganhaste ao Arrais, não foi?|Vê-se na tua cara!'})
# ---------- eventos ----------
def eventos():
    q = Z.g_; pessoa, porta, placa = R1.pessoa, R1.porta, R1.placa; p_ = {p['nome']: VR.porta_tile(p) for p in P.PREDIOS if p['tipo'] != 'passagem'}; it = lambda i, n, b, p: GU.item(i, n, b, *q(p), R1); LE = 5 + len(CASAS)
    chega = lambda x, y: P.grelha()[y][x] != 'agua'
    pl = [placa(PL[k], *q(p)) for k, p in PLACAS.items()] + [placa(t, *q(p_[n])) for n, t in T.items()]
    for n, x, y in P.FIGURAS:
        t, (w, h) = {'moli': T_MOL, 'barr': T_BAR, 'sal': T_SAL, 'barc': T_BCO}.get(n[:4]), ZJ.TAMANHO.get(n, (1, 1))
        if t and (n != 'moliceiro' or (x, y) == (41, 91)) and n != 'sal': pl += [placa(t, *q((x + k, y))) for k in range(w)]
    pl += [placa(T_MOL, *q((x, 79))) for x in range(42, 47)]
    pl += [placa(T_SAL, *q((15, 21))), placa(T_SAL, *q((18, 19)))]
    pe = [pessoa(0, 34, GN[0], *q((79, 16)), L), pessoa(1, 319, GN[1], *q((49, 40)), O), pessoa(2, 328, GN[2], *q((16, 20)), S), pessoa(3, 331, GN[3], *q((56, 24)), S), pessoa(4, 330, GN[4], *q((20, 74)), N), pessoa(5, 341, GN[5], *q((11, 70)), O), pessoa(6, 348, GN[6], *q((41, 77)), L), pessoa(7, 317, GN[7], *q((83, 50)), N), pessoa(8, 34, GN[8], *q((66, 50)), S),
          pessoa(9, 348, B_IDA, *q((46, 78)), O), pessoa(10, 348, B_VOLTA, *q((46, 91)), L), pessoa(11, 347, 3000 + 18 - 1, *q((17, 33)), N, treinador=1, vista=3)]
    pe += [it(12 + i, n, b, p) for i, ((n, b), p) in enumerate(zip([(7105, 1282), (7198, 1226), (7163, 1215), (7162, 1214), (7169, 1219), (7213, 1233)], PA.ITENS))]
    po = [porta(*q((80, 9)), CAB_NORTE, 0), porta(*q((81, 9)), CAB_NORTE, 0), porta(*q(p_['Centro Pokémon']), CAB_CENTRO, 0), porta(*q(p_['Loja']), CAB_LOJA, 0), porta(*q(p_[GIN]), CAB_GIN, 0)] + [porta(*q(p_[n]), c, 0) for n, c in CASAS.items()] + [porta(*q((89, 37)), CAB_LESTE, 0), porta(*q((89, 38)), CAB_LESTE, 0)]
    ev = {EV[CAB]: R1.ficheiro(pl, pe, po, [])}; F_ = dict(zip(CASAS, (341, 329, 331, 328, 325, 330, 331, 326, 319, 317, 325, 326, 328, 348, 318, 341, 329, 330)))
    for k, (n, c) in enumerate(CASAS.items()):
        gente = {ARTE: [pessoa(0, 341, CASA[n], 11, 5, O), pessoa(1, 319, VIS[0], 7, 9, N), pessoa(2, 331, VIS[1], 2, 6, L)], MERC: [pessoa(0, 328, CASA[n], 2, 4, L), pessoa(1, 325, VIS[2], 8, 6, O)], JOANA: [pessoa(0, 325, CASA[n], 5, 5, S), pessoa(1, 341, VIS[3], 9, 7, N)]}.get(n) or [pessoa(0, F_[n], CASA[n], 5, 5, S)]
        ev[EV[c]] = R1.ficheiro([], gente, [porta(*INT.get(n, (0, (4, 8)))[1], CAB, 5 + k)], [])
    ev[EV[CAB_NORTE]] = R1.ficheiro([], [pessoa(0, 0x18a, PASS[0], 1, 8, L, mov=17), pessoa(1, 331, PASS[1], 8, 7, O)], [porta(5, 12, CAB, 0), porta(5, 2, 36, 4)], [])
    ev[EV[CAB_LESTE]] = R1.ficheiro([], [pessoa(0, 0x149, PASS[0], 6, 4, S)] + [pessoa(1 + i, 34, PASS[2], 8, 6 + i, O) for i in range(3)], [porta(1, 7, CAB, LE), porta(10, 7, CAB, LE)], [])
    ev[EV[CAB_LOJA]] = R1.ficheiro([], [pessoa(0, 334, 1, 2, 6, L, mov=0), pessoa(1, 334, 4, 2, 4, L, mov=0)], [porta(4, 11, CAB, 3)], [])
    return ev
def interiores(evs):
    a = struct.pack('<2H', CAB, 1); e = evs[EV[CAB_CENTRO]]; assert e.count(a) == 1; sai = {EV[CAB_CENTRO]: e.replace(a, struct.pack('<2H', CAB, 2))}
    e = bytearray(evs[EV[CAB_GIN]]); p = 4 + 20 * struct.unpack_from('<I', e, 0)[0] + 4; n = struct.unpack_from('<I', e, p - 4)[0]
    for i in range(n):
        o = p + 32 * i; fig, sc = struct.unpack_from('<H', e, o + 2)[0], struct.unpack_from('<H', e, o + 10)[0]
        if sc >= 3000: struct.pack_into('<H', e, o + 2, {3155: 348, 3156: 343, 3250: 347, 3158: 348}[sc])
        if os.environ.get('SEM_VISTA'): struct.pack_into('<H', e, o + 14, 0)
    a = struct.pack('<2H', CAB, 0); assert bytes(e).count(a) == 1; sai[EV[CAB_GIN]] = bytes(e).replace(a, struct.pack('<2H', CAB, 4)); return sai
REGRESSO = (4, CAB_CENTRO, CAB, (Z.GX + 67, Z.GY + 60))
def cabecalhos(arm9, matrizes):
    orig = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'orig', 'arm9.bin'), 'rb').read(); ZJ.cabecalho_zona(arm9, CAB, AREA, GUI, TXT, EV, CASAS.values(), [(CAB_NORTE, 'NS'), (CAB_LESTE, 'EO')]); h = lambda k: 0xF6BE0 + 24 * k; pp = lambda k, o, v: struct.pack_into('<H', arm9, h(k) + o, v); sec = arm9[h(CAB) + 18]
    for n, (o, _) in INT.items(): c = CASAS[n]; arm9[h(c):h(c) + 24] = orig[h(o):h(o) + 24]; pp(c, 6, GUI); pp(c, 8, 471); pp(c, 10, TXT); pp(c, 16, EV[c]); arm9[h(c)] = 255; arm9[h(c) + 18] = sec
    arm9[h(CAB_LOJA):h(CAB_LOJA) + 24] = orig[h(227):h(227) + 24]; pp(CAB_LOJA, 16, EV[CAB_LOJA]); arm9[h(CAB_LOJA) + 18] = sec; pp(CAB_CENTRO, 8, 643)
    R9.no_centro(arm9, matrizes, [CAB, CAB_CENTRO, CAB_LOJA, CAB_GIN, CAB_NORTE, CAB_LESTE, *CASAS.values()], 14, 16)
def emblema(tl):
    """chao da entrada do ginasio: o punho de Lutador do jogo original da lugar a uma gota por cima de duas ondas (textura mg6_pt18, 32 x 32, com transparencia)."""
    sys.path.insert(0, '/home/claude/hg/calcada'); from por_textura import btx_tex0
    pk = bytearray(tl[33]); t = btx_tex0(pk, 0); a = t.tex_abs(next(q for q in t.tex if q['name'] == 'mg6_pt18')); cor = max(pk[a:a + 1024], key=lambda v: v >> 5) & 31
    for y in range(32):
        for x in range(32):
            u, v = x - 15.5, y - 15.5; r = math.hypot(u, v); f = 1 if 13 <= r <= 15.4 else 0
            if r < 12.2:
                w = 1.5 * math.sin(u * .78)
                if abs(v - 3.4 - w) < 1.05 or abs(v - 7.6 - w) < 1.05: f = 1
                k = (v + 9.6) / 9.4                                                # gota: bico em cima, redonda em baixo
                if 0 <= k <= 1 and abs(u) <= 3.7 * math.sqrt(max(0, math.sin(math.pi * k ** 1.55))) * (.55 + .45 * k): f = 1
                if f and -4 < v < -1.6 and -2.2 < u < -.9: f = 0                          # brilho
            pk[a + 32 * y + x] = cor | (7 if f else 1 if r < 13 else 0) << 5
    tl[33] = bytes(pk)
