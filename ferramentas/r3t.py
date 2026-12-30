# ginasio de Braga do principio ao fim, guarda da Rota 3 com cracha e elevador. uso: gin rom sav pasta
import sys,shutil; sys.path.insert(0,'/home/claude/hg/calcada')
from jogador import *
rom,sav,V=sys.argv[1:4]; shutil.rmtree(V,ignore_errors=True); os.makedirs(V); V+='/'; R=lambda *a: print('>',*a,flush=True)
shutil.copy(sav,'/home/claude/melon_sys/'+os.path.basename(rom)[:-4]+'.sav')
j=Jogo(rom); j.espera(500); j.martela('A',7,158); j.espera(300); j.martela('B',10,34); R(j.achar(ordem='LRUD'),j.local())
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
R(andar((7,45))); j.atravessar('D'); R('fora',j.local()); 
r3=lambda x,y: j.ir(('rota3',x,y),max_parado=14)
j.ir(('braga',93,53),max_parado=8); j.tecla('R',14,60); j.martela('B',4,30); j.tecla('R',14,40); j.foto(V+'e0.png'); R('com cracha',j.local()); j.tecla('R',30,330); R('portaria',j.pos()); j.foto(V+'e1.png')
for _ in range(14): j.tecla('R',14,6)
j.espera(200); R('ROTA3',j.local())
if os.environ.get('GRAVA'):
    r3(8,52); g_='/home/claude/melon_sys/'+os.path.basename(rom)[:-4]+'.sav'; antes=open(g_,'rb').read(); j.martela('B',10,34); j.toca(123,75); j.espera(120)
    for i in range(3): j.tecla('A',8,250)
    j.espera(1200); j.tecla('A',8,100); j.martela('B',5,40)
    for i in range(40):
        j.espera(120)
        if open(g_,'rb').read()!=antes: break
    j.espera(600); time.sleep(1); shutil.copy(g_,os.environ['GRAVA']); R('gravado')
def treina(x,y,k,n):
    r3(x,y); j.tecla(k,14,20); j.espera(60); j.foto(V+n+'0.png'); j.espera(60); j.foto(V+n+'0b.png'); R(n,j.vencer(V+n)); j.foto(V+n+'9.png'); R(j.local())
j.falar(('rota3',9,52),'U',1,V+'placa1')
treina(13,52,'R','Marta'); treina(18,34,'U','Nelo'); j.falar(('rota3',24,28),'U',0) if 0 else None
r3(23,26); j.tecla('U',40,330); R(j.pos()); j.tecla('U',14,8); j.tecla('U',14,8); j.tecla('A',6,150); j.foto(V+'penedo.png'); j.martela('B',12,40); j.atravessar('D'); R(j.local())
j.falar(('rota3',19,11),'L',3,V+'item1'); treina(49,44,'R','Artur'); j.falar(('rota3',55,37),'L',3,V+'item2')
treina(67,27,'L','Simao'); j.falar(('rota3',52,25),'L',4,V+'mulher'); r3(60,10); j.tecla('U',40,330); j.tecla('U',14,8); j.tecla('U',14,8); j.tecla('A',6,150); j.foto(V+'abrigo1.png'); j.martela('A',14,60); j.martela('B',10,40); j.foto(V+'abrigo2.png'); j.atravessar('D'); R(j.local())
j.falar(('rota3',70,9),'U',1,V+'espigueiro'); j.falar(('rota3',66,8),'U',1,V+'eolica'); j.falar(('rota3',89,10),'R',3,V+'fojo_item'); j.falar(('rota3',64,10),'U',2,V+'velho')
treina(82,22,'D','Albino'); r3(88,44); j.toca(40,75); j.espera(200); j.foto(V+'fim_menu.png',True)
R('FIM',j.local())
