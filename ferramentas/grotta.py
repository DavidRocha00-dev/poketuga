# grotta.py ROM SAV PASTA terra x,y : vai ate a entrada, fotografa, entra, fotografa a clareira, fala com o Pokemon; guarda o estado em PASTA/x.dst
import sys; exec(open('/home/claude/dbg/gin5.py').read().split("R(j.ir(('aveiro',45,77)")[0])
def anda(q):
    for _ in range(6):
        if j.ir(q,max_parado=14): return True
        R('parou',j.local(),j.vencer()); j.martela('B',10,40)
    return False
t=sys.argv[4]; x,y=map(int,sys.argv[5].split(','))
if len(sys.argv)>6:
    for q in sys.argv[6:]: a,b=map(int,q.split(',')); R(anda((t,a,b)),j.local())
ok=anda((t,x,y+1)); 
if j.local()!=(t,x,y+1): j.ir((t,x,y+2),max_parado=14); vai('v',0,0) if False else None
R('a porta',ok,j.local()); j.espera(60); f('_fora'); j.guardar(V+'fora.dst')
j.tecla('U',24,30); j.tecla('U',20,300); R('dentro',j.pos()); f('_dentro'); j.guardar(V+'dentro.dst')
for _ in range(10): j.tecla('U',14,8)
j.espera(40); f('_meio'); j.guardar(V+'x.dst')
for _ in range(12): j.tecla('D',14,8)
j.tecla('D',24,350); R('saiu',j.local()); f('_saiu')
