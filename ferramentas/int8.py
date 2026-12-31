# int8.py ROM SAV PASTA zona x,y passos...  : entra, da passos (letras UDLR, A fala, f foto) e sai pela porta com 'S'
import sys,shutil; sys.path.insert(0,'/home/claude/hg/calcada')
from jogador import *
rom,sav,V,Z=sys.argv[1:5]; os.makedirs(V,exist_ok=True); V+='/'; R=lambda *a: print('>',*a,flush=True)
shutil.copy(sav,'/home/claude/melon_sys/'+os.path.basename(rom)[:-4]+'.sav')
j=Jogo(rom); j.espera(500); j.martela('A',7,158); j.espera(300); j.martela('B',10,34); R(j.achar(ordem='LRUD'),j.local())
for t in sys.argv[5:]:
    q,ps=t.split(':'); x,y=map(int,q.split(',')); ok=j.ir((Z,x,y),max_parado=14); j.tecla('U',40,330); R(q,ok,j.pos()); k=0; e=j.pos()
    for c in ps:
        if c in 'UDLR': j.tecla(c,14,24)
        elif c=='f': j.foto(f'{V}{x}_{y}_{k}.png'); k+=1
        elif c=='A':
            for _ in range(4): j.tecla('A',6,130); j.foto(f'{V}{x}_{y}_{k}.png'); k+=1
            j.martela('A',5,60); j.martela('B',8,40)
        elif c=='S':
            import random; random.seed(1)
            for i in range(120):
                a,b=j.pos()
                if abs(a-e[0])>25 or abs(b-e[1])>25: break
                d='D' if a==e[0] else 'L' if a>e[0] else 'R'
                if random.random()<.35: d=random.choice('UDLRDD')
                j.tecla(d,14,14)
        elif c=='p': R('pos',j.pos())
    j.espera(200); R('fora',j.local())
