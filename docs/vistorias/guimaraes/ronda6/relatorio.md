# Vistoria — Guimarães — ronda 6

Data: 2026-12-30. Vistoria feita por agente à parte, só a partir das provas da pasta `guim_r6` (ficha, relatório da ronda 5, plantas, 10 folhas, fotografias soltas, dois registos, os dois medidores). Não vi a cidade a ser feita, não corri o jogo nem o emulador e não alterei nada do jogo nem das provas.

Como medi: abri as 10 folhas e a planta; ampliei as fotografias soltas sem interpolação (3× a 10×) para `/tmp/v6`; corri os dois medidores da pasta e quatro contagens minhas (faixa escura encostada a qualquer coisa que não seja árvore, arestas verticais copa/relva, chão escuro por cima de relva, manchas não-árvore cercadas por copas, incluindo as fotografias de noite, que os medidores da pasta saltam). Comparei ainda, píxel a píxel, cada fotografia desta ronda com a de mesmo nome da ronda 4 (mesma hora do jogo, por isso a comparação é exata). Os píxeis referem-se ao ecrã de cima (256×192). "≈" quer dizer estimado pela imagem.

## 1. Veredicto

**REPROVADA — ronda 6.**

O defeito da ronda 5 está resolvido: a faixa escura a direito ao lado das copas desapareceu das orlas leste e oeste (0 troços, eram 21), e por baixo das copas continua a não sair nada. As duas saídas novas servem. Mas ficou um furo de relva entre copas, de 19 píxeis, na fotografia 47 (de noite, canto sudoeste da mata), e os medidores da ficha não o viram porque saltam as fotografias de noite. É o mesmo defeito que reprovou as rondas 2 e 4, agora num só sítio fotografado; a fasquia fixada na ronda 5 era zero furos com 3 ou mais píxeis. É o único impedimento.

## 2. Critérios

| # | Critério | Estado | Porquê, em curto |
|---|---|---|---|
| 1 | Identidade portuguesa | **Passa** | Sem mudança desde a ronda 5: castelo, Paço, igreja e Padrão, oliveira, muralha com inscrição, tanques, capela, estátua, vinhas. Textos novos das saídas em português correto. |
| 2 | Bugs de jogo | **Passa** | Portas nos dois sentidos (01, 08, 14, 21, 22); saídas fechadas pela mata (POS no registo); tanque fechado; combate (43); gravação desta versão (45, 46); 0 destinos falhados. |
| 3 | Bugs gráficos | **Reprova** | Furo de relva entre copas na foto 47 (defeito 1). |
| 4 | Acabamentos | **Passa** | Orla da mata sem faixa a direito; fila da frente com troncos e sombra. Fim das estradas: ver sugestão 3.3-A. |
| 5 | Design visual | **Passa** | Cada ecrã lê-se; as saídas leem-se como estrada que entra na mata, com guarda e placa. |
| 6 | Entrega | **Passa** | Gravação e estado desta versão; ficha com as contagens e a hora. A planta lado a lado está desatualizada nas saídas (ver 3.3-B); não impede, mas tem de ir certa para o dono. |

## 3. Defeitos

### 3.1 Impede a aprovação

**1. Furo de relva entre copas no canto sudoeste da mata.** Gravidade: **a corrigir** (critério 3, buracos; é o defeito das rondas 2 e 4, que ficou num sítio).

- **Prova principal: foto 47 (noite, saída de Braga).** Mancha de relva de **19 píxeis, em x 81–85, y 179–183** (5×5), entre duas copas da fila de baixo, mais 2 píxeis em (47–48, 180), no intervalo ao lado. A cor é exatamente a da relva de noite, (64,120,144), cercada por contorno de copa. Vê-se a 1× na folha 10 como um ponto azul-claro dentro da mata escura.
- **Onde fica no mapa (estimado):** o jogador da 47 está ≈ em (4,56), no canto sudoeste do Toural; o furo fica ≈ 2,5 colunas a oeste e 5 a 6 linhas a sul: **coluna ≈ 1, linhas ≈ 61–62**, no intervalo entre as árvores das colunas 0–1 e 2–3.
- **O mesmo sítio visto de dia:** foto 14-fora (Casa de Couros, jogador ≈ na mesma linha): lasca em (36–37, 96) com (35, 97), 3 píxeis contando a relva em sombra. Vista de lado é uma lasca; vista de 5 linhas acima abre para 19 píxeis. Nenhuma fotografia de dia foi tirada da posição da 47, por isso de dia não aparece nas provas; não há razão para não estar lá.
- **O espelho, no canto sudeste:** foto 12c, **lasca de 9 píxeis em x 248–251, y 179–183** (1 de relva lisa, 8 de relva em sombra: (80,176,144), (96,200,152), (56,136,112)), ≈ coluna 29, linhas ≈ 61–62. Já lá estava nas rondas 4 e 5; a ronda 5 contou-a como 1 píxel porque o contador só conhece dois tons de relva.
- **Não é limite do emulador:** os píxeis soltos aceites são de 1 píxel e também aparecem em `orig_*`; isto são manchas de 9 e de 19 píxeis, e o jogo original não tem nenhuma.
- **Porque passou na contagem do autor:** `contar_furos_vistoriador.py` salta as fotografias 47 e 48 e só conta os tons de relva de dia (112,216,168) e (112,208,168). A frase da ficha "10 manchas, 2 com 3 ou mais" é verdadeira para o que o contador vê, mas o contador não vê a noite nem a relva em sombra.
- **Causa provável (hipótese, não a vi):** os três sítios caem na mesma fila de árvores, perto do fim sul do mapa, nos dois cantos. Parece a costura sul com o bloco vizinho: a regra do chão escuro só olha para "árvore a sul" dentro do mapa da cidade.

O que fazer:
1. Fechar o chão nos intervalos entre copas da fila ≈ 60–63, nas colunas 0–3 e 28–31, tratando a árvore do bloco vizinho a sul como árvore para efeitos da regra (ou pondo o chão escuro do lado do bloco vizinho, que já é feito à medida). Sem mexer na regra da coluna de fora, que é decisão do dono e está certa.
2. Corrigir o contador antes de fotografar: incluir as fotografias de noite com a relva (64,120,144) e, de dia, os tons de relva em sombra acima. Fasquia: zero manchas com 3 ou mais píxeis, de dia e de noite.
3. Fotografar, de dia e de noite, da posição da 47 (≈ (4,56)) e do espelho no lado da Penha (≈ (27,56)), e da linha da Casa de Couros; repetir 12c, 14-fora e 47.

### 3.2 Conferência da ronda 5

| Ponto | Estado | Prova e medida |
|---|---|---|
| Chão escuro a direito **ao lado** das copas (orlas leste e oeste) | **Resolvido** | Medidor da ronda 5 (tom (88,104,56), largura ≥ 4, altura ≥ 14, encostado à relva): **0 troços** (ronda 5: 21). A minha contagem dá o mesmo. Vistas e ampliadas: 02, 09, 12c, 20, 20a, 23, 24b, 26b, 30, 41c, 42. Com largura 3, sobram 6 lascas de 14–15 px de altura encostadas à relva — 01-fora (42,75–89), 20 (31–33, 21–34), 24b (236–238, 11–24), 37 (43–44, 53–66), 40b (52–53, 123–137), 41c (223–224, 21–34): são o fundo de entalhes entre duas copas, leem-se como sombra e cabem na solução que o dono escolheu. Não são defeito. |
| Orla igual à da ronda 4 fora dos furos | **Confirmado** | Comparação píxel a píxel com a ronda 4: fora das duas saídas, as orlas só diferem em manchas de 5 a 65 píxeis, que são os furos e entalhes agora fechados; 30 fotografias são idênticas ou só diferem em personagens. |
| Chão a sair **por baixo** das copas | **Não voltou** | Zero troços horizontais de chão escuro sobre relva com 8 ou mais píxeis, em todas as fotografias. Fila da frente com troncos e sombra em 12c, 13b, 14-fora, 15, 16, 17, 18. |
| Furos de relva entre copas | **Ficou um sítio** | Defeito 1. Contador da pasta: 10 manchas; as duas "grandes", 05 (122,104) e 10c (133,104), são de facto o mosaico de erva onde o jogador está, como diz a ficha — conferi nas ampliações. |
| Hora das fotografias na ficha | **Feito** | 11h50; os tons batem com os da ronda 4 (comparação exata). |
| Subida ao dono | **Feita** | A ficha regista a escolha ("sem chão escuro na coluna de fora"). Respeitada. |

### 3.3 As duas saídas (mudaram nesta ronda)

Sem defeito que impeça:

- **Braga** (01-fora, 02, 03, 04, 05, 45, 47): calçada até à mata, guarda em ≈ (2,53), placa "Rota 2 / Guimarães – Braga" lida de frente, fala "A estrada para Braga está fechada. Há nevoeiro cerrado na serra." De (2,54) e (2,55) não se avança (POS (674,342) e (674,343)). O jogador não fica tapado por copas em nenhuma das duas posições.
- **Penha** (09, 10, 10b, 10c, 11, 12): terra até à mata, guarda em ≈ (29,53), placa "Caminho da Penha / Fechado: obras no teleférico", fala correta. De (29,54) e (29,55) não se avança (POS (701,342) e (701,343)).
- Saída fechada de propósito por personagem e placa: cumpre o critério. Sem furos nem faixa escura contra a relva atrás das saídas; a costura com a mata vizinha a oeste e a leste não se vê.

Sugestões (não impedem):

- **A. Fim da estrada cortado a direito contra a sombra da mata.** A calçada (Braga) e a terra (Penha) acabam numa linha vertical, sem rebordo, encostadas a uma faixa de chão escuro de 3 a 8 px: 01-fora x ≈ 33–38, y 97–147; 02 x ≈ 64–71, y ≈ 66–110; 45 x 22–27, y 63–101; 09 x ≈ 169, y ≈ 76–104; 11 x 229–234, y 64–101; 12 x 245–250, y 64–100. Lê-se como a estrada a entrar na sombra das árvores e por isso não reprovo; ficava melhor com um mosaico de remate (calçada ou terra a desfazer-se) na última coluna.
- **B. Planta desatualizada.** `plantas_aprovada_e_jogo.png` é da ronda 3: ainda mostra as vedações vermelhas e a faixa de erva atrás delas, e o ponto 1 da lista ("a estrada acaba numa vedação") já não é verdade. A ficha explica a mudança por escrito, mas a planta do jogo e a lista do que mudou têm de ser refeitas antes de ir ao dono, porque esta alteração às saídas ele ainda não a viu.
- **C. Coerência da fala de Braga.** O guarda fala de nevoeiro na serra, mas o que fecha a estrada são árvores, e o guarda não tapa a passagem (passa-se ao lado dele até à mata). Funciona; fica à consideração.
- As sugestões antigas que a ficha declara por fazer: faixa de erva de 1 px atrás da muralha norte, vinha junto à igreja, textura da estátua, taça do chafariz, caldeira da oliveira, fresta das casas 11 e 16, peitoril da casa 12.

### 3.4 Passagem completa ao resto

Sem defeito novo. Castelo e portão (36b, 36c ×5, 39, 40, 40b, 41, 41c), muralhas, Paço, igreja, Padrão, oliveira, capela, estátua, tanques, chafariz, vinhas, casas, calçada e lancis, porta sul e Rota 1: iguais à ronda 4, píxel a píxel, onde a câmara é a mesma; nas seis fotografias com a câmara noutro sítio (13b, 26b, 30, 33, 34b, 36c-l20) conferi à vista e pelas contagens. Portas, placas e textos em português correto. Registo: todos os destinos atingidos; POS (686,317) é a tentativa atrás da muralha norte, já explicada na ronda 4. Noite (47, 48): orlas sem faixa a direito.

### 3.5 Observações sem gravidade

- Píxeis soltos de 1 a 2 px: 12c (244,150), 20 (18,109), 26 (203,96) e (205,97), 45 (22,101) e (22,104). Limite do emulador, aceite na ficha.
- Arestas verticais copa/relva de 14 a 48 px no mesmo x (96 troços; ronda 4: 102): são o recorte das copas tal como a ronda 4 o tinha e a ronda 5 aceitou; os mais compridos (03 em x = 135, y 14–61; 09 em x = 136, y 4–49) estão iguais aos da ronda 4.
- Decisões do dono, fora do veredicto: solução da orla da mata, textos antigos em inglês (43), selvagens provisórios, interiores e cenas mais tarde, desenho das casas.
- O castelo não cabe num ecrã: limite da câmara. Jogador da gravação chama-se AAAAAAA; a ficha avisa.

## 4. O que não foi possível ver

- O canto sudoeste e o sudeste da mata, de dia, vistos da posição da foto 47 e do seu espelho; a fila sul da mata fora do alcance do percurso. Pode haver mais furos da mesma família que as provas não mostram.
- O teste de perder nesta versão (w6, w7 e `registo_perder.txt` são da ronda 3; a w7 ainda mostra a vedação antiga).
- Entardecer; entrada pela Rota 1 vinda de Entre-os-Rios; o voo.
- O `.sav` e o `.dst` abertos por mim; outro emulador; telemóvel.

## 5. Ordem de trabalho para a ronda 7

1. **Furos na fila sul da mata (defeito 1).** É a única coisa que impede. Fechar os intervalos nos dois cantos, corrigir o contador (noite e relva em sombra) e só depois fotografar.
2. **Provas.** De dia e de noite: posição da 47 e o espelho na Penha, linha da Casa de Couros, 12c, 14-fora; passagem rápida ao resto com a comparação píxel a píxel.
3. **Planta.** Refazer a planta do jogo e o ponto 1 da lista de alterações com as saídas novas.
4. Se houver tempo, o remate do fim das duas estradas (sugestão A).

**Aviso para quem coordena.** A mata vai na quinta ronda seguida. Se o dono preferir não gastar mais uma, a alternativa é ele aceitar o furo como está: é um ponto de 5×5 píxeis no fundo do ecrã, visível do canto sudoeste do Toural, e uma lasca de 9 píxeis no canto oposto. Recomendo corrigir: o arranjo é curto e é da mesma natureza do que já foi feito no resto da mata.

Fica o que passou, para não se estragar: orlas leste e oeste sem faixa escura, orla sul com troncos e sombra, as duas saídas com guarda e placa, portão do castelo, flancos e faces do castelo, oliveira, casas de granito, calçada e lancis, muralhas, Paço, igreja, capela, tanques, vinhas, placas e textos, portas, costura com a Rota 1, gravação.
