# Vistoria — Guimarães — ronda 1

Data: 2026-12-29. Vistoria feita por agente à parte, só a partir das provas da pasta `guim_r1` (ficha, 7 folhas com 46 fotografias, fotografias soltas ampliadas, registo de posições). Não vi a cidade a ser feita, não corri o jogo e não alterei nada.

Coordenadas: mosaico da cidade = posição do registo menos (672, 288). Onde escrevo "≈" a posição foi estimada pela imagem. Os píxeis referem-se ao ecrã de cima das fotografias soltas (256×192).

## 1. Veredicto

**REPROVADA — ronda 1.**

Reconheço Guimarães no Paço, na igreja, na calçada e na ordem dos sítios de sul para norte, e o que foi testado a andar (portas, barreiras, combate) funciona. Mas a cidade não está acabada: há costuras à vista na areia e na calçada, largos e ruas cortados a direito sem remate, marcos que são borrões transparentes do tamanho da personagem, e uma placa tapada pelo guarda. Não assino obra com isto à vista.

## 2. Critérios

| # | Critério | Estado | Porquê, em curto |
|---|---|---|---|
| 1 | Identidade portuguesa | **Reprova** | Casas de Johto nas duas praças e em Couros; muralha do Toural reduzida a dois blocos; chafariz, padrão e estátua ilegíveis; oliveira é um pinheiro; tanques são um lago. |
| 2 | Bugs de jogo | **Reprova** (1 defeito) e provas em falta | Placa da Rota 2 tapada pelo guarda e lida de um mosaico que não é o dela. Portas, barreiras, linha 29 e combate: passam. |
| 3 | Bugs gráficos | **Reprova** | Fio de relva de 1 píxel a atravessar a areia em 8 fotografias; furos de 1 píxel na calçada; padrão transparente; furos na mata. |
| 4 | Acabamentos | **Reprova** | Calçada cortada a direito na porta sul, no lado oeste de Santiago, no lado leste da Oliveira e no caminho do castelo; franjas de areia à volta dos prédios novos. |
| 5 | Design visual | **Reprova** | Castelo lê-se como muro baixo com pátio de areia; marcos mais pequenos do que a personagem; relvados vazios dentro de muralhas. |
| 6 | Entrega | **Sem provas** | Não recebi a planta aprovada nem a lista de alterações; o estado guardado na pasta (`fim.dst`) está a meio de um combate. |

## 3. Defeitos

### Bloqueantes

**B1. Padrão do Salado transparente e minúsculo.**
Sítio: Largo da Oliveira, mosaico ≈(24,42). Provas: fotos 23, 24, 24b, 25 e sobretudo 26 (ao centro, por cima da cabeça do jogador). O padrão ocupa cerca de 16×30 píxeis, menos do que a personagem, e vê-se a calçada através dele; na 26 a metade de cima é um fantasma. É um marco numerado e não se percebe o que é.
O que fazer: refazer como peça opaca, com 2×2 mosaicos de base no mínimo e mais alta do que a personagem (quatro arcos, cobertura, cruz), contorno escuro como os objetos do jogo. Confirmar que o material não tem transparência.

**B2. Fio de relva de 1 píxel a atravessar a areia.**
Uma linha horizontal cor de relva, um píxel abaixo do rebordo de cima das manchas de areia. Medido nas fotografias soltas:
- foto 42: y=141, x 68–170 (areia entre o Campo de São Mamede e o Paço);
- foto 15: y=102, x 30–92 (caminho da Casa de Couros, linha ≈62); também foto 13: y=141, x 1–39;
- foto 09: y=78, x 164–183 (saída da Penha, passa atrás do guarda e do poste); também 08-fora: y=102, x 247–254; 07: y=141, x 235–254;
- foto 27: y=78, x 200–254 (areia atrás da igreja);
- foto 28: y=24, x 71–81 (caminho de terra da capela).
É o mesmo defeito repetido: está no mosaico de rebordo norte da areia.
O que fazer: corrigir a textura ou a malha desse mosaico (linha transparente ou UV um píxel fora) e voltar a fotografar todos estes sítios.

**B3. Placa da Rota 2 tapada pelo guarda e lida de lado.**
Sítio: saída de Braga. Guarda em (2,53), desenho da placa em ≈(2,52), barreira em (1,53–54). Provas: fotos 01-fora, 02, 03, 04 (a cabeça do guarda cobre a tábua da placa em todas) e 05. Na 05 o texto "Rota 2 / Guimarães – Braga" aparece com o jogador em (3,52) virado a norte, ou seja, ao lado da placa e a olhar para a relva. Ou o texto está preso ao mosaico errado, ou a fotografia não mostra o que a legenda diz; em qualquer dos casos o sítio natural para ler a placa (à frente dela) está ocupado pelo guarda.
O que fazer: tirar a placa de trás do guarda (por exemplo para (3,52) ou para o lado sul da rua), confirmar em que mosaico está o texto, e fotografar a leitura de frente.

**B4. Porta sul: calçada cortada a direito contra a terra, sem porta.**
Sítio: limite sul, linhas 63|64, colunas ≈15–17. Provas: fotos 11 (canto inferior esquerdo), 15, 16 (ao centro, por baixo do jogador) e 17 (duas linhas acima do jogador). A calçada acaba numa linha reta, o rebordo dela fica pendurado na relva e a terra da Rota 1 começa desalinhada cerca de meio mosaico para a esquerda. A planta chama-lhe "porta sul" e não há porta, arco nem muro.
O que fazer: fazer a transição calçada–terra com remate (mosaicos de passagem ou soleira de granito), alinhar as larguras, e construir a porta (dois cunhais de muralha ou arco) se é isso que a planta mostra.

**B5. Praça de Santiago (lado oeste) e Largo da Oliveira (lado leste) sem rebordo, contra mata cortada a meio.**
Provas: fotos 20, 20b, 21-fora e 22-fora (borda esquerda da praça, x≈100 na 21); fotos 23, 24b, 25 e 26 (borda direita do largo, x≈165 na 26). A calçada acaba numa linha vertical reta, com os losangos cortados e sem a faixa cinzenta que os outros lados têm; a mata encosta como papel de parede, com as árvores cortadas ao meio.
O que fazer: pôr rebordo em todo o contorno dos dois largos, deixar uma faixa de relva e fazer a orla da mata com árvores inteiras (ou muro, ou casas, que é o que lá há na cidade real).

**B6. Caminho do portão do castelo cortado a direito contra a areia.**
Sítio: colunas 15–16, linhas ≈14–18. Provas: fotos 33, 34, 37, 38, 39, 40, 41. A calçada atravessa a areia com as duas bordas em linha reta, sem remate, e o topo do caminho fica a uns 5 píxeis da porta, com uma tira de areia no meio (foto 41, canto superior esquerdo; foto 39, ao centro).
O que fazer: rebordo próprio calçada–areia nos dois lados e levar a calçada até à soleira do portão.

**B7. Castelo lê-se como muro baixo com pátio de areia; portão do tamanho de um alçapão; torre de menagem nunca aparece.**
Provas: fotos 37 a 42. O pano sul tem menos de dois mosaicos de face; logo atrás das ameias vê-se areia igual à de fora (foto 39, x 61–104 e 168–210, y 0–55), o que faz o conjunto parecer uma planta desenhada no chão. O portão mede 22×10 píxeis (foto 41, x 16–37, y 52–61), mais largo do que alto, mais pequeno do que a porta de uma casa. O bloco central (foto 39, topo, ao centro) fica cortado pelo cimo do ecrã: de nenhum sítio fotografado se vê o topo do castelo. As faces laterais das torres aparecem como tiras esborratadas (foto 41, x≈5–11, y 10–64; foto 42, x≈71–77, y 0–88).
O que fazer: subir os panos e as torres (o castelo tem de ser a coisa mais alta da cidade), chão do pátio diferente da areia de fora ou tapado, portão em arco com 2 mosaicos de largura e mais alto do que a personagem, e a torre de menagem visível inteira a partir da linha 14–16. Rever o mapeamento das faces laterais.

**B8. Chafariz do Toural: um mosaico, azul liso, some-se atrás do jogador.**
Sítio: ≈(11,54). Provas: fotos 01-fora (à direita), 06, 07, 11, 13, 14-fora, 15, 16, 19. É uma caixa cinzenta de cerca de 16×22 píxeis com um quadrado azul vivo e um quadradinho oco por cima; na 07, que devia mostrá-lo, o jogador tapa-o por inteiro. Parece marcador provisório. Também não há prova de que tenha texto.
O que fazer: chafariz com taça e coluna, 2×2 ou 3×3 mosaicos, no meio do largo, água com a cor da água do jogo; texto ao ler.

**B9. Muralha do Toural: dois blocos soltos.**
Sítio: (12–13,51) e (18–19,51). Provas: fotos 06, 07, 08-fora, 19. São dois troços de 2 mosaicos, cada um com relva ao lado e por trás; não fecham nada e leem-se como dois bancos de pedra. A inscrição "AQUI NASCEU PORTUGAL" só existe como texto.
O que fazer: fazer um troço de muralha ou torre a sério, mais alto do que a personagem, a ligar ao Centro e à Loja ou assumido como torre isolada, com as letras desenhadas na face.

**B10. Casas de Johto nas praças.**
Provas: fotos 14-fora (Casa de Couros), 20, 20b, 21-fora, 22-fora (as duas da Praça de Santiago), 27 e 28 (vistas de trás). São as casas de origem do HeartGold, com canteiro de flores, ao lado de prédios novos de granito. A Praça de Santiago vive das casas e aqui não tem nenhuma que seja dela. O critério 1 reprova casas que cheirem a Johto.
O que fazer: casas próprias (granito e cal, varanda de madeira, telha), pelo menos nas duas da praça e na de Couros. O Centro Pokémon e a Loja aceito-os como estão, por serem casas da marca. Se o dono aprovou as casas de origem na planta, é decisão dele e este ponto sobe ao dono em vez de ser corrigido.

### A corrigir

**C1. Furos de 1 píxel cor de relva na calçada.** Em quase todas as fotografias com calçada, nos cantos dos mosaicos. Exemplos medidos: foto 06 em (168,86), (169,105), (170,124), (171,143), (199,75), (201,96); foto 24b em (18,22), (15,41), (45,42), (40,85), (2,123), (35,128); foto 22-fora em (195,33), (197,54), (230,71), (208,170); foto 04 em (153,118); foto 01-fora em (250,98). Pode ser do emulador. O que fazer: fotografar uma cidade de origem no mesmo emulador; se lá não houver furos, fechar os vértices da malha da calçada; se houver, dizê-lo na ficha e fica encerrado.

**C2. Franjas de areia à volta dos prédios novos.** Igreja: fotos 23, 24, 24b, 25, 26 (pintas cor de areia ao longo das duas arestas laterais e por cima da torre). Capela: fotos 33, 35, 36, 37 (halo à volta do telhado). Paço: fotos 29, 30, 31, 32 (tira sob a fachada e na aresta oeste). O que fazer: ou alargar a areia até ser um terreiro com pelo menos um mosaico inteiro e rebordo limpo, ou tirá-la de debaixo dos prédios.

**C3. Remates do largo da estátua com o caminho de terra.** Sítio ≈(10–14, 19–23). Provas: fotos 28 (topo, x≈48–130, y 15–26), 29 (x≈60–106, y 36–48), 33, 34, 37 (por baixo da estátua). A areia entra pelo rebordo da calçada em degrau e sobram lascas de relva de 2–3 píxeis entre a areia e a calçada, em cima e em baixo. O que fazer: resolver o encontro dos três chãos com mosaicos de canto; nada de lascas.

**C4. Estátua do rei fundador ilegível.** Sítio ≈(12,20). Provas: fotos 29, 33, 34, 35, 37, 39. Borrão cinzento-esverdeado de cerca de 16×24 píxeis, sem contorno; na 33 e na 34 fica atrás da cabeça do jogador. O que fazer: figura com espada e escudo sobre pedestal alto, 1×2 ou 2×3, com contorno escuro.

**C5. A oliveira é uma conífera do jogo.** Sítio ≈(18,41). Provas: fotos 19, 23, 24, 24b, 25, 26. O autor declara-o na ficha; declarar não resolve. O largo tem o nome dela. A copa também é mais larga do que o canteiro. O que fazer: árvore de copa redonda, verde-acinzentada, tronco torcido, dentro do canteiro.

**C6. Tanques de Couros são um lago natural.** Sítio ≈(20–26, 58–60). Provas: fotos 08-fora, 09, 11, 12, 13, 15, 16. Uma só bacia com margem de terra; a margem sul e o canto sudoeste ficam tapados pelas copas da fila de árvores (foto 11). O que fazer: tanques retangulares de granito em grelha, com as quatro margens à vista; recuar as árvores uma linha.

**C7. Capela de São Miguel é uma caixa com telhado.** Sítio: porta em (5,22). Provas: fotos 33, 35, 36, 37. Sem cruz, sem sineira, porta sem arco; passa por arrecadação. O que fazer: cruz na empena, porta em arco, fresta.

**C8. Furos na mata.** Pintas cor de relva entre as árvores, a intervalos regulares. Provas: fotos 21-fora (x≈35, 68 e y≈109, 137, 165), 20, 14-fora, 26, 35, 42. O que fazer: fechar a textura ou a malha da mata de enchimento.

**C9. Prédios novos sem sombra no chão.** As casas de origem e o Centro têm faixa de sombra na base; a igreja (foto 25), o Paço (foto 30), a capela (foto 35), a muralha norte (foto 28) e o castelo (foto 39) não. O que fazer: a mesma sombra em todos.

**C10. Relvados vazios dentro das muralhas.** Provas: foto 28 (metade esquerda), 27, 29 (esquerda), 35 e 36 (a sul da capela). Entre a muralha norte e a Praça de Santiago, a oeste da rua, e entre a capela e a muralha, há áreas de cerca de 10×6 mosaicos só de relva. O que fazer: casas, quintais, muros ou arvoredo com sentido.

**C11. Muralha norte: abertura sem porta.** Sítio: linha 29, colunas ≈14–16. Provas: fotos 27, 28, 29. O muro para dos dois lados da rua e mais nada; na 30 as copas da mata entram por cima do extremo leste do muro. O que fazer: cunhais ou arco na passagem; afastar as árvores do muro.

**C12. Saídas fechadas: um poste só, e a Penha sem placa.** Provas: fotos 02, 04, 09, 10. Um poste com faixa vermelha numa rua de duas linhas não fecha nada à vista (fecha nas colisões, confirmado no registo). A estrada de Braga continua mais um mosaico e some-se debaixo das árvores. O que fazer: cancela ou vedação a toda a largura; placa "Caminho da Penha"; rematar o fim da calçada atrás da barreira.

**C13. Textos de porta.** "Museu. Abre em breve." (fotos 31 e 32, o mesmo texto na porta e na placa) soa a aviso de obra por acabar. "Fechada a esta hora." (fotos 25 e 36) promete que abre a outra hora, e não abre. O que fazer: uma razão do mundo do jogo, e texto diferente na placa do Paço.

**C14. Campo de São Mamede sem nada que o diga.** Provas: fotos 41, 42. É um retângulo de erva alta. O que fazer: marco ou placa da batalha.

## 4. O que não foi possível ver

- A planta aprovada e a planta da app: não as recebi. Não posso confirmar que o jogo é igual à planta.
- O sítio n.º 2 da planta: a ficha salta do (1) para o (3) e nenhuma fotografia o mostra.
- O castelo inteiro, a torre de menagem e o limite norte do mapa.
- A cidade de noite e ao entardecer (a ficha confirma).
- A entrada pela Rota 1 vinda de Entre-os-Rios nesta versão (a ficha confirma).
- Os cantos fora do percurso: leste do Toural por trás da Loja, a ligação entre Santiago e a Oliveira de ponta a ponta, os lados do castelo.
- A segunda fala do pescador. A ficha diz que a foto 13 mostra essa fala e que a placa dos tanques não foi lida; é ao contrário: a foto 13 mostra a placa ("Tanques de Couros / Aqui curtiam-se as peles.") e a segunda fala não aparece em nenhuma fotografia. Corrigir a ficha.
- A entrega do objeto pelo pescador (só há o início da fala, foto 12).
- Os textos completos: fotos 03, 10, 12, 20b, 24, 24b, 38 e 40 apanharam o texto a meio. Não pude conferir o fim das frases nem se cabem na caixa.
- O chafariz lido.
- Água: ninguém tentou andar para dentro do tanque, pescar ou surfar.
- Regresso ao Centro Pokémon depois de perder e voo para a cidade.
- Gravar e continuar dentro da cidade; estado de emulador aberto num jogo acabado de ligar. O `fim.dst` da pasta está a meio do combate da foto 43.
- Falar com as pessoas dentro das casas (troca, velho das quinas). Interiores, cenas da história, língua dos textos antigos ("Go!", menus) e lista de selvagens (Pidgey nv. 3 na foto 43) são decisão do dono para fase posterior: anoto, não reprovo.
- Telemóvel e outro emulador.

## 5. Ordem de trabalho para a ronda 2

1. **Costuras primeiro (B2, C1, C8).** São defeitos de mosaico: um arranjo na textura limpa oito ou mais sítios de uma vez, e tudo o que se fotografar depois já sai limpo.
2. **Remates (B4, B5, B6, C2, C3).** Rebordo em todo o contorno dos largos, transição calçada–terra e calçada–areia, encontros do largo da estátua, franjas dos prédios. É o grosso do que se vê mal em cada ecrã.
3. **Placa da Rota 2 (B3).** Mudança pequena; confirmar o mosaico do texto.
4. **Peças pequenas (B1, B8, C4, C12).** Padrão, chafariz, estátua e barreiras: opacos, com contorno, maiores do que a personagem.
5. **Marcos grandes (B7, B9, C5, C6, C7, C11).** Castelo, muralha do Toural, oliveira, tanques, capela, porta da muralha norte.
6. **Casas (B10).** Perguntar ao dono só se a planta aprovada já previa as casas de origem; se não previa, fazer casas próprias.
7. **Enchimento e luz (C9, C10, C13, C14).**
8. **Provas da ronda 2:** tudo o que mudou, mais uma passagem ao resto; textos fotografados com a frase completa; noite; castelo de todos os lados; os cantos em falta; o sítio n.º 2; a planta aprovada ao lado das capturas; lista do que mudou; estado guardado dentro da cidade, parado na rua, aberto num jogo acabado de ligar.

Fica o que passou, para não se estragar: calçada de losangos, Paço dos Duques com chaminés e torres, igreja com torre, ordem dos sítios de sul para norte, nomes e textos novos em português com acentos, as cinco portas a entrar e a sair, as duas barreiras e a linha 29 fechadas nas colisões, combate na erva alta.
