# primeira visita a Braga: guim.sav/rota2 -> passagem -> Braga. uso: b1 rom sav pasta sitios...
import sys,shutil; sys.path.insert(0,'/home/claude/hg/calcada')
from jogador import *
rom,sav,V=sys.argv[1:4]; os.makedirs(V,exist_ok=True); V+='/'; R=lambda *a: print('>',*a,flush=True)
g='/home/claude/melon_sys/'+os.path.basename(rom)[:-4]+'.sav'; shutil.copy(sav,g)
j=Jogo(rom); j.espera(500); j.martela('A',7,158); j.espera(300); j.martela('B',10,34); R(j.achar(ordem='LRUD'),j.local())
if j.local()[0]!='braga':
    j.ir(('rota2',42,9)); R(j.local()); j.tecla('U',40,330); [j.tecla('U',14,6) for _ in range(9)]; j.espera(60); j.tecla('U',40,330); R('braga?',j.local()); j.foto(V+'00_chegada.png')
for a in sys.argv[4:]:
    x,y=map(int,a.split(',')); ok=j.ir(('braga',x,y),max_parado=8); j.espera(20); j.foto(f'{V}{x}_{y}.png'); R(a,ok,j.local())
if os.environ.get('GRAVA'):
    antes=open(g,'rb').read(); j.martela('B',10,34); j.toca(123,75); j.espera(120)
    for i in range(3): j.tecla('A',8,250)
    j.espera(1200); j.tecla('A',8,100); j.martela('B',5,40)
    for i in range(40):
        j.espera(120)
        if open(g,'rb').read()!=antes: break
    j.espera(600); time.sleep(1); shutil.copy(g,os.environ['GRAVA']); R('gravado')
