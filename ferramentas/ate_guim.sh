#!/bin/bash
# Do arranque ate Guimaraes (rua de Santa Maria, a porta do castelo). uso: ate_guim.sh rom prefixo
R=$1; P=$2
./ate_inicial.sh $R $P
python3 play.py $R --load ${P}_fora2.dst --save ${P}_norte.dst --shot ${P}_9 wait:30 hold:U:36 wait:10 hold:L:244 wait:10 hold:U:164 wait:10 hold:R:116 wait:10 hold:U:132 wait:10 hold:L:68 wait:30 hold:U:60 wait:30 mash:B:40:30 wait:200 mash:B:20:30 wait:100 >> ${P}.log 2>&1
python3 play.py $R --load ${P}_norte.dst --save ${P}_er.dst --shot ${P}_10 wait:30 hold:R:40 wait:10 hold:D:100 wait:30 >> ${P}.log 2>&1
python3 play.py $R --load ${P}_norte.dst --save ${P}_rota.dst --shot ${P}_11 wait:30 hold:L:60 wait:10 hold:U:100 wait:30 hold:U:120 wait:20 hold:L:160 wait:20 hold:U:200 wait:20 >> ${P}.log 2>&1
python3 play.py $R --load ${P}_rota.dst --save ${P}_entrada.dst --shot ${P}_12 wait:30 hold:U:300 wait:60 >> ${P}.log 2>&1
python3 play.py $R --load ${P}_entrada.dst --save ${P}_castelo.dst --shot ${P}_13 wait:30 hold:U:900 wait:30 >> ${P}.log 2>&1
grep -ci undefined ${P}.log; true
