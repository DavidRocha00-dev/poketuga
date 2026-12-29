# Guimarães — ficha de provas, ronda 3

Jogo: ROM hack de Pokémon sobre HeartGold (hg-engine). Ecrã 256×192; fotografias ampliadas 2×. A câmara mostra cerca de 5 linhas acima e abaixo do jogador; um prédio tapa 0,6 linhas a norte por cada mosaico de altura (o castelo, com 10 linhas de fundo, nunca cabe inteiro num ecrã: limite aceite na ronda 2).

## Provas nesta pasta
- `folha_1.png` … `folha_11.png`: 82 fotografias legendadas — percurso completo de dia (60), gravação (2), noite (4), perder um combate (7), comparação com o jogo original (3 de 6). Fotografias soltas `nome.png` (256×384).
- `plantas_aprovada_e_jogo.png`: a planta aprovada pelo dono (a da app) ao lado da planta do jogo, com a lista do que mudou.
- `registo.txt` (percurso: 0 destinos falhados) e `registo_perder.txt` (teste de perder).
- `relatorio_ronda2.md`: o relatório da ronda 2.
- `contar_furos.py`: o programa com que o autor contou manchas de erva fechadas entre copas e píxeis soltos (uso: `python3 contar_furos.py PASTA`).
- `gravacao/Guimaraes.sav` e `.dst`: gravação e estado, parados no Toural (fotos 45, 46).
- `orig_a.png` … `orig_f.png`: seis fotografias do jogo ORIGINAL (New Bark Town) no mesmo emulador, só para comparação.

## Resposta aos cinco defeitos da ronda 2
1. **Parede invisível ao lado das barreiras.** A vedação passou a ir de mata a mata: cinco marcos de granito e duas traves vermelhas nas linhas 52–55, em Braga (x≈1,7) e na Penha (x≈30,3). O que está fechado vê-se fechado (fotos 01-fora, 02–05, 09–10c). Registo: de (2,54) e (2,55) para oeste não se avança; de (29,54) e (29,55) para leste também não. Os mosaicos (2,52) e (29,52), por cima dos guardas, deixaram de ser alcançáveis: ficam entre a placa, o guarda e a vedação (o cálculo de caminho pelas colisões não encontra percurso até lá).
2. **Furos de relva na mata.** Duas causas, duas correções: (a) nos blocos da cidade e da Rota 1, todo o mosaico de árvore que tem outra árvore a sul passou a ter chão de folhagem escura; (b) os sete blocos vizinhos da cidade deixaram de usar a mata de enchimento do jogo e usam um bloco de mata feito da mesma maneira. Contagem do autor com `contar_furos.py` nas 60 fotografias de dia do percurso: nenhuma mancha fechada entre copas; as que o programa lista com contexto "mata" são erva à vista junto à vedação (01-fora 49,139), junto à placa da cidade (07 240,156) e entre o cunhal da porta norte e a rua (28, 28b, 29). Repetir a contagem nas fotos 05, 09, 20a, 21, 26b e 42.
3. **Franja de areia nos flancos do castelo.** O chão por baixo do castelo passou a erva; só o Terreiro da Ordem, à frente, é de terra (fotos 37, 39, 40b, 41, 41c).
4. **Faces laterais em ruído.** As faces viradas a leste e a oeste de muros, torres, igreja, Paço, capela e casas passaram a cor de pedra lisa (fotos 40b, 41c, 28, 32b).
5. **Tronco da oliveira.** Casca própria (cinzento-acastanhado com veios), na mesma textura da copa (fotos 19, 23, 24, 27).

## Provas que faltavam
- **Planta aprovada e lista do que mudou:** `plantas_aprovada_e_jogo.png`.
- **Regresso ao Centro depois de perder:** fotos w2–w7 e `registo_perder.txt`. Curou-se no Centro de Guimarães, perdeu-se um combate selvagem no Campo de São Mamede (só com o ataque que não faz dano) e o jogador acordou dentro do Centro (POS 8,13 = interior) e saiu para (679,340), a porta do Centro de Guimarães.
- **Colisões por cima dos guardas:** ver ponto 1.

## Sugestões da ronda 2 que foram feitas
Padrão um mosaico mais a sul (a porta da igreja fica livre: foto 25); muralha encostada ao Centro (fotos 01-fora, 06b); o largo da estátua encosta ao terreiro com lancil (fotos 33, 36b, 39); portão do castelo com as duas folhas juntas (39, 40); vinha no relvado entre a rua e a igreja (27, 28); ficha com as contagens certas.
Não foram feitas: textura própria para a estátua, rebordo de pedra na taça do chafariz, terra dentro da caldeira da oliveira.

## Casas (B10 da ronda 1): decisão do dono
O dono viu a folha 7 da ronda 2 (capela e Paço) e escreveu "eu gostei do design das casas que está aqui". As três casas (11, 12 e 16) deixaram de ser as do HeartGold: são de granito com telha, no desenho da capela; uma tem o telhado virado à rua, com chaminé. Mantêm a porta do jogo, que abre e leva ao interior, e têm uma floreira de granito onde estava a caixa do correio (fotos 01-fora, 07, 14, 20–22). As três portas entram e saem (registo: 679,350 / 677,327 / 682,327).

## Píxeis soltos (C1): comparação com o jogo original
No jogo ORIGINAL, no mesmo emulador, contei por programa 38 píxeis isolados em 6 fotografias de New Bark Town (`orig_a`…`orig_f`), vários na mesma posição do ecrã em fotografias diferentes — por exemplo (24,85), (21,107), (170,124) e (206,149) em `orig_a` e `orig_b`. É o emulador a desenhar as juntas entre polígonos; no jogo original aparecem a preto, aqui aparecem da cor do forro.

## O que NÃO foi visto
- Entardecer e manhã cedo; as saídas e a capela de noite.
- Entrada pela Rota 1 vinda de Entre-os-Rios nesta versão; o voo (não há voo nesta fase do jogo).
- A mensagem do objeto dada pelo homem dos tanques (vê-se a 1.ª fala e a fala da 2.ª vez).
- As pessoas dentro das casas e do Centro (são as do jogo original, em inglês).
- Telemóvel e outro emulador; o `.dst` foi feito no DeSmuME 0.9.12.

## O que o autor declara
- Decisões do dono, fora desta vistoria: língua dos textos antigos (inglês), lista de selvagens provisória (Pidgey, Sentret), interiores e cenas da história (castelo, Paço, igreja e capela não abrem nesta fase).
- O agente das vedações usa a figura de polícia do jogo original; a água dos tanques e do chafariz usa a textura de água parada do jogo.
- A planta da app ainda mostra a versão aprovada; é atualizada para a versão do jogo depois de a cidade ser aprovada.
