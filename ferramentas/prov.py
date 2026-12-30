# provas de Braga: placas e frases; cura no Centro; lider a serio; regresso depois de perder. uso: prov rom sav pasta
import sys,shutil; sys.path.insert(0,'/home/claude/hg/calcada')
from jogador import *
rom,sav,V=sys.argv[1:4]; shutil.rmtree(V,ignore_errors=True); os.makedirs(V); V+='/'; R=lambda *a: print('>',*a,flush=True)
shutil.copy(sav,'/home/claude/melon_sys/'+os.path.basename(rom)[:-4]+'.sav')
j=Jogo(rom); j.espera(500); j.martela('A',7,158); j.espera(300); j.martela('B',10,34); R(j.achar(ordem='LRUD'),j.local())
def le(x,y,k,n,q=1):
    ok=j.ir(('braga',x,y),max_parado=8); j.tecla(k,4,20); j.tecla('A',6,150); j.foto(V+f'p_{n}.png'); 
    for i in range(1,q): j.tecla('A',6,130); j.foto(V+f'p_{n}{i}.png')
    j.martela('B',8,40); R(n,ok)
for x,y,k,n,q in ((72,92,'U','cidade',1),(84,81,'U','palacio',2),(91,78,'U','idolo',2),(64,81,'U','teatro',1),(26,72,'U','x',1),(31,70,'U','se',2),(3,76,'U','viana',1),(13,62,'U','arco',2),(19,55,'U','souto',1),(38,34,'U','ginasio',1),(53,51,'U','torre',2),(69,52,'U','arcada',2),(69,58,'U','chafariz',1),(92,55,'U','rota3',1),(87,39,'U','bomjesus',1),(88,30,'U','fonte',2),(83,19,'U','igreja',2),(48,63,'U','paco',2),(53,63,'R','livros',2),(2,77,'U','ag_viana',2),(92,52,'R','ag_rota3',3)): le(x,y,k,n,q)
# centro
j.ir(('braga',81,70)); j.tecla('U',40,330); [j.tecla('U',14,8) for _ in range(9)]; j.foto(V+'q1.png'); j.tecla('A',6,150); j.foto(V+'q2.png')
for i in range(16): j.tecla('A',6,90)
j.martela('B',10,40); j.foto(V+'q3.png'); R('centro',j.pos()); 
for i in range(12): j.tecla('D',14,8)
j.espera(200); R('fora',j.local())
from rota2_jogo import ler
col={}
for k,i in enumerate((316,374)):
    p,_=ler(GJ.E.mapas[i])
    for y in range(32):
        for x in range(32): col[(x,y+32*k)]=struct.unpack_from('<H',p,2*(y*32+x))[0]
gente={(10,17),(13,34),(9,43),(7,3)}
def andar(b):
    for _ in range(400):
        a=j.pos()
        if a==b: return True
        ant={a:None}; f=deque([a])
        while f:
            p=f.popleft()
            for d in ((0,-1),(1,0),(-1,0),(0,1)):
                q=(p[0]+d[0],p[1]+d[1])
                if q not in ant and col.get(q,0x8000)&0x8000==0 and q[0]<15 and q not in gente: ant[q]=p; f.append(q)
        if b not in ant: return False
        c=b
        while ant[c]!=a: c=ant[c]
        j.tecla({(0,-1):'U',(0,1):'D',(-1,0):'L',(1,0):'R'}[(c[0]-a[0],c[1]-a[1])],10,8); j.espera(4)
    return False
j.ir(('braga',34,31)); j.tecla('U',40,330); R('lider',andar((7,4))); j.tecla('U',4,20)
for i in range(9): j.tecla('A',6,110)
j.espera(500); j.foto(V+'r0.png',True)
for i in range(40):
    j.toca(128,90); j.espera(40); j.toca(64,50); j.martela('A',4,60)
    if i%4==0: j.foto(V+f'r{i:02d}.png')
    if j.na_rua(): break
j.martela('B',20,60); j.espera(300); j.foto(V+'s_regresso.png'); R('depois',j.pos()); 
