# poe_flag.py SAV_ENTRADA SAV_SAIDA n ... : liga marcas de guiao (numero de flags.inc) nas duas copias da gravacao; -n desliga
import sys,struct; sys.path.insert(0,'/home/claude/dbg')
from poe_mapa import crc,blocos
d=bytearray(open(sys.argv[1],'rb').read())
for b,r in blocos(d):
    for n in map(int,sys.argv[3:]):
        i=b+0x12b4+abs(n)//8; d[i]=d[i]|1<<abs(n)%8 if n>0 else d[i]&~(1<<abs(n)%8)
    struct.pack_into('<H',d,r+14,crc(d[b:r]))
open(sys.argv[2],'wb').write(d)
