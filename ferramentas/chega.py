# chega.py zona x,y : o que nao se alcanca a pe a partir de (x, y): objetos, gente, placas e portas
import sys; z,PP=sys.argv[1],[tuple(map(int,q.split(','))) for q in sys.argv[2:]]; sys.path[:0]=['/home/claude/hg/calcada']; A=sys.argv[:]; sys.argv=['x']
import os,struct; os.environ.setdefault('HORA_TZ','UTC')
import jogador as J
md,Z=next((m,q) for m in J.GJ.ato1.MODULOS for q in m.ZONAS if q.nome==z); P=lambda x,y: Z.perm[y+32][x+32] if 0<=x<Z.W and 0<=y<Z.H else 0x8000
bg,ob,wp=[],[],[]; EVS=md.eventos()
for c in sorted({Z.CAB,*getattr(Z,'CABS',{}).values()}):
    e=EVS[md.EV[c]]; n=struct.unpack_from('<I',e,0)[0]; bg+=[struct.unpack_from('<H2xii',e,4+20*i) for i in range(n)]; o=4+20*n; n=struct.unpack_from('<I',e,o)[0]; ob+=[struct.unpack_from('<16H',e,o+4+32*i) for i in range(n)]; o+=4+32*n; n=struct.unpack_from('<I',e,o)[0]; wp+=[struct.unpack_from('<4H',e,o+4+12*i) for i in range(n)]
L=lambda x,y:(x-Z.GX,y-Z.GY); gente={L(q[12],q[13]) for q in ob}; ok=lambda q: not P(*q)&0x8000 and P(*q)!=0x15 and q not in gente
vis=set(PP); f=list(PP)
while f:
    x,y=f.pop()
    for q in ((x+1,y),(x-1,y),(x,y+1),(x,y-1)):
        if q not in vis and ok(q): vis.add(q); f.append(q)
perto=lambda q: q in vis or any(r in vis for r in ((q[0]+1,q[1]),(q[0]-1,q[1]),(q[0],q[1]+1),(q[0],q[1]-1)))
for t,l in (('objeto/pessoa',[(q[0],q[5],L(q[12],q[13])) for q in ob]),('placa',[(q[0],L(q[1],q[2])) for q in bg]),('porta',[(q[2],L(q[0],q[1])) for q in wp])):
    for q in l:
        if not perto(q[-1]): print(z,'NAO SE ALCANCA',t,q)
livres=[(x,y) for y in range(Z.H) for x in range(Z.W) if ok((x,y)) and (x,y) not in vis]; print(z,'alcancados',len(vis),'livres sem acesso',len(livres),livres[:60])
