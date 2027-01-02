# funcoes: abana(zona,x,y,nome): vai para baixo da arvore e da cabecadas ate cair um Pokemon
def abana(z,x,y,nome,mx=14):
    for _ in range(5):
        if j.ir((z,x,y),max_parado=14): break
        j.vencer(); j.martela('B',8,40)
    R('debaixo',j.local()); j.tecla('U',3,20)
    for k in range(mx):
        j.tecla('A',6,120)
        if k==0: f('_'+nome+'_perg')
        j.tecla('A',6,90); j.tecla('A',6,60)
        if k==0: f('_'+nome+'_perg2')
        j.tecla('A',6,160)
        if not j.na_rua(): break
        f('_'+nome+'_nada') if k<2 else None
        for _ in range(3): j.tecla('B',6,40)
    R(nome,'tentativas',k+1,'combate' if not j.na_rua() else 'NADA'); j.espera(700); j.martela('B',2,60); f('_'+nome)
    for _ in range(25):
        if j.na_rua(): break
        j.tecla('B',5,50); j.toca(128,178); j.espera(60)
    j.martela('B',6,40)
