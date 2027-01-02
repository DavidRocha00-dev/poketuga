"""Monta o guiao 845 (casa do jogador): o original tirado do ROM de cada um, mais a mae a dar o mapa da regiao e as sapatilhas de corrida.
Da-os na conversa do inicio do jogo; em gravacoes mais antigas da o que faltar quando se fala com ela.   uso: casa_guiao.py REF saida.s"""
import sys
ref, saida = sys.argv[1:3]; e = open(ref + '/data/scr_seq/scr_seq_0845_T20R0201.s').read()
def troca(a, b):
    global e
    assert e.count(a) == 1, (e.count(a), a); e = e.replace(a, b)
DAR = '\tnpc_msg 39\n\tgiveitem ITEM_TOWN_MAP, 1, VAR_SPECIAL_RESULT\n\tbuffer_players_name 0\n\tnpc_msg 40\n\tplay_fanfare SEQ_ME_KEYITEM\n\twait_fanfare\n\tnpc_msg 41\n'
BOTAS = '\tnpc_msg 43\n\tgive_running_shoes\n\tbuffer_players_name 0\n\tnpc_msg 44\n\tplay_fanfare SEQ_ME_KEYITEM\n\twait_fanfare\n\tnpc_msg 45\n'
troca('\tplay_fanfare SEQ_SE_PL_KIRAKIRA\n\twait_fanfare\n\tnpc_msg 5\n\tclosemsg\n', '\tplay_fanfare SEQ_SE_PL_KIRAKIRA\n\twait_fanfare\n\tnpc_msg 5\n' + DAR + BOTAS + '\tnpc_msg 42\n\tclosemsg\n')
troca('scr_seq_T20R0201_001:\n', 'scr_seq_T20R0201_001:\n\tcheck_running_shoes VAR_SPECIAL_RESULT\n\tcompare VAR_SPECIAL_RESULT, 1\n\tgoto_if_eq casa_tem_tudo\n\tplay_se SEQ_SE_DP_SELECT\n\tlockall\n\tfaceplayer\n\thasitem ITEM_TOWN_MAP, 1, VAR_SPECIAL_RESULT\n\tcompare VAR_SPECIAL_RESULT, 0\n\tgoto_if_ne casa_tem_mapa\n' + DAR + 'casa_tem_mapa:\n' + BOTAS + '\twait_button\n\tclosemsg\n\treleaseall\n\tend\ncasa_tem_tudo:\n')
inc = open(ref + '/data/scr_seq/include/event_T20R0201.inc').read(); troca('.include "data/scr_seq/include/event_T20R0201.inc"', '\n'.join(l for l in inc.split('\n') if l.startswith('.equ')))
open(saida, 'w').write('// Casa do jogador (ficheiro 845): guiao original, com a mae a dar o mapa da regiao e as sapatilhas.\n' + e)
