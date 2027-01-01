# gelo.py ROM SAV PASTA [guia] [treinadores] : ginasio da Guarda do principio ao fim (ROM com FRACO=1). Calcula o caminho no gelo a cada passo.
import sys; A=sys.argv; exec(open('/home/claude/dbg/gin5.py').read().split("R(j.ir(('aveiro',45,77)")[0])
import struct; sys.path.insert(0,'/home/claude/poketuga/mapa')
import genmapa as G
from collections import deque
mp=G.narc_ler(open('/home/claude/hg/hg-engine/base/root/a/0/6/5','rb').read()); DIR={'U':(0,-1),'D':(0,1),'L':(-1,0),'R':(1,0)}
def sala(m,w,h):
    b=mp[m]; q=struct.unpack_from('<4I',b,0); i=16+(4+struct.unpack_from('<H',b,18)[0] if struct.unpack_from('<H',b,16)[0]==0x1234 else 0); return lambda x,y: struct.unpack_from('<H',b,i+2*(32*y+x))[0] if 0<=x<w and 0<=y<h else 0x8000
def bfs(P,ini,fim,B0,FIX):
    t0=(ini,frozenset(B0)); vis={t0:None}; fi=deque([t0]); livre=lambda q,B: not (P(*q)&0x8000 and P(*q)!=0x8069) and q not in B and q not in FIX
    while fi:
        s=fi.popleft(); q,B=s
        if q==fim:
            c=[]
            while vis[s]: c.append((vis[s][0],s)); s=vis[s][1]
            return c[::-1]
        for k,(a,b) in DIR.items():
            p=q; n=(p[0]+a,p[1]+b)
            if n in B:
                m=n; r=(m[0]+a,m[1]+b)
                while livre(r,B-{n}) and P(*r)&0xff==0x20: m=r; r=(m[0]+a,m[1]+b)
                if m!=n: t=(q,(B-{n})|{m}); t in vis or (vis.__setitem__(t,(k,s)),fi.append(t))
                continue
            while livre(n,B):
                p=n
                if P(*p)&0xff!=0x20 or p==fim: break
                n=(p[0]+a,p[1]+b)
            if p!=q: t=(p,B); t in vis or (vis.__setitem__(t,(k,s)),fi.append(t))
def blocos(W=14,H=22):
    """posicao atual dos blocos de gelo (figura 406), lida da memoria do jogo."""
    r=j.ram(); o=set()
    for m in __import__('re').finditer(struct.pack('<I',406),r,):
        h=m.start()
        if h%4 or h+0x60>len(r): continue
        a=struct.unpack_from('<3I',r,h+0x3c); b=struct.unpack_from('<3I',r,h+0x54)
        if 0<a[0]<W and 0<a[2]<H and 0<b[0]<W and 0<b[2]<H and a[1]==0: o.add((b[0],b[2]))
    return frozenset(o)
def resolve(nome,P,fim,_,FIX):
    for _ in range(30):
        a=j.pos()
        if a==fim: return True
        B=blocos(); c=bfs(P,a,fim,B,FIX)
        if not c: R('sem caminho',nome,a,sorted(B)); return False
        d,(prox,Bn)=c[0]
        for t in range(4):
            j.tecla(d,12,6); j.espera(80)
            if not j.na_rua(): luta(nome+'_tr')
            if j.pos()!=a or blocos()!=B: break
        else: luta(nome+'_tr'); j.martela('B',8,40)   # treinador a falar
        R(nome,d,a,'->',j.pos(),'esperava',prox,'blocos',sorted(blocos())); f('_'+nome)
def fala(d,n,t):
    j.tecla(d,3,20); [(j.tecla('A',6,130),f('_'+t)) for _ in range(n)]; j.martela('B',8,40)
S1,S2,S3=sala(255,9,21),sala(335,13,17),sala(336,11,21)
R(j.ir(('guarda',41,58),max_parado=14),j.local()); j.tecla('U',40,330); R('dentro',j.pos()); f('_sala1')
if 'guia' in A: vai('v',4,17); fala('R',4,'guia'); vai('v',4,18); vai('h',3,18); fala('L',2,'placa')
resolve('s1',S1,(3,3),[(4,12),(4,8)],{(5,17),(2,17),(2,18),(6,17),(6,18)}); j.tecla('U',40,330); R('sala2',j.pos()); f('_sala2')
if 'treinadores' in A: resolve('s2a',S2,(2,13),[(5,10),(8,10)],{(2,12),(11,12)}); j.tecla('U',3,20); luta('jacinta' ); resolve('s2b',S2,(11,13),[(5,10),(8,10)],{(2,12),(11,12)}); j.tecla('U',3,20); luta('boarder')
resolve('s2',S2,(6,3),[(5,10),(8,10)],{(2,12),(11,12)}); j.tecla('U',40,330); R('sala3',j.pos()); f('_sala3')
resolve('s3',S3,(7,5),[(4,13),(6,13),(9,16)],{(7,4),(2,16),(9,12),(3,9)}); f('_mestra'); fala('U',5,'fala') if 'so' in A else None
j.tecla('U',3,20); luta('lider')
for k in range(8): j.tecla('A',6,130); f('_premio')
j.martela('B',8,40); fala('U',3,'depois')
