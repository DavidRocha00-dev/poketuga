# provas de jogo: passos  zona:x,y  F:nome  | S:nome (anda na erva ate haver combate) | P:nome:dir (pesca virado para dir) | C:dir:nome (entra por uma porta e fotografa, sem falar) | A:nome:n
import sys; exec(open('/home/claude/dbg/gin5.py').read().split("R(j.ir(('aveiro',45,77)")[0])
def foge():
    for _ in range(25):
        if j.na_rua(): break
        j.tecla('B',5,50); j.toca(128,178); j.espera(60)
    j.martela('B',8,40); R('fora do combate',j.na_rua())
def combate(t):
    for _ in range(14):
        j.tecla('A',5,60)
    j.espera(200); f('_'+t)
for c in sys.argv[4:]:
    a=c.split(':')
    if a[0]=='F': j.espera(40); f('_'+a[1])
    elif a[0]=='S':
        for i in range(150):
            j.tecla('LR'[i//2%2],16,8)
            if not j.na_rua(): break
        R('selvagem',not j.na_rua(),i); j.espera(500); f('_'+a[1]); foge()
    elif a[0]=='P':
        j.tecla(a[2],3,20); ok=False
        for i in range(8):
            j.tecla('X',8,150); j.toca(45,113); j.espera(200); j.toca(238,12); j.espera(150); j.toca(190,40); j.espera(120); j.toca(47,143); j.espera(160); f('_'+a[1]+'_linha')
            from PIL import Image
            def olha(): j.foto('/tmp/_p%s.png'%os.path.basename(rom)); return sum(1 for q in Image.open('/tmp/_p%s.png'%os.path.basename(rom)).convert('RGB').crop((112,40,144,76)).get_flattened_data() if min(q)>240)
            b0=olha()
            for k in range(160):
                j.espera(4); b1=olha()
                if b1>b0+25: f('_'+a[1]+'_puxa'); j.tecla('A',5,120); break
            for k in range(6):
                if not j.na_rua(): break
                j.tecla('A',4,60)
            if not j.na_rua(): ok=True; break
            j.martela('B',8,40)
        R('pesca',ok,i); j.espera(600); f('_'+a[1]); foge()
    elif a[0]=='T':                                   # falar com treinador e ver o combate
        j.tecla(a[2],3,20); j.tecla('A',6,130); f('_'+a[1]+'_fala'); combate(a[1]); sys.exit()
    elif a[0]=='C':
        j.tecla(a[1],40,330); R('dentro',j.pos()); f('_'+a[2])
    elif a[0]=='d':                                   # anda ate a um sitio dentro de casa
        x,y=map(int,a[2].split(',')); vai(a[1],x,y)
    elif a[0]=='v': j.tecla(a[1],3,20)
    elif a[0]=='W': j.espera(400)
    elif a[0]=='B': j.foto(V+a[1]+'.png',True)
    elif a[0]=='t': j.toca(*map(int,a[1].split(','))); j.espera(150)
    elif a[0]=='a': j.tecla('A',6,int(a[1]))
    elif a[0]=='k':
        for q in a[1].split(','): [j.tecla(q[0],14,8) for _ in range(int(q[1:] or 1))]
    elif a[0]=='A':
        for n in range(int(a[2])): j.tecla('A',6,130); f('_'+a[1])
        j.martela('B',8,40)
    else: x,y=map(int,a[1].split(',')); R(c,j.ir((a[0],x,y),max_parado=14),j.local())
