import sys,shutil; sys.path.insert(0,'/home/claude/hg/calcada')
from jogador import *
rom,sav,V=sys.argv[1:4]; os.makedirs(V,exist_ok=True); V+='/'; R=lambda *a: print('>',*a,flush=True)
shutil.copy(sav,'/home/claude/melon_sys/'+os.path.basename(rom)[:-4]+'.sav')
j=Jogo(rom); j.espera(500); j.martela('A',7,158); j.espera(300); j.martela('B',10,34); R(j.achar(ordem='LRUD'),j.local())
j.ir(('rota4',28,29)); j.tecla('U',40,330); R(j.ir(('mina',40,41)),j.local())
for i in range(90):
    j.tecla('L' if i%2 else 'R',36,20)
    if i%6==5: j.foto(f'{V}{i:02d}.png')
R(j.local())
