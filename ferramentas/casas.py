import sys,shutil; sys.path.insert(0,'/home/claude/hg/calcada')
from jogador import *
rom,sav,V,Z=sys.argv[1:5]; os.makedirs(V,exist_ok=True); V+='/'; R=lambda *a: print('>',*a,flush=True)
shutil.copy(sav,'/home/claude/melon_sys/'+os.path.basename(rom)[:-4]+'.sav')
j=Jogo(rom); j.espera(500); j.martela('A',7,158); j.espera(300); j.martela('B',10,34); R(j.achar(ordem='LRUD'),j.local())
for q in sys.argv[5:]:
    x,y=map(int,q.split(',')); ok=j.ir((Z,x,y),max_parado=14); j.tecla('U',40,330); j.tecla('U',16,20); j.tecla('R',8,16); j.tecla('U',8,10); R(q,ok,j.pos())
    for k in range(4): j.tecla('A',6,130); j.foto(f'{V}{x}_{y}_{k}.png')
    j.martela('A',6,60); j.martela('B',8,40); j.tecla('L',16,20); j.tecla('D',60,30); j.espera(200); R('fora',j.local())
