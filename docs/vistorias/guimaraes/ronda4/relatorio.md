# Vistoria — Guimarães — ronda 4

Data: 2026-12-29. Vistoria feita por agente à parte, só a partir das provas da pasta `guim_r4` (ficha, relatório da ronda 3, plantas lado a lado, 10 folhas com 74 fotografias, fotografias soltas, dois registos, contador do autor). Não vi a cidade a ser feita, não corri o jogo nem o emulador e não alterei nada.

Como medi: abri as 10 folhas e a planta; ampliei as fotografias soltas sem interpolação (3× a 8×); corri o contador do autor e cinco contagens minhas (fios de relva de 1 píxel, relva vista através da pedra do castelo, arestas direitas entre mata e relva, relva fechada entre copas, píxeis soltos comparados com `orig_*`). Os píxeis referem-se ao ecrã de cima das fotografias soltas (256×192). Mosaico = posição do registo menos (672, 288); "≈" quer dizer estimado pela imagem.

Nota de método: para datar um defeito corri a mesma contagem de relva entre copas nas pastas `guim_r2b` e `guim_r3`. Usei-as só para saber quando apareceu; o veredicto assenta nas fotografias da ronda 4.

## 1. Veredicto

**REPROVADA — ronda 4.**

Os dois defeitos da ronda 3 estão resolvidos, e bem: o portão do castelo está limpo em todas as distâncias e a orla da mata voltou a ter troncos e sombra. Mas a correção da orla reabriu os furos de relva entre copas que a ronda 2 tinha reprovado e a ronda 3 tinha dado por fechados: conto 13 furos de 3 ou mais píxeis onde a ronda 3 tinha zero. O contador do autor não os vê, e por isso a ficha afirma o contrário do que está nas fotografias. É um arranjo curto e é o único que falta.

## 2. Critérios

| # | Critério | Estado | Porquê, em curto |
|---|---|---|---|
| 1 | Identidade portuguesa | **Passa** | Castelo, Paço, igreja com Padrão, oliveira, muralha com inscrição, tanques, capela, estátua, vinhas; casas de granito e telha (decisão do dono). Textos novos em português correto. |
| 2 | Bugs de jogo | **Passa** | Portas nos dois sentidos (01, 08, 14, 21, 22), vedações fechadas, tanque fechado, combate, gravação nova, registo com 0 destinos falhados. Regresso ao Centro provado na versão da ronda 3 (ver secção 4). |
| 3 | Bugs gráficos | **Reprova** | Relva à vista entre copas nas faixas de mata de duas filas (defeito 1). O portão do castelo passa. |
| 4 | Acabamentos | **Passa** | Orla da mata sem chão a direito; ruas, largos, muralhas e margens rematados. |
| 5 | Design visual | **Passa** | Cada ecrã lê-se; marcos maiores do que as casas. Ficam sugestões. |
| 6 | Entrega | **Passa** | Planta aprovada ao lado da do jogo com 13 alterações listadas; gravação e estado feitos nesta versão (45, 46). A ficha tem uma afirmação errada sobre os furos (ver defeito 1). |

## 3. Defeitos

### 3.1 Impede a aprovação

**1. Furos de relva entre copas nas faixas de mata de duas filas.** Gravidade: **a corrigir** (critério 3; regressão do defeito 2 da ronda 2, criada pela correção do defeito 2 da ronda 3).

O que é: no ponto onde se juntam duas árvores da fila da frente e a fila de trás, vê-se um losango de relva viva (112,216,168) com 3 a 5 píxeis de largura, fechado no meio do verde-escuro das copas. O jogo original não tem isto: em `orig_e` e `orig_f` a mata é fechada, sem relva entre copas.

Medida (manchas de relva com até 150 píxeis cujo anel de 3 píxeis à volta é 70 % ou mais de cores de copa):

| Pasta | Manchas | Com 3 ou mais píxeis |
|---|---|---|
| `guim_r2b` | 94 | 42 |
| `guim_r3` | 3 | 0 |
| `guim_r4` | 30, em 17 fotografias | 13 |

Os 13 furos de 3 ou mais píxeis (x, y do centro; tamanho em píxeis):

- **Faixa a sul dos Tanques de Couros**, mosaicos ≈ colunas 19 a 26, linha ≈ 61: foto 12c em (101,180) 18 px, (137,181) 18 px, (174,180) 18 px e (210,180) 9 px; os mesmos sítios na foto 13b em (152,150) 9 px e (188,150) 5 px; foto 46 em (229,179) 3 px. São quatro seguidos na base do ecrã do Toural.
- **Faixa a sul da saída de Braga**, ≈ colunas 0 a 3, linhas ≈ 57 a 60: foto 05 em (119,137) 11 px, mesmo ao lado da vedação; foto 02 em (66,150) 5 px; foto 01-fora em (27,179) 5 px.
- **Faixa a sul do Caminho da Penha**, ≈ colunas 28 a 30, linha ≈ 58: foto 10c em (137,137) 11 px; foto 09 em (173,150) 7 px.
- **A sudeste do Paço**: foto 30 em (228,175) 3 px.

Há mais 17 manchas de 1 ou 2 píxeis nos mesmos encontros de copas (fotos 05, 09, 11, 12c, 13b, 14-fora, 15, 16, 20, 20a, 26, 45).

Porque voltou: a ronda 3 pediu o chão de folhagem só nos mosaicos rodeados de árvores. O autor pôs-o só onde há pelo menos três linhas de árvores a sul. As faixas de duas filas ficaram sem ele, e é nessas que os furos reapareceram, nos mesmos sítios da ronda 2: (119,137) na foto 05, (173,150) na foto 09 e os quatro da foto 12c têm as mesmas coordenadas em `guim_r2b`.

Porque o autor não deu por isso: o `contar_furos.py` só conta manchas até 8 píxeis e só as dá como "mata" se a vizinhança for verde vivo. Os contornos escuros das copas, (72,64,56), (80,88,64) e (88,104,56), caem em "outro". O furo de 11 píxeis da foto 05 sai classificado como "outro" e os de 18 da foto 12c nem entram. A frase da ficha "continua sem manchas fechadas entre copas" não é verdadeira. De passagem: o contador dá 8 em "mata", não as 6 da ficha; as duas a mais são píxeis soltos, em 25 (33,19) e 45 (25,100).

O que fazer:
1. Pôr o chão escuro (ou uma face da cor da sombra das copas) em cada mosaico de árvore que tenha árvore imediatamente a sul e árvores dos dois lados. Aí fica tapado pela copa da fila da frente e não sai pela orla. Não o pôr na fila mais a sul nem nos mosaicos de ponta: foi isso que deu o defeito da ronda 3.
2. Corrigir o contador: aceitar manchas até 150 píxeis e contar como copa também os três tons escuros de contorno. Tem de dar zero manchas de 3 ou mais píxeis.
3. Repetir as fotos 01-fora, 02, 05, 09, 10c, 12c, 13b, 30 e 46 e voltar a medir as duas coisas: furos e arestas direitas.

### 3.2 Conferência da ronda 3, ponto a ponto

| Ponto | Estado | Prova e medida |
|---|---|---|
| 1 Fio de relva por cima do portão | **Resolvido** | Fotos 36c (linhas 20, 18, 17, 16, 15), 36b (linha 19), 39 e 40. Nas três linhas por cima das folhas, de x = 115 a 155, só há tons de pedra em todas. Zero píxeis de relva ou de terra fechados em pedra em 15 fotografias do castelo. As folhas ocupam x = 122 a 149–151 e 22 linhas de altura. |
| Folhas do portão juntas (sugestão) | **Feito** | Duas folhas encostadas, sem pilar ao meio (36b, 36c, 39, 40). |
| 2 Chão de folhagem a direito na orla | **Resolvido** | Fotos 12c, 14-fora, 15, 16, 17, 18, 20a, 21-fora, 30, 41c, 42: troncos e sombra na relva, sem faixa nem caixa. Em 65 fotografias de exterior, zero troços horizontais de mata sobre relva com 14 ou mais píxeis a direito. Os troços verticais de 14 a 20 píxeis junto às vedações (03, 04, 05, 10, 10b, 10c) são o recorte lateral das copas, em escada. Ficou o defeito 1 deste relatório. |

### 3.3 Passagem completa ao resto

Sem defeito novo:

- **Fios de 1 píxel.** Fora do portão, a contagem dá: linhas em y = 190 por baixo das caixas de texto e y = 1 no topo. As linhas 0 e 191 saem escurecidas também no jogo original (`orig_a` a `orig_f`), portanto é o emulador a escurecer a borda e o chão normal a ver-se ao lado.
- **Foto 28b, y = 79, x = 1 a 93.** É mesmo a faixa de relva entre a vinha e a muralha norte, tapada pelo topo do muro: por cima tem a terra da vinha (144,112,80) e por baixo o contorno do muro (96,88,88); na foto 32b a mesma faixa vê-se com vários píxeis. Não é junta. Fica como sugestão.
- **Foto 24, x = 150, y = 15 a 23.** Coluna de relva de 1 píxel entre a vinha e a parede da igreja. É chão verdadeiro; a vinha não chega a encostar.
- **Píxeis soltos.** 57 píxeis de relva isolados na terra e 13 na calçada, em 65 fotografias; no máximo 6 por fotografia (14-fora em y = 88, de 16 em 16 píxeis; 16; 18). No jogo original há 0 a 4 por fotografia, na cor de fundo (32,32,32). São as juntas entre polígonos: no original mostram o fundo, aqui mostram a relva de baixo. Limite do emulador, aceite na ficha.
- **Vedações.** Marcos e traves de copa a copa (02, 05, 09, 10c); registo com POS (674,342), (674,343), (701,342), (701,343).
- **Portas.** Centro, Loja e as três casas, entrada e saída no sítio certo.
- **Textos novos.** Todos em português correto (03, 04, 06, 07b, 10, 10b, 12, 12b, 13, 15, 20b, 24, 24b, 25, 26, 31, 32, 34, 36, 38, 40, 41b).
- **Noite** (47, 48, 50), **costura com a Rota 1** (17, 18), **gravação** (45, 46): sem nada a apontar. Os quadrados escuros na base das fotos 46 e 47 são os marcos de granito da porta sul cortados pelo fim do ecrã.

### 3.4 Sugestões (não impedem a aprovação)

- **Faixa de relva atrás da muralha norte** (28b): dar mais uma linha à vinha ou afastá-la, para não ficar 1 píxel de relva entre a terra e o muro.
- **Vinha junto à igreja** (24, 25): encostar à parede ou afastar 2 píxeis.
- **Por fazer das rondas anteriores**, como a ficha declara: textura própria da estátua, rebordo de pedra na taça do chafariz, terra na caldeira da oliveira, fresta do frontão das casas 11 e 16, peitoril da casa 12.

### 3.5 Observações sem gravidade

- Decisões do dono, fora do veredicto: textos antigos em inglês (43 "You encounter", w2 "We've restored"), selvagens provisórios (Pidgey), interiores e cenas numa fase posterior, desenho das casas.
- O castelo não cabe inteiro num ecrã: limite da câmara, aceite.
- A gravação tem o jogador com o nome AAAAAAA; a ficha avisa.
- No registo, POS (686,317) depois de IR (688,317): é a tentativa de ir para oeste atrás da muralha (foto 28b), que pára dois mosaicos depois, junto ao cunhal.

## 4. O que não foi possível ver

- O teste de perder um combate nesta versão: as fotos w2, w3, w6, w7 e o `registo_perder.txt` são da versão da ronda 3. Aceito-o porque a ficha declara que colisões, eventos e tabela de regresso não mudaram, mas não o vi.
- A tentativa de passar por (2,52) e (29,52): sem linha no registo; aceite pela fotografia (02, 09).
- Entardecer e manhã cedo; saídas, capela e flancos do castelo de noite.
- A entrada pela Rota 1 vinda de Entre-os-Rios; o voo.
- A mensagem do objeto dada pelo homem dos tanques; as pessoas dentro das casas e do Centro.
- O `.sav` e o `.dst` abertos por mim; outro emulador; telemóvel.
- As matas fora do alcance das 74 fotografias: pode haver mais furos em faixas de duas filas que não foram fotografadas.

## 5. Ordem de trabalho para a ronda 5

1. **Furos nas faixas de duas filas (defeito 1).** É a única coisa. Aplicar a regra do ponto 3.1, corrigir o contador e medir antes de fotografar.
2. **Provas.** As nove fotografias indicadas, mais as da orla (12c, 14, 15, 16, 17, 18) para confirmar que o chão não voltou a sair, e uma passagem rápida ao resto.
3. **Ficha.** Corrigir a frase sobre os furos e o número de manchas "mata".

Aviso para quem coordena: o acabamento da mata vai na terceira ronda seguida (furos na 2, chão a sair na 3, furos outra vez na 4). Pela regra do ofício, se a ronda 5 não o fechar, sobe ao dono com as saídas lado a lado: fechar como dito acima (recomendada), engrossar as faixas para três filas, ou aceitar os furos por decisão dele.

Fica o que passou, para não se estragar: portão do castelo, orla da mata, vedações, flancos e faces do castelo, oliveira, casas de granito, calçada e lancis, muralhas, Paço, igreja, capela, tanques, vinhas, placas e textos, portas, costura com a Rota 1, gravação.
