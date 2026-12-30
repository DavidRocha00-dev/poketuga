# regresso pelos ressaltos, gruta, portaria leste com agente, noite. uso: rom sav pasta
import sys,shutil; sys.path.insert(0,'/home/claude/hg/calcada')
from jogador import *
rom,sav,V=sys.argv[1:4]; os.makedirs(V,exist_ok=True); V+='/'; R=lambda *a: print('>',*a,flush=True)
g='/home/claude/melon_sys/'+os.path.basename(rom)[:-4]+'.sav'; shutil.copy(sav,g)
j=Jogo(rom); j.espera(500); j.martela('A',7,158); j.espera(300); j.martela('B',10,34); R(j.achar(ordem='LRUD'),j.local())
def f(n): j.foto(V+n+'.png')
j.ir(('rota3',88,44),max_parado=8); j.tecla('R',30,330); R('portaria leste',j.pos()); f('leste1')
for _ in range(9): j.tecla('R',14,6)
R('parou em',j.pos()); j.tecla('A',8,120); f('leste2'); j.tecla('A',8,60); j.martela('B',6,40)
for _ in range(12): j.tecla('L',14,6)
j.espera(200); R('fora',j.local())
j.ir(('rota3',77,26),max_parado=8); f('ressalto1a'); j.tecla('L',30,60); R('ressalto 1: 77 ->',j.local()); f('ressalto1b')
j.tecla('R',40,40); R('ao contrario?',j.local())
j.ir(('rota3',28,44),max_parado=8); j.tecla('L',30,60); R('ressalto 2: 28 ->',j.local()); f('ressalto2'); j.tecla('R',40,40); R('ao contrario?',j.local())
j.ir(('rota3',45,41),max_parado=8); f('gruta0')
for _ in range(12): j.tecla('U',14,8)
j.espera(330); R('gruta',j.pos()); f('gruta1'); j.tecla('L',20,20); f('gruta2'); 
j.ir_=0
j.tecla('R',20,20); j.tecla('D',30,330); R('fora da gruta',j.local()); f('gruta3')
