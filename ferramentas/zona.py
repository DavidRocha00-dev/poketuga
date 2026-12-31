# fotografa sitios. uso: zona rom sav pasta passos...  passo: zona:x,y  |  @K (atravessa porta para K)  |  @KK2 (entra e volta por K2)  |  >K (anda para K 14 mosaicos; portarias)  |  A (fala)  | A:n   GRAVA=ficheiro
import sys,shutil; sys.path.insert(0,'/home/claude/hg/calcada')
from jogador import *
rom,sav,V=sys.argv[1:4]; os.makedirs(V,exist_ok=True); V+='/'; R=lambda *a: print('>',*a,flush=True)
g='/home/claude/melon_sys/'+os.path.basename(rom)[:-4]+'.sav'; shutil.copy(sav,g)
j=Jogo(rom); j.espera(500); j.martela('A',7,158); j.espera(300); j.martela('B',10,34); R(j.achar(ordem='LRUD'),j.local())
n=0
for a in sys.argv[4:]:
    if a[0]=='@':
        j.tecla(a[1],40,330); d=j.pos(); j.foto(f'{V}{n:02d}_dentro.png'); R(a,'dentro',d)
        if len(a)>2: j.atravessar(a[2]); j.espera(120); R('fora',j.local())
    elif a[0]=='>':
        for _ in range(14): j.tecla(a[1],14,6)
        j.espera(200); R(a,j.local()); j.foto(f'{V}{n:02d}_sai.png')
    elif a[0]=='A':
        j.tecla('A',6,150); j.foto(f'{V}{n:02d}_fala.png'); j.martela('A' if ':' in a else 'B',int(a[2:] or 0) if ':' in a else 8,60); j.martela('B',8,40)
    elif a[0]=='k':      # kU3,L2 passos a mao
        for q in a[1:].split(','):
            for _ in range(int(q[1:] or 1)): j.tecla(q[0],14,8)
        R(a,j.pos()); j.foto(f'{V}{n:02d}_{a.replace(",","")}.png')
    elif a in ('viraU','viraD','viraL','viraR'): j.tecla(a[4],3,20)
    else:
        z,p=a.split(':'); x,y=map(int,p.split(',')); ok=j.ir((z,x,y),max_parado=14); j.espera(20); j.foto(f'{V}{n:02d}_{x}_{y}.png'); R(a,ok,j.local())
    n+=1
if os.environ.get('GRAVA'):
    antes=open(g,'rb').read(); j.martela('B',10,34); j.toca(123,75); j.espera(120)
    for i in range(3): j.tecla('A',8,250)
    j.espera(1200); j.tecla('A',8,100); j.martela('B',5,40)
    for i in range(40):
        j.espera(120)
        if open(g,'rb').read()!=antes: break
    j.espera(600); time.sleep(1); shutil.copy(g,os.environ['GRAVA']); R('gravado')
