# Vistoria — Guimarães — ronda 2

Data: 2026-12-29. Vistoria feita por agente à parte, só a partir das provas da pasta `guim_r2b` (ficha, relatório da ronda 1, planta do jogo, 9 folhas, fotografias soltas, registo de posições). Não vi a cidade a ser feita, não corri o jogo e não alterei nada.

Como medi: abri as 9 folhas e a planta; depois ampliei as fotografias soltas a escala inteira (5× a 14×, sem interpolação) e passei três contagens por programa em 60 fotografias de dia (fios de relva dentro da terra, píxeis de relva isolados na calçada, píxeis de relva fechados entre copas). Os píxeis que indico referem-se ao ecrã de cima das fotografias soltas (256×192). Mosaico da cidade = posição do registo menos (672, 288); "≈" quer dizer estimado pela imagem.

Nota de método: nas folhas reduzidas o Padrão do Salado parece translúcido. Ao píxel real é opaco. Não confiem nas folhas para julgar transparências; eu não confiei.

## 1. Veredicto

**REPROVADA — ronda 2.**

A cidade deu um salto: reconheço Guimarães sem ler o nome, os dez bloqueantes da ronda 1 estão resolvidos nas fotografias ou subiram ao dono, e não encontrei um único fio de relva na terra. Mas não assino: os furos da mata que a ficha dá por fechados continuam lá, nos mesmos píxeis da ronda 1; as duas barreiras deixam um mosaico de erva livre ao lado, fechado por parede invisível; e o castelo tem uma franja de areia e faces laterais em ruído ao longo dos dois flancos. São cinco arranjos pequenos e três provas em falta. Aprovar é binário.

## 2. Critérios

| # | Critério | Estado | Porquê, em curto |
|---|---|---|---|
| 1 | Identidade portuguesa | **Passa** | Castelo, Paço com chaminés, igreja com o Padrão à frente, oliveira, muralha com inscrição, tanques de Couros, capela e estátua, na ordem certa de sul para norte; granito, telha e calçada; textos novos em português correto. Casas de origem: pergunta ao dono (não conta). |
| 2 | Bugs de jogo | **Reprova** | Parede invisível em erva livre ao lado das duas barreiras (defeito 1). Falta a prova do regresso ao Centro. Portas, placas, tanque, costura com a Rota 1, combate e gravação: passam. |
| 3 | Bugs gráficos | **Reprova** | Furos cor de relva na mata, iguais aos da ronda 1 (defeito 2); faces laterais do castelo em ruído (defeito 4); tronco da oliveira com a textura da porta (defeito 5). |
| 4 | Acabamentos | **Reprova** | Franja de areia ao longo dos flancos do castelo (defeito 3). O resto dos remates da ronda 1 está feito. |
| 5 | Design visual | **Passa** | Cada ecrã tem ponto de interesse e lê-se; marcos maiores do que a personagem; relvados com vinha. Ficam sugestões (secção 3.3). |
| 6 | Entrega | **Sem provas completas** | Gravação e estado dentro da cidade, testados (43b, 44, 45, 46): passa. A planta do jogo bate com as fotografias. Não recebi a planta aprovada pelo dono nem a lista do que mudou em relação a ela. |

## 3. Defeitos

### 3.1 Impedem a aprovação

**1. Parede invisível ao lado das duas barreiras.** Gravidade: **bloqueante** (critério 2, "paredes invisíveis à vista"; critério 4, saídas).
Sítio: saída de Braga, mosaico (1,55); Caminho da Penha, mosaico (30,55).
Prova: foto 05 e registo. O jogador chega a (2,55), uma linha abaixo da estrada; a barreira só cobre as linhas 53–54 (o marco de baixo acaba ao nível do ombro do jogador, foto 05 x≈113–118, y≈56–90). À esquerda dele está erva lisa com cerca de mosaico e meio até às árvores (foto 05 x≈90–112, y≈86–100) e a ficha diz que dali não se avança. Na Penha é o espelho: foto 09, erva livre a leste e a sul do marco de baixo (x≈171–200, y≈104–122), e a ficha diz que de (29,55) não se avança. Atrás de cada barreira fica uma bolsa de erva de cerca de 2×4 mosaicos, à vista e fechada sem nada que o explique.
Ainda: a planta do jogo marca (2,55) e (29,55) como tracejado (fechado) e o registo mostra o jogador lá. Ou a planta ou as colisões estão um mosaico ao lado.
O que fazer: fechar à vista o que está fechado nas colisões. Uma árvore em (1,55) e outra em (30,55) encostadas ao último marco, ou mais um marco e uma trave até à linha 55. Testar e registar também (2,52)→(1,52) e (29,52)→(30,52), por cima dos guardas. Acertar o tracejado da planta com as colisões.

**2. Furos cor de relva na mata (C8 da ronda 1): não resolvido.** Gravidade: **a corrigir**.
A ficha diz que o chão no interior da mata passou a folhagem escura. As fotografias não mostram isso: contei 57 manchas de relva viva, cor exata (112,216,168), de 1 a 8 píxeis, fechadas entre copas, em 24 fotografias, a intervalos regulares de cerca de 35 píxeis na horizontal e 27 na vertical. Na foto 21 estão em (35,109) e (32,136), os mesmos sítios que a ronda 1 apontou (x≈35, y≈109 e 137).
Provas, medidas:
- foto 05 (mata a oeste da saída de Braga): (52,109), (14,136), (50,136), (85,137), (82,165);
- foto 20a (a oeste de Santiago): (55,72), (53,96), (16,122), (51,123), (12,150), (48,150), (84,151);
- foto 26b (a leste da Oliveira): (172,137), (207,136), (210,165);
- foto 09 (a sul da Penha): (206,123), (173,151), (208,150), (211,180);
- foto 42 (a leste do Campo de São Mamede): (223,123), (226,150);
- também nas fotos 02, 03, 04, 10, 10b, 12c, 13b, 14-fora, 15, 16, 20, 20b, 26, 36, 45.
Aparecem quase só na metade de baixo do ecrã (y > 95), onde a câmara olha mais a pique: é o chão a ver-se entre os modelos das árvores. Boa parte fica nas colunas de fora da cidade (floresta de enchimento a oeste da coluna 0 e a leste da 31), que é onde o arranjo não chegou.
O que fazer: pôr o chão escuro debaixo de todas as árvores de mata, incluindo as colunas da orla e os blocos de enchimento vizinhos, ou fechar os texels transparentes da textura da árvore. Prova para a ronda 3: repetir as fotos 05, 20a, 21, 26b, 09 e 42 e a contagem tem de dar zero.

**3. Franja de areia ao longo dos flancos do castelo.** Gravidade: **a corrigir** (critério 4; é o defeito C2 da ronda 1, que foi tirado da igreja, da capela e do Paço e ficou no castelo; na ronda 1 os flancos não tinham sido fotografados).
Sítio: base da face oeste (limite da coluna 9) e da face leste (limite da coluna 22), linhas ≈4–13.
Provas: foto 40b, x 131–137, y 25–143 (104 linhas de píxeis seguidas com areia, largura mediana 3 px); foto 41c, x 121–126, y 35–160 (113 linhas, mediana 4 px); foto 37, x 115–124, y 2–69; foto 41, x 136–142, y 1–69; cantos na foto 39 (x 17–25, y 75–94) e na 36b (x 26–33, y 21–39). É o dente do remate da terra que está por baixo do castelo a sair para a erva.
O que fazer: tirar a terra de debaixo do castelo fora do terreiro (chão de erva ou de pedra até à parede, com o soco), ou assumir um caminho de ronda com um mosaico inteiro e rebordo limpo. Fotografar outra vez os dois flancos.

**4. Faces laterais do castelo em ruído (resto do B7).** Gravidade: **a corrigir**.
A ronda 1 pediu para rever o mapeamento das faces laterais das torres. Continuam a aparecer como tiras pontilhadas, com a textura de pedra esmagada.
Provas: foto 41c, x≈28–39, y 0–72 e x≈42–49, y≈78–122; foto 40b, x≈217–224, y 0–55 e x≈207–212, y≈67–98; mais estreitas na foto 39 (x≈53–57 e x≈217–222, y≈12–50).
O que fazer: nas faces leste e oeste das torres altas usar uma textura lisa ou de fiadas largas (ou cor de pedra sem textura), com aresta escura. Fotografar os flancos.

**5. Tronco da oliveira com a textura da porta.** Gravidade: **a corrigir** (menor; critério 3, textura partilhada onde não devia).
Sítio: Largo da Oliveira, (18–19, 40–41).
Provas: foto 19, x 160–171, y 19–29; foto 27, x 167–180, y 168–177. O tronco tem as mesmas quatro cores da porta da igreja e do portão — (40,32,16), (64,40,24), (80,56,32), (96,64,40) —, as tábuas ao alto, as travessas escuras e os dois pontos amarelados das ferragens. É uma porta enrolada.
O que fazer: textura de casca própria, tronco torcido se couber. A copa e a caldeira passam.

### 3.2 Provas em falta (têm de vir na ronda 3)

- **Planta aprovada pelo dono e lista do que mudou em relação a ela.** Recebi só a planta do jogo. A ficha cita a planta aprovada (B10) mas não a junta. Sem ela não fecho o critério 6.
- **Regresso ao Centro depois de perder.** A ficha confirma que não foi jogado nesta versão. Perder um combate e fotografar onde se acorda.
- **Colisões por cima das barreiras:** (2,52)→(1,52) e (29,52)→(30,52), como dito no defeito 1.

### 3.3 Sugestões (não impedem a aprovação)

- **Padrão do Salado.** Está opaco e maior do que a personagem. O telhado não tem contorno escuro e é da cor da igreja que tem atrás: a silhueta perde-se (fotos 23, 24, 26). O cruzeiro não se distingue. À porta da igreja a personagem fica tapada da cintura para baixo pela cobertura (foto 25, só se vê do y≈80 ao 94). Um mosaico mais a sul e pedra mais clara resolviam as três coisas.
- **Estátua.** Pedestal e figura, cerca de 15×31 px, opaca. A espada e o escudo que a ficha declara não se distinguem, e a figura usa a pedra de fiadas da muralha (foto 36b, x≈69–86, y≈80–114). Textura própria e silhueta mais aberta.
- **Chafariz.** Lê-se como chafariz. A taça de cima é um quadrado azul sem rebordo de pedra (foto 07, x≈114–127, y≈45–53) e a água é azul liso.
- **Muralha do Toural.** Do lado da Loja encosta. Do lado do Centro fica uma fresta de erva de 10–12 px (foto 06b, x≈44–55, y≈45–88; foto 46, x≈60–74, y≈12–46). Meio mosaico de muro fechava-a.
- **Terreiro e largo da estátua.** Entre a terra e a calçada sobra uma tira de erva de 2–3 px a todo o comprimento (foto 36b, y≈80–84, x≈46–120; foto 39, y≈146–150, x≈40–115). Ou encostar com lancil, como no caminho, ou afastar um mosaico inteiro.
- **Portão do castelo.** São duas folhas separadas por um pilar de pedra, sem arco: lê-se como duas portas (fotos 36b, 39).
- **Igreja e Paço.** Aresta oeste das torres serrilhada e com ruído, 3–6 px (foto 28, x≈207–218, y≈128–192; foto 32b, x≈217–224, y≈45–150). O mesmo arranjo do defeito 4 serve.
- **Caldeira da oliveira** com calçada lá dentro em vez de terra.
- **Relvado** de cerca de 4×8 mosaicos entre a Rua de Santa Maria e a igreja, a sul da muralha norte (foto 28): o único que ficou vazio.
- **Píxeis soltos na calçada (C1).** Passaram de dezenas por fotografia para 18 em 60 fotografias, um píxel cada: foto 07 (207,8), (223,146), (225,163); 08-fora (10,187); 12 e 12b (2,123); 13 e 20 (56,85); 22-fora (230,71); 23 (31,34); 24b (18,22) e (2,123); 27 e 28 (106,21); 28b (166,175); 32b (181,45); 34 (199,75); 41 (2,123). O (2,123) repete-se em quatro sítios diferentes da cidade, o que cheira a emulador. Uma fotografia de uma cidade de origem no mesmo emulador, na ficha, encerra o assunto.
- **Ficha.** Diz 65 fotografias; são 70. Diz soco "escuro"; nas fotografias é uma faixa clara.

### 3.4 Conferência da ronda 1, ponto a ponto

| Ponto | Estado nas fotografias | Prova |
|---|---|---|
| B1 Padrão | Resolvido (opaco ao píxel real, 2×2, cerca de 32×45 px). Sugestões em 3.3 | 23, 24, 25, 26, 48 |
| B2 fio de relva | Resolvido. Nenhuma linha de relva dentro da terra em 60 fotografias | 07, 14, 16, 17, 33, 36b, 39, 41 |
| B3 placa da Rota 2 | Resolvido. Placa em (3,52), lida de (3,53), guarda ao lado | 02, 04, registo |
| B4 porta sul | Resolvido. Dois marcos, lancil, larguras alinhadas | 15, 16, 17 |
| B5 Santiago oeste / Oliveira leste | Resolvido. Rebordo e faixa de erva, árvores inteiras | 20a, 26b |
| B6 caminho do castelo | Resolvido. Lancil dos dois lados, calçada até ao portão | 36b, 39 |
| B7 castelo | Resolvido no essencial (altura, adarve de pedra, portão de 2 mosaicos). Torre de menagem inteira: limite da câmara, aceite. Ficam os defeitos 3 e 4 | 36b–41c |
| B8 chafariz | Resolvido. Tanque, coluna, texto | 06, 07, 07b |
| B9 muralha do Toural | Resolvido. Cunhais ameados, faixa de inscrição, texto ao encostar. Fresta em 3.3 | 06, 06b, 19 |
| B10 casas de origem | Decisão do dono. Sobe como pergunta | 14, 20, 21, 22 |
| C1 furos na calçada | Resolvido no essencial. Resto em 3.3 | — |
| C2 franjas nos prédios | Resolvido na igreja, na capela e no Paço. Aparece no castelo (defeito 3) | 25, 30, 35 |
| C3 largo da estátua | Resolvido. Caminho da capela em calçada | 32b, 33 |
| C4 estátua | Resolvido no essencial. Sugestão em 3.3 | 34b, 36b |
| C5 oliveira | Árvore própria, copa e caldeira certas. Tronco: defeito 5 | 19, 23, 27 |
| C6 tanques | Resolvido. Três tanques de granito, margens à vista, não se entra | 11, 12c, 13b |
| C7 capela | Resolvido. Cruz e fresta | 35, 36 |
| C8 furos na mata | **Não resolvido** (defeito 2) | 05, 20a, 21, 26b |
| C9 sombras | Resolvido por soco na base (claro, não escuro) | 25, 30, 35, 39 |
| C10 relvados vazios | Resolvido. Vinha atrás das casas e junto à capela | 27, 28, 32b, 35 |
| C11 porta da muralha norte | Resolvido. Cunhais ameados | 28, 28b, 29 |
| C12 saídas | Barreira a toda a largura da estrada, placa da Penha, estrada acaba na barreira. Fica o defeito 1 | 02, 05, 09, 10b |
| C13 textos de porta | Resolvido | 25, 31, 32, 36 |
| C14 Campo de São Mamede | Resolvido. Placa da batalha de 1128 | 41b |
| Provas em falta | Textos completos, castelo dos quatro lados, sítio n.º 2, noite, gravação: vieram. Planta aprovada e lista de alterações: não vieram | — |

Conferi ainda, sem defeito: os 23 textos fotografados (ortografia e acentos certos); as cinco portas nos dois sentidos; o tanque fechado; a linha atrás da muralha norte; a costura com a Rota 1; o combate na erva alta; gravar, continuar e andar; a noite no Toural e na Oliveira (a água escurece na mesma proporção da calçada, medi).

## 4. O que não foi possível ver

- A planta aprovada pelo dono e a planta da app.
- O regresso ao Centro depois de perder e o voo.
- A entrega do objeto pelo homem dos tanques: vejo a primeira fala e a fala da segunda vez, não a mensagem do objeto nem qual é.
- O castelo inteiro num ecrã e o topo da torre de menagem (limite da câmara, explicado na ficha); o limite norte do mapa por trás do castelo.
- O castelo, o Paço, a capela e as saídas de noite; entardecer e manhã cedo.
- A entrada pela Rota 1 vinda de Entre-os-Rios.
- A colisão do próprio chafariz (só foi lido de sul) e a fresta entre o Centro e a muralha.
- As pessoas dentro das casas e do Centro.
- O estado `.dst` aberto por mim ou noutro emulador; telemóvel.
- Se os furos da mata existem no HeartGold de origem: não tenho fotografia de comparação. A ronda 1 mandou fechá-los e é isso que conta.

Para o dono, sem peso no veredicto: casas de origem recoloridas (B10); textos antigos em inglês ("You encountered a wild Sentret!", menus); lista de selvagens provisória; interiores e cenas do castelo, Paço, igreja e capela numa fase posterior; polícia do jogo original nas barreiras.

## 5. Ordem de trabalho para a ronda 3

1. **Mata (defeito 2).** Primeiro, porque entra em todas as fotografias com árvores e porque a ficha o deu por feito sem estar. Confirmar com a contagem antes de fotografar o resto.
2. **Barreiras (defeito 1).** Duas árvores ou dois marcos, mais o teste por cima dos guardas e o acerto do tracejado da planta.
3. **Castelo (defeitos 3 e 4).** Tirar a terra de debaixo dos flancos e alisar as faces laterais. Aproveitar para a igreja e o Paço, se quiserem.
4. **Oliveira (defeito 5).** Trocar a textura do tronco.
5. **Provas.** Planta aprovada ao lado da planta do jogo, lista do que mudou, regresso ao Centro, e as fotografias 05, 09, 19, 20a, 21, 26b, 27, 37, 39, 40b, 41, 41c e 42 repetidas, mais uma passagem rápida ao resto.
6. **Sugestões**, se houver tempo: Padrão um mosaico a sul, fresta do Centro, tira de erva do terreiro.

Fica o que passou, para não se estragar: calçada e remates, lancis, porta sul, muralhas e cunhais, Paço, igreja, capela, tanques, vinhas, placas e textos, as cinco portas, a costura com a Rota 1, a gravação dentro da cidade.
