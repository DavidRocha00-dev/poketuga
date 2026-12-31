import sys,shutil; sys.path.insert(0,'/home/claude/hg/calcada')
from jogador import *
rom,sav,V=sys.argv[1:4]; os.makedirs(V,exist_ok=True); V+='/'; R=lambda *a: print('>',*a,flush=True)
shutil.copy(sav,'/home/claude/melon_sys/'+os.path.basename(rom)[:-4]+'.sav')
j=Jogo(rom); j.espera(500); j.martela('A',7,158); j.espera(300); j.martela('B',10,34); R(j.achar(ordem='LRUD'),j.local())
j.ir(('rota4',28,29)); j.tecla('U',40,330); j.foto(V+'00_dentro.png'); n=1
def foto(x,y):
    global n
    ok=j.ir(('mina',x+32,y+32)); j.espera(20); j.foto(f'{V}{n:02d}_{x}_{y}.png'); R(x,y,ok,j.local()); n+=1
def luta(x,y,k):
    global n
    foto(x,y); j.tecla(k,4,16); r=j.vencer(); j.espera(200); j.martela('B',6,40); j.tecla('A',6,130); j.foto(f'{V}{n:02d}_depois.png'); n+=1; j.martela('B',8,40); R('venceu',r)
foto(8,24); j.tecla('L',4,16); 
for i in range(6): j.tecla('A',6,100); j.foto(f'{V}{n:02d}_mineiro{i}.png')
n+=1; j.martela('B',8,40)
for p in ((5,7),(13,8),(25,8),(30,9)): foto(*p)
luta(37,8,'U'); foto(47,11); foto(59,9); foto(47,18); luta(49,26,'U'); foto(56,24); foto(54,29); j.tecla('D',40,330); j.foto(f'{V}{n:02d}_planalto.png'); R('saiu',j.local())
