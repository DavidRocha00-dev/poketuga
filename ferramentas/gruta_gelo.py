# gruta_gelo.py ROM SAV PASTA SAIDA : atravessa a gruta de gelo da Serra, da boca do planalto ate ao vale (gravacao junto a boca, na Serra)
import sys; A=sys.argv; R=lambda *a: print('>',*a,flush=True)
import shutil; sys.path.insert(0,'/home/claude/hg/calcada'); sys.path.insert(0,'/home/claude/poketuga/plantas')
from jogador import *
import gruta as PG
rom,sav,V,SA=A[1:5]; os.makedirs(V,exist_ok=True); V+='/'; M='/home/claude/melon_sys/'+os.path.basename(rom)[:-4]+'.sav'; shutil.copy(sav,M)
j=Jogo(rom); j.espera(500); j.martela('A',7,158); j.espera(300); j.martela('B',10,34); R(j.achar(ordem='LRUD'),j.local()); n=[0]
def f(t): j.foto('%s%02d_%s.png'%(V,n[0],t)); n[0]+=1
if j.local()[0]!='?' and j.local()[0]!='mina': R(j.ir(('serra',38,34),max_parado=14),j.local()); j.tecla('U',40,330)
R('dentro',j.pos()); f('entrada'); g=lambda: (j.pos()[0]-32,j.pos()[1]-32)
def vai(x,y,t=None):
    for k in range(60):
        a=g()
        if a==(x,y): break
        d='R' if x>a[0] else 'L' if x<a[0] else 'D' if y>a[1] else 'U'; j.tecla(d,12,6); j.espera(50)
        if not j.na_rua() or (g()==a and k%4==3): f('combate'); R('combate perto de',a,j.vencer(),j.na_rua()); j.martela('B',8,40)
    R((x,y),'->',g(),'OK' if g()==(x,y) else 'FALHOU'); t and f(t); return g()==(x,y)
for q in [(47,60),(48,60),(48,54,'lago'),(48,47),(47,47),(47,46,'tanque1'),(48,46),(48,30,'t1a'),(39,30),(39,45),(54,45),(54,40),(41,40),(41,27,'t1b'),(41,25),(29,25,'sala'),(29,22),(23,22),(23,20,'parede'),(23,25),(8,25,'oeste'),(23,25),(23,35),(23,47,'tanque2'),(21,47),(21,39),(8,39),(8,36,'t2b'),(13,36),(13,50,'fim'),(13,61,'saida')]:
    if not vai(*q): f('falhou'); break
j.tecla('D',40,330); R('fora',j.local()); f('vale')
if len(A)>5: j.tecla('X',8,150); j.toca(124,75); j.espera(200); j.martela('A',6,160); j.espera(900); j.martela('B',6,60); shutil.copy(M,SA)
