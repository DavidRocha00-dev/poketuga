"""Textos de Braga (556), do ginasio (558), das casas (560) e das pessoas do Centro (559) e da loja (557). Correr DEPOIS de aplicar_texto.py."""
import sys; sys.path.insert(0, '/home/claude/hg/portugal/texto')
from vila_texto import fala, N, SN
T = '/home/claude/hg/portugal/texto'; DEST = '/home/claude/hg/hg-engine/data/text/custom'
BRAGA = ['', 'Braga\\nA cidade dos arcebispos', 'Ginásio Pokémon de Braga\\nLíder: Hortênsia, jardineira-chefe', 'Rota 3\\nBraga - Vila Real', 'Estrada de Viana\\nFechada', 'Bom Jesus do Monte\\nEscadório e elevador',
         'Rua do Souto\\nSé e Arco da Porta Nova', '', '', '',
         'Palácio do Raio. A casa mais azul da cidade.|Está tudo fechado à chave.', 'Theatro Circo. Hoje não há espetáculo.', 'A Arcada.|O café por baixo dos arcos ainda está em obras.', 'Torre de Menagem. É o que resta do castelo de Braga.|A porta está trancada.',
         'Sé de Braga. É mais antiga do que o próprio país.|Lá dentro ouve-se o órgão, mas a porta não abre.', 'Arco da Porta Nova. Nunca teve portas.|Diz-se que é por isso que quem é de Braga as deixa abertas.', 'Bom Jesus do Monte. A igreja está fechada.|Mas a vista cá de cima vale a subida.',
         'O chafariz da Praça da República.', 'Uma fonte do escadório. A água cai dos olhos de uma cara de pedra.', 'Fonte do Ídolo. Está aqui desde os romanos.|A pedra tem letras gastas que já ninguém lê bem.',
         'A Rota 3 vai para Vila Real, pela serra.|Só deixo passar quem tem o crachá do ginásio de Braga.', 'A estrada de Viana está cortada.|Veio um nevoeiro do mar e não levanta há dias.',
         'De dia, Braga cheira a flores. À noite cheira a chuva.', 'Mais velho que a Sé de Braga... Já ouviste dizer isto?|É o que dizem de mim!', 'Se levares os Pokémon cansados, o Centro é na Avenida, do lado direito de quem sobe.',
         'Compra Poções na loja antes de ires ao ginásio.|A Hortênsia não perdoa!', 'A Rua do Souto é a mais comprida de Braga.|Vai dar ao Arco da Porta Nova.', 'A Hortênsia trata deste jardim sozinha.|O ginásio é a estufa, lá ao cimo.',
         'Uf... São mais de quinhentos degraus!|Na próxima vou de elevador.', 'Daqui vê-se Braga inteira.|Nos dias limpos, dizem que se vê o mar.', 'No rio Este já não há quem pesque como dantes.|Mas eu cá venho todos os dias.',
         'O elevador do Bom Jesus anda a água: enche-se a cabina de cima e ela puxa a de baixo.|Queres subir? ' + SN, 'Queres descer de elevador? ' + SN, 'Então vai pelas escadas. Faz bem às pernas!',
         'O crachá da Hortênsia! Muito bem.|Podes passar. Lá em cima, na serra, faz vento a sério!',
         'A fonte do Largo do Paço.|O pelicano lá em cima parece que está à espera de peixe.', 'Dantes viviam aqui os arcebispos.|Agora há livros até ao teto, mas é preciso fazer pouco barulho.']
GINASIO = ['Hortênsia: Bem-vindo à minha estufa!|Eu sou a Hortênsia, jardineira-chefe de Braga e líder deste ginásio.|Dizem que as flores são delicadas.|Vamos ver se dizes o mesmo daqui a cinco minutos!|',
           'Hortênsia: Ora esta... Fiquei sem pétalas!|Perder também faz parte. No inverno poda-se, na primavera volta tudo mais forte.|Toma o crachá deste ginásio. É teu por direito.|', f'{N} recebeu o Crachá da Hortênsia!',
           'Hortênsia: Com este crachá, os Pokémon até ao nível 20 obedecem-te sempre, mesmo os que vieram de trocas.|E leva também isto.|',
           'Hortênsia: É a TM009, Bullet Seed.|Uma TM só ensina um golpe: escolhe bem a quem a dás.|O próximo ginásio é em Bragança. Segue pela Rota 3.', 'Hortênsia: O próximo ginásio é em Bragança. Segue pela Rota 3.|E passa por cá na primavera, que o jardim fica outro!',
           'Ora viva, futuro campeão!|A Hortênsia só usa Pokémon de Planta.|Fogo, Voador, Inseto e Gelo dão-lhe conta das flores.|Água e Terra é que não!', 'Que combate! Sais daqui a cheirar a rosas e com um crachá ao peito!',
           'Ginásio Pokémon de Braga', f'Ginásio Pokémon de Braga|Líder: Hortênsia. Treinadores aprovados: {N}', 'Não tens espaço na mochila. Arruma-a e volta cá.']
CASAS = ['Fui eu que plantei as primeiras flores do Jardim de Santa Bárbara.|A Hortênsia era a minha aprendiz. Agora é ela que me ensina!', 'Os azulejos da fachada são todos pintados à mão.|Há um que está ao contrário. Já o encontraste?', 'Da minha janela vê-se o Bom Jesus.|Ao fim da tarde fica todo dourado.',
         'O rio Este passa mesmo aqui à porta. No inverno, até se ouve da cama.', 'A minha avó dizia que a Sé já cá estava antes de haver Portugal.|E tinha razão!', 'Quando era novo, subia o escadório a correr.|Agora vou de elevador, que também tem a sua graça.']
CENTRO = {10: 'Foi um tal Bill que inventou o sistema de guardar Pokémon no PC.|Podes usá-lo ali, ao lado da receção.', 11: 'Aqui há três anos, andava por aí um bando chamado Team Rocket.|Faziam mal aos Pokémon.|Mas o que é mau não dura!|Um rapaz deu-lhes uma lição e acabou-se o bando.', 12: 'Os Pokémon são espertos.|Um Pokémon de troca pode não te obedecer logo, se não tiveres crachás que cheguem.'}
LOJA = {1: 'Quando se apanha um Pokémon, ele pode ser fraco.|Mas com o tempo vai crescendo.|O importante é tratá-lo com carinho.', 2: 'Os Pokémon podem levar objetos, como uma Poção ou um Antídoto.|Mas não sabem usar as coisas feitas pelas pessoas.'}
def orig(n): return open(f'{T}/orig_{n}.txt', encoding='utf-8', newline='').read().split('\r\n')
def gravar(n, m): open(f'{DEST}/{n}.txt', 'w', encoding='utf-8', newline='').write('\r\n'.join(m) + '\r\n')
placa = lambda t: t if '\\n' in t else fala(t, '')
fim = lambda t: '\\r' if t.endswith('|') else ''
gravar('556', [placa(t) for t in BRAGA]); gravar('558', [fala(t.rstrip('|'), '') + fim(t) for t in GINASIO]); gravar('560', [fala(t, '') for t in CASAS])
for n, d in (('559', CENTRO), ('557', LOJA)):
    m = orig(n); m.pop()
    for k, t in d.items(): m[k - 1] = fala(t, '')
    gravar(n, m)
m = open(f'{DEST}/279.txt', encoding='utf-8', newline='').read(); assert m.count('Violet City') == 1; open(f'{DEST}/279.txt', 'w', encoding='utf-8', newline='').write(m.replace('Violet City', 'Braga'))
for n in ('556', '558', '560', '557', '559'):
    for l in open(f'{DEST}/{n}.txt', encoding='utf-8', newline='').read().split('\r\n'):
        import re
        for p in re.split(r'\\[nrf]', l.replace(N, 'x' * 8).replace(SN, '')):
            if len(p) > 38 and n in ('556', '558', '560'): print('LINHA COMPRIDA', n, len(p), p)
