# percurso completo da Rota 2 a partir da gravacao de Guimaraes
import sys,shutil; sys.path.insert(0,'/home/claude/hg/calcada')
from jogador import *
rom,sav,V=sys.argv[1:4]; shutil.rmtree(V,ignore_errors=True); V+='/'; R=lambda *a: print('>',*a,flush=True)
shutil.copy(sav,'/home/claude/melon_sys/'+os.path.basename(rom)[:-4]+'.sav')
j=Jogo(rom); j.espera(500); j.martela('A',7,158); j.espera(300); j.martela('B',10,34); R(j.achar(ordem='LRUD'),j.local())
def vai(m,x,y,t=None):
    for k in range(3):
        if j.ir((m,x,y),max_parado=14): break
    ok=j.local()==(m,x,y); ((R('NAO CHEGOU',m,x,y,j.local()),j.foto(V+'zz_parou.png',True),os._exit(3)) if not ok else None); j.espera(20)
    if t: j.foto(V+t+'.png')
    return ok
r2=lambda x,y,t=None: vai('rota2',x,y,t)
r2=lambda x,y,t=None: vai('rota2',x,y,t)
r2(54,50); j.ir(('rota2',54,49)); j.tecla('U',40,330); [j.tecla('U',14,6) for _ in range(8)]; j.espera(30); j.tecla('U',40,330); R('passagem',j.local())
r2(54,36,'c1_norte')
j.ir(('rota2',46,35)); j.tecla('L',12,20); j.espera(60); R('Rui',j.vencer(V+'c2_rui')); j.foto(V+'c3_rui.png'); R(j.local())
r2(39,31,'c4_ponte_sul'); j.falar(('rota2',41,32),'U',2,V+'c5_mulher'); r2(38,27,'c6_ponte'); r2(39,24,'c7_ponte_norte'); r2(30,20,'c8_caminho')
j.ir(('rota2',18,21)); j.tecla('L',12,20); j.espera(60); R('Quim',j.vencer(V+'d1_quim')); R(j.local())
r2(6,18,'d2_termas'); j.tecla('U',40,330); j.foto(V+'d3_dentro.png'); R(j.pos())

[j.tecla('U',14,6) for _ in range(2)]; j.falar_aqui=None; j.tecla('U',4,20); j.tecla('A',6,150); j.foto(V+'d4_cura.png'); j.martela('A',14,60); j.martela('B',10,40); j.foto(V+'d5_cura.png'); R(j.pos())
j.atravessar('D'); R('fora das termas',j.local()); j.foto(V+'d6_fora.png')

j.falar(('rota2',8,21),'L',1,V+'e1_tanque'); j.falar(('rota2',10,19),'D',1,V+'e2_placa'); r2(13,14,'e3_subida'); r2(20,13,'e4_erva')
j.ir(('rota2',27,14)); j.tecla('R',12,20); j.espera(60); R('Falcao',j.vencer(V+'f1_falcao')); R(j.local()); j.foto(V+'f2.png')
j.falar(('rota2',32,8),'U',3,V+'g1_item'); r2(27,16,'g2_socalco_cima'); r2(42,12,'g3_passagem'); j.falar(('rota2',44,13),'U',1,V+'g4_placa')
j.falar(('rota2',48,13),'U',1,V+'h1_placa'); r2(53,16,'h2_citania'); r2(57,17,'h3_citania'); j.falar(('rota2',52,16),'U',1,V+'h4_casa'); j.falar(('rota2',59,13),'R',3,V+'h5_item')
j.ir(('rota2',42,11)); j.tecla('U',40,330); [j.tecla('U',14,6) for _ in range(8)]; j.espera(20); j.foto(V+'i1_agente.png'); R(j.pos()); j.tecla('A',6,90); j.foto(V+'i2_agente.png'); j.martela('B',8,40); j.atravessar('D'); R('volta',j.local())
r2(30,16,'k1'); j.tecla('D',20,60); j.espera(40); R('socalco',j.local()); j.foto(V+'k2_salto.png'); a=j.local(); j.tecla('U',20,40); R('nao sobe',a==j.local())
r2(38,33); r2(33,33,'l1_erva'); r2(59,35,'l2_erva'); j.ir(('rota2',54,38)); j.tecla('D',40,330); R(j.pos()); j.atravessar('D'); R(j.local())
j.falar(('rota2',45,50),'L',3,V+'m1_item'); vai('guim',4,54,'m2_guimaraes')
