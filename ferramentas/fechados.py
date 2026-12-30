# fechados.py rom estado mapa pasta: quadrados fechados, encostados a zona onde se anda, que no ecra parecem so chao
import sys; sys.path.insert(0,'/home/claude/hg/calcada')
from jogador import *
from collections import Counter
import json,os
rom,est,mapa,pas=sys.argv[1:5]; os.makedirs(pas,exist_ok=True)
j=Jogo(rom,est,registo=False); j.martela('B',10,34); j.achar(ordem='LRUD')
ox,oy=ORIGEM[mapa]; H={'entre':32,'rota':128,'guim':64}[mapa]
# zona alcancavel
a=j.pos(); vis={a}; f=deque([a])
while f:
    p=f.popleft()
    for dx,dy in ((0,-1),(0,1),(-1,0),(1,0)):
        q=(p[0]+dx,p[1]+dy)
        if q not in vis and livre(q): vis.add(q); f.append(q)
alvo={(x+dx,y+dy) for x,y in vis for dx,dy in ((0,-1),(0,1),(-1,0),(1,0)) if ox<=x+dx<ox+64 and oy<=y+dy<oy+H and (x+dx,y+dy) not in vis and (x+dx,y+dy) not in GENTE}
falta=set(alvo); print('> alvo',len(alvo),flush=True)
def ret(dx,dy):
    s=1+dy*.045; cx=128+dx*16*s; cy=104+dy*15.2*(1+dy*.02); return (int(cx-7),int(cy-6),int(cx+7),int(cy+6))
base=Counter(); obs=[]
import time; t0=time.time()
while falta and time.time()-t0<float(sys.argv[5]):
    # melhor paragem: a que ve mais alvos numa janela, por distancia
    a=j.pos(); best=None
    for p in vis:
        if p[1]<oy or p[1]>=oy+H or MUNDO.get(p)!=0: continue
        n=sum((p[0]+dx,p[1]+dy) in falta for dx in range(-5,6) for dy in range(-3,3))
        if n:
            d=abs(p[0]-a[0])+abs(p[1]-a[1]); v=n/(6+d)
            if best is None or v>best[0]: best=(v,p)
    if not best: break
    p=best[1]; j.ir((mapa,p[0]-ox,p[1]-oy),max_parado=10); q=j.pos(); j.espera(16); im=j.ecra().crop((0,0,256,192))
    if q!=p:
        for dx in range(-5,6):
            for dy in range(-3,3): falta.discard((p[0]+dx,p[1]+dy))
        vis.discard(p); continue
    nome=f'{q[0]-ox}_{q[1]-oy}'; im.save(f'{pas}/{nome}.png')
    for dx in range(-5,6):
        for dy in range(-3,3):
            t=(q[0]+dx,q[1]+dy); r=ret(dx,dy)
            px=Counter((a>>3,b>>3,c>>3) for a,b,c in im.crop(r).getdata())
            if t in vis and MUNDO.get(t)==0 and max(abs(dx),abs(dy))>=2: base.update(px)
            if t in falta: obs.append((t,nome,r,dict(px))); falta.discard(t)
n=sum(base.values()); G={c for c,k in base.items() if k>n*.004}
res=[]
for t,nome,r,px in obs:
    k=sum(v for c,v in px.items() if c in G)/sum(px.values())
    if k>=.8: res.append((t[0]-ox,t[1]-oy,round(k,2),MUNDO.get(t),nome,r))
res.sort(key=lambda z:(z[1],z[0])); json.dump(res,open(pas+'/res.json','w')); print('> vistos',len(obs),'por ver',len(falta),'suspeitos',len(res)); [print('>',*z[:5]) for z in res]
