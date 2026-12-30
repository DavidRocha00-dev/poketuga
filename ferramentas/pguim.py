# portas de Guimaraes e termas, e floreiras como obstaculo. uso: pguim rom sav pasta
import sys,shutil; sys.path.insert(0,'/home/claude/hg/calcada')
from jogador import *
rom,sav,V=sys.argv[1:4]; shutil.rmtree(V,ignore_errors=True); os.makedirs(V); V+='/'; R=lambda *a: print('>',*a,flush=True)
shutil.copy(sav,'/home/claude/melon_sys/'+os.path.basename(rom)[:-4]+'.sav')
j=Jogo(rom); j.espera(500); j.martela('A',7,158); j.espera(300); j.martela('B',10,34); R(j.achar(ordem='LRUD'),j.local())
def porta(z,x,y,n):
    ok=j.ir((z,x,y),max_parado=14); j.tecla('U',40,330); d=j.pos(); j.foto(V+n+'.png'); j.atravessar('D'); f=j.local(); R(n,ok,'dentro',d,'fora',f,'CERTO' if f==(z,x,y) else 'ERRADO')
def bate(z,x,y,k,n):
    j.ir((z,x,y)); a=j.local(); j.tecla(k,30,20); R(n,'TRAVA' if j.local()==a else 'PASSA',a,j.local()); j.foto(V+n+'.png')
bate('guim',10,62,'U','floreira_sul'); porta('guim',7,62,'casa16')
porta('guim',GJ.porta_de(13)[0],GJ.porta_de(13)[1]+1,'centro'); porta('guim',GJ.porta_de(14)[0],GJ.porta_de(14)[1]+1,'loja')
bate('guim',9,39,'U','floreira_norte'); porta('guim',6,39,'casa11'); porta('guim',12,39,'casa12')
