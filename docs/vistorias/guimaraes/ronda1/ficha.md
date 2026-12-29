# Guimarães — ficha de provas, ronda 1

Jogo: ROM hack de Pokémon sobre HeartGold (hg-engine), região inventada com base em Portugal. Guimarães é a 2.ª localidade (depois de Entre-os-Rios), sem ginásio. Ecrã do jogo: 256×192; as fotografias estão ampliadas 2×.

## O que a cidade deve ser (planta aprovada pelo dono do jogo)
Cidade de 32×64 mosaicos, de sul para norte:
- Porta sul e Rota 1 (a sul). Tanques de Couros (17) com um pescador. Casa de Couros (16).
- Largo do Toural (15) com chafariz, Centro Pokémon (13) e Loja (14); muralha com a inscrição "AQUI NASCEU PORTUGAL" (7).
- Saída oeste para Braga (Rota 2) e saída leste para a Penha (18): AINDA NÃO EXISTEM as rotas; devem estar fechadas de forma clara.
- Rua de Santa Maria até à Praça de Santiago (10), com a Casa da troca (11) e a Casa do velho das quinas (12), e ao Largo da Oliveira (9), com a Igreja da Oliveira (8), a oliveira e o Padrão do Salado.
- Muralha norte; Paço dos Duques (6); estátua do rei fundador (5); Capela de São Miguel (4); Castelo (1) no alto; Campo de São Mamede (3) com erva alta.
Decisão do dono: o castelo, o Paço, a igreja e a capela NÃO abrem nesta fase (os interiores e as cenas da história são uma fase posterior); têm de dizer que estão fechados.

## Provas
- `folha_1.png` … `folha_7.png`: 46 fotografias legendadas, tiradas no emulador a jogar a partir de uma gravação dentro da cidade, de dia. As fotografias soltas (`NN_nome.png`, 256×384 com o ecrã de baixo) estão na mesma pasta.
- `registo.txt`: posições lidas da memória do jogo durante o percurso (coordenadas do mundo; cidade = x−672, y−288).

## O que foi testado e o resultado
- Entrar e sair: Centro Pokémon, Loja, Casa de Couros, Casa da troca, Casa do velho das quinas — todas entram e devolvem o jogador à porta certa (fotos 01, 08, 14, 21, 22).
- Barreira de Braga: jogador em (2,54) a andar 40 passos para oeste ficou em (2,54) (POS 674,342). Barreira da Penha: ficou em (29,54) (POS 701,342).
- Linha 29, atrás da muralha norte: a partir de (16,29), 30 passos para oeste levaram-no só até (14,29) (POS 686,317) — o resto da linha está fechado.
- Todos os 43 destinos do percurso foram alcançados pelo caminho calculado a partir das colisões (0 falhas no registo).
- Textos lidos no jogo: guarda de Braga (03), placa da Rota 2 (05), muralha (06), guarda da Penha (10), pescador (12, deu o objeto; à 2.ª vez diz a fala de 13), placa da cidade (15), pessoa de Santiago (20b), oliveira (24), pessoa do Largo (24b), igreja (25), padrão (26), Paço porta e placa (31, 32), estátua (34), capela (36), placa do castelo (38), portão (40). Algumas fotografias apanharam o texto a meio de ser escrito.
- Costura com a Rota 1 atravessada a pé (17, 18). Combate selvagem na erva alta do Campo de São Mamede (43).

## O que NÃO foi visto
- A cidade de noite e ao entardecer. A cidade vista a entrar pela Rota 1 a partir de Entre-os-Rios nesta versão (foi visto na versão anterior).
- A placa dos Tanques de Couros lida (a foto 13 mostra a 2.ª fala do pescador, não a placa).
- Cantos da cidade fora do percurso (por exemplo o lado oeste da Praça de Santiago junto à mata, o lado leste do Largo do Toural por trás da Loja).
- Nada foi visto num telemóvel nem noutro emulador.

## O que o autor já sabe e declara
- A oliveira do largo é uma árvore normal do jogo (não tem forma de oliveira).
- A lista de Pokémon selvagens é provisória (o dono vai enviar a lista final).
- Os textos antigos do jogo (menus, combate, interiores das casas e do Centro) estão em inglês: o dono ainda não decidiu a língua do jogo. Os textos novos da cidade estão em português. O nome do objeto "Mystic Water" ficou em inglês por ser o nome que o jogo usa.
- Os interiores das casas são os do jogo original, com as pessoas originais.
