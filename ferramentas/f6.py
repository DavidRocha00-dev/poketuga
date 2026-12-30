# faz uma gravacao .sav a partir de um estado, e abre-a num jogo acabado de ligar. uso: f6 rom estado|- saida.sav prefixo [so abrir]
import sys,os,shutil,time; sys.path.insert(0,'/home/claude/hg/calcada')
rom,est,sav,pre=sys.argv[1:5]; g='/home/claude/melon_sys/'+os.path.basename(rom)[:-4]+'.sav'
if est!='-':
    from jogador import *
    if os.path.exists(g): os.remove(g)
    j=Jogo(rom,est); j.martela('B',10,34); j.toca(123,75); j.espera(120)
    for i in range(3): j.tecla('A',8,250)
    j.espera(1200); j.tecla('A',8,100); j.martela('B',5,40)
    for i in range(40):
        j.espera(120)
        if os.path.exists(g) and sum(x not in(0,255) for x in open(g,'rb').read())>1000: break
    j.espera(600); time.sleep(1); shutil.copy(g,sav); j.foto(pre+'_0.png',True); print('> gravado',i,flush=True)
else:
    from melon import Melon
    shutil.copy(sav,g); m=Melon(rom); m.espera(500)
    for i in range(14): m.tecla('A',8,150)
    m.foto(pre+'_1.png',True); m.espera(300); m.tecla('D',60,60); m.foto(pre+'_2.png',True)
print('> fim')
