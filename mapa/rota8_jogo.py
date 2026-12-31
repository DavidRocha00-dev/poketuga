"""Rota 8 (Entre-os-Rios - Porto): Gondomar, a barragem de Crestuma e as pedreiras de lousa de Valongo. Planta: plantas/rota8.py. Cabecalho 46 (eventos 43, guioes 257, textos 404). Casas: 374 ourives, 375 casa de lousa. Casa de passagem para o Porto: 376 (eventos 333). Casa de passagem de Entre-os-Rios: 378 (eventos 335)."""
import struct, sys, os
sys.path.insert(0, '/home/claude/plantas')
import rota8 as P8, genmapa as G, volume as V, rota1_jogo as R1, zona_jogo as ZJ, vreal_jogo as VR, guiao as GU, braga_jogo as BR, zona_tex as ZT, rota3_tex, edificios as ED
from zona_jogo import N, S, O, L, B
CAB, CX, CY, AREA, GUI, TXT, CAB_PASS, CAB_LESTE = 46, 18, 12, 116, 257, 404, 376, 378; CASAS = {'Ourives da filigrana, em Gondomar': 374, 'Casa de lousa, em Valongo: cura a equipa': 375}; EV = {CAB: 43, 374: 331, 375: 332, CAB_PASS: 333, CAB_LESTE: 335}
P8.PREDIOS.append(dict(n=0, tipo='passagem', nome='Casa de passagem de Entre-os-Rios', x=90, y=8, w=6, h=7, portas=[(89, 11), (96, 11)]))
import importlib.util
PORTO = bool(os.environ.get('PORTO', '1'))              # enquanto o Porto nao existir, a casa de passagem do lado de la fica deste lado e fechada
P8.AGUA[:] = [(66, 22, 95, 25) if q == (64, 22, 95, 25) else q for q in P8.AGUA]; P8.MATA.append((64, 22, 65, 23))
if not PORTO: P8.PREDIOS.append(dict(n=0, tipo='passagem', nome='Casa de passagem do Porto', x=0, y=1, w=6, h=7, portas=[(-1, 4), (6, 4)]))
P = ZJ.planta(P8, FIGURAS=[('rabelo', 66, 29), ('lousa', 30, 3), ('lousa', 31, 9), ('lousa', 31, 3), ('lousa', 30, 4), ('lousa', 11, 3), ('lousa', 12, 3), ('lousa', 28, 10), ('banco', 60 + 2, 43), ('candeeiro', 61, 43), ('poco', 21, 19 + 1), ('meda', 78, 51), ('meda', 60, 59), ('cruzeiro', 49, 43 - 7)] + [('moita_mata', 38, y) for y in range(0, 14, 2)],
              CASTANHEIROS=[(82, 7), (22, 40), (76, 54), (42, 60), (86, 34)], SEM_MARGEM=[(28, 34, 29, 34)], SEM_VIZ=[(-1, 2)] if PORTO else [], MUROS=[(32, 37, 50, 37), (74, 30, 88, 30)][:1])
PLACAS = {1: (87, 10), 2: (71, 20), 3: (55, 43), 4: (27, 37), 5: (20, 17), 6: (27, 4), 7: (8, 3)}
def ourives(F, q): BR.casa(F, dict(q, tipo='azul'), 0)
ourives.chave = lambda q: 'casa z azul 0'
def extra(s, F, c, r, aqui):
    if aqui(28, 24):
        with s.solto('crestuma', 28, 29): ED.crestuma(F, 27.75, 24.2, 33.8)
def mais(s, t, poe, fecha, predio, res): ZJ.fecha_figuras(P, fecha)
Z = ZJ.Zona('rota8', P, CX, CY, CAB, AREA, None, entram=CASAS, placas=PLACAS, passagens=[(0, 4, 'O'), (0, 5, 'O')] if PORTO else [], mais=mais, desenhos={'solar': ourives, 'xisto': ED.casa_lousa, 'extra': extra})
ZONAS = [Z]
def novas(pk):
    if not PORTO: return {**ZT.tons(pk, .2, (.9, .84, .76)), ('slope', 'slope_pl'): (rota3_tex.rocha, ZT.molha(rota3_tex.PAL_ROCHA, (.74, .76, .84)), 0)}
    pg = ZT.molha(ZT.PAL_PARALELO, (.74, .75, .8)); t = ZT.tons(pk, .2, (.9, .84, .76), mais={'road01_r': lambda c: c}); g_, c, tr = t[('road01_r', 'road01_r')]; t[('road01_r', 'road01_r')] = (g_, ZT.bordo(pg)(c), tr)      # o granito do Porto, que se ve ao fundo
    return {**t, ('road01', 'road01'): (ZT.paralelo, pg, 0), ('slope', 'slope_pl'): (rota3_tex.rocha, ZT.molha(rota3_tex.PAL_ROCHA, (.74, .76, .84)), 0)}
TEXTURAS = [novas]
g = GU.Guiao(GUI, TXT, 'rota8', 'Rota 8: placas, gente, casas e casa de passagem'); f = g.fala
PL = {1: g.placa('Rota 8\\nEntre-os-Rios - Porto'), 2: g.placa('Ponte para a margem sul'), 3: g.placa('Gondomar\\nOurives da filigrana'), 4: g.placa('Barragem de Crestuma\\nComportas fechadas. Passar a pé'), 5: g.placa('Serra de Valongo\\nEscadas'), 6: g.placa('Casa de lousa\\nEntra e descansa'), 7: g.placa('Porto\\nPela casa de passagem')}
T_LOUSA = f('Placas de lousa empilhadas. Daqui saíam os quadros das escolas.|Numa vê-se um bicho às riscas, em pedra!')
GN = [f('Este nevoeiro nunca mais acabava!|Agora já se vê o caminho para o Porto.'), f('Nas pedreiras encontram-se trilobites.|São bichos do mar com centenas de milhões de anos. Aqui na serra!'), f('A sopa seca, o biscoito e o pão de Valongo...|Dantes o Porto inteiro comia pão feito aqui.')]
CASA = {374: g.da('ITEM_AMULET_COIN', 'FLAG_GOT_SHARP_BEAK_FROM_MONICA', 'Filigrana é fio de ouro mais fino do que um cabelo.|Faz-se à mão, com muita paciência. Esta moeda é um ensaio. Leva-a!', 'Quem anda com ouro, atrai ouro.'), 375: g.cura('Esta casa é toda de lousa. É fresca no verão e fria no inverno!|Queres que tratemos dos teus Pokémon?', 'Já está! Duros como pedra.', 'Então descansa só um bocadinho.')}
PASS = [f('Boa viagem!'), f('O Porto é já ali! Ouvem-se as gaivotas.|Guarda bem o lanche.' if PORTO else 'O Porto é já ali! Ouvem-se as gaivotas.|Mas a entrada da cidade ainda está em obras. Volta em breve!'), f('Ainda ontem não se via a própria mão.|O nevoeiro desapareceu de um momento para o outro. Estranho, não é?')]
TREINAM = {300: ('Eurico', 'BIRD_KEEPER_GS', [('PIDGEOTTO', 21), ('WINGULL', 21), ('FEAROW', 22)], 'As gaivotas já sobem o rio até aqui!|Sabes o que isso quer dizer?', 'Quer dizer que perdi.', 'Quer dizer que o mar está perto.'),
           152: ('Benedita', 'PICNICKER', [('SKIPLOOM', 21), ('FURRET', 22)], 'Fugi da cidade para apanhar ar.|E apanhei-te a ti!', 'Agora preciso é de ar.', 'Em Gondomar há ourives por todo o lado.'),
           573: ('Vando', 'BIKER', [('KOFFING', 21), ('GRIMER', 21), ('KOFFING', 22)], 'Vrrrum! Ninguém dobra esta serra à minha frente!', 'Fiquei sem gasolina.', 'Cuidado com o piso molhado.'),
           350: ('Américo', 'POKEFAN_M', [('SNUBBULL', 22), ('MAREEP', 21)], 'Reformei-me ontem.|Hoje já não sei o que fazer ao tempo!', 'Olha, já passou um bocado.', 'Amanhã volto para aqui outra vez.'),
           357: ('Ludgero', 'HIKER', [('GRAVELER', 22), ('ONIX', 23)], 'Trabalhei na lousa quarenta anos.|Os meus Pokémon são feitos do mesmo!', 'Partiram-se em lascas.', 'Se encontrares uma pedra às riscas, olha bem. Pode ser um fóssil.')}
def dados():
    g.gravar(); GU.treinadores(TREINAM); GU.nomes({'Route 44': 'Rota 8'})
    m = 'PIDGEOTTO GRAVELER FURRET SKIPLOOM GRIMER STANTLER KOFFING PIDGEOTTO SANDSLASH FEAROW STANTLER LICKITUNG'.split()
    GU.selvagens('ENCDATA_R44_ROUTE_44', (20, 20, 20, 21, 21, 21, 20, 22, 21, 22, 22, 23), m, m, 'HOOTHOOT GRAVELER NOCTOWL GRIMER GOLBAT KOFFING MURKROW NOCTOWL SANDSLASH GOLBAT MURKROW LICKITUNG'.split(),
        [(20, 23, 'GOLDEEN'), (20, 23, 'MARILL'), (21, 24, 'POLIWHIRL'), (21, 24, 'GOLDUCK'), (23, 25, 'SEAKING')], [(10, 13, 'MAGIKARP'), (10, 13, 'GOLDEEN'), (11, 14, 'MAGIKARP'), (11, 14, 'POLIWAG'), (12, 15, 'BARBOACH')], [(18, 20, 'GOLDEEN'), (18, 20, 'BARBOACH'), (18, 20, 'MAGIKARP'), (20, 20, 'CORPHISH'), (20, 20, 'POLIWAG')], [(35, 40, 'SEAKING'), (35, 40, 'WHISCASH'), (35, 40, 'GOLDEEN'), (38, 40, 'GYARADOS'), (40, 40, 'CRAWDAUNT')])
def eventos():
    q = Z.g_; pessoa, porta, placa = R1.pessoa, R1.porta, R1.placa; tr = lambda i, fig, n, x, y, v, vi: pessoa(i, fig, 3000 + n - 1, *q((x, y)), v, treinador=1, vista=vi); it = lambda i, n, b, p: GU.item(i, n, b, *q(p), R1); p_ = {p['nome']: VR.porta_tile(p) for p in P.PREDIOS if p['tipo'] != 'passagem'}
    pl = [placa(PL[k], *q(p)) for k, p in PLACAS.items()] + [placa(T_LOUSA, *q((x, y))) for n, x, y in P.FIGURAS if n == 'lousa']
    pe = [pessoa(0, 331, GN[0], *q((80, 10)), S), pessoa(1, 319, GN[1], *q((29, 6)), O), pessoa(2, 328, GN[2], *q((14, 3)), S), tr(3, 323, 300, 82, 13, N, 2), tr(4, 346, 152, 74, 40, O, 2), tr(5, 328, 350, 45, 58, N, 2), tr(6, 229, 573, 40, 55, S, 2), tr(7, 333, 357, 17, 10, L, 2)]
    pe += [it(8 + i, n, b, P8.ITENS[i]) for i, (n, b) in enumerate([(7141, 1196), (7142, 1198), (7095, 1164), (7148, 1203), (7146, 1201), (7113, 1175), (7125, 1185)])]
    xo = 0 if PORTO else 6; po = [porta(*q((xo, 4)), CAB_PASS, 1), porta(*q((xo, 5)), CAB_PASS, 1)] + [porta(*q(p_[n]), c, 0) for n, c in CASAS.items()] + [porta(*q((89, 11)), CAB_LESTE, 0), porta(*q((89, 12)), CAB_LESTE, 0)]
    ev = {EV[CAB]: R1.ficheiro(pl, pe, po, [])}; F_ = {374: 341, 375: 331}
    for k, c in enumerate(CASAS.values()): ev[EV[c]] = R1.ficheiro([], [pessoa(0, F_[c], CASA[c], 5, 5, S)], [porta(4, 8, CAB, 2 + k)], [])
    ev[EV[CAB_PASS]] = R1.ficheiro([], [pessoa(0, 0x149, PASS[0], 6, 4, S), pessoa(1, 34, PASS[1], 3, 6, L)], [porta(1, 7, 77 if PORTO else CAB, 0), porta(10, 7, CAB, 0)], [])
    ev[EV[CAB_LESTE]] = R1.ficheiro([], [pessoa(0, 0x149, PASS[0], 6, 4, S), pessoa(1, 330, PASS[2], 8, 6, O)], [porta(1, 7, CAB, 4), porta(10, 7, 60, PORTA_ENTRE)], [])
    return ev
PORTA_ENTRE = 7                                                           # ancora em Entre-os-Rios
def cabecalhos(arm9, matrizes): ZJ.cabecalho_zona(arm9, CAB, AREA, GUI, TXT, EV, CASAS.values(), [(CAB_PASS, 'EO'), (CAB_LESTE, 'EO')])
