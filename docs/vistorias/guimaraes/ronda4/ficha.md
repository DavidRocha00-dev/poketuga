# Guimarães — ficha de provas, ronda 4

Jogo: ROM hack de Pokémon sobre HeartGold. Ecrã 256×192; fotografias ampliadas 2×. Limites já aceites: a câmara mostra cerca de 5 linhas acima e abaixo do jogador (o castelo nunca cabe inteiro); o emulador desenha píxeis isolados nas juntas entre polígonos também no jogo original (`orig_a`…`orig_f`).

## Provas nesta pasta
- `folha_1.png` … `folha_10.png`: 74 fotografias legendadas — percurso completo de dia refeito nesta versão (65, incluindo a série do portão do castelo visto das linhas 20, 18, 17, 16 e 15), gravação nova (2), noite (3), perder um combate (4).
- `registo.txt`: percurso desta versão, 0 destinos falhados. `registo_perder.txt`: teste de perder.
- `relatorio_ronda3.md`; `plantas_aprovada_e_jogo.png`; `contar_furos.py`; `gravacao/Guimaraes.sav` e `.dst` (feitos nesta versão; fotos 45, 46).

## Resposta aos dois defeitos da ronda 3
1. **Fio de relva por cima do portão do castelo.** A causa era o lintel ser uma peça solta por cima da abertura: pela junta via-se o chão. Agora a parede é inteira atrás do portão e as folhas de madeira assentam na face. Série do portão: fotos 36c (linhas 20, 18, 17, 16, 15), 36b (linha 19), 39 e 40 (linha 14). Contagem do autor de fios de relva (segmentos horizontais de 8 ou mais píxeis com 1 de altura) nessas fotografias: zero.
   Com a mesma correção as duas folhas ficaram juntas, sem pilar ao meio (sugestão da ronda 3).
2. **Chão de folhagem a sair a direito por baixo e ao lado das copas.** O chão escuro passou a existir só nos mosaicos de árvore rodeados de árvores dos lados e com pelo menos três linhas de árvores a sul; na orla volta a ver-se o chão normal das árvores, com troncos e sombra. Rever as fotos 12c, 14, 15, 16, 17, 18, 20a, 21, 30, 41c e 42. A contagem de furos (`contar_furos.py`) continua sem manchas fechadas entre copas: as seis que lista com contexto "mata" são as mesmas da ronda 3 (erva à vista junto à vedação e junto ao cunhal da porta norte).

Nota: a mesma contagem dá uma linha de erva de 1 píxel na foto 28b (y = 79, x 1–93). Não é uma junta: é a faixa de erva que existe entre a vinha (linhas 25–27) e a muralha norte (linha 30), de que só se vê 1 píxel porque o topo do muro tapa o resto. As linhas em y = 190 de várias fotografias são a última linha do ecrã.

## O que mudou desde a ronda 3
Só estas duas coisas (junta/folhas do portão e regra do chão escuro da mata). Tudo o resto é igual; mesmo assim o percurso completo foi refeito e fotografado nesta versão.

## O que NÃO foi refeito nesta versão
- O teste de perder um combate (fotos w2, w3, w6, w7 e `registo_perder.txt`) é o da versão da ronda 3; desde então não mudaram colisões, eventos nem a tabela de regresso.
- As fotografias do jogo original e a planta comparada são as da ronda 3.

## O que NÃO foi visto
- Entardecer e manhã cedo; saídas, capela e flancos do castelo de noite.
- Entrada pela Rota 1 vinda de Entre-os-Rios nesta versão; o voo (não existe nesta fase).
- A mensagem do objeto dada pelo homem dos tanques; as pessoas dentro das casas e do Centro (as do jogo original).
- Telemóvel e outro emulador; o `.dst` foi feito no DeSmuME 0.9.12.
- Os mosaicos (2,52) e (29,52) não têm linha de registo porque não são alcançáveis (placa, guarda e vedação à volta).

## O que o autor declara
- Decisões do dono, fora desta vistoria: textos antigos em inglês, selvagens provisórios, interiores e cenas da história numa fase posterior, desenho das casas (granito e telha, escolhido pelo dono).
- Cada vedação tem três marcos de granito e duas traves vermelhas (a ficha da ronda 3 dizia cinco marcos: erro da ficha).
- Sugestões das rondas anteriores por fazer: textura própria da estátua, rebordo de pedra na taça do chafariz, terra na caldeira da oliveira, fresta do frontão das casas 11 e 16 meio tapada pela porta, peitoril da casa 12.
- A gravação tem o jogador com o nome AAAAAAA (posto pelo teste automático); é essa que vai para o dono, com esse aviso.
