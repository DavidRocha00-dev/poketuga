#!/bin/bash
# Abre a gravacao de Guimaraes num ROM e corre comandos, de dia. uso: ver.sh rom prefixo cmd...
R=$1; P=$2; shift 2
cp $R /tmp/sv/t_guim.nds; rm -f /root/.config/desmume/t_guim.dsv
TZ=Etc/GMT+8 python3 play.py /tmp/sv/t_guim.nds --importar /tmp/sv/guim.sav --shot ${P}_fim wait:900 mash:A:6:60 mash:A:8:60 wait:300 achar:676:684:338:344 "$@" 2>&1 | grep "IR\|ACHAR\|POS"
