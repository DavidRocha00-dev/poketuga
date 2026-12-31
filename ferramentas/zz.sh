#!/bin/bash
# zz.sh SLOT ROM SAV PASTA HORA(0-23) passos...   (hora do jogo pretendida)
cd /home/claude/hg/calcada; S=/tmp/$1.nds; [ "$2" -ef "$S" ] || cp "$2" $S; H=$(date -u +%H); H=$((10#$H)); D=$(( $5 - H )); [ $D -gt 12 ] && D=$((D-24)); [ $D -lt -11 ] && D=$((D+24)); [ $D -ge 0 ] && export HORA_TZ=UTC-$D || export HORA_TZ=UTC+$((-D))
P=$4; rm -rf $P; mkdir -p $P; SAV=$3; shift 5
/home/claude/dbg/tenta.sh $P/log /home/claude/dbg/zona.py $S "$SAV" $P "$@"; cat $P/log; ls $P/*.png >/dev/null 2>&1 && python3 /home/claude/dbg/fb.py $P $P/folha.png 4
