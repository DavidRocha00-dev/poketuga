import sys; exec(open('/home/claude/dbg/gin5.py').read().split("R(j.ir(('aveiro',45,77)")[0])
def casa(x,y,passos,vira,t):
    R(t,j.ir(('aveiro',x,y),max_parado=14)); j.tecla('U',40,330); 
    for k,a,b in passos: vai(k,a,b)
    j.tecla(vira,3,20)
    for n in range(6): j.tecla('A',6,130); f('_'+t)
    j.martela('B',8,40)
    for k,a,b in passos[::-1][1:]: vai(k,a,b)
    return
def sai(x,y): 
    vai('v',x,y-1); vai('h',x,y-1); j.tecla('D',60,30); j.espera(250); R('fora',j.local()); f('_fora')
casa(53,25,[('v',5,6)],'U','goncalinho'); sai(5,8)
casa(40,25,[('v',5,7),('h',4,7),('v',4,4)],'L','mercado'); vai('v',4,7); sai(5,9)
casa(42,40,[('v',5,9),('h',7,9)],'D','arte'); sai(5,10)
casa(46,75,[('v',5,7)],'U','joana'); sai(5,9)
casa(68,25,[('v',4,7),('h',5,7),('v',5,6)],'U','casa_i'); vai('v',5,7); sai(4,8)
