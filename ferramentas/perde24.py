import sys; A=sys.argv; exec(open('/home/claude/dbg/gin5.py').read().split("R(j.ir(('aveiro',45,77)")[0])
R(j.ir(('viseu',58,51),max_parado=14)); j.tecla('U',40,330); vai('v',8,13) ; j.tecla('U',3,20)
for k in range(4): j.tecla('A',6,120); f('_enf')
j.martela('A',5,120); j.espera(300); j.martela('B',8,50); f('_curou'); vai('v',8,18); j.tecla('D',60,30); j.espera(250); R('fora',j.local())
R(j.ir(('viseu',7,51),max_parado=14)); j.tecla('L',40,330); [j.tecla('L',16,16) for _ in range(14)]; j.espera(300); R(j.local()); R(j.ir(('rota10',113,20),max_parado=14)); j.tecla('D',3,20); j.tecla('A',6,120); f('_mar'); j.martela('A',3,60)
for i in range(12):
    for k in range(10):
        j.tecla('A',5,80)
        if j.na_rua(): break
    if j.na_rua() and i>1: break
    for q in ((190,30),(64,75),(190,75)): j.martela('B',3,40); j.toca(*q); j.espera(70); j.toca(128,90); j.espera(90)
j.foto(V+'baixo.png',True); f('_perdeu'); j.espera(300); j.martela('B',20,50); f('_acordou'); R('acordou',j.pos(),j.local()); j.martela('B',20,50); 
for _ in range(20): j.tecla('D',16,10)
j.espera(250); R('sai',j.local()); f('_sai')
