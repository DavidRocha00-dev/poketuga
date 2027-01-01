import sys,shutil; sys.path.insert(0,'/home/claude/hg/calcada')
from jogador import *
rom,sav,V=sys.argv[1:4]; shutil.rmtree(V,ignore_errors=True); os.makedirs(V); V+='/'; R=lambda *a: print('>',*a,flush=True)
shutil.copy(sav,'/home/claude/melon_sys/'+os.path.basename(rom)[:-4]+'.sav'); n=0
j=Jogo(rom); j.espera(500); j.martela('A',7,158); j.espera(300); j.martela('B',10,34); R(j.achar(ordem='LRUD'),j.local())
def f(t=''):
    global n; j.foto(V+f'{n:03d}{t}.png'); n+=1
def luta(nome,denso=False):
    for _ in range(40):
        if not j.na_rua(): break
        j.tecla('A',6,30)
    j.espera(300); f('_'+nome); S=[(192,50),(64,110),(64,50),(192,110)]
    for i in range(70):
        if j.na_rua(): j.espera(60)
        if j.na_rua(): break
        j.toca(128,90); j.espera(30)
        if not j.na_rua(): j.toca(*S[i%4]); 
        for k in range(5):
            j.tecla('B',5,40)
            if denso and i>1 and k%2: f()
        if i%6==3: f('_'+nome+'c')
    R(nome,'turnos',i,'rua' if j.na_rua() else 'EM COMBATE',j.pos())
    for k in range(9): j.tecla('A',6,70); f('_'+nome+'d')
    j.martela('B',8,40)
def vai(k,x,y):
    for _ in range(60):
        a,b=j.pos()
        if (a,b)==(x,y): break
        d=('U' if b>y else 'D') if (b!=y and k=='v') or a==x else ('L' if a>x else 'R'); j.tecla(d,10,10); j.espera(6)
        if not j.na_rua(): break
    R('vai',k,x,y,j.pos())
def cura():
    j.espera(100)
D='d' in sys.argv[4:]
R(j.ir(('aveiro',45,77),max_parado=14),j.local()); j.tecla('R',4,20); j.tecla('D',4,20)
def barqueiro(d):
    j.tecla(d,3,20); j.tecla('A',6,130); f('_barco'); 
    for k in range(4): j.tecla('A',6,90); f('_b')
    j.espera(500); R('barco',j.local()); f('_chegou')
R(j.ir(('aveiro',44,78),max_parado=14),j.local()) or R(j.ir(('aveiro',46,77),max_parado=14),j.local())
if j.local()==('aveiro',46,77): barqueiro('D')
else: barqueiro('R')
if 'volta' in sys.argv: R(j.ir(('aveiro',46,92),max_parado=14),j.local()); barqueiro('U'); sys.exit()
R(j.ir(('aveiro',54,92),max_parado=14)); f(); j.tecla('U',40,330); R('ginasio',j.pos()); f('_gin')
vai('v',13,15); f(); vai('v',13,12); vai('v',13,11); j.tecla('U',3,20); j.tecla('A',6,150); f('_agua'); j.tecla('A',6,100); f('_agua'); j.martela('B',8,40)
vai('v',13,12); vai('h',7,12); vai('v',7,9); pass
vai('h',10,9); vai('v',10,7); vai('h',4,7); vai('v',4,5); vai('h',6,5); vai('v',6,3); vai('h',10,3); j.tecla('U',3,20); f('_man'); j.tecla('A',6,130); f('_man'); j.tecla('A',6,100); f('_man'); j.tecla('A',6,60); f('_man')
for k in range(6): j.espera(100); f('_cai')
j.martela('B',6,40)
vai('h',6,3); vai('v',6,5); vai('h',4,5); vai('v',4,7); vai('h',10,7); vai('v',10,9); vai('h',7,9); vai('v',7,12); vai('h',13,12); vai('v',13,11); j.tecla('U',3,20); luta('lider')
j.tecla('U',3,20); j.tecla('A',6,130); f('_fim'); j.martela('A',6,60); j.martela('B',8,40)
vai('v',13,18); j.tecla('D',60,30); j.espera(250); R('fora',j.local()); f('_fora')
R(j.ir(('aveiro',47,91),max_parado=14),j.local()); barqueiro('L')
