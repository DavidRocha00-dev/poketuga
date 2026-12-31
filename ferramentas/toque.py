# toque.py ROM SAV PASTA passos: fotografa os dois ecras. passo: t:x,y (toca) | L|R|U|D|A|B|X|Y|S (tecla) | e:n (espera)
import sys,shutil; sys.path.insert(0,'/home/claude/hg/calcada')
from jogador import *
rom,sav,V=sys.argv[1:4]; shutil.rmtree(V,ignore_errors=True); os.makedirs(V); V+='/'; shutil.copy(sav,'/home/claude/melon_sys/'+os.path.basename(rom)[:-4]+'.sav')
j=Jogo(rom); j.espera(500); j.martela('A',7,158); j.espera(300); j.martela('B',10,34); n=0
for a in sys.argv[4:]:
    if a[:2]=='t:': j.toca(*map(int,a[2:].split(','))); j.espera(150)
    elif a[:2]=='e:': j.espera(int(a[2:]))
    else: j.tecla(a,8,150)
    j.foto(V+f'{n:02d}.png',True); n+=1
