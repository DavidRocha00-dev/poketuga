# que chao aberto, personagens e objetos se alcancam a pe nas duas rotas
import sys; sys.path.insert(0,'/home/claude/hg/calcada'); sys.argv=['x']
from jogador import *
import struct
def corre(m,ini,saltos,k):
    ox,oy=ORIGEM[m]; W,H=TAM[m]; f=deque([ini]); v={ini}
    while f:
        p=f.popleft()
        for q in [(p[0]+1,p[1]),(p[0]-1,p[1]),(p[0],p[1]+1),(p[0],p[1]-1)]+([saltos[p]] if p in saltos else []):
            a=MUNDO.get((ox+q[0],oy+q[1]),0x8000)
            if a==0x803b and q[1]==p[1]+1: q=(q[0],q[1]+1); a=MUNDO.get((ox+q[0],oy+q[1]),0x8000)
            if 0<=q[0]<W and 0<=q[1]<H and q not in v and a in (0,2): v.add(q); f.append(q)
    ab=[(x,y) for y in range(H) for x in range(W) if MUNDO[(ox+x,oy+y)] in (0,2) and (x,y) not in v]
    ev=(GJ.R1.eventos(GJ.ROTA_PLACAS) if m=='rota' else GJ.R2.eventos())[k]; n=struct.unpack_from('<I',ev,0)[0]; q=4+20*n; g=struct.unpack_from('<I',ev,q)[0]
    P=[struct.unpack_from('<HH',ev,q+4+32*i+24) for i in range(g)]
    print(m,'alcancados',len(v),'abertos sem acesso',ab[:40]); print('  gente/objetos sem acesso',[(x-ox,y-oy) for x,y in P if not any((x-ox+a,y-oy+b) in v for a,b in ((0,0),(1,0),(-1,0),(0,1),(0,-1)))])
corre('rota2',(62,53),{**{(54+i,49):(54+i,38) for i in (0,1)}},31)
corre('rota',(24,107),{},30)
