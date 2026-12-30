# ginasio de Braga do principio ao fim, guarda da Rota 3 com cracha e elevador. uso: gin rom sav pasta
import sys,shutil; sys.path.insert(0,'/home/claude/hg/calcada')
from jogador import *
rom,sav,V=sys.argv[1:4]; shutil.rmtree(V,ignore_errors=True); os.makedirs(V); V+='/'; R=lambda *a: print('>',*a,flush=True)
shutil.copy(sav,'/home/claude/melon_sys/'+os.path.basename(rom)[:-4]+'.sav')
j=Jogo(rom); j.espera(500); j.martela('A',7,158); j.espera(300); j.martela('B',10,34); R(j.achar(ordem='LRUD'),j.local())

r3=lambda x,y: j.ir(('rota3',x,y),max_parado=14)
def treina(x,y,k,n):
    r3(x,y); j.tecla(k,14,20); j.espera(150)
    for i in range(3): j.foto(V+f'{n}{i}.png'); j.tecla('A',6,100)
    R(n,j.vencer(None)); j.espera(60); j.tecla(dict(Marta='U',Nelo='R',Artur='D',Simao='D',Albino='L')[n],4,20); j.tecla('A',6,140); j.foto(V+n+'3.png'); j.tecla('A',6,140); j.foto(V+n+'4.png'); j.martela('B',8,40)
def casa(n,sn):
    j.tecla('U',40,330); [j.tecla('U',14,8) for _ in range(3)]; j.tecla('R',4,20)
    for i in range(3): j.tecla('A',6,150); j.foto(V+f'{n}{i}.png',True)
    for i in range(6): j.tecla('A',6,150); j.foto(V+f'{n}{i+3}.png')
    j.martela('B',10,40); j.atravessar('D'); R(n,j.local())
treina(13,52,'R','Marta'); treina(18,34,'U','Nelo'); r3(23,26); casa('penedo',0); treina(49,44,'R','Artur'); treina(67,27,'L','Simao'); r3(60,10); casa('abrigo',1); treina(82,22,'D','Albino')
