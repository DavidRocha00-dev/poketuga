# sem cracha: o agente manda para tras (copia com vista). uso: rom sav pasta
import sys,shutil; sys.path.insert(0,'/home/claude/hg/calcada')
from jogador import *
rom,sav,V=sys.argv[1:4]; os.makedirs(V,exist_ok=True); V+='/'; R=lambda *a: print('>',*a,flush=True)
g='/home/claude/melon_sys/'+os.path.basename(rom)[:-4]+'.sav'; shutil.copy(sav,g)
j=Jogo(rom); j.espera(500); j.martela('A',7,158); j.espera(300); j.martela('B',10,34); R(j.achar(ordem='LRUD'),j.local())
j.ir(('braga',90,19),max_parado=8); j.foto(V+'terraco.png'); j.ir(('braga',84,33),max_parado=8); j.ir(('braga',92,40)); j.foto(V+'elev.png')
for y in (52,53,50,55):
    j.ir(('braga',93,y),max_parado=8); j.tecla('R',14,60); j.foto(V+f'ag{y}.png'); a=j.local(); j.tecla('A',8,60); j.tecla('A',8,60); j.tecla('A',8,60); j.espera(60); R(y,a,j.local())
