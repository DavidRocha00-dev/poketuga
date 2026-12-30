# ginasio de Braga do principio ao fim, guarda da Rota 3 com cracha e elevador. uso: gin rom sav pasta
import sys,shutil; sys.path.insert(0,'/home/claude/hg/calcada')
from jogador import *
rom,sav,V=sys.argv[1:4]; shutil.rmtree(V,ignore_errors=True); os.makedirs(V); V+='/'; R=lambda *a: print('>',*a,flush=True)
shutil.copy(sav,'/home/claude/melon_sys/'+os.path.basename(rom)[:-4]+'.sav')
j=Jogo(rom); j.espera(500); j.martela('A',7,158); j.espera(300); j.martela('B',10,34); R(j.achar(ordem='LRUD'),j.local())
j.ir(('braga',92,40)); j.tecla('R',4,20); j.tecla('A',6,120); j.foto(V+'a1.png'); j.tecla('A',6,120); j.foto(V+'a2.png',True)
for i in range(4): j.tecla('A',6,90)
j.espera(300); R('elevador',j.local()); j.foto(V+'a3_cima.png')
j.ir(('braga',90,19)); j.tecla('U',4,20); j.tecla('A',6,150); j.foto(V+'a4.png')
for i in range(4): j.tecla('A',6,90)
j.espera(300); R('descer',j.local()); j.foto(V+'a5_baixo.png')
from rota2_jogo import ler
col={}
for k,i in enumerate((316,374)):
    p,_=ler(GJ.E.mapas[i])
    for y in range(32):
        for x in range(32): col[(x,y+32*k)]=struct.unpack_from('<H',p,2*(y*32+x))[0]
ev=GJ.BR.eventos()[131]; n=struct.unpack_from('<I',ev,0)[0]; q=4+20*n; m=struct.unpack_from('<I',ev,q)[0]; gente=set(struct.unpack_from('<HH',ev,q+4+32*i+24) for i in range(m))
def andar(b,dest=None):
    par=0
    while True:
        a=j.pos()
        if a==b: return True
        ant={a:None}; f=deque([a])
        while f:
            p=f.popleft()
            for d in ((0,-1),(1,0),(-1,0),(0,1)):
                q=(p[0]+d[0],p[1]+d[1])
                if q not in ant and col.get(q,0x8000)&0x8000==0 and q[0]<15 and q not in gente: ant[q]=p; f.append(q)
        if b not in ant: R('sem caminho',a,b); return False
        c=b
        while ant[c]!=a: c=ant[c]
        k={(0,-1):'U',(0,1):'D',(-1,0):'L',(1,0):'R'}[(c[0]-a[0],c[1]-a[1])]; j.tecla(k,10,8); j.espera(4)
        if j.pos()==a:
            par+=1; j.espera(30)
            if not j.na_rua() or par>4: r=j.vencer(V+f'c{a[1]}'); R('combate em',a,r); gente.add(c); par=0
            if par>12: return False
        else: par=0
j.ir(('braga',34,31)); j.tecla('U',40,330); R('dentro',j.pos()); j.foto(V+'b1.png')
R(andar((8,43))); j.tecla('R',4,20); j.tecla('A',6,150); j.foto(V+'b2_guia.png'); j.martela('B',12,40)
R(andar((11,17))); j.espera(60); R('Violeta',j.vencer(V+'b3')); j.foto(V+'b4.png')
R(andar((13,36))); j.espera(60); R('Rosa',j.vencer(V+'b5')); 
R(andar((7,4))); j.foto(V+'b6_lider.png'); j.tecla('U',4,20); j.tecla('A',6,150); j.foto(V+'b7.png'); R('Hortensia',j.vencer(V+'b8'))
for i in range(16): j.foto(V+f'c{i:02d}.png'); j.tecla('A',6,150)
j.martela('B',10,40); R(j.pos()); j.tecla('A',6,150); j.foto(V+'d_depois.png'); j.martela('B',10,40)
R(andar((7,45))); j.atravessar('D'); R('fora',j.local()); j.ir(('braga',92,52)); j.tecla('R',4,20); j.tecla('A',6,150); j.foto(V+'e_guarda.png')
