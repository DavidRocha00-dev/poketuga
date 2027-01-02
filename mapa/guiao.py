"""Escreve, para uma zona, o ficheiro de guioes (.s) e o de textos: placas, conversas, objetos dados, curas. Cada chamada devolve o numero do guiao a usar nos eventos."""
import sys, re, os
sys.path.insert(0, '/home/claude/hg/portugal/texto')
from vila_texto import fala, SN, N
S_ = '/home/claude/poketuga/hg-engine-alteracoes/data/scr_seq/'; HG = '/home/claude/hg/hg-engine/data/'
FIM = '\twait_button\n\tcloseml\n\treleaseall\n\tend\n'.replace('closeml', 'closemsg')
class Guiao:
    def __init__(s, num, texto, nome, titulo):
        s.num, s.texto, s.nome, s.titulo, s.msgs, s.corpo, s.n = num, texto, nome, titulo, [], [], 0
    def m(s, t):
        s.msgs.append(t if '\\n' in t or '\\r' in t or SN in t else fala(t, '')); return len(s.msgs) - 1
    def novo(s, corpo): s.n += 1; s.corpo.append('scr_%s_%d:\n' % (s.nome, s.n) + corpo.replace('@', '_%s%d_' % (s.nome, s.n))); return s.n
    def placa(s, t): return s.novo('\tplaca_%s %d\n' % (s.nome, s.m(t)))
    def fala(s, t):
        if os.environ.get('MOSTRA') and t == 'Boa viagem!':                    # so nas copias de teste: equipa (EQUIPA=ESPECIE:nivel[:item],...) e um combate selvagem por cada especie de MOSTRA=A,B,C
            eq = [q.split(':') for q in os.environ['EQUIPA'].split(',')]; lst = os.environ['MOSTRA'].split(',')
            return s.novo('\tplay_se SEQ_SE_DP_SELECT\n\tlockall\n\tfaceplayer\n\tcompare VAR_TEMP_x4000, 0\n\tgoto_if_ne @luta\n\tgive_running_shoes\n\tgive_pokedex\n\tsetflag FLAG_GOT_POKEDEX\n\tsetflag 2518\n' + ''.join('\tgive_mon SPECIES_%s, %s, %s, 0, 0, VAR_SPECIAL_RESULT\n' % (q[0], q[1], 'ITEM_' + q[2] if len(q) > 2 else '0') for q in eq) + ''.join('\tgiveitem ITEM_%s, %d, VAR_SPECIAL_RESULT\n' % q for q in (('RARE_CANDY', 90), ('FIRE_STONE', 9), ('TART_APPLE', 2), ('SWEET_APPLE', 2), ('SOOTHE_BELL', 2), ('DIANCITE', 1), ('MASTER_BALL', 50))) + '@luta:\n' + ''.join('\tcompare VAR_TEMP_x4000, %d\n\tgoto_if_eq @m%d\n' % (i, i) for i in range(len(lst))) + FIM + ''.join('@m%d:\n\tsetvar VAR_TEMP_x4000, %d\n\theal_party\n\twild_battle SPECIES_%s, 5, 0\n\treleaseall\n\tend\n' % (i, i + 1, e) for i, e in enumerate(lst)))
        if os.environ.get('KIT') and t == 'Boa viagem!':                       # so nas copias de teste: equipa e mala para as gravacoes de prova
            return s.novo('\tplay_se SEQ_SE_DP_SELECT\n\tlockall\n\tfaceplayer\n\tgive_running_shoes\n\tgive_pokedex\n\tsetflag FLAG_GOT_POKEDEX\n' + ''.join('\tgive_mon SPECIES_%s, %s, 0, 0, 0, VAR_SPECIAL_RESULT\n' % (e, os.environ['KIT']) for e in ('FLAAFFY', 'GROWLITHE', 'MARILL')) + ''.join('\tgiveitem ITEM_%s, %d, VAR_SPECIAL_RESULT\n' % q for q in (('OLD_ROD', 1), ('GOOD_ROD', 1), ('RARE_CANDY', 12), ('SUPER_POTION', 10), ('REVIVE', 3), ('POKE_BALL', 10), ('REPEL', 5))) + '\theal_party\n\tnpc_msg %d\n' % s.m(t) + FIM)
        return s.novo('\tsimple_npc_msg %d\n\tend\n' % s.m(t))
    def da(s, item, flag, antes, depois, cheio='Tens a mochila cheia! Volta quando tiveres espaço.', treinadores=(), falta=None, n=1):
        a, b, c = s.m(antes), s.m(depois), s.m(cheio); f = s.m(falta) if treinadores else 0
        return s.novo('\tplay_se SEQ_SE_DP_SELECT\n\tlockall\n\tfaceplayer\n\tgoto_if_set %s, @ja\n' % flag + ''.join('\tgoto_if_not_defeated %d, @falta\n' % t for t in treinadores)
            + '\tnpc_msg %d\n\tgoto_if_no_item_space %s, %d, @cheio\n\tcallstd std_give_item_verbose\n\tsetflag %s\n@ja:\n\tnpc_msg %d\n' % (a, item, n, flag, b) + FIM + '@cheio:\n\tnpc_msg %d\n' % c + FIM + ('@falta:\n\tnpc_msg %d\n' % f + FIM if treinadores else ''))
    def cura(s, pergunta, depois, nao):
        a, b, c = s.m(fala(pergunta, '') + SN), s.m(depois), s.m(nao)
        return s.novo('\tplay_se SEQ_SE_DP_SELECT\n\tlockall\n\tfaceplayer\n\tnpc_msg %d\n\ttouchscreen_menu_hide\n\tgetmenuchoice VAR_SPECIAL_RESULT\n\ttouchscreen_menu_show\n\tcompare VAR_SPECIAL_RESULT, 0\n\tgoto_if_ne @nao\n\tclosemsg\n\tfade_screen 6, 1, 0, RGB_BLACK\n\twait_fade\n\tplay_fanfare SEQ_ME_ASA\n\twait_fanfare\n\theal_party\n\tfade_screen 6, 1, 1, RGB_BLACK\n\twait_fade\n\tnpc_msg %d\n' % (a, b) + FIM + '@nao:\n\tnpc_msg %d\n' % c + FIM)
    def troca(s, num, flag, pergunta, feita, outro, nao, depois):
        """troca de Pokemon com uma personagem. num: troca do jogo (arquivo a/1/1/2: a 2 da um Voltorb por um Krabby)."""
        a, b, c, d, e = s.m(fala(pergunta, '') + SN), s.m(feita), s.m(outro), s.m(nao), s.m(depois)
        return s.novo('\tplay_se SEQ_SE_DP_SELECT\n\tlockall\n\tfaceplayer\n\tgoto_if_set %s, @ja\n\tnpc_msg %d\n\ttouchscreen_menu_hide\n\tgetmenuchoice VAR_SPECIAL_RESULT\n\ttouchscreen_menu_show\n\tcompare VAR_SPECIAL_RESULT, 0\n\tgoto_if_ne @nao\n\tclosemsg\n\tfade_screen 6, 1, 0, RGB_BLACK\n\twait_fade\n\tscrcmd_566\n\tget_party_selection VAR_SPECIAL_RESULT\n\trestore_overworld\n\tfade_screen 6, 1, 1, RGB_BLACK\n\twait_fade\n\tcompare VAR_SPECIAL_RESULT, 255\n\tgoto_if_eq @nao\n\tload_npc_trade %d\n\tcopyvar VAR_SPECIAL_x8004, VAR_SPECIAL_RESULT\n\tget_partymon_species VAR_SPECIAL_x8004, VAR_SPECIAL_x8005\n\tnpc_trade_get_req_species VAR_SPECIAL_RESULT\n\tcompare VAR_SPECIAL_x8005, VAR_SPECIAL_RESULT\n\tgoto_if_ne @outro\n\tnpc_trade_exec VAR_SPECIAL_x8004\n\tnpc_trade_end\n\tsetflag %s\n\tnpc_msg %d\n' % (flag, a, num, flag, b) + FIM + '@outro:\n\tnpc_trade_end\n\tnpc_msg %d\n' % c + FIM + '@nao:\n\tnpc_msg %d\n' % d + FIM + '@ja:\n\tnpc_msg %d\n' % e + FIM)
    def cabecada(s, pergunta, especie, nivel, em, noite, fora='Ninguém caiu desta vez.|Só umas folhas.', hora=None):
        """arvore a que se da uma cabecada: uma vez em cada 'em' cai um Pokemon. noite: True so de noite, False so de dia, None sempre."""
        a, b, c = s.m(fala(pergunta, '') + SN), s.m(fora), s.m(hora or fora); ve = '' if noite is None else '\tGetHour VAR_SPECIAL_x8000\n' + ('\tcompare VAR_SPECIAL_x8000, 20\n\tgoto_if_ge @horas\n\tcompare VAR_SPECIAL_x8000, 4\n\tgoto_if_lt @horas\n\tgoto @cedo\n@horas:\n' if noite else '\tcompare VAR_SPECIAL_x8000, 20\n\tgoto_if_ge @cedo\n\tcompare VAR_SPECIAL_x8000, 4\n\tgoto_if_lt @cedo\n')
        return s.novo('\tplay_se SEQ_SE_DP_SELECT\n\tlockall\n\tnpc_msg %d\n\ttouchscreen_menu_hide\n\tgetmenuchoice VAR_SPECIAL_RESULT\n\ttouchscreen_menu_show\n\tcompare VAR_SPECIAL_RESULT, 0\n\tgoto_if_ne @nao\n\tclosemsg\n\tplay_se SEQ_SE_GS_KI_UGOKU\n\twait 30, VAR_SPECIAL_RESULT\n' % a + ve + '\trandom VAR_SPECIAL_RESULT, %d\n\tcompare VAR_SPECIAL_RESULT, 0\n\tgoto_if_ne @nada\n\tplay_cry SPECIES_%s, 0\n\twait_cry\n\twild_battle SPECIES_%s, %d, 0\n\tcheck_battle_won VAR_SPECIAL_RESULT\n\tcompare VAR_SPECIAL_RESULT, 0\n\tgoto_if_eq @perdeu\n\treleaseall\n\tend\n@perdeu:\n\twhite_out\n\treleaseall\n\tend\n@nao:\n\tclosemsg\n\treleaseall\n\tend\n@nada:\n\tnpc_msg %d\n' % (em, especie, especie, nivel, b) + FIM + '@cedo:\n\tnpc_msg %d\n' % c + FIM)
    def gravar(s):
        cab = open(S_ + 'scr_seq_00230_rota3.s', encoding='utf-8').read().split('// Rota 3')[0]
        t = cab + '// %s (ficheiro %d; textos: arquivo %d). Feito por mapa/guiao.py: nao mexer a mao.\n.data\n\n' % (s.titulo, s.num, s.texto) + ''.join('scrdef scr_%s_%d\n' % (s.nome, i + 1) for i in range(s.n)) + 'scrdef_end\n\n.macro placa_%s msg\n\tscrcmd_055 2, 0\n\tscrcmd_057 3\n\tscrcmd_058\n\ttrainer_tips \\msg, VAR_SPECIAL_RESULT\n\tcallstd std_signpost\n\tend\n.endm\n\n' % s.nome + ''.join(s.corpo) + '\t.balign 4\n'
        for d in (S_, HG + 'scr_seq/'): open(d + 'scr_seq_%05d_%s.s' % (s.num, s.nome), 'w', encoding='utf-8').write(t)
        open(HG + 'text/custom/%d.txt' % s.texto, 'w', encoding='utf-8', newline='').write('\r\n'.join(s.msgs) + '\r\n')
        for x in s.msgs:
            for p in re.split(r'\\[nrf]', x.replace(SN, '')):
                if len(re.sub(r'\{[^}]*\}', '', p)) > 38: print('LINHA COMPRIDA', s.nome, len(p), p)
# ---------- treinadores e selvagens (data/Trainers.c e data/Encounters.c do hg-engine) ----------
TELEFONE = {8, 57, 27, 4, 61, 17, 30, 20, 178, 397, 131, 66, 78, 7, 257, 35, 256, 254, 259, 261, 253, 21, 258, 255, 31, 33, 32, 211, 102, 113, 114, 137, 145, 151, 182, 414, 65, 24, 400, 44, 123, 402, 124, 184, 64, 388, 401, 140, 48, 59, 558, 559, 358, 561, 565, 567, 382, 331, 569, 313, 574, 579} - {8, 57, 27, 4, 61, 17, 30, 20, 21, 31, 32, 33, 35, 7}      # numeros do livro de telefones (tel/pmtel_book.dat): depois de vencidos pedem o contacto, em ingles. Os mestres de ginasio ficam de fora
def treinadores(T):
    mau = TELEFONE & set(T)
    if mau: print('TREINADOR COM TELEFONE', mau)
    """T: {id: (nome, classe, [(especie, nivel[, ataques])], intro, perde, depois)}. Falas: | separa paragrafos."""
    p = HG + 'Trainers.c'; s = open(p, encoding='utf-8').read(); esc = lambda t, f: (fala(t, '') + f).replace('\\', '\\\\')
    for k, (nome, classe, eq, a, b, c, *extra) in T.items():
        if os.environ.get('FRACO'): eq = [('RATTATA', 2)]
        if os.environ.get('FORTE'): eq = [('GYARADOS', 100)]                     # para provar onde se acorda depois de perder
        i = s.index('\n    [%d] = {' % k); j = s.index('\n    },\n', i) + 8; golpes = any(len(q) > 2 for q in eq)
        mon = ''.join('            {\n                .ivs = %d,\n                .abilitySlot = TRAINER_POKEMON_ABILITY_1,\n                .level = %d,\n                .species = SPECIES_%s,\n%s                .ballSeal = 0,\n            },\n' % (100 if golpes else 20, q[1], q[0], '                .moves = { %s },\n' % ', '.join('MOVE_' + x for x in (list(q[2]) + ['NONE'] * 4)[:4]) if golpes else '') for q in eq)
        txt = ''.join('            {\n                .type = TRMSG_%s,\n                .text = "%s",\n            },\n' % q for q in (('INTRO', esc(a, '\\r')), ('LOSE', esc(b, '\\n')), ('AFTER', esc(c, '\\n'))))
        s = s[:i] + '\n    [%d] = {\n        .name = "%s",\n        .data = {\n            .trainerType = TRAINER_DATA_TYPE_%s,\n            .trainerClass = TRAINERCLASS_%s,\n            .items = { %s },\n            .aiFlags = F_PRIORITIZE_SUPER_EFFECTIVE%s,\n            .battleType = SINGLE_BATTLE,\n        },\n        .party = {\n' % (k, nome, 'MOVES' if golpes else 'NOTHING', classe, ', '.join((list(extra[0]) if extra else []) + ['ITEM_NONE'] * (4 - len(extra[0] if extra else []))), ' | F_EVALUATE_ATTACKS | F_EXPERT_ATTACKS' if golpes else '') + mon + '        },\n        .text = {\n' + txt + '        },\n    },\n' + s[j:]
    open(p, 'w', encoding='utf-8').write(s)
def selvagens(chave, niveis, manha, dia, noite, surf=None, velha=None, boa=None, super_=None, taxa=None):
    """tabela de encontros ENCDATA_...: 12 niveis e 12 especies por hora do dia; pesca e surf: 5 trios (min, max, especie)."""
    p = HG + 'Encounters.c'; e = open(p, encoding='utf-8').read(); i = e.index('    [%s] = {' % chave); j = e.index('\n    },\n', i); b = [e[i:j]]
    lista = lambda nome, l: b.__setitem__(0, re.sub(r'(\.%s = \{\n)(?:\s+SPECIES_\w+,\n)+' % nome, lambda m: m.group(1) + ''.join('                SPECIES_%s,\n' % x for x in l), b[0]))
    b[0] = re.sub(r'\.levels = \{\n[^}]*\}', '.levels = {\n                %s\n            }' % ', '.join(map(str, niveis)), b[0])
    for n, l in (('speciesMorning', manha), ('speciesDay', dia), ('speciesNight', noite)): assert len(l) == 12, (chave, n); lista(n, l)
    for r, v, l in (('Surf', 15, surf), ('OldRod', 35, velha), ('GoodRod', 50, boa), ('SuperRod', 75, super_)):
        if l is None: continue
        assert len(l) == 5; b[0] = re.sub(r'\.rate%s = \d+' % r, '.rate%s = %d' % (r, v), b[0]); nome = r[0].lower() + r[1:] + 'Slots'
        b[0], k = re.subn(r'(\.%s = \{\n)(?:\s+\{[^\n]*\},\n)+' % nome, lambda m: m.group(1) + ''.join('            { %d, %d, SPECIES_%s },\n' % x for x in l), b[0]); assert k, (chave, nome)
    if taxa is not None: b[0] = re.sub(r'\.rateWalk = \d+', '.rateWalk = %d' % taxa, b[0])
    open(p, 'w', encoding='utf-8').write(e[:i] + b[0] + e[j:])
def traduz(n, d):
    """troca mensagens (numeradas a partir de 1) de um arquivo original."""
    m = open(f'/home/claude/hg/portugal/texto/orig_{n}.txt', encoding='utf-8', newline='').read().split('\r\n'); m.pop()
    for k, t in d.items(): m[k - 1] = fala(t, m[k - 1])
    open(HG + 'text/custom/%d.txt' % n, 'w', encoding='utf-8', newline='').write('\r\n'.join(m) + '\r\n')
def nomes(d):
    """nomes das terras (arquivo 279): letreiro ao entrar e mapa."""
    f = HG + 'text/custom/279.txt'; m = open(f, encoding='utf-8', newline='').read()
    for a, b in d.items(): m = m.replace(a + '\r', b + '\r')
    open(f, 'w', encoding='utf-8', newline='').write(m)
def sem_gente(e, ids):
    """o mesmo ficheiro de eventos sem estas pessoas (pelo numero delas)."""
    import struct
    n = struct.unpack_from('<I', e, 0)[0]; p = 4 + 20 * n; m = struct.unpack_from('<I', e, p)[0]; g = [e[p + 4 + 32 * i:p + 36 + 32 * i] for i in range(m)]; f = [q for q in g if struct.unpack_from('<H', q, 0)[0] not in ids]
    return e[:p] + struct.pack('<I', len(f)) + b''.join(f) + e[p + 4 + 32 * m:]
def item(i, n, b, x, y, R1): return R1.pessoa(i, 87, n, x, y, 0, bandeira=b, mov=0)
