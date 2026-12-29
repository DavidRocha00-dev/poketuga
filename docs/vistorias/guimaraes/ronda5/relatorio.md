# Vistoria — Guimarães — ronda 5

Data: 2026-12-29. Vistoria feita por agente à parte, só a partir das provas da pasta `guim_r5` (ficha, relatório da ronda 4, plantas lado a lado, 10 folhas, fotografias soltas, dois registos, contador da ronda 4). Não vi a cidade a ser feita, não corri o jogo nem o emulador e não alterei nada.

Como medi: abri as 10 folhas e a planta; ampliei as fotografias soltas sem interpolação (3× a 6×) para `/tmp/v5`; corri o contador da ronda 4 e quatro contagens minhas (furos com critério mais largo, relva nos 13 pontos da ronda 4, arestas mata/relva horizontais e verticais, faixas planas da cor do chão escuro encostadas à relva). Os píxeis referem-se ao ecrã de cima das fotografias soltas (256×192). "≈" quer dizer estimado pela imagem.

Nota de método: para datar o defeito corri as mesmas contagens nas pastas `guim_r4` e `guim_r3`. Usei-as só para comparar; o veredicto assenta nas fotografias da ronda 5.

## 1. Veredicto

**REPROVADA — ronda 5.**

Os furos de relva entre copas estão fechados: zero com 3 ou mais píxeis, e nos 13 pontos da ronda 4 não há relva num raio de 4 píxeis. Por baixo das copas também não sai nada: a fila da frente tem troncos e sombra. Mas o chão escuro sai agora **ao lado** das copas, a direito, em todas as orlas verticais da mata: uma faixa lisa de 4 a 9 píxeis de largura, em linha reta, com 21 troços medidos onde a ronda 4 tinha zero. É a metade "ao lado" do defeito da ronda 3, num tom mais escuro. É o único impedimento.

## 2. Critérios

| # | Critério | Estado | Porquê, em curto |
|---|---|---|---|
| 1 | Identidade portuguesa | **Passa** | Castelo, Paço, igreja com Padrão, oliveira, muralha com inscrição, tanques, capela, estátua, vinhas; casas de granito e telha (decisão do dono). Textos novos em português correto. |
| 2 | Bugs de jogo | **Passa** | Portas nos dois sentidos (01, 08, 14, 21, 22), vedações fechadas, tanque fechado, combate (43), gravação nova (45, 46), registo com 0 destinos falhados. Regresso ao Centro provado na versão da ronda 3 (secção 4). |
| 3 | Bugs gráficos | **Passa** | Furos entre copas fechados. Portão do castelo limpo (36b, 36c, 39, 40). |
| 4 | Acabamentos | **Reprova** | Chão escuro da mata cortado a direito ao lado das copas nas orlas verticais (defeito 1). |
| 5 | Design visual | **Passa** | Cada ecrã lê-se; marcos maiores do que as casas. Ficam as sugestões antigas. |
| 6 | Entrega | **Passa** | Planta aprovada ao lado da do jogo com 13 alterações; gravação e estado desta versão. A frase da ficha "sem faixa a direito por baixo das copas" é verdadeira, mas cala a faixa ao lado (defeito 1). |

## 3. Defeitos

### 3.1 Impede a aprovação

**1. Chão escuro da mata a sair a direito ao lado das copas.** Gravidade: **a corrigir** (critério 4, mosaicos sem transição; regresso parcial do defeito 2 da ronda 3, criado pela correção dos furos).

O que é: nas orlas da mata viradas a leste ou a oeste, o chão escuro (88,104,56) ultrapassa o recorte das copas e acaba numa linha reta contra a relva. As copas deixam de fazer a silhueta; a mata passa a ler-se como uma cunha ou um muro escuro com árvores coladas por cima. Na ronda 4 a mesma orla era o recorte das copas, em escada, e o jogo original (`orig_a`, `orig_e`, `orig_f`) também só mostra copas na orla.

Medida (troços onde a relva encosta a 4 ou mais píxeis seguidos de (88,104,56) lisos, em 14 ou mais linhas seguidas):

| Pasta | Troços |
|---|---|
| `guim_r4` | 0 |
| `guim_r5` | 21, em 12 fotografias |

Onde (x, y no ecrã; largura da faixa lisa medida linha a linha):

- **Orla leste, Campo de São Mamede** — foto 41c: faixa contínua de (225,30) a (245,170), de cima a baixo do ecrã, com 4 a 8 px de largura (8 px em y = 30, 6 em y = 50 e 70, 6 em y = 170). Foto 42: o mesmo, de (179,10) a (192,185), 3 a 6 px. Foto 41b: troços em x ≈ 231–238, y 84–134. Foto 41: x ≈ 236–254, y 1–123.
- **Orla leste, junto ao Paço** — fotos 30, 31, 32: faixa em x ≈ 208–219, y 1–115, com 4 a 8 px (8 px em y = 55); troços medidos em (214,73)–(216,87) e (217,96)–(219,113).
- **Orla leste, Largo da Oliveira** — foto 24b: x ≈ 238–248, y 25–87, com 4 a 7 px; e (220,122)–(222,140). Foto 23: (238,136)–(241,158) e (242,164)–(245,184). Fotos 25, 26 e 26b: aresta direita em x ≈ 169–172, y 17–110 (na 26b, troço vertical de 34 px em x = 141, y 151–184).
- **Orla leste, Toural e Tanques** — foto 12c: (237,122)–(239,142), ao lado dos tanques. Foto 11: (204,136)–(206,149). Foto 08-fora: x ≈ 224–254, y 25–72. Fotos 09, 10, 10b, 10c: faixa em x ≈ 197–216, y 50–120 (5 a 7 px), e aresta vertical direita de 43 px em x = 136, y 140–182 na foto 09 (na ronda 4 tinha 26; na ronda 3 tinha 43, no mesmo sítio).
- **Orla oeste, saída de Braga** — foto 02: faixa em x ≈ 32–43, y 50–121 (5 a 9 px), com canto em esquadria em ≈ (44,51); aresta vertical direita de 31 px em x = 101, y 148–178 (ronda 4: 26 em escada; ronda 3: 31, igual). Fotos 01-fora, 03, 04, 37: o mesmo bloco.
- **Orla oeste, Praça de Santiago e capela** — foto 20: (28,62)–(26,77) e (49,165)–(48,179). Foto 20a: aresta vertical de 37 px em x = 119, y 140–176 (ronda 3: 37, igual). Fotos 21, 35, 36, 45: o mesmo bloco.

O que está bem e não se pode estragar: por baixo das copas não sai nada (zero troços horizontais de mata sobre relva com 10 ou mais píxeis a direito, em todas as fotografias); as filas da frente das fotos 12c, 13b, 14-fora, 15, 16, 17 e 18 têm troncos e sombra na relva.

Porque aconteceu: a regra desta ronda põe o chão escuro nos quatro mosaicos de cada árvore que tem árvore a sul, incluindo as árvores da coluna de fora. A copa é mais estreita do que os dois mosaicos da árvore, e a câmara inclina as colunas junto às margens do ecrã, pelo que o mosaico de fora fica à vista.

Porque o autor não deu por isso: a ficha só verificou "por baixo" e o contador só conta furos. A cor nova é a do contorno das copas, e por isso a faixa passa por copa em qualquer contagem por cor.

O que fazer:
1. Nas árvores da coluna de fora (sem árvore a leste, ou sem árvore a oeste), tirar o chão escuro da coluna de mosaicos de fora e deixá-lo só na coluna de dentro. Os furos nascem no encontro de quatro copas, que fica do lado de dentro; a faixa tem menos de um mosaico de largura. Em alternativa, dar ao chão escuro um rebordo recortado como o das copas, que era a segunda saída escrita na ronda 3.
2. Medir antes de fotografar, as três coisas: furos (zero com 3 ou mais píxeis), troços horizontais a direito (zero) e faixas lisas de (88,104,56) encostadas à relva com 4 ou mais px de largura e 14 ou mais de altura (zero).
3. Repetir as fotos 02, 09, 12c, 20, 20a, 23, 24b, 26b, 30, 41c e 42, mais as dos furos (01-fora, 05, 10c, 13b, 46) e as da orla sul (14 a 18).

### 3.2 Conferência da ronda 4

| Ponto | Estado | Prova e medida |
|---|---|---|
| 1 Furos de relva entre copas | **Resolvido** | Contador da ronda 4: 5 manchas, todas de 1 píxel, 0 com 3 ou mais — 09 (203,118), 12c (248,179), 14-fora (37,96), 20 (22,104), 21-fora (66,166). Nos 13 pontos da ronda 4 (12c ×4, 13b ×2, 46, 05, 02, 01-fora, 10c, 09, 30): zero píxeis de relva num raio de 4. A minha contagem mais larga (anel de 2 px, 55 % de copa, até 300 px) só acrescenta píxeis soltos e três bolsas abertas, que não são furos: 05 (120,104), a relva entre a vedação e as copas; 12c (63,180), entre o marco da porta sul e a primeira copa; 18 (234,173), clareira da Rota 1. |
| 2 Contador corrigido | **Feito** | Aceita manchas até 150 px e conta os tons escuros de contorno. |
| 3 Frase da ficha sobre os furos | **Corrigida** | A contagem da ficha (5 manchas de 1 px, 0 de 3 ou mais) bate com a minha. |
| Chão a direito por baixo das copas (ronda 3) | **Não voltou** | Zero troços horizontais em todas as fotografias. |
| Chão a direito ao lado das copas (ronda 3) | **Voltou** | Defeito 1. |

### 3.3 Passagem completa ao resto

Sem defeito novo fora da mata:

- **Portão e flancos do castelo, muralhas, Paço, igreja, capela, tanques, chafariz, oliveira, estátua, vinhas, casas, calçada e lancis, vedações, porta sul e Rota 1**: mesmas formas e mesmas posições, píxel a píxel, que na ronda 4.
- **Portas** (Centro, Loja, três casas) e **textos novos**: como na ronda 4, em português correto.
- **Registo**: 0 destinos falhados; POS (674,342), (674,343), (701,342), (701,343) nas vedações; POS (686,317) é a tentativa atrás da muralha norte, já explicada na ronda 4.
- **Píxeis soltos**: os 5 da tabela acima, de 1 píxel; o de 20 (22,104) já vinha da ronda 3. Limite do emulador, aceite na ficha.

### 3.4 Sugestões (não impedem a aprovação)

As mesmas da ronda 4, que a ficha declara por fazer: faixa de relva de 1 píxel atrás da muralha norte (28b), vinha junto à igreja (24, 25), textura da estátua, taça do chafariz, caldeira da oliveira, fresta das casas 11 e 16, peitoril da casa 12.

### 3.5 Observações sem gravidade

- **Tom dos prédios.** Em todas as fotografias, a pedra e os prédios estão um degrau mais escuros do que na ronda 4 (por exemplo (104,112,96) passou a (96,104,88); diferença máxima de 16 por canal), sem mudança nenhuma de forma. Parece a luz da hora do jogo a que se fotografou, mas a ficha diz que só mudou o chão da mata e não fala disto. Peço uma linha na próxima ficha a confirmar a hora.
- Decisões do dono, fora do veredicto: textos antigos em inglês (43 "You encountered"), selvagens provisórios (Pidgey), interiores e cenas numa fase posterior, desenho das casas.
- O castelo não cabe inteiro num ecrã: limite da câmara, aceite.
- A gravação tem o jogador com o nome AAAAAAA; a ficha avisa.

## 4. O que não foi possível ver

- O teste de perder nesta versão: w6, w7 e `registo_perder.txt` são da versão da ronda 3. A folha 10 só traz w6 e w7.
- A noite nesta versão (fotografada na ronda 4, não repetida): não vi o chão escuro de noite.
- Entardecer; entrada pela Rota 1 vinda de Entre-os-Rios; o voo.
- O `.sav` e o `.dst` abertos por mim; outro emulador; telemóvel.
- As matas fora do alcance do percurso.

## 5. Ordem de trabalho para a ronda 6

1. **Faixa escura nas orlas verticais (defeito 1).** É a única coisa. Aplicar o ponto 3.1, medir as três contagens e só depois fotografar.
2. **Provas.** As fotografias indicadas em 3.1 e uma passagem rápida ao resto.
3. **Ficha.** Dizer a hora do jogo das fotografias e incluir a contagem das faixas laterais.

**Aviso para quem coordena: isto sobe ao dono.** O acabamento da mata vai na quarta ronda seguida (furos na 2, chão a sair na 3, furos na 4, chão a sair de lado na 5). A regra do ofício manda levar ao dono um defeito que não fecha em três rondas, com as saídas lado a lado:

1. **Tirar o chão escuro do mosaico de fora nas árvores da orla** (recomendada). Arranjo curto, mantém os furos fechados; custa mais uma ronda de fotografias.
2. **Dar rebordo recortado ao chão escuro.** Fica mais bonito, mas é desenho novo e mais uma coisa que pode falhar.
3. **Aceitar a faixa por decisão do dono.** O tom é o do contorno das copas e à distância passa por sombra; fecha já, mas as orlas leste e oeste ficam a direito em cerca de 30 fotografias.

Fica o que passou, para não se estragar: mata sem furos, orla sul com troncos e sombra, portão do castelo, vedações, flancos e faces do castelo, oliveira, casas de granito, calçada e lancis, muralhas, Paço, igreja, capela, tanques, vinhas, placas e textos, portas, costura com a Rota 1, gravação.
