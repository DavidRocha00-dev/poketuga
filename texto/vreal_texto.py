"""Textos de Vila Real: rua e casas de passagem (564), casas (570), Mateus (571), gente do Centro (568) e da loja (565). Correr DEPOIS de rota3_texto.py."""
import re, sys; sys.path.insert(0, '/home/claude/hg/portugal/texto')
from vila_texto import fala, N, SN
T = '/home/claude/hg/portugal/texto'; DEST = '/home/claude/hg/hg-engine/data/text/custom'
RUA = ['', 'Vila Real\\nEntre o Corgo e o Cabril', 'Palácio de Mateus\\nEntrada pela frente do lago', 'Rota 4\\nVila Real - Bragança', 'Vila Velha\\nMiradouro e museu', 'Passadiços do Corgo\\nPelas escadas', 'Bairro dos Ferreiros\\nPonte para Mateus', '', '', '',
       'Câmara Municipal de Vila Real.|A escadaria veio de um convento antigo. Hoje já está tudo fechado.', 'Sé de Vila Real.|Lá dentro está escuro e cheira a cera. A porta não abre.', 'Capela Nova. Está mesmo entalada entre duas ruas!|A porta está fechada.',
       'Igreja de São Pedro.|Os sinos ouvem-se até lá abaixo, ao rio.', 'Casa dos Marqueses. Também lhe chamam Casa do Arco.|Não está ninguém.', 'Igreja de São Dinis.|É do tempo em que a vila cabia toda aqui.', 'Museu da Vila Velha.|Está fechado para arrumações.',
       'Carvalho Araújo, marinheiro.|Está a olhar para o mar. Que fica muito longe daqui!', 'O pelourinho de Vila Real.', 'O lago de Mateus.|O palácio vê-se nele ao contrário.', 'Circuito de Vila Real.|Fechado. Só abre nos dias de corrida.',
       'Nasci nesta Avenida.|Subo-a de manhã e desço-a à tarde. É o meu desporto!', 'O segundo ginásio é em Bragança.|Mas a Rota 4 ainda está fechada.', 'Lá em baixo juntam-se dois rios: o Corgo e o Cabril.|Cuidado com a beira!',
       'Uma vez por ano, a estrada vira pista de corridas.|O barulho ouve-se em toda a cidade!', 'O Corgo corre depressa, mas aqui há sítios calmos.|Bons para a cana.', 'Dantes isto era só ferreiros.|Batiam no ferro de manhã à noite.',
       'Os cedros deste túnel são podados com escadotes curvos!|Dão uma trabalheira...', 'Já foste a Mateus?|Há sempre três pessoas na sala à espera de um combate.', 'Aquela casa com a escada de pedra é a de Diogo Cão.|Diz-se que foi ali que nasceu.',
       'Boa viagem!', 'A estrada para Bragança ainda está em obras.|Volta em breve!', 'Quero ir ver os caretos, mas não me deixam passar!']
CASAS = ['Os livros dizem que Diogo Cão nasceu nesta casa.|Foi de barco até à foz de um rio enorme, em África.|E eu nem o Corgo atravesso a nado!', 'Prova um pito! É doce de abóbora, dobrado em quatro.|Em dezembro, as raparigas dão pitos e os rapazes dão ganchas.|É a tradição de Santa Luzia!',
         'Isto é barro de Bisalhães. Fica preto por causa do fumo do forno, debaixo da terra.|Leva esta peça contigo.', 'A loja é aqui ao lado. Mesmo assim, chego sempre depois de fechar.', 'O meu quarto dá para a Avenida.|Nas festas ninguém dorme!', 'Eu chamo-lhe a cidade das escarpas.|A minha mãe diz que é só para não me chegar à beira.',
         'O meu avô fazia ferraduras. O meu pai fazia chaves.|Eu faço croché.', 'O segredo é o fumo. Mas não digas a ninguém.', 'Tens a mochila cheia! Volta quando tiveres espaço.']
MATEUS = ['Bem-vindo a Mateus.|Se venceres os três treinadores desta sala, tenho uma lembrança para ti.', 'Venceste os três! Há muito que não se via um combate assim nesta sala.|Aceita isto, por favor.', 'Volta sempre. O lago é mais bonito ao fim da tarde.', 'Não tens espaço na mochila. Eu espero.']
CENTRO = {1: 'Algum dos teus Pokémon sabe um golpe daqueles especiais, que servem fora dos combates?|Mesmo que desmaie, continua a poder usá-lo. Só não pode é combater.', 2: 'O PC do Bill guarda até 30 Pokémon em cada caixa.', 3: 'Sabes o que é um Apricorn?|Tira-se o caroço, mete-se numa máquina especial... e dá uma Poké Ball!|Antes de haver Poké Balls, toda a gente usava Apricorns.'}
LOJA = {1: 'Pelos crachás vê-se se um treinador é forte.|Quanto mais tiveres, melhores coisas aparecem nas lojas!', 2: 'Uma Great Ball apanha Pokémon melhor do que uma Poké Ball.'}
def orig(n): return open(f'{T}/orig_{n}.txt', encoding='utf-8', newline='').read().split('\r\n')
def quebra(t): return t if '\\n' in t else fala(t, '')
for n, l in (('564', RUA), ('570', CASAS), ('571', MATEUS)):
    m = [quebra(t) for t in l]; open(f'{DEST}/{n}.txt', 'w', encoding='utf-8', newline='').write('\r\n'.join(m) + '\r\n')
    for x in m:
        for p in re.split(r'\\[nrf]', x.replace(SN, '')):
            if len(p) > 38: print('LINHA COMPRIDA', n, len(p), p)
for n, d in (('568', CENTRO), ('565', LOJA)):
    m = orig(n); m.pop()
    for k, t in d.items(): m[k - 1] = fala(t, m[k - 1])
    open(f'{DEST}/{n}.txt', 'w', encoding='utf-8', newline='').write('\r\n'.join(m) + '\r\n')
m = open(f'{DEST}/279.txt', encoding='utf-8', newline='').read()
if 'Azalea Town' in m: open(f'{DEST}/279.txt', 'w', encoding='utf-8', newline='').write(m.replace('Azalea Town', 'Vila Real'))
