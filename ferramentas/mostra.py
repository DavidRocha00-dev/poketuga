# mostra.py ROM SAV PASTA [ate]: fala com o funcionario de teste (MOSTRA/EQUIPA, ver guiao.py) e fotografa cada Pokemon selvagem em combate. Grava em PASTA/fim.sav
import sys; exec(open('/home/claude/dbg/gin5.py').read().split("R(j.ir(('aveiro',45,77)")[0])
N=int(sys.argv[4]) if len(sys.argv)>4 else 5
R(j.ir(('guarda',42,85),max_parado=14),j.local()); j.tecla('D',40,330); R('dentro',j.pos())
vai('v',5,8); vai('h',2,8); vai('h',3,8); j.tecla('L',3,20); f('_antes')
for k in range(60):
    j.tecla('A',6,70)
    if k%8==0: f('_da')
    if not j.na_rua() and k>12: break
j.martela('B',20,30); f('_dado')
def foge():
    for _ in range(25):
        if j.na_rua(): break
        j.tecla('B',5,50); j.toca(128,178); j.espera(60)
    j.martela('B',4,30)
for i in range(N):
    for k in range(40):
        j.tecla('A',6,20)
        if not j.na_rua(): break
    j.espera(420); f('_a%03d'%i); j.martela('B',3,60); j.espera(200); f('_b%03d'%i); foge()
    if not j.na_rua(): R('PRESO',i); f('_preso'); break
R('fim',i)
