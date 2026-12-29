# Guimarães — ficha de provas, ronda 2

Jogo: ROM hack de Pokémon sobre HeartGold (hg-engine). Ecrã do jogo 256×192; fotografias ampliadas 2×. A câmara do jogo mostra cerca de 5 linhas de mosaicos acima do jogador e 5 abaixo; um prédio alto tapa 0,6 linhas a norte por cada mosaico de altura (por isso o castelo, que tem 10 linhas de fundo, nunca cabe inteiro num ecrã).

## Provas nesta pasta
- `folha_1.png` … `folha_9.png`: 65 fotografias legendadas (percurso completo de dia, gravação, noite). Fotografias soltas `NN_nome.png` (256×384, com o ecrã de baixo).
- `planta_do_jogo.png`: a planta tal como está no jogo nesta ronda (gerada dos mesmos dados que geram o mapa).
- `registo.txt`: posições lidas da memória do jogo (cidade = x−672, y−288). 0 destinos falhados.
- `relatorio_ronda1.md`: o relatório da ronda 1.
- `gravacao/Guimaraes.sav` e `gravacao/Guimaraes.dst`: gravação do jogo e estado de emulador, parados no Toural (fotos 43b, 45, 46).

## Resposta ponto a ponto à ronda 1
- **B1 Padrão do Salado**: refeito com 2×2 mosaicos, quatro pilares grossos, cobertura em pirâmide, cruzeiro ao meio; mais alto do que a personagem (fotos 23–26b, 48). É um alpendre aberto: vê-se o chão entre os pilares, como no monumento real.
- **B2 fio de relva na areia**: causa encontrada (o remate da terra estava levantado e deixava ver a erva por baixo); o remate passou a entrar 1 texel pela terra dentro. Rever nas fotos 09, 13b, 14, 16–18, 33–41.
- **B3 placa da Rota 2**: mudou para (3,52), ao lado do guarda e não atrás dele; lida de frente, de (3,53) virado a norte (foto 04). Na ronda 1 o texto estava certo, mas a placa ficava tapada.
- **B4 porta sul**: dois marcos de granito a ladear a calçada, lancil de granito onde a calçada toca na terra (fotos 15–17).
- **B5 Santiago oeste / Oliveira leste**: nenhuma árvore fica encostada à calçada; há faixa de erva com rebordo (fotos 20a, 26b).
- **B6 caminho do castelo**: lancil de granito dos dois lados onde a calçada atravessa o terreiro; a calçada chega ao portão (fotos 33, 36b, 37, 39).
- **B7 castelo**: muros 2,8 mosaicos, torres 4, torres da porta 4,5, menagem 6,5; o interior é um adarve de pedra (não se vê pátio de terra); portão de duas folhas com 2 mosaicos de largura e 2 de altura; ameias em todas as torres (fotos 36b–41c). A torre de menagem não cabe inteira no ecrã por limite da câmara (ver acima).
- **B8 chafariz**: 2×2, tanque com água, coluna e taça, com texto (fotos 01, 06b, 07, 07b).
- **B9 muralha do Toural**: fecha do Centro à Loja, com dois cunhais ameados na porta e uma faixa com a inscrição gravada na face (fotos 06, 06b, 19). As letras são pequenas demais para se lerem a 16 píxeis por mosaico: a faixa mostra que há inscrição; o texto lê-se ao encostar.
- **B10 casas**: a planta aprovada pelo dono diz, para as três casas, "usa a casa pequena do HeartGold". Foram recoloridas (telha de barro, cal, porta verde). Fazer casas próprias é decisão do dono: sobe a ele como pergunta.
- **C1 furos na calçada**: o forro por baixo de cada chão passou a ser do material desse chão (granito claro sob a calçada, terra sob a terra).
- **C2 franjas de terra nos prédios novos**: o chão por baixo da igreja, da capela e do Paço passou a erva; os prédios têm soco de granito na base.
- **C3 largo da estátua**: o caminho da capela passou a calçada (deixou de haver encontro de três chãos).
- **C4 estátua**: pedestal alto e figura com espada e escudo, mais alta do que a personagem; a linha atrás dela fica fechada (fotos 33–34b, 36b).
- **C5 oliveira**: árvore própria, tronco à vista, copa larga verde-acinzentada, dentro da caldeira de granito (fotos 19, 23, 24, 27, 48).
- **C6 tanques**: três tanques num maciço de granito encostado ao Toural, fora do alcance das copas; o homem dos tanques está no largo (fotos 08-fora, 11–13b). Não se entra na água (foto 12c e registo).
- **C7 capela**: cruz de pedra na empena e fresta (fotos 33–36).
- **C8 mata**: o chão no interior da mata passou a folhagem escura.
- **C9 sombras**: soco de granito escuro na base de muros, torres e prédios novos.
- **C10 relvados vazios**: quintais com vinha atrás das casas de Santiago e entre a capela e a muralha (fotos 27–29, 32b, 35).
- **C11 porta da muralha norte**: dois cunhais ameados (fotos 28, 28b, 29).
- **C12 saídas fechadas**: a estrada acaba na barreira (três marcos de granito e duas traves vermelhas a toda a largura); atrás é erva e mata; placa nova "Caminho da Penha"; não se contorna pelo lado (registo: (2,54), (2,55), (29,54), (29,55) não avançam).
- **C13 textos**: Paço (porta e placa diferentes), igreja e capela com razão do mundo do jogo (fotos 25, 31, 32, 36).
- **C14 Campo de São Mamede**: placa com a batalha (foto 41b).
- **Provas em falta na ronda 1**: textos completos (03, 10, 12, 12b, 20b, 24b…); as duas falas do homem dos tanques (12, 12b); castelo de quatro pontos (36b, 37, 39, 40b, 41, 41c); sítio n.º 2 = Terreiro da Ordem (37, 39); noite (47, 48); gravação parada na rua aberta num jogo acabado de ligar (45, 46).

## Testado a andar (resultado no registo)
Cinco portas entram e saem; barreiras e tanque não se atravessam; linha atrás da muralha norte fechada para lá da porta; costura com a Rota 1 atravessada; combate selvagem na erva alta; gravar e continuar.

## O que NÃO foi visto
- Entardecer e manhã cedo. Entrada pela Rota 1 vinda de Entre-os-Rios nesta versão.
- Regresso ao Centro depois de perder e voo: os valores da tabela foram confirmados na memória do jogo na versão anterior (Centro de Guimarães = 679,340), mas não foi jogado até perder.
- Falar com as pessoas dentro das casas e do Centro (são as do jogo original, em inglês).
- Telemóvel e outro emulador; o estado `.dst` foi feito no DeSmuME 0.9.12 e não foi aberto noutra versão.

## O que o autor declara
- Decisões do dono, fora desta vistoria: língua dos textos antigos (inglês), lista de selvagens provisória, interiores e cenas da história (castelo, Paço, igreja e capela não abrem nesta fase), casas de origem recoloridas (B10).
- A água dos tanques e do chafariz usa a textura de água parada do jogo.
- O agente da barreira usa a figura de polícia do jogo original.
