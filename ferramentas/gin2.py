# ginasio de Braganca: percorre o caminho certo (procura-o a andar) ate ao Mestre. uso: gin2 rom sav pasta
import sys,shutil; sys.path.insert(0,'/home/claude/hg/calcada')
from jogador import *
from rota2_jogo import ler
rom,sav,V=sys.argv[1:4]; shutil.rmtree(V,ignore_errors=True); os.makedirs(V); V+='/'; R=lambda *a: print('>',*a,flush=True)
shutil.copy(sav,'/home/claude/melon_sys/'+os.path.basename(rom)[:-4]+'.sav')
import genmapa as G
M=G.narc_ler(open('/home/claude/hg/hg-engine/base/root/a/0/4/1','rb').read())[90]; w,h,a1,a2,nl=struct.unpack_from('<5B',M,0); ids=struct.unpack_from('<%dH'%(w*h),M,5+nl+(2*w*h if a1 else 0)+(w*h if a2 else 0)); R('matriz',w,h,ids)
col={}
for k,i in enumerate(ids):
    if i==0xffff: continue
    p,_=ler(GJ.E.mapas[i])
    for y in range(32):
        for x in range(32): col[(x+32*(k%w),y+32*(k//w))]=struct.unpack_from('<H',p,2*(y*32+x))[0]
BM=__import__('braganca_jogo'); ev=BM.eventos()[77]; p=0; n=struct.unpack_from('<I',ev,0)[0]; q=4+20*n; m=struct.unpack_from('<I',ev,q)[0]; gente={struct.unpack_from('<HH',ev,q+4+32*i+24):struct.unpack_from('<H',ev,q+4+32*i+10)[0] for i in range(m)}; q+=4+32*m; n=struct.unpack_from('<I',ev,q)[0]; q+=4+12*n; n=struct.unpack_from('<I',ev,q)[0]
mau=set()
for i in range(n):
    s,x,y,w_,h_,*_=struct.unpack_from('<8H',ev,q+4+16*i); mau|={(x+a,y+b) for a in range(w_) for b in range(h_)}
for y in range(2,55): print(''.join('G' if (x,y) in gente else 'x' if (x,y) in mau else '#' if col.get((x,y),0x8000)&0x8000 else '.' for x in range(2,30)),y)
def cam(a,b):
    ant={a:None}; f=deque([a])
    while f:
        c=f.popleft()
        if c==b: break
        for d in ((0,-1),(1,0),(-1,0),(0,1)):
            t=(c[0]+d[0],c[1]+d[1])
            if t not in ant and not col.get(t,0x8000)&0x8000 and t not in mau and t not in gente: ant[t]=c; f.append(t)
    if b not in ant: return None
    c=b
    while ant[c]!=a: c=ant[c]
    return c
j=Jogo(rom); j.espera(500); j.martela('A',7,158); j.espera(300); j.martela('B',10,34); R(j.achar(ordem='LRUD'),j.local())
j.ir(('braganca',52,23)); j.tecla('U',40,330); R('dentro',j.pos()); j.foto(V+'0.png'); alvo=(10,9); par=0; k_=0
while j.pos()!=alvo:
    a=j.pos(); c=cam(a,alvo)
    if c is None: R('SEM CAMINHO',a); break
    k={(0,-1):'U',(0,1):'D',(-1,0):'L',(1,0):'R'}[(c[0]-a[0],c[1]-a[1])]; j.tecla(k,10,8); j.espera(4)
    if j.pos()==a:
        par+=1; j.espera(30)
        if not j.na_rua() or par>4: j.foto(V+f'c{k_}.png'); r=j.vencer(V+f'c{k_}'); R('combate',a,r); par=0; k_+=1
        if k_>8: break
R('no Mestre',j.pos()); j.foto(V+'m0.png'); j.tecla('U',4,20); j.tecla('A',6,150); j.foto(V+'m1.png'); R('mestre',j.vencer(V+'m2'))
for i in range(12): j.foto(V+f'n{i:02d}.png'); j.tecla('A',6,150)
j.martela('B',10,40); j.tecla('A',6,150); j.foto(V+'o_depois.png'); j.martela('B',10,40); R('fim',j.pos())
# cair de proposito
if j.local()[1]!=0:
    for k in 'DDDD': j.tecla(k,14,8)
    j.foto(V+'p0_antes.png'); j.tecla('R',14,30); j.foto(V+'p1_cai.png'); j.espera(500); j.foto(V+'p2_entrada.png'); R('caiu para',j.pos())
