# Vistoria — Guimarães — ronda 3

Data: 2026-12-29. Vistoria feita por agente à parte, só a partir das provas da pasta `guim_r3` (ficha, relatório da ronda 2, plantas lado a lado, 11 folhas com 82 fotografias, fotografias soltas, dois registos, contador do autor). Não vi a cidade a ser feita, não corri o jogo nem o emulador e não alterei nada.

Como medi: abri as 11 folhas e a planta; ampliei as fotografias soltas a escala inteira (4× a 12×, sem interpolação); corri o contador do autor e quatro contagens minhas (furos fechados entre copas, fios de relva, areia nos flancos do castelo, píxeis isolados comparados com `orig_*`). Os píxeis referem-se ao ecrã de cima das fotografias soltas (256×192). Mosaico = posição do registo menos (672, 288); "≈" quer dizer estimado pela imagem.

Nota de método: para saber se dois defeitos eram novos, comparei três fotografias (16, 17 e 36b) com as mesmas da pasta `guim_r2b`. Usei-as só para datar os defeitos; o veredicto assenta nas fotografias da ronda 3.

## 1. Veredicto

**REPROVADA — ronda 3.**

Os cinco defeitos da ronda 2 estão resolvidos nas fotografias e nas contagens, e as três provas em falta vieram. As casas de granito aguentam-se e são decisão do dono. Não assino por duas coisas pequenas, ambas tornadas visíveis pelas próprias correções: um fio de relva de 29 píxeis por cima do portão do castelo, e o chão de folhagem da mata a sair a direito por baixo e ao lado das copas. São dois arranjos curtos; o resto fica como está.

## 2. Critérios

| # | Critério | Estado | Porquê, em curto |
|---|---|---|---|
| 1 | Identidade portuguesa | **Passa** | Castelo, Paço, igreja com Padrão, oliveira, muralha com inscrição, tanques, capela, estátua, vinhas; casas de granito e telha (decisão do dono). Textos novos em português correto. |
| 2 | Bugs de jogo | **Passa** | Vedações fechadas à vista, portas nos dois sentidos, tanque fechado, combate, gravação, regresso ao Centro depois de perder. |
| 3 | Bugs gráficos | **Reprova** | Fio de relva por cima do portão do castelo (defeito 1). |
| 4 | Acabamentos | **Reprova** | Chão de folhagem cortado a direito contra a erva (defeito 2). |
| 5 | Design visual | **Passa** | Cada ecrã lê-se; marcos maiores do que as casas. Ficam sugestões. |
| 6 | Entrega | **Passa** | Planta aprovada ao lado da do jogo, com 13 alterações listadas; gravação e estado dentro da cidade (45, 46). A planta da app só é atualizada depois da aprovação (declarado). |

## 3. Defeitos

### 3.1 Impedem a aprovação

**1. Fio de relva por cima do portão do castelo.** Gravidade: **a corrigir** (critério 3, face que deixa ver através).
Sítio: fachada sul do castelo, por cima das duas folhas do portão, mosaicos ≈(15–16, 13).
Prova: foto 36b, linha y = 12, de x = 121 a x = 149: 29 píxeis seguidos, 1 de altura, na cor exata da relva (112,216,168), com os píxeis de trama (112,208,168) em x = 136, 137, 147 e 148. Tem a largura exata do bloco do portão. Por cima e por baixo é pedra.
Não é o emulador: nas seis fotografias do jogo original só encontrei píxeis isolados (2 a 5 por fotografia, pretos), nunca uma linha.
Não aparece nas fotos 37, 39, 40 e 41, tiradas mais de perto. Ou seja, aparece e desaparece conforme a distância, no eixo por onde o jogador sobe para o marco principal.
Origem: a junta já lá estava na ronda 2, na cor da terra (mesma foto, mesmo sítio, em dois troços). Ao passar o chão debaixo do castelo a erva (defeito 3 da ronda 2), ficou verde-água sobre pedra cinzenta.
O que fazer: fechar a junta entre o bloco do portão e a parede de cima (vértices comuns ou sobreposição) ou pôr uma face de pedra por trás. Fotografar o portão das linhas 15 a 20, uma fotografia por linha, e passar a contagem de fios: tem de dar zero.

**2. Chão de folhagem cortado a direito por baixo e ao lado das copas.** Gravidade: **a corrigir** (critério 4, mancha quadrada de mosaicos sem transição). Criado pela correção dos furos da mata.
O chão de folhagem posto debaixo das árvores é verde-azeitona claro (104,136,40) e acaba a direito contra a relva. Onde a mata faz orla sai por baixo das copas como uma faixa de 6 a 7 píxeis de altura com o fundo em linha reta, e ao lado como uma aresta vertical direita. As árvores passam a parecer assentes numa caixa.
Provas:
- foto 16, grupo a leste da porta sul: faixa em y ≈ 123–130, de x ≈ 154 a 256; aresta vertical direita em x ≈ 153–155, de y ≈ 73 a 130;
- foto 17: grupo a leste, faixa em y ≈ 84–90, x ≈ 153–256; grupo a oeste, faixa em y ≈ 110–115, x 0–87, com dente no canto direito;
- foto 18, as duas filas do topo; foto 15, grupo a leste da placa;
- foto 14-fora: placa a sair à direita da copa, x ≈ 100–102, y ≈ 148–186, e aresta direita do bloco de mata a oeste da casa;
- foto 12c: aresta vertical direita à esquerda da fila a sul dos tanques;
- mais discreto, como tira clara ao longo da orla: fotos 20a, 21, 30, 41c, 42.
Comparação: na foto 17 da ronda 2 o grupo a oeste não tinha faixa nenhuma e o de leste só a tinha em parte. A fila simples a sul da casa de Couros (foto 14-fora), que não levou chão de folhagem, vê-se limpa: troncos e sombra na relva.
O que fazer: pôr o chão de folhagem só nos mosaicos rodeados de árvores pelos quatro lados (os furos só apareciam entre quatro copas), ou escurecê-lo para o tom da sombra das copas e dar-lhe rebordo recortado. Repetir as fotos 12c, 14, 15, 16, 17 e 18 e voltar a correr a contagem de furos, que tem de continuar a zero.

### 3.2 Conferência da ronda 2, ponto a ponto

| Ponto | Estado | Prova e medida |
|---|---|---|
| 1 Parede invisível nas barreiras | **Resolvido** | Fotos 02, 05, 09, 10c: marcos e traves vermelhas da copa de cima à copa de baixo. Em (2,55) e (29,55) o jogador tem o marco ao lado e uma árvore a sul. Registo: POS (674,342), (674,343), (701,342), (701,343). |
| 2 Furos na mata | **Resolvido** | A minha contagem em 69 fotografias: 1 píxel solto (foto 20, (22,104)). Nos 23 pontos que a ronda 2 apontou (05, 09, 20a, 21, 26b, 42) não há relva num raio de 4 píxeis. Ficou o defeito 2 deste relatório. |
| 3 Franja de areia no castelo | **Resolvido** | Zero píxeis de terra ao longo dos flancos nas fotos 37, 40b, 41 e 41c. |
| 4 Faces laterais em ruído | **Resolvido** | Faixas lisas cor de pedra nas fotos 40b, 41c, 42, 28, 30 e 32b. |
| 5 Tronco da oliveira | **Resolvido** | Casca própria, sem tábuas nem ferragens (19, 23, 25, 27). |
| Planta aprovada e lista | **Veio** | `plantas_aprovada_e_jogo.png`; a planta do jogo bate com as fotografias. |
| Regresso ao Centro | **Veio** | w2 a w7: cura em Guimarães, perde no Campo de São Mamede, acorda no interior (8,13), sai em (679,340). |
| Colisões por cima dos guardas | **Aceite pela fotografia** | (2,52) e (29,52) ficam entre a placa, o guarda, a vedação e a árvore (02, 09). Não há linha no registo: ver secção 4. |

Conferi ainda, sem defeito: as três casas novas (empenas fechadas, soco, floreira, as três portas nos dois sentidos); os textos fotografados; a noite (47 a 50); a costura com a Rota 1; a fresta entre o Centro e a muralha, que passou de 10–12 píxeis para 1–2.

### 3.3 Sugestões (não impedem a aprovação)

- **Portão do castelo.** A ficha diz que as folhas ficaram juntas. Não ficaram: há um pilar de 5 píxeis entre duas folhas de 10 (foto 36b, y = 30). Continua a ler-se como duas portas.
- **Casas 11 e 16.** A fresta do frontão fica meio tapada pelo topo da porta do jogo (07, 20a, 21). Subi-la 2 píxeis ou tirá-la.
- **Casa 12.** Barra castanha de cerca de 18×3 píxeis debaixo da janela (21, 22-fora, 27). Não se percebe se é banco.
- **Chafariz, estátua e caldeira da oliveira:** como na ronda 2, por fazer.
- **Fresta de 1–2 píxeis** entre o Centro e a muralha (foto 01-fora, x = 175, y 56–67).
- **Ficha.** Diz cinco marcos por vedação; nas fotografias vêem-se três e duas traves.

### 3.4 Observações sem gravidade

- **Píxeis soltos.** 26 píxeis isolados cor de relva em 62 fotografias de dia. No jogo original, no mesmo emulador, há 2 a 5 por fotografia, pretos, e repetem-se nas mesmas posições em `orig_a` e `orig_b`: (24,85), (21,107), (170,124), (206,149). É do emulador.
- **Foto 50.** A caixa de texto está vazia porque foi apanhada a meio da subida: o topo está 16 píxeis mais abaixo do que na foto 40. O texto do portão vê-se na foto 40.
- **Gravação.** O jogador chama-se AAAAAAA. Convém saber se é essa a gravação que vai para o dono.
- Decisões do dono, fora do veredicto: textos antigos em inglês, selvagens provisórios, interiores e cenas numa fase posterior, desenho das casas, polícia do jogo original nas vedações.

## 4. O que não foi possível ver

- O portão do castelo a outras distâncias além das fotos 36b e 39: não sei em quantas linhas o fio aparece.
- A tentativa de passar por cima dos guardas: o registo não tem linha para (2,52) nem (29,52), e os empurrões contra a vedação só aparecem como posição final.
- Entardecer e manhã cedo; saídas, capela e flancos do castelo de noite.
- A entrada pela Rota 1 vinda de Entre-os-Rios; o voo.
- A mensagem do objeto dada pelo homem dos tanques.
- As pessoas dentro das casas e do Centro.
- O `.sav` e o `.dst` abertos por mim; outro emulador; telemóvel.
- O castelo inteiro num ecrã (limite da câmara, aceite na ronda 2).

## 5. Ordem de trabalho para a ronda 4

1. **Chão de folhagem (defeito 2).** Primeiro, porque entra em todas as fotografias com orla de mata. Confirmar com as duas contagens antes de fotografar.
2. **Junta do portão (defeito 1).** Fechar e fotografar das linhas 15 a 20. Se mexerem no bloco do portão, aproveitar para juntar as folhas.
3. **Provas.** As fotos 12c, 14, 15, 16, 17, 18 e 36b repetidas, a série do portão, uma passagem rápida ao resto e, se der, uma linha de registo para (2,52) e (29,52).

Fica o que passou, para não se estragar: vedações, mata sem furos, flancos do castelo, faces laterais, oliveira, casas de granito, calçada e lancis, muralhas, Paço, igreja, capela, tanques, vinhas, placas e textos, portas, costura com a Rota 1, regresso ao Centro, gravação.
