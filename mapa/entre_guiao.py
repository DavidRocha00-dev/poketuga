"""Monta o guiao 842 (Entre-os-Rios): guioes originais tirados do ROM de cada um + a nossa cena das saidas (entre_cena.s).
Antes: no hg-engine, python3 tools/source/dumptools/dump_event_scripts.py ROM --scripts-only --repo-root REF.   uso: entre_guiao.py REF saida.s"""
import sys, os
ref, saida = sys.argv[1:3]; e = open(ref + '/data/scr_seq/scr_seq_0842_T20.s').read(); novo = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'entre_cena.s')).read()
i = e.index('scr_seq_T20_002:\n'); j = e.rindex('\t.balign 4', 0, e.index('_09B8:', i)); e = e[:i] + novo + e[j:]
e = e.replace('scrdef scr_seq_T20_017\nscrdef_end', 'scrdef scr_seq_T20_017\nscrdef scr_eor_guarda_porto   // 19\nscrdef scr_eor_guarda_regua   // 20\nscrdef scr_eor_capela\nscrdef scr_eor_chafariz\nscrdef scr_eor_cais\nscrdef_end')
casa, lab = [open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'entre_cena_%s.s' % k)).read() for k in ('casa', 'lab')]
i = e.index('scr_seq_T20_003:\n'); j = e.rindex('\t.balign 4', 0, e.index('_0E08:', i)); e = e[:i] + casa + e[j:]
i = e.index('scr_seq_T20_008:\n'); j = e.rindex('\t.balign 4', 0, e.index('_0F84:', i)); e = e[:i] + lab + e[j:]
for a, b in (('obj_T20_var_1, 686, 0, 396, DIR_WEST', 'obj_T20_var_1, 710, 0, 406, DIR_WEST'), ('obj_T20_follower_mon_static_marill, 685, 0, 396, DIR_SOUTH', 'obj_T20_follower_mon_static_marill, 711, 0, 405, DIR_SOUTH')): assert e.count(a) == 1; e = e.replace(a, b)
inc = open(ref + '/data/scr_seq/include/event_T20.inc').read(); e = e.replace('.include "data/scr_seq/include/event_T20.inc"', '\n'.join(l for l in inc.split('\n') if l.startswith('.equ')))
open(saida, 'w').write('// Entre-os-Rios (antiga New Bark, ficheiro 842): guioes originais, com a cena das saidas refeita.\n' + e)
