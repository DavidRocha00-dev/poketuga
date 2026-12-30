"""Monta o guiao 842 (Entre-os-Rios): guioes originais tirados do ROM de cada um + a nossa cena das saidas (entre_cena.s).
Antes: no hg-engine, python3 tools/source/dumptools/dump_event_scripts.py ROM --scripts-only --repo-root REF.   uso: entre_guiao.py REF saida.s"""
import sys, os
ref, saida = sys.argv[1:3]; e = open(ref + '/data/scr_seq/scr_seq_0842_T20.s').read(); novo = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'entre_cena.s')).read()
i = e.index('scr_seq_T20_002:\n'); j = e.rindex('\t.balign 4', 0, e.index('_09B8:', i)); e = e[:i] + novo + e[j:]
e = e.replace('scrdef scr_seq_T20_017\nscrdef_end', 'scrdef scr_seq_T20_017\nscrdef scr_eor_guarda_porto   // 19\nscrdef scr_eor_guarda_regua   // 20\nscrdef_end')
inc = open(ref + '/data/scr_seq/include/event_T20.inc').read(); e = e.replace('.include "data/scr_seq/include/event_T20.inc"', '\n'.join(l for l in inc.split('\n') if l.startswith('.equ')))
open(saida, 'w').write('// Entre-os-Rios (antiga New Bark, ficheiro 842): guioes originais, com a cena das saidas refeita.\n' + e)
