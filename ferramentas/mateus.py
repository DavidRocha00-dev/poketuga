import sys,shutil; sys.path.insert(0,'/home/claude/hg/calcada')
from jogador import *
rom,sav,V=sys.argv[1:4]; os.makedirs(V,exist_ok=True); V+='/'; R=lambda *a: print('>',*a,flush=True)
shutil.copy(sav,'/home/claude/melon_sys/'+os.path.basename(rom)[:-4]+'.sav')
j=Jogo(rom); j.espera(500); j.foto(V+'a0_arranque.png'); j.martela('A',7,158); j.espera(300); j.martela('B',10,34); R(j.achar(ordem='LRUD'),j.local()); j.foto(V+'a1_na_cidade.png')
def anda(s):
    for q in s.split(','):
        for _ in range(int(q[1:])): j.tecla(q[0],14,8)
    R(s,j.pos())
def luta(k,n): j.tecla(k,3,20); j.foto(V+n+'0.png'); r=j.vencer(V+n+'c'); j.espera(60); R(n,r,j.pos()); j.tecla('A',6,130); j.foto(V+n+'_depois.png'); j.martela('B',8,40)
j.ir(('vreal',39,44)); luta('L','lino'); j.ir(('vreal',28,60)); luta('U','rita'); 
j.ir(('vreal',35,22)); j.tecla('U',40,330); anda('U3'); j.tecla('R',3,20)
for i in range(9): j.tecla('A',6,90); j.foto(V+f'oleiro{i}.png')
j.martela('B',6,40); anda('D3'); j.atravessar('D'); j.espera(100)
j.ir(('vreal',56,11)); j.tecla('U',40,330); anda('U3,L1'); luta('L','m1'); anda('R1,U1'); anda('U1'); 
j.tecla('L',3,20); luta('L','m2'); anda('D2,R5'); R(j.pos()); anda('U1'); 
for k in 'URL': 
    j.tecla(k,3,20); r=j.na_rua(); j.tecla('A',6,60)
    j.espera(60)
    if not j.na_rua(): break
luta(k,'m3'); anda('L5,U4,R1'); R(j.pos())
for k in 'RU':
    j.tecla(k,3,20)
    for i in range(6): j.tecla('A',6,90); j.foto(V+f'premio{k}{i}.png')
R('fim',j.pos())
