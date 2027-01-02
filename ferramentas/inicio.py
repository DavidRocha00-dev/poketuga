# inicio.py ROM PASTA SAIDA.sav : jogo novo, a mae da o mapa e as sapatilhas, o professor da o inicial e a Pokedex; prova a corrida; grava
import sys,shutil; sys.path.insert(0,'/home/claude/hg/calcada')
from jogador import *
rom,V,SA=sys.argv[1:4]; shutil.rmtree(V,ignore_errors=True); os.makedirs(V); V+='/'; R=lambda *a: print('>',*a,flush=True); n=[0]
g='/home/claude/melon_sys/'+os.path.basename(rom)[:-4]+'.sav'; os.path.exists(g) and os.remove(g)
def f(t='',d=False): j.foto(V+'%02d_%s.png'%(n[0],t),d); n[0]+=1
j=Jogo(rom); j.comandos('wait:900 mash:A:13:30 wait:150 touch:130:152 wait:60 mash:A:40:30 mash:A:120:30 wait:60 hold:L:52 wait:20 hold:U:30 wait:90 mash:A:25:30 mash:A:25:30 hold:L:40 wait:120'); j.martela('A',60,70); j.martela('B',12,34); j.espera(60); f('casa',True)
R(j.achar(ordem='DRLU')); 
def anda(d,k):
    p=j.pos(); j.tecla(d,k,2); q=j.pos(); return abs(q[0]-p[0])+abs(q[1]-p[1])
j.comandos('hold:D:130 wait:150 mash:A:12:30 wait:400 mash:A:6:30 wait:120'); R('fora',j.local()); f('rua')
j.martela('B',6,30); R(j.ir(('entre',36,21),max_parado=14),j.local()); j.comandos('hold:U:30 wait:220 hold:U:200 wait:60 mash:A:45:30'); f('lab0')
j.comandos('mash:A:45:30 mash:A:30:30 hold:R:72 wait:10 hold:U:40 wait:10 A:200 A:120 A:120'); f('lab1')
j.comandos('hold:L:20 wait:10 hold:U:12 wait:10 A:240 A:150 A:150 wait:60'); f('lab2',True)
j.comandos('touch:128:100 wait:120 A:150'); f('inicial',True)
for i in range(34): j.tecla('B' if i<3 else 'A',5,100); f('prof')
j.martela('B',12,34); j.comandos('hold:D:200 wait:30 mash:B:25:30 hold:D:120 wait:200 mash:B:20:30 wait:60'); R('fora',j.local()); f('fora')
j.comandos('hold:D:100 wait:220 mash:B:15:40 mash:B:25:40 wait:200 mash:B:10:40 wait:60'); R(j.local()); f('livre')
j.tecla('X',8,150); f('menu',True); j.martela('B',4,60)
def corre(b):
    j.ir(('entre',15,10),max_parado=14); p=j.pos(); j.comandos('hold:%sR:48'%b) if False else None
    return p
j.tecla('X',8,150); j.toca(43,40); j.espera(500); f('pokedex',True); j.martela('B',10,80); f('volta',True)
import hashlib; h=hashlib.md5(open(g,'rb').read()).hexdigest() if os.path.exists(g) else ''
j.tecla('X',8,150); j.toca(124,75); j.espera(200); j.martela('A',6,160); j.espera(900); j.martela('B',6,60); j.espera(200); R('gravou',hashlib.md5(open(g,'rb').read()).hexdigest()!=h); shutil.copy(g,SA)
