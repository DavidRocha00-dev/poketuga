"""Textos da Rota 1, das casas de passagem, da quinta e das saidas de Entre-os-Rios. Correr DEPOIS de aplicar_texto.py."""
T = '/home/claude/hg/portugal/texto'; DEST = '/home/claude/hg/hg-engine/data/text/custom'
NOME = '{STRVAR_1 3, 0, 0}'
R1 = [f'Lyra: {NOME}! Espera por mim!\\rJá tens o teu Pokémon!\\r', f'Ethan: {NOME}! Espera por mim!\\rJá tens o teu Pokémon!\\r',
      'Lyra: Sabes apanhar Pokémon\\nselvagens com Poké Balls?\\rVê como se faz!\\r', 'Ethan: Sabes apanhar Pokémon\\nselvagens com Poké Balls?\\rVê como se faz!\\r',
      'Lyra: É assim!\\rPrimeiro cansa-se o Pokémon,\\ndepois atira-se a Poké Ball.\\rToma, leva estas.\\r', 'Ethan: É assim!\\rPrimeiro cansa-se o Pokémon,\\ndepois atira-se a Poké Ball.\\rToma, leva estas.\\r',
      'Lyra: Guimarães é sempre em frente,\\npelo caminho de terra.\\rAté já!\\r', 'Ethan: Guimarães é sempre em frente,\\npelo caminho de terra.\\rAté já!\\r',
      'Este é o Tâmega. Desce até\\nEntre-os-Rios e mete-se no Douro.\\rQuem tem rio à porta\\ntem de saber pescar. Toma!\\r',
      'Vira-te para a água, lança a linha\\ne espera que piquem.',
      'Rota 1\\nEntre-os-Rios - Guimarães', 'Rota 1\\nGuimarães, já a seguir', 'Quinta do Tâmega\\nVinho verde da casa',
      'Estas videiras são do meu avô.\\rSe a tua equipa vier cansada,\\nfala com a minha mãe, lá dentro.',
      'Umas alminhas à beira do caminho.\\rAlguém deixou aqui flores frescas.',
      'Um cruzeiro de granito,\\ncheio de musgo do lado norte.',
      'Um espigueiro. Guarda o milho\\nlonge da chuva e dos ratos.']
PASSAGEM = ['Os socalcos não se sobem.\\rMas podes saltar para baixo\\ne poupar caminho.',
            'De noite aparecem Pokémon\\nque de dia ninguém vê.\\rVolta cá a outras horas!',
            'Guimarães fica já aqui ao lado.\\rSobe ao castelo:\\nfoi lá que tudo começou.']
QUINTA = ['Ai, filho, que ar cansado!\\rSenta-te, que os teus Pokémon\\ntambém precisam de sossego.\\r',
          'Pronto, estão como novos.\\rVolta amanhã, se precisares.', 'Por hoje já descansaram.\\rEm Guimarães há um Centro Pokémon.', '']
def gravar(n, m):
    orig = open(f'{T}/orig_{n}.txt', encoding='utf-8', newline='').read()
    open(f'{DEST}/{n}.txt', 'w', encoding='utf-8', newline='').write('\r\n'.join(m) + ('\r\n' if orig.endswith('\r\n') else ''))
gravar('373', R1); gravar('374', PASSAGEM); gravar('376', QUINTA)
m = open(f'{DEST}/542.txt', encoding='utf-8', newline='').read().split('\r\n')
if m[-1] == '': m.pop()
m = m[:38]; assert len(m) == 38, len(m)
m += ['A estrada do Porto está fechada.\\rNão se vê um palmo à frente\\ncom este nevoeiro.', 'A estrada da Régua está cortada.\\rCaiu um muro em cima do caminho.',
      'Capela da vila. A porta só abre\\nem dia de festa.', 'Um chafariz de granito.\\rA água vem fresca, mesmo no verão.',
      'Um barco rabelo, carregado de pipas.\\rAntes da estrada, o vinho descia\\no Douro nestes barcos até ao Porto.']
m = m[:43]; assert len(m) == 43, len(m)
m += [f'Lyra: Olá, {NOME}!\\rDesculpa lá o meu Marill,\\nnão para quieto um segundo.\\rO professor Elm anda à tua procura.\\nEle está no laboratório.\\r', f'Ethan: Olá, {NOME}!\\rDesculpa lá o meu Marill,\\nnão para quieto um segundo.\\rO professor Elm anda à tua procura.\\nEle está no laboratório.\\r']
gravar('542', m)
for n in ('373', '374', '376', '542'):
    for l in open(f'{DEST}/{n}.txt', encoding='utf-8').read().split('\n'):
        for p in l.replace('\\r', '\\n').split('\\n'):
            if n != '542' and len(p.replace(NOME, 'x' * 7)) > 38: print('LINHA COMPRIDA', n, len(p), p)
