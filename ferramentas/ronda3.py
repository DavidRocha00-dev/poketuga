import sys,shutil; sys.path.insert(0,'/home/claude/hg/calcada')
from jogador import *
rom,sav,V=sys.argv[1:4]; os.makedirs(V,exist_ok=True); V+='/'; R=lambda *a: print('>',*a,flush=True)
shutil.copy(sav,'/home/claude/melon_sys/'+os.path.basename(rom)[:-4]+'.sav')
j=Jogo(rom); j.espera(500); j.martela('A',7,158); j.espera(300); j.martela('B',10,34); R(j.achar(ordem='LRUD'),j.local())
if 'r4_b' in sav:
    R('leste',j.ir(('rota4',49,53)),j.local()); j.foto(V+'0_leste.png'); j.tecla('L',40,120); R('salta para oeste',j.local()); j.foto(V+'1_saltou.png')
    for y in (53,54,51,52,55):
        R('oeste',j.ir(('rota4',46,y)),j.local())
        for k in range(4): j.tecla('R',20,40)
        R('empurrar para leste em y',y,'->',j.local()); j.foto(V+f'2_oeste{y}.png')
    R('contornar de (46,53) para (60,53):',j.ir(('rota4',60,53)),j.local())
else:
    R(j.ir(('rota4',103,26)),j.local()); j.tecla('U',4,16); r=j.vencer(); j.espera(200); j.martela('B',6,40); R('venceu',r)
    for i in range(3): j.tecla('A',6,130); j.foto(V+f'3_pescador{i}.png')
