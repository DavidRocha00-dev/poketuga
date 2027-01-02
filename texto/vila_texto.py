"""Falas em portugues de Entre-os-Rios (rua, casas, laboratorio) e de Guimaraes (Centro, loja, casas). Correr depois de aplicar_texto.py e antes de rota1_texto.py.
Escreve-se por paragrafos separados por |; as linhas sao partidas aqui (36 letras) e o fim (\\r) e as marcas do original mantem-se."""
import re
T = '/home/claude/hg/portugal/texto'; DEST = '/home/claude/hg/hg-engine/data/text/custom'
N = '{STRVAR_1 3, 0, 0}'; P = '{STRVAR_1 0, 1, 0}'; SN = '{YESNO 0}'
def tam(p): return len(re.sub(r'\{STRVAR[^}]*\}', 'x' * 8, re.sub(r'\{(YESNO|COLOR)[^}]*\}', '', p)))
def partir(par, larg=36):
    par = par.replace(N, N.replace(' ', '\0')).replace(P, P.replace(' ', '\0')).replace('{YESNO 0}', '{YESNO\0000}').replace('{STRVAR_1 1, 1, 0}', '{STRVAR_1\0001,\0001,\0000}')
    lin = ['']
    for w in par.split(' '):
        c = (lin[-1] + ' ' + w).strip(); real = c.replace('\0', ' ')
        if tam(real) <= larg: lin[-1] = c
        else: lin.append(w)
    lin = [l.replace('\0', ' ') for l in lin]; s = lin[0]
    for i, l in enumerate(lin[1:]): s += ('\\n' if i == 0 else '\\f') + l
    return s
def fala(t, orig):
    s = '\\r'.join(partir(p.strip()) for p in t.split('|')); fim = re.search(r'(\\r|\\n)+$', orig)
    return s + (fim.group(0) if fim else '')
ELM_A = (f'Prof. Elm: Olá, {N}! Estava à tua espera!|Sabes alguma coisa da minha investigação?|Hoje em dia, os Pokémon andam dentro das Poké Balls.|Mas antes de haver Poké Balls, as pessoas andavam com eles ao lado. Como faz ',
         '!|As Poké Balls dão jeito: levam-se muitos Pokémon.|Mas andar ao lado deles também há de ter vantagens.|Talvez tenha a ver com a forma como crescem e evoluem...|Por isso, vou dar-te um Pokémon!|Leva-o contigo, fora da Poké Ball, e vê se isso cria algum laço especial entre vocês.|Naquela máquina há uns Pokémon à escolha...')
PT = {
 '542': {1: 'Que Pokégear tão bonito!', 2: f'Espera, {N}!', 3: f'Espera, {N}!', 4: 'Onde é que pensas que vais?', 5: 'É perigoso sair sem um Pokémon!|No caminho para Guimarães saltam Pokémon selvagens da erva.', 6: 'Ai, o teu Pokémon é tão querido! Quem me dera ter um!',
         7: f'Olá, {N}! Vais sair outra vez?|Avisa a tua mãe antes de ires.', 8: f'Olá, {N}! Vais sair outra vez?|Avisa a tua mãe antes de ires.', 9: 'Liga à tua mãe pelo Pokégear, para ela saber de ti.', 10: 'Gosto da tua mochila!', 11: 'Espera aí!', 12: 'Deixaste o Pokégear em casa?|Vai perguntar à tua mãe.',
         13: f'Então, {N}!|Ouvi dizer que o professor Elm descobriu uns Pokémon novos.', 14: '...|Então é este o famoso laboratório do Elm...', 15: '...Que é que estás a olhar?',
         16: f'Lyra: {N}!|Então escolheste... {P}!|Que Pokémon tão giro!|Se andares com ele ao lado, fica mais teu amigo.|Vai mostrá-lo à tua mãe!', 17: f'Ethan: {N}!|Então escolheste... {P}!|Que Pokémon tão fixe!|Se andares com ele ao lado, fica mais teu amigo.|Vai mostrá-lo à tua mãe!',
         18: 'Prof. Elm: Espera um segundo!', 19: 'Ia-me esquecendo de uma coisa... Toma, fica com o meu número.', 20: f'{N} guardou o número do Prof. Elm no Pokégear!', 21: 'Prof. Elm: Se houver novidades, eu ligo-te.',
         22: '{STRVAR_1 1, 0, 0}! Onde vais?', 23: 'O professor Elm está à tua espera. Diz que tem uma coisa para te dar.', 24: 'Não me ouviste? O professor Elm está à tua espera!', 25: 'Olha que eu zango-me!',
         28: f'Lyra: Olá, {N}!', 29: f'Ethan: Olá, {N}!', 30: f'Onde é que pensas que vais, {N}?', 31: f'Onde é que pensas que vais, {N}?', 32: 'Lyra: Hum... Acho que o meu Pokémon anda a engordar...', 33: 'Ethan: Hum... Acho que o meu Pokémon anda a engordar...', 34: 'MARILL: Murfu.'},
 '543': {1: ELM_A[0] + 'a tua amiga Lyra' + ELM_A[1], 2: ELM_A[0] + 'o teu amigo Ethan' + ELM_A[1], 3: 'Prof. Elm: Olha! Recebi um email!', 4: 'Prof. Elm: ... Hum... Pois... Está bem...',
         5: 'Prof. Elm: Ouve, tenho um conhecido a quem chamam Sr. Pokémon.|Está sempre a encontrar coisas estranhas e a gabar-se delas.|Mandou-me agora um email a dizer que desta vez é a sério.|Deve ser outro ovo de Pokémon, mas nós aqui não temos mãos a medir...|Espera! Já sei!|Podes ir tu no nosso lugar?|Escolhe um dos Pokémon que estão ali.',
         6: 'Prof. Elm: Se aparecer um Pokémon selvagem, põe o teu a combater!', 7: 'Prof. Elm: Onde vais? As Poké Balls estão naquela máquina.', 8: f'{N} recebeu {P} do Prof. Elm!', 9: f'Queres dar uma alcunha a {P}? {SN}', 10: 'A alcunha é {STRVAR_1 1, 1, 0}? ' + SN,
         11: 'Prof. Elm: Que tal andar com o teu Pokémon? Nada mau, pois não?|Podes levá-lo assim até à casa do Sr. Pokémon.|Se ele se magoar...', 12: 'Trata-o nesta máquina.|É muito fácil: basta usares o PC da minha secretária!',
         13: f'Prof. Elm: O Sr. Pokémon corre tudo à procura de raridades.|A casa dele fica para lá de Guimarães.|Conto contigo, {N}!', 14: f'Prof. Elm: O Sr. Pokémon corre tudo à procura de raridades.|A casa dele fica para lá de Guimarães.|Conto contigo, {N}!',
         15: 'Este PC está ligado à máquina de curar!', 16: 'Restam dois Pokémon valiosos! ...Mas são do Prof. Elm.', 17: 'Resta um Pokémon valioso! Agora está atrás de um vidro grosso, para não lhe acontecer nada.', 18: 'Já não há Pokémon valiosos...|A quem terá o Prof. Elm dado o último?',
         19: 'Hã? Eu? Eu não sou o professor.|Ele está ao fundo da sala.', 20: f'{N}, leva isto. Vai fazer-te falta pelo caminho.', 21: f'{N}, leva isto. Vai fazer-te falta pelo caminho.', 22: 'Os Pokémon no início são fracos.|Se o teu estiver em perigo, usa logo uma Poção.', 23: 'Os Pokémon no início são fracos.|Se o teu estiver em perigo, usa logo uma Poção.',
         41: 'Prof. Elm: Não desistas! Se souber mais do ovo, ligo-te!', 93: 'Queres curar os teus Pokémon? ' + SN, 94: f'{N} abriu um livro.|Dica de viagem 1: carrega em A.|Dá para ver coisas, falar com as pessoas e muito mais.', 95: f'{N} abriu um livro.|Dica de viagem 2: o Cartão de Treinador é a tua identificação em viagem.|Grava a tua aventura em SAVE!',
         96: f'{N} abriu um livro.|Dica de viagem 3: os objetos da mochila estão arrumados por categorias.', 97: f'{N} abriu um livro.|Dica de viagem 4: o Pokégear dá muito jeito.|Serve para telefonar, ouvir rádio, ver o mapa e muito mais.', 98: 'Está aqui um papel... Se um Pokémon estiver a evoluir, podes travá-lo.|Carrega em B durante a evolução.'},
 '544': {1: f'Olá, {N}!|O meu marido anda sempre tão ocupado... Espero que esteja bem.|Quando se mete na investigação, até se esquece de comer.', 2: f'Olá, {N}!|O meu marido anda sempre tão ocupado... Espero que esteja bem.|Quando se mete na investigação, até se esquece de comer.', 3: 'Quando for grande, vou ajudar o meu pai!|Vou ser um grande Professor Pokémon!',
         4: '“Pokémon. De onde vêm eles? Para onde vão?|Porque é que nunca ninguém viu nascer um Pokémon?|Quero saber! Vou dedicar a vida a estudá-los!”|...|É um dos trabalhos do Prof. Elm.'},
 '545': {1: f'Olá, {N}! Até que enfim que acordaste.|A tua amiga Lyra esteve cá agora mesmo.|Anda a jogar às escondidas com o MARILL dela.|Ah, já me esquecia! O nosso vizinho, o professor Elm, anda à tua procura.|Diz que te quer pedir um favor.|Sabes onde é o laboratório? É já ao pé do rio, com umas escadas ao lado.|Olha, tens tudo o que precisas para sair? Toma, leva esta mochila...',
         2: f'Olá, {N}! Até que enfim que acordaste.|O teu amigo Ethan esteve cá agora mesmo.|Anda a jogar às escondidas com o MARILL dele.|Ah, já me esquecia! O nosso vizinho, o professor Elm, anda à tua procura.|Diz que te quer pedir um favor.|Sabes onde é o laboratório? É já ao pé do rio, com umas escadas ao lado.|Olha, tens tudo o que precisas para sair? Toma, leva esta mochila...',
         3: 'Este é o teu Cartão de Treinador...', 4: 'Aqui podes gravar a tua aventura...', 5: 'E isto também dá muito jeito...', 6: 'Vai tocando nos botões que aprendes num instante.', 7: 'O professor Elm está à tua espera. Vai lá ajudá-lo, sim?',
         8: f'Ah! {N}! Que Pokémon tão querido.|Foi o professor Elm que to deu?|O professor tem uma tarefa para ti? Que tarefa?|...|Estou a ver. Parece difícil.|Mas se ele te pediu a ti, é porque é importante!|Ah, é verdade! Já me esquecia!|O teu Pokégear voltou do arranjo!|Toma!', 9: f'{N} recebeu o Pokégear!', 10: 'O Pokémon Gear, ou Pokégear, faz falta a qualquer Treinador.', 11: 'E sabes que mais? Também dá para telefonar.|Lembras-te como se faz? ' + SN,
         12: 'É só ligar o Pokégear e tocar no botão do telefone, está bem?', 13: 'Escolhe POKéGEAR no ecrã de baixo e depois toca no botão do telefone.', 14: 'As pessoas a quem podes ligar ficam logo guardadas.|Escolhes uma e já está.|Quem diria que telefonar é tão fácil!',
         15: 'Então?|Não sabes ir para casa do Sr. Pokémon?|Fica para lá de Guimarães. Tem cuidado contigo.', 16: '... Então vais mesmo partir à aventura...|Está bem! Eu também ajudo.|Já sei! Do dinheiro que ganhares, guardo-te uma parte.|Numa viagem grande, faz sempre falta.|Queres que te guarde o dinheiro? ' + SN,
         17: f'Quero ajudar-te na aventura, {N}.|Já sei! Do dinheiro que ganhares, guardo-te uma parte.|Numa viagem grande, faz sempre falta.|Queres que te guarde o dinheiro? ' + SN, 18: 'Está bem, eu guardo-to.|Tem cuidado.|Os Pokémon são teus amigos. Juntos conseguem tudo!|Vá, vai lá!', 19: 'Está bem, mas tem cuidado.|Os Pokémon são teus amigos. Juntos conseguem tudo!|Vá, vai lá!',
         20: f'Força, {N}! Estou sempre aqui para ti!', 21: 'Olá! Que bom ver-te em casa!|Tens o quarto limpo e arrumado. Ou...|Vens por causa do dinheiro? ' + SN, 22: 'Faz o que puderes.', 23: 'Olha! Não tens dinheiro guardado.', 24: 'O teu dinheiro está bem guardado! Cuida de ti!', 25: f'{N}, pensa bem no que gastas!', 26: 'Queres guardar dinheiro? ' + SN,
         27: 'Olha! Já não tens dinheiro para guardar.|Não o gastes em disparates, está bem?|Sei que tens juízo!', 28: 'Já tenho muito guardado. Não cabe mais.', 29: 'Já tens dinheiro a mais contigo. Não te dou mais.', 30: 'LEVANTAR', 31: 'GUARDAR', 32: 'MUDAR', 33: 'SAIR', 34: f'Olá, {N}!|O professor Elm diz que tem uma coisa para te dar!', 35: 'O professor Elm diz que tem uma coisa para te dar.|Porque não passas no laboratório?',
         36: 'Está a dar um filme!|Dois rapazes procuram um tesouro numa gruta!|É melhor eu ir andando...', 37: 'Bacalhau à Brás! A especialidade da mãe!', 38: 'O lava-loiça a brilhar! A mãe gosta dele limpo.', 39: 'O que há no frigorífico...?|Muita água e limonada fresquinha!'},
 '546': {1: f'{N} ligou o PC e foi ver o correio!', 2: 'Não há cartas...', 3: 'É uma Wii! Também faz sucesso por cá!'},
 '547': {1: 'O PIKACHU é um Pokémon evoluído.|...Quem descobriu isso foi o professor Elm.|Fiquei de boca aberta.|Ele é famoso por estudar a evolução dos Pokémon.|Ai...|Quem me dera ser investigador como ele...'},
 '548': {k: v for ks, v in (((1,), f'Olá, {N}! A Lyra está lá em cima.|Está a brincar com os Pokémon dela, como sempre.|Não trouxeste o teu... Pokémon? ...Ai, que cabeça a minha.|Ainda não tens nenhum.|Não leves a mal, {N}.'), ((2,), f'Olá, {N}! O Ethan está lá em cima.|Está a brincar com os Pokémon dele, como sempre.|Não trouxeste o teu... Pokémon? ...Ai, que cabeça a minha.|Ainda não tens nenhum.|Não leves a mal, {N}.'),
         ((3,), f'Olá, {N}! A Lyra não está.|Anda a ajudar o professor. Tem mais que fazer do que eu!'), ((4,), f'Olá, {N}! O Ethan não está.|Anda a ajudar o professor. Tem mais que fazer do que eu!'), ((5,), f'Olá, {N}! A Lyra está lá em cima.|Está a brincar com os Pokémon dela, como sempre.'), ((6,), f'Olá, {N}! O Ethan está lá em cima.|Está a brincar com os Pokémon dele, como sempre.')) for k in ks},
 '551': {1: 'Já há Poké Balls! Agora sim, vou apanhar Pokémon!', 2: 'Já há Poké Balls! Agora sim, vou apanhar Pokémon!', 3: 'Andava eu na erva alta e um Pokémon Inseto envenenou o meu!|Continuei a andar e ele quase desmaiou.|Leva sempre um Antídoto.'},
 '552': {1: 'Que maravilha. Guardo os Pokémon que quiser, e de graça.', 2: 'Aquele PC é para todos os Treinadores.', 3: 'O Centro de Comunicação lá em cima é novo.|Mas ainda não o acabaram.', 4: 'O Centro de Comunicação lá em cima é novo.|Já lá troquei Pokémon!', 5: 'Bem-vindo à Sala de União.|...Ah, estava só a decorar a frase.|Ainda falta um bocado para abrirmos.', 6: 'Bem-vindo ao Coliseu.|...Ah, estava só a decorar a frase.|Ainda falta um bocado para abrirmos.'},
 '553': {1: 'Queres saber se és bom Treinador?|Então vai aos Ginásios do país e junta os Crachás.', 2: 'Quando for grande, vou ser Líder de Ginásio!|Ponho os meus Pokémon a combater com os dos meus amigos, para ficarem mais fortes!'},
 '554': {1: 'Quando eu era novo, era cá um Treinador!|Ouve um conselho: apanha muitos Pokémon!|Mas contigo só podes levar seis.|Os outros vão para o PC.|De lá não fogem, podes ficar descansado.|E nunca te esqueças: trata-os a todos com carinho!'},
 '555': {1: 'Os Pokémon ganham experiência nos combates e mudam de forma.', 2: 'Cada Pokémon tem a sua natureza, e isso mexe com a força dele!'},
}
_POKE, _FOLHAS, _FALTAM, _PREMIO = '{STRVAR_1 0, 1, 0}', '{STRVAR_1 50, 1, 0}', '{STRVAR_1 50, 2, 0}', '{STRVAR_1 1, 1, 0}'
_FALAR = 'Vai falando com ele pelo caminho, que a amizade cresce assim!|...'
_QUARTO = {        # quarto da Lyra (ou do Ethan, se o jogador for a rapariga): (linha da Lyra, linha do Ethan): fala
 (1, 2): f'{N}!|O professor Elm anda à tua procura.|Já foste ao laboratório dele?',
 (3, 4): f'O meu MARILL é um amor...|Mas o teu {_POKE} também tem muita pinta, {N}!',
 (6, 7): f'Já reparaste? Com os Pokémon ao lado, passear tem outra graça!|{N}! Vai a sítios diferentes e fala com os teus Pokémon!|Vais ver o que descobres sobre eles!',
 (8, 9): f'Olá, {N}! Como estão os teus Pokémon?|Não te esqueças de falar com...|Olha lá! O teu Pokémon traz uma folha...|Será uma Folha Brilhante?|Dizem os antigos que só as encontram os Pokémon muito amigos das pessoas...|E quem juntava cinco fazia com elas uma coroa linda.|Que maravilha! Eu sabia que ias conseguir uma, {N}!|Quando achares outra, mostra-me!',
 (10, 11): f'Olá, {N}! Como está o Pokémon que anda contigo?|{_FALAR}|Oh! Encontraste uma Folha Brilhante! Deixa ver!|Ena! Já juntaste...|{_FOLHAS}!|Boa, continua assim! Folhas que faltam: {_FALTAM}!',
 (12, 13): f'Olá, {N}! Como está o Pokémon que anda contigo?|{_FALAR}|Ena! Já tens as cinco Folhas Brilhantes!|Dá cá, que eu faço-te uma coroa com elas!|E mais... Leva também isto!',
 (14, 15): 'Que a amizade com os teus Pokémon dure muitos anos!',
 (16, 17): f'Olá, {N}! Como está o teu Pokémon?|{_FALAR}|Ah, já percebi.|Vens saber do prémio com o teu {_PREMIO}?'}
PT['549'] = {**{l: q + ': ' + t for ks, t in _QUARTO.items() for l, q in zip(ks, ('Lyra', 'Ethan'))}, 5: 'MARILL: Rilurilu.', 18: 'É uma consola!|Também há disto por cá!', 19: 'Não se mexe no PC dos outros!'}
# falas novas, a seguir as do original (casa: a mae da o mapa; ver mapa/casa_guiao.py)
MAIS = {'545': ['Olha, e leva também isto!|É o mapa da nossa região. Era do teu avô, que a correu toda a pé.\\r', f'{N} recebeu o Mapa da mãe!', 'Está nos objetos importantes da mochila.|Mostra as terras todas e diz-te onde estás. Assim não te perdes!\\r', 'E agora vai, que o professor Elm está à tua espera. Ajuda-o, sim?',
    'E não vás com esses chinelos!|Comprei-te umas sapatilhas de corrida.\\r', f'{N} recebeu as Sapatilhas de Corrida da mãe!', 'Carrega em B enquanto andas e já vais a correr.|Também há um botão para isso no ecrã de baixo.|Mas olha para a frente, está bem?\\r'],
  '543': ['Prof. Elm: Ah, e antes que vás! Isto é para ti.|É uma Pokédex. Regista sozinha todos os Pokémon que encontrares.\\r', f'{N} recebeu a Pokédex do Prof. Elm!', 'Prof. Elm: Ninguém a completou ainda com os Pokémon desta região.|Gostava que fosses tu!\\r']}
if __name__ == '__main__':
    for n, d in PT.items():
        orig = open(f'{T}/orig_{n}.txt', encoding='utf-8', newline='').read(); m = orig.split('\r\n'); fim = m.pop() if m[-1] == '' else None
        try: atual = open(f'{DEST}/{n}.txt', encoding='utf-8', newline='').read().split('\r\n')[:len(m)] if n in ('542',) else list(m)
        except FileNotFoundError: atual = list(m)
        for k, t in d.items():
            novo = fala(t, m[k - 1]); a = sorted(re.findall(r'\{STRVAR[^}]*\}', m[k - 1])); b = sorted(re.findall(r'\{STRVAR[^}]*\}', novo))
            if not set(b) <= set(a): print('MARCAS', n, k, a, b)
            if ('{YESNO' in m[k - 1]) != ('{YESNO' in novo): print('SIM/NAO', n, k)
            atual[k - 1] = novo
        atual += [fala(t, '') for t in MAIS.get(n, ())]
        open(f'{DEST}/{n}.txt', 'w', encoding='utf-8', newline='').write('\r\n'.join(atual) + ('\r\n' if fim is not None else ''))
    # escolha do inicial (190), objetos apanhados do chao (199, 210) e frases comuns do hg-engine (040): so as linhas em portugues, por numero de linha
    import json, subprocess
    H = '/home/claude/hg/hg-engine'
    for k, linhas in json.load(open(f'{T}/comuns.json', encoding='utf-8')).items():
        t = subprocess.run(['git', '-C', H, 'show', 'HEAD:data/text/040.txt'], capture_output=True).stdout.decode() if k == '040' else open(f'{T}/orig_{k}.txt', encoding='utf-8', newline='').read()
        l = t.replace('\r\n', '\n').split('\n')
        for i, novo in linhas.items(): l[int(i)] = novo
        # sempre CRLF: com LF o montador salta as linhas vazias e desalinha tudo
        open(H + '/data/text/040.txt' if k == '040' else f'{DEST}/{k}.txt', 'wb').write('\r\n'.join(l).encode())
