# passo.py ROM ESTADO_ENTRADA ESTADO_SAIDA PASTA comandos... : k=tecla (A,B,..), t:x,y toque, w:n espera, f:nome foto dos dois ecras, m:A:n martela
import sys,os; sys.path.insert(0,'/home/claude/hg/calcada')
from jogador import *
rom,a,b,V=sys.argv[1:5]; os.makedirs(V,exist_ok=True); j=Jogo(rom,a)
for c in sys.argv[5:]:
    q=c.split(':')
    if q[0]=='t': j.toca(*map(int,q[1].split(','))); j.espera(70)
    elif q[0]=='w': j.espera(int(q[1]))
    elif q[0]=='f': j.foto(f'{V}/{q[1]}.png',True)
    elif q[0]=='m': j.martela(q[1],int(q[2]),40)
    else: j.tecla(q[0],5,int(q[1]) if len(q)>1 else 50)
if b!='-': j.guardar(b)
