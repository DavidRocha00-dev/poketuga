# prova todas as portas, pessoas, placas e itens de uma zona. uso: tudo rom sav pasta zona evento oque(p=portas g=gente l=placas) [de:ate]
import sys,shutil; sys.path.insert(0,'/home/claude/hg/calcada')
from jogador import *
rom,sav,V,Z,EV,Q=sys.argv[1:7]; os.makedirs(V,exist_ok=True); V+='/'; R=lambda *a: print('>',*a,flush=True)
fa=slice(*[int(v) if v else None for v in sys.argv[7].split(':')]) if len(sys.argv)>7 else slice(None)
g='/home/claude/melon_sys/'+os.path.basename(rom)[:-4]+'.sav'; shutil.copy(sav,g)
MOD={'vreal':GJ.VR,'rota3':GJ.R3,'braga':GJ.BR,**{z.nome:md for md in GJ.ato1.MODULOS for z in md.ZONAS}}[Z]
ev=MOD.eventos()[int(EV)]; ox,oy=ORIGEM[Z]; p=0
n=struct.unpack_from('<I',ev,p)[0]; pl=[struct.unpack_from('<HHII',ev,4+20*i)[0:1]+struct.unpack_from('<II',ev,4+20*i+4) for i in range(n)]; p=4+20*n
n=struct.unpack_from('<I',ev,p)[0]; pe=[(struct.unpack_from('<HH',ev,p+4+32*i)+(struct.unpack_from('<H',ev,p+4+32*i+10)[0],)+struct.unpack_from('<HH',ev,p+4+32*i+24)) for i in range(n)]; p+=4+32*n
n=struct.unpack_from('<I',ev,p)[0]; po=[struct.unpack_from('<4H',ev,p+4+12*i) for i in range(n)]
j=Jogo(rom); j.espera(500); j.martela('A',7,158); j.espera(300); j.martela('B',10,34); R(j.achar(ordem='LRUD'),j.local())
K={'U':(0,1),'D':(0,-1),'L':(1,0),'R':(-1,0)}
def junto(x,y,ordem='ULRD'):
    for k in ordem:
        q=(x+K[k][0],y+K[k][1])
        if livre(q) and (j.pos()==q or j.caminho(j.pos(),q,True)): return k,q
    return None,None
if 'p' in Q:
    visto=set()
    for i,(x,y,c,a) in list(enumerate(po))[fa]:
        if (c,a) in visto: continue
        visto.add((c,a)); q=(x,y+1)
        if not livre(q): R('porta',i,c,'de lado',(x-ox,y-oy)); continue
        ok=j.ir((Z,x-ox,y+1-oy),max_parado=14); j.tecla('U',40,330); d=j.pos(); j.foto(f'{V}p{i:02d}_c{c}.png'); 
        dentro=d!=q and not(ox<=d[0]<ox+TAM[Z][0] and oy<=d[1]<oy+TAM[Z][1]); r=j.atravessar('D'); j.espera(150); R('porta',i,c,(x-ox,y-oy),ok,'dentro' if dentro else 'NAO ENTROU',d,'fora',j.local(),'OK' if j.pos() in((x,y+1),(x,y)) else 'VOLTA ERRADA')
if 'g' in Q:
    for i,(oid,fig,scr,x,y) in list(enumerate(pe))[fa]:
        GENTE.discard((x,y)); k,q=junto(x,y); GENTE.add((x,y))
        if not k: R('gente',i,(x-ox,y-oy),'SEM SITIO'); continue
        ok=j.ir((Z,q[0]-ox,q[1]-oy),max_parado=14); j.tecla(k,4,16); j.tecla('A',6,130); j.foto(f'{V}g{i:02d}.png'); R('gente',i,fig,scr,(x-ox,y-oy),ok); j.tecla('A',6,130); j.foto(f'{V}g{i:02d}b.png'); j.espera(200)
        
        if 3000<=scr<7000: r_=j.vencer(); j.espera(200); j.martela('B',6,40); j.tecla('A',6,130); j.foto(f'{V}g{i:02d}c.png'); R('  venceu',r_)
        j.martela('B',8,40)
if 'l' in Q:
    for i,(s,x,y) in list(enumerate(pl))[fa]:
        k,q=junto(x,y,'U'); 
        if not k: R('placa',i,s,(x-ox,y-oy),'SEM SITIO'); continue
        ok=j.ir((Z,q[0]-ox,q[1]-oy),max_parado=14); j.tecla(k,4,16); j.tecla('A',6,150); j.foto(f'{V}l{i:02d}_{s}.png'); R('placa',i,s,(x-ox,y-oy),ok); j.martela('B',8,40)
