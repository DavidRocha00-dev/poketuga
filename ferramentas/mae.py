# mae.py ROM SAV|novo PASTA : a mae da o mapa (gravacao antiga: fala-se com ela; novo: cena do inicio) e abre-se o mapa pela mochila. GRAVA=ficheiro
import sys,shutil,glob; sys.path.insert(0,'/home/claude/hg/calcada')
from jogador import *
rom,sav,V=sys.argv[1:4]; shutil.rmtree(V,ignore_errors=True); os.makedirs(V); V+='/'; R=lambda *a: print('>',*a,flush=True); n=0
g='/home/claude/melon_sys/'+os.path.basename(rom)[:-4]+'.sav'
def f(t='',dois=False):
    global n; j.foto(V+f'{n:02d}{t}.png',dois); n+=1
if sav=='novo':
    if os.path.exists(g): os.remove(g)
    j=Jogo(rom); j.comandos('wait:900 mash:A:13:30 wait:150 touch:130:152 wait:60 mash:A:40:30 mash:A:120:30 wait:60 hold:L:52 wait:20 hold:U:30 wait:90 mash:A:25:30 mash:A:25:30'); f('quarto'); j.comandos('hold:L:40 wait:120')
    for i in range(46):
        j.tecla('A',6,110); f('cena')
else:
    shutil.copy(sav,g); j=Jogo(rom); j.espera(500); j.martela('A',7,158); j.espera(300); j.martela('B',10,34); R(j.achar(ordem='LRUD'),j.local())
    j.ir(('entre',15,10),max_parado=14); j.tecla('U',40,330); R(j.pos()); f('casa')
    def ate(x,y):
        for _ in range(40):
            a,b=j.pos()
            if (a,b)==(x,y): return
            j.tecla('U' if b>y else 'D' if b<y else 'R' if a<x else 'L'); j.espera(6)
    ate(j.pos()[0],6); ate(6,6); j.tecla('D',4,20)
    for i in range(12): j.tecla('A',6,110); f('fala')
j.martela('B',12,34); j.espera(60); R(j.pos()); f('fim',True)
if os.environ.get('GRAVA'):
    antes=open(g,'rb').read(); j.toca(123,75); j.espera(120)
    for i in range(3): j.tecla('A',8,250)
    j.espera(1500); j.martela('B',6,40)
    for i in range(40):
        j.espera(120)
        if open(g,'rb').read()!=antes: break
    j.espera(600); time.sleep(1); shutil.copy(g,os.environ['GRAVA']); R('gravado')
j.toca(*map(int,os.environ.get('MOCHILA','43,40').split(','))); j.espera(200); f('menu',True)
