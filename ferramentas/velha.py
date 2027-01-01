# velha.py ROM SAV FOTO : a gravacao abre, a personagem anda e fotografa-se
import sys,shutil,os; sys.path.insert(0,'/home/claude/hg/calcada')
from jogador import *
rom,f,o=sys.argv[1:4]; shutil.copy(f,'/home/claude/melon_sys/'+os.path.basename(rom)[:-4]+'.sav'); j=Jogo(rom); j.espera(500); j.martela('A',7,158); j.espera(300); j.martela('B',10,34)
j.achar(ordem='LRUD'); a=j.pos(); q=[]
for k in 'LRUD': j.tecla(k,16,16); q.append(j.pos())
print('>',os.path.basename(f),a,'ANDA' if len(set(q+[a]))>1 else 'PARADO',flush=True); j.foto(o)
