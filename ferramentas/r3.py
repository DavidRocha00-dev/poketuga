# Rota 3. uso: r3 rom sav pasta sitios...   (sitio x,y na rota3; b:x,y em Braga; @K atravessa porta) GRAVA=ficheiro
import sys,shutil; sys.path.insert(0,'/home/claude/hg/calcada')
from jogador import *
rom,sav,V=sys.argv[1:4]; os.makedirs(V,exist_ok=True); V+='/'; R=lambda *a: print('>',*a,flush=True)
g='/home/claude/melon_sys/'+os.path.basename(rom)[:-4]+'.sav'; shutil.copy(sav,g)
j=Jogo(rom); j.espera(500); j.martela('A',7,158); j.espera(300); j.martela('B',10,34); R(j.achar(ordem='LRUD'),j.local())
if j.local()[0]=='braga':
    R(j.ir(('braga',94,52),max_parado=8)); j.foto(V+'00_braga.png'); j.tecla('R',30,330); R('portaria',j.pos()); j.foto(V+'01_portaria.png')
    for _ in range(14): j.tecla('R',14,6)
    j.espera(200); R('rota3?',j.local()); j.foto(V+'02_saida.png')
n=3
for a in sys.argv[4:]:
    if a[0]=='@':
        j.tecla(a[1],40,330); d=j.pos(); j.foto(f'{V}{n:02d}_dentro.png'); R(a,'dentro',d)
        if len(a)>2: j.atravessar(a[2]); R('fora',j.local())
    else:
        x,y=map(int,a.split(',')); ok=j.ir(('rota3',x,y),max_parado=8); j.espera(20); j.foto(f'{V}{n:02d}_{x}_{y}.png'); R(a,ok,j.local())
    n+=1
if os.environ.get('GRAVA'):
    antes=open(g,'rb').read(); j.martela('B',10,34); j.toca(123,75); j.espera(120)
    for i in range(3): j.tecla('A',8,250)
    j.espera(1200); j.tecla('A',8,100); j.martela('B',5,40)
    for i in range(40):
        j.espera(120)
        if open(g,'rb').read()!=antes: break
    j.espera(600); time.sleep(1); shutil.copy(g,os.environ['GRAVA']); R('gravado')
