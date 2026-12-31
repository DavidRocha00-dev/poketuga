# poe_marcas.py SAV n.. : liga as marcas de "terra visitada" n (0-37) nas duas copias da gravacao e refaz a soma
import sys,struct; sys.path.insert(0,'/home/claude/dbg')
from poe_mapa import crc,blocos
f=sys.argv[1]; d=bytearray(open(f,'rb').read()); L=blocos(d); assert L
for b,r in L:
    assert crc(d[b:r])==struct.unpack_from('<H',d,r+14)[0]
    for n in map(int,sys.argv[2:]): d[b+0x13ea+n//8]|=1<<n%8
    struct.pack_into('<H',d,r+14,crc(d[b:r]))
open(f,'wb').write(d)
