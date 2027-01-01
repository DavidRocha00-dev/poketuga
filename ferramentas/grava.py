# grava.py ROM SAV PASTA SAIDA.sav zona:x,y | P:cab:tecla | F:nome | T:x,y | G : vai andando; P atravessa casa de passagem (porta em zona actual), F fotografa, G grava no jogo
import sys,shutil; sys.path.insert(0,'/home/claude/hg/calcada')
from jogador import *
rom,sav,V,SA=sys.argv[1:5]; os.makedirs(V,exist_ok=True); V+='/'; R=lambda *a: print('>',*a,flush=True); M='/home/claude/melon_sys/'+os.path.basename(rom)[:-4]+'.sav'
if sav!=M: shutil.copy(sav,M)
j=Jogo(rom); j.espera(500); j.martela('A',7,158); j.espera(300); j.martela('B',10,34); R(j.achar(ordem='LRUD'),j.local()); n=0
def vai(z,x,y):
    for _ in range(2 if os.environ.get('CONT') else 6):
        if j.ir((z,x,y),max_parado=14): return True
        r=j.vencer(); R('parou em',j.local(),'combate',r); j.martela('B',10,40)
    return False
for c in sys.argv[5:]:
    a=c.split(':')
    if a[0]=='P':
        k=a[1]; j.martela('B',6,30); j.tecla(k,40,330); p=j.pos()
        for i in range(40):
            j.tecla(k,16,16); b=j.pos()
            if abs(b[0]-p[0])+abs(b[1]-p[1])>30: break
        j.espera(300); R('passou',j.local())
    elif a[0]=='F': j.espera(40); j.foto(V+a[1]+'.png')
    elif a[0]=='E': j.tecla(a[1],int(a[2]) if len(a)>2 else 4,60); R('tecla',a[1],j.local())
    elif a[0]=='A': j.tecla('A',6,150); j.foto(V+a[1]+'.png',True)
    elif a[0]=='B': j.martela('B',12,40)
    elif a[0]=='T': j.toca(*map(int,a[1].split(','))); j.espera(150); j.foto(V+f'toque{n}.png',True); n+=1
    elif a[0]=='X': j.tecla('X',8,150); j.foto(V+f'menu{n}.png',True); n+=1
    elif a[0]=='G':
        import hashlib; h=hashlib.md5(open(M,'rb').read()).hexdigest(); j.tecla('X',8,150); j.foto(V+'g0.png',True); j.toca(128,144) if len(a)<2 else j.toca(*map(int,a[1].split(',')))
        j.espera(200); j.foto(V+'g1.png',True); j.martela('A',6,160); j.espera(900); j.foto(V+'g2.png',True); j.martela('B',6,60); j.espera(200); ok=hashlib.md5(open(M,'rb').read()).hexdigest()!=h; R('gravou',ok); ok and shutil.copy(M,SA)
    else:
        x,y=map(int,a[1].split(',')); k=vai(a[0],x,y); R(a[0],x,y,k,j.local())
        if not k and not os.environ.get('CONT'): j.foto(V+'parou.png'); break
