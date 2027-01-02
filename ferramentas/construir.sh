#!/bin/bash
# textos -> mapas -> make -> cores. uso: construir.sh saida.nds
set -e
cp -r /home/claude/poketuga/hg-engine-alteracoes/data/. /home/claude/hg/hg-engine/data/
( cd /home/claude/hg/hg-engine; python3 /home/claude/poketuga/pokemon/aplicar.py; python3 /home/claude/poketuga/pokemon/depois.py ) > /tmp/pokemon.log 2>&1 || { tail -5 /tmp/pokemon.log; exit 1; }      # Pokemon inventados (pacote do dono)
python3 /home/claude/hg/portugal/texto/aplicar_texto.py > /tmp/txt.log; python3 /home/claude/hg/portugal/texto/vila_texto.py; python3 /home/claude/hg/portugal/mapa/entre_guiao.py /home/claude/hg/ref /home/claude/hg/hg-engine/data/scr_seq/scr_seq_00842_entre.s; python3 /home/claude/hg/portugal/mapa/casa_guiao.py /home/claude/hg/ref /home/claude/hg/hg-engine/data/scr_seq/scr_seq_00845_casa.s; python3 /home/claude/hg/portugal/mapa/lab_guiao.py /home/claude/hg/ref /home/claude/hg/hg-engine/data/scr_seq/scr_seq_00843_lab.s; python3 /home/claude/hg/portugal/texto/rota1_texto.py; python3 /home/claude/hg/portugal/texto/rota2_texto.py; python3 /home/claude/hg/portugal/texto/braga_texto.py; python3 /home/claude/hg/portugal/texto/rota3_texto.py; python3 /home/claude/hg/portugal/texto/vreal_texto.py; python3 /home/claude/poketuga/ferramentas/vreal_dados.py
python3 /home/claude/hg/portugal/mapa/guim_jogo.py > /tmp/ger.log 2>&1 || { tail -5 /tmp/ger.log; exit 1; }
python3 /home/claude/hg/portugal/mapa/mapa_regiao.py >> /tmp/ger.log 2>&1 || { tail -5 /tmp/ger.log; exit 1; }
tail -3 /tmp/ger.log | cut -c1-300
cd /home/claude/hg/hg-engine; make -j2 > /tmp/make_g.log 2>&1 || { grep -i "error" /tmp/make_g.log | head; exit 1; }
python3 /home/claude/hg/portugal/mapa/entre_os_rios.py test.nds $1 > /dev/null
python3 /home/claude/dbg/portas.py $1 > /tmp/portas.log || { echo 'PORTAS TROCADAS'; grep MAU /tmp/portas.log; }
