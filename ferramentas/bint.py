# portas de Braga nos dois sentidos, elevador e conversas. uso: bint rom sav pasta
import sys,shutil; sys.path.insert(0,'/home/claude/hg/calcada')
from jogador import *
rom,sav,V=sys.argv[1:4]; os.makedirs(V,exist_ok=True); V+='/'; R=lambda *a: print('>',*a,flush=True)
shutil.copy(sav,'/home/claude/melon_sys/'+os.path.basename(rom)[:-4]+'.sav')
j=Jogo(rom); j.espera(500); j.martela('A',7,158); j.espera(300); j.martela('B',10,34); R(j.achar(ordem='LRUD'),j.local())
for q in GJ.BR.PB.PREDIOS:
    if q['tipo'] not in ('centro','loja','casa','azul','estufa'): continue
    x,y=q['portas'][0]; ok=j.ir(('braga',x,y),max_parado=14); j.tecla('U',40,330); d=j.pos(); n=(q['nome'].strip() or str(x)).replace(' ','_')
    j.foto(V+n+'.png'); 
    if q['tipo'] in ('casa','azul'): j.tecla('U',14,8); j.tecla('U',14,8); j.tecla('U',14,8); j.tecla('R',4,20); j.tecla('A',6,120); j.foto(V+n+'_fala.png'); j.martela('B',8,40); j.tecla('D',14,8); 
    j.atravessar('D'); f=j.local(); R(n,ok,'dentro',d,'fora',f,'CERTO' if f==('braga',x,y) else 'ERRADO')
