# pesca ate N combates com a cana na posicao (x,y) da mala
import sys; exec(open('/home/claude/dbg/gin5.py').read().split("R(j.ir(('aveiro',45,77)")[0])
z=sys.argv[4]; cana=tuple(map(int,sys.argv[5].split(','))); N=int(sys.argv[6]); ox,oy=ORIGEM[z]; from PIL import Image
a=j.pos(); c=[]
for (x,y),v in MUNDO.items():
    if v==0x15 and ox<=x<ox+TAM[z][0] and oy<=y<oy+TAM[z][1]:
        for k,(dx,dy) in {'U':(0,1),'D':(0,-1),'L':(1,0),'R':(-1,0)}.items():
            q=(x+dx,y+dy)
            if livre(q,False): c.append((abs(q[0]-a[0])+abs(q[1]-a[1]),q,k))
c.sort(); q,k=next((q,k) for _,q,k in c if j.caminho(a,q,True) is not None or q==a); R(j.ir((z,q[0]-ox,q[1]-oy),max_parado=14),j.local(),k); j.guardar(V+'e.dst'); nome='/tmp/_q%s.png'%os.path.basename(rom)
def olha(): j.foto(nome); return sum(1 for q in Image.open(nome).convert('RGB').crop((112,40,144,76)).getdata() if min(q)>240)
for n_ in range(N):
    for t in range(6):
        j.tecla(k,3,20); j.tecla('X',8,150); j.toca(44,115); j.espera(200); j.toca(238,12); j.espera(150); j.toca(*cana); j.espera(120); j.toca(47,143); j.espera(160); b0=olha()
        for _ in range(160):
            j.espera(4)
            if olha()>b0+25: j.tecla('A',5,120); break
        for _ in range(6):
            if not j.na_rua(): break
            j.tecla('A',4,60)
        if not j.na_rua(): break
        j.martela('B',8,40)
    if j.na_rua(): R('nada'); continue
    j.espera(600); f('_p%02d'%n_)
    for _ in range(25):
        if j.na_rua(): break
        j.tecla('B',5,50); j.toca(128,178); j.espera(60)
    j.martela('B',8,40)
