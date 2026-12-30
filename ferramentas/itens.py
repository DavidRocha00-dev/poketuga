import sys; sys.argv=['x','999']
exec(open('/home/claude/dbg/evw.py').read().split("if __name__")[0])
gs=G.narc_ler(open(E.RAIZ+'0/1/2','rb').read())[141]
off=[]; q=0
while struct.unpack_from('<H',gs,q)[0]!=0xFD13: off.append(q+4+struct.unpack_from('<i',gs,q)[0]); q+=4
import re
nomes={}
for l in open('/home/claude/hg/hg-engine/include/constants/item.h'):
    m=re.match(r'#define (ITEM_\w+)\s+(\d+)\s*$',l)
    if m: nomes.setdefault(int(m[2]),m[1])
r={}
for i,e in enumerate(ev):
    try: d=evs(e)
    except Exception: continue
    for p in d['gente']:
        if p[1]==87 and 7000<=p[5]<7400:
            it=struct.unpack_from('<4H',gs,off[p[5]-7000]); r[p[5]]=(p[4],i,nomes.get(it[2],it))
for k in sorted(r): print(k,*r[k],end=' | ')
