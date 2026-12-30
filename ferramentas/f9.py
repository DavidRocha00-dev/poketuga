# anda a partir de uma .sav ate um sitio e grava la. uso: f9 rom sav saida.sav foto zona,x,y ... @U
import sys,time; sys.path.insert(0,'/home/claude/hg/calcada')
from jogador import *
import shutil
rom,est,sai,ft=sys.argv[1:5]; g='/home/claude/melon_sys/'+os.path.basename(rom)[:-4]+'.sav'
shutil.copy(est,g); j=Jogo(rom); j.espera(500); j.martela('A',7,158); j.espera(300); j.martela('B',10,34); j.achar(ordem='LRUD')
for a in sys.argv[5:]:
    if a[0]=='@': j.tecla(a[1],40,330); j.atravessar(a[1]); print('>',a,j.local(),flush=True); continue
    m,x,y=a.split(','); print('>',a,j.ir((m,int(x),int(y)),max_parado=8),j.local(),flush=True); j.espera(20)
antes=open(g,'rb').read()
j.martela('B',10,34); j.toca(123,75); j.espera(120); j.foto(ft+'_menu.png',True)
for i in range(3): j.tecla('A',8,250)
j.espera(1200); j.foto(ft+'_grav.png',True); j.tecla('A',8,100); j.martela('B',5,40)
for i in range(40):
    j.espera(120)
    if open(g,'rb').read()!=antes: break
j.espera(600); time.sleep(1); shutil.copy(g,sai); print('> gravado',open(sai,'rb').read()!=antes,flush=True)
