import sys; sys.path.insert(0,'/home/claude/hg/calcada')
from jogador import *
rom,est,pas=sys.argv[1:4]
if est.endswith('.sav'):
    import shutil; shutil.copy(est,'/home/claude/melon_sys/'+os.path.basename(rom)[:-4]+'.sav'); j=Jogo(rom); j.espera(500); j.martela('A',7,158); j.espera(300)
else: j=Jogo(rom,est)
j.martela('B',10,34); j.achar(ordem='LRUD')
for a in sys.argv[4:]:
    if a[0]=='@': j.tecla(a[1],40,330); j.atravessar(a[1]); print('>',a,j.local(),flush=True); continue
    m,x,y=a.split(','); ok=j.ir((m,int(x),int(y)),max_parado=8); j.espera(20); j.foto(f'{pas}/{m}_{x}_{y}.png'); print('>',a,ok,j.local(),flush=True)
