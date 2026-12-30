# Guimarães — ficha de provas, ronda 6

Limites já aceites: câmara (cerca de 5 linhas acima e abaixo do jogador) e píxeis isolados do emulador (também no jogo original, `orig_*`).

## Decisão do dono sobre a orla da mata
A ronda 5 mandou subir ao dono o acabamento da mata, com três saídas. O dono viu as três construídas no jogo, lado a lado, e escolheu a primeira: **"sem chão escuro na coluna de fora"**. É essa que está nesta versão: o chão escuro continua debaixo de cada árvore que tem outra a sul, exceto nos mosaicos que têm relva (e não árvore) a leste ou a oeste.

## Provas nesta pasta
- `folha_1.png` … `folha_10.png`: percurso completo de dia refeito nesta versão (65 fotografias), gravação desta versão (45, 46), duas de noite nas orlas (47, 48) e duas do teste de perder (da versão da ronda 3).
- **Hora do jogo das fotografias de dia: cerca das 11h50** (na ronda 5 foram tiradas ao fim da tarde do jogo, e por isso a pedra saiu um degrau mais escura).
- `registo.txt` (0 destinos falhados), `registo_perder.txt`, `relatorio_ronda5.md`, `plantas_aprovada_e_jogo.png`.
- `contar_furos_vistoriador.py` (contador de furos da ronda 4) e `medir_faixas_vistoriador.py` (medidor de faixas lisas da ronda 5; uso: `python3 -I medir_faixas_vistoriador.py PASTA 88,104,56 4`).
- `gravacao/Guimaraes.sav` e `.dst`, feitos nesta versão.

## As três contagens pedidas na ronda 5, feitas antes de fotografar
1. Furos de relva entre copas (contador da ronda 4): 10 manchas, 2 com 3 ou mais píxeis — as duas são o mesmo caso, nas fotos 05 (122,104) e 10c (133,104): é o mosaico de erva onde o jogador está parado ((2,55) e (29,55), a faixa de erva a sul do fim da estrada), que na fotografia fica cercado pelas copas e pelo próprio jogador. Não é um furo entre quatro copas. As outras 8 manchas têm 1 ou 2 píxeis.
2. Faixas lisas do tom (88,104,56) encostadas à relva, com 4 ou mais píxeis de largura (medidor da ronda 5): ver o resultado em baixo; na ronda 5 eram 21 troços.
3. Chão a direito por baixo das copas: a fila da frente continua sem chão escuro (rever 12c, 14, 15, 16, 17, 18).

Resultado do medidor de faixas nesta pasta: **0 troços** (ronda 5: 21).

## Outra mudança nesta ronda: as saídas de Braga e da Penha
Atrás das vedações a cidade tinha uma faixa de erva de 2 mosaicos até ao limite do mapa, e era nessa costura com a mata vizinha que sobrava sempre ou uma faixa escura ou furos. Agora a mata fecha até ao limite: três árvores de cada lado (colunas 0–1 e 30–31, linhas 52–57). Com as árvores encostadas ao fim da estrada, as vedações de marcos e traves ficavam meio tapadas pelas copas e foram retiradas: a estrada acaba na mata, com o guarda e a placa (fotos 01-fora, 02–05, 09–10c). Os blocos de mata vizinhos passaram a ser feitos à medida de cada lado da cidade. Registo: de (2,54), (2,55), (29,54) e (29,55) continua a não se avançar.

## O que mudou desde a ronda 5
A regra do chão escuro (coluna de fora retirada), as duas saídas (acima) e a hora das fotografias. O percurso completo foi refeito.

## O que NÃO foi refeito / visto
- Teste de perder: é o da versão da ronda 3 (colisões, eventos e tabela de regresso não mudaram).
- Entardecer; entrada pela Rota 1 vinda de Entre-os-Rios; telemóvel e outro emulador; matas fora do alcance do percurso.

## O que o autor declara
Decisões do dono fora da vistoria (textos antigos em inglês, selvagens provisórios, interiores e cenas numa fase posterior, desenho das casas, solução da orla da mata); sugestões por fazer (textura da estátua, taça do chafariz, caldeira da oliveira, fresta das casas 11 e 16, peitoril da casa 12, faixa de erva de 1 píxel atrás da muralha norte, vinha junto à igreja); jogador da gravação chama-se AAAAAAA.
