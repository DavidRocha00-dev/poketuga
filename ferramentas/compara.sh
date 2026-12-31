#!/bin/bash
# compara.sh ROM PASTA NOME : fotografa os edificios (Braga, Guimaraes, Rota 2, Rota 3)
cd /home/claude/hg/calcada; T=/home/claude/dbg/tenta.sh; export HORA_TZ=UTC-11; R=/tmp/$3.nds; cp $1 $R
timeout 200 $T /tmp/$3a.log /home/claude/dbg/b1.py $R /tmp/fim/gr/braga15.sav $2 74,78 64,82 62,53 53,52 41,71 31,71 34,31 83,19 84,82 34,82 41,82 16,53
timeout 160 $T /tmp/$3b.log /home/claude/dbg/f8.py $R /tmp/sv/guim.sav $2 guim,16,15 guim,12,17 guim,8,40 guim,17,43 guim,24,41 guim,12,57
timeout 90 $T /tmp/$3c.log /home/claude/dbg/f8.py $R /tmp/fim/gr/rota2b.sav $2 rota2,8,19 
timeout 130 $T /tmp/$3d.log /home/claude/dbg/r3.py $R /tmp/r3a.sav $2 72,9 60,10 23,26
echo FEITO $3
