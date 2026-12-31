# passa.py ROM SAV PASTA zona cab : vai a porta da casa de passagem cab, atravessa-a e diz onde sai; depois volta
import sys,shutil; sys.path.insert(0,'/home/claude/hg/calcada')
from jogador import *
rom,sav,V,Z,C=sys.argv[1:6]; C=int(C); os.makedirs(V,exist_ok=True); V+='/'; R=lambda *a: print('>',*a,flush=True)
shutil.copy(sav,'/home/claude/melon_sys/'+os.path.basename(rom)[:-4]+'.sav')
MOD={'rota2':GJ.R2,'vreal':GJ.VR,'rota3':GJ.R3,'braga':GJ.BR,**{z.nome:md for md in GJ.ato1.MODULOS for z in md.ZONAS}}[Z]; ox,oy=ORIGEM[Z]
P=[]
for ev in MOD.eventos().values():
    p=0; n=struct.unpack_from('<I',ev,p)[0]; p=4+20*n; n=struct.unpack_from('<I',ev,p)[0]; p+=4+32*n; n=struct.unpack_from('<I',ev,p)[0]
    P+=[struct.unpack_from('<4H',ev,p+4+12*i) for i in range(n)]
P=[(x,y) for x,y,c,a in P if c==C and ox<=x<ox+TAM[Z][0] and oy<=y<oy+TAM[Z][1]]; R('portas',[(x-ox,y-oy) for x,y in P])
j=Jogo(rom); j.espera(500); j.martela('A',7,158); j.espera(300); j.martela('B',10,34); R(j.achar(ordem='LRUD'),j.local())
D={'U':(0,-1),'D':(0,1),'L':(-1,0),'R':(1,0)}; OP={'U':'D','D':'U','L':'R','R':'L'}
for k,(dx,dy) in sorted(D.items(),key=lambda t:(t[0] in 'UD')==(len({x for x,y in P})==1 and len(P)>1)):
    c=[(x-dx,y-dy) for x,y in P if livre((x-dx,y-dy)) and j.caminho(j.pos(),(x-dx,y-dy),True)]
    if c: break
q=c[0]
for _ in range(4):
    ok=j.ir((Z,q[0]-ox,q[1]-oy),max_parado=14); R('ir',ok,j.local())
    if ok: break
    j.foto(V+'preso.png'); print(j.vencer()); j.martela('B',10,40)
for k in (k,OP[k]):
    j.martela('B',8,40); j.tecla(k,40,330); R('dentro',j.pos()); j.foto(V+k+'d.png'); a=j.pos()
    for i in range(40):
        j.tecla(k,16,16); b=j.pos()
        if abs(b[0]-a[0])+abs(b[1]-a[1])>30: break

    j.espera(300); R('saiu',j.local()); j.foto(V+k+'f.png')
    if k!=OP[k]: j.tecla(k,16,40)
