#!/bin/bash
# Faz a gravacao "dentro de Guimaraes" para um ROM novo: importa a gravacao antiga, entra e sai do Centro (para o mapa carregar as personagens novas),
# grava no jogo e exporta .sav (cru) + estado .dst. uso: gravar_guim.sh rom pasta_saida nome
R=$1; O=$2; N=$3; mkdir -p "$O"
cp $R /tmp/sv/g_novo.nds; rm -f /root/.config/desmume/g_novo.dsv
TZ=Etc/GMT+12 python3 play.py /tmp/sv/g_novo.nds --importar /tmp/sv/guim.sav --save "$O/$N.dst" --shot "$O/gravar_fim" wait:900 mash:A:6:60 mash:A:8:60 wait:300 achar:676:684:338:344 \
  ir:679:340:yx hold:U:40 wait:220 hold:D:70 wait:220 pos ir:680:342:xy shot:"$O/g1" touch:123:75 wait:150 shot:"$O/g2" A:120 A:120 shot:"$O/g3" A:120 A:120 shot:"$O/g4" wait:1500 shot:"$O/g5" mash:B:4:60 wait:120 shot:"$O/g6" "exportar:$O/$N.sav*" 2>&1 | grep "POS\|ACHAR\|rror"
ls -la "$O" | grep -v png
