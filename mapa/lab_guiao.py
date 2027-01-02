"""Monta o guiao 843 (laboratorio do professor): o original tirado do ROM de cada um, mais a Pokedex, que o professor da logo a seguir ao inicial.
Em gravacoes mais antigas da-a quando se fala com ele.   uso: lab_guiao.py REF saida.s"""
import sys
ref, saida = sys.argv[1:3]; e = open(ref + '/data/scr_seq/scr_seq_0843_T20R0101.s').read(); M = 106      # primeira fala nova do arquivo 543 (ver MAIS em texto/vila_texto.py)
def troca(a, b):
    global e
    assert e.count(a) == 1, (e.count(a), a); e = e.replace(a, b)
DAR = '\tnpc_msg %d\n\tgive_pokedex\n\tsetflag FLAG_GOT_POKEDEX\n\tbuffer_players_name 0\n\tnpc_msg %d\n\tplay_fanfare SEQ_ME_KEYITEM\n\twait_fanfare\n\tscrcmd_573\n\tnpc_msg %d\n' % (M, M + 1, M + 2)
troca('\tnpc_msg 11\n\tclosemsg\n', '\tnpc_msg 11\n' + DAR + '\tclosemsg\n')
troca('_03BA:\n', '_03BA:\n\tgoto_if_unset FLAG_GOT_STARTER, lab_segue\n\tgoto_if_set FLAG_GOT_POKEDEX, lab_segue\n' + DAR + '\tclosemsg\n\treleaseall\n\tend\nlab_segue:\n')
inc = open(ref + '/data/scr_seq/include/event_T20R0101.inc').read(); troca('.include "data/scr_seq/include/event_T20R0101.inc"', '\n'.join(l for l in inc.split('\n') if l.startswith('.equ')))
open(saida, 'w').write('// Laboratorio (ficheiro 843): guiao original, com o professor a dar a Pokedex.\n' + e)
