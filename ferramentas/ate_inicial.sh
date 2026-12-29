#!/bin/bash
# Joga desde o arranque ate sair do laboratorio com o inicial (Rebentim). uso: ate_inicial.sh rom prefixo
R=$1; P=$2
python3 play.py $R --save ${P}_casa.dst --shot ${P}_1 \
 wait:900 mash:A:10:30 mash:A:6:30 touch:140:156 wait:60 mash:A:40:30 mash:A:120:30 \
 wait:60 hold:L:52 wait:20 hold:U:30 wait:90 mash:A:25:30 mash:A:25:30 \
 hold:L:40 wait:120 mash:A:30:30 mash:A:30:30 mash:A:20:30 > ${P}.log 2>&1
python3 play.py $R --load ${P}_casa.dst --save ${P}_livre.dst --shot ${P}_2 hold:D:130 wait:150 mash:A:12:30 wait:400 mash:A:6:30 wait:120 >> ${P}.log 2>&1
python3 play.py $R --load ${P}_livre.dst --save ${P}_lab0.dst --shot ${P}_3 wait:30 hold:D:36 wait:10 hold:R:100 wait:10 hold:D:164 wait:10 hold:R:244 wait:10 hold:U:30 wait:220 hold:U:200 wait:60 mash:A:45:30 >> ${P}.log 2>&1
python3 play.py $R --load ${P}_lab0.dst --save ${P}_lab1.dst --shot ${P}_4 mash:A:45:30 mash:A:30:30 hold:R:72 wait:10 hold:U:40 wait:10 A:200 A:120 A:120 >> ${P}.log 2>&1
python3 play.py $R --load ${P}_lab1.dst --save ${P}_lab2.dst --shot ${P}_5 hold:L:20 wait:10 hold:U:12 wait:10 A:240 A:150 A:150 wait:60 >> ${P}.log 2>&1
python3 play.py $R --load ${P}_lab2.dst --save ${P}_lab3.dst --shot ${P}_6 touch:128:100 wait:120 A:150 mash:B:20:30 mash:B:40:30 mash:B:40:30 wait:60 >> ${P}.log 2>&1
python3 play.py $R --load ${P}_lab3.dst --save ${P}_fora.dst --shot ${P}_7 hold:D:200 wait:30 mash:B:25:30 hold:D:120 wait:200 mash:B:20:30 wait:60 >> ${P}.log 2>&1
python3 play.py $R --load ${P}_fora.dst --save ${P}_fora2.dst --shot ${P}_8 wait:30 hold:D:100 wait:220 mash:B:15:40 mash:B:25:40 wait:200 mash:B:10:40 wait:60 >> ${P}.log 2>&1
grep -ci undefined ${P}.log; true
