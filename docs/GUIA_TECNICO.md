# Guia técnico

## Montar
1. Clonar o hg-engine e ir para o commit de `hg-engine-alteracoes/VERSAO_DO_HG_ENGINE.txt`. Pôr o vosso `rom.nds` (HeartGold EUA) na raiz e fazer um `make` normal uma vez (cria `base/`).
2. Aplicar `hg-engine-alteracoes/alteracoes.patch` (`git apply`) e copiar por cima as pastas `data/` de `hg-engine-alteracoes/`.
3. Guardar cópias dos originais que os geradores precisam, numa pasta `orig/` fora do repositório: `base/root/a/0/6/5`, `a/0/3/2`, `a/0/4/1`, `base/arm9.bin`, `data/Encounters.c`.
4. Ordem de construção: `texto/aplicar_texto.py` → `mapa/guim_jogo.py` → `make -j2` no hg-engine → `mapa/entre_os_rios.py test.nds saida.nds` (põe as texturas e paletas próprias).
5. **Nunca correr `make dump_scripts` nem `dump_prepare`: apagam a pasta `base`.**

Os programas têm caminhos fixos (`/home/claude/hg/...`): é preciso ajustá-los à vossa máquina. É a primeira coisa a arrumar.

## Como os mapas são feitos
- Um mapa do jogo tem: colisões (32×32), lista de prédios, modelo 3D e alturas. O gerador (`mapa/genmapa.py`) usa o modelo de um mapa original como molde e só lhe reescreve as formas; não precisa do conversor da Nintendo.
- 1 mosaico = 1024 unidades; chão a y = 1024; 16 texels por mosaico; só quadriláteros.
- Colisões: 0 livre, 0x8000 fechado, 0x0002 erva alta, 0x0015 água, 0x8069 porta.
- Cidades maiores do que um bloco usam vários ficheiros de mapa novos, acrescentados ao fim do arquivo de mapas, e a matriz 0 diz que bloco fica em cada célula.
- `mapa/formas.py` faz peças em volume no próprio terreno (paredes de granito, telhados, portas, janelas, ameias, estátua, padrão, chafariz, oliveira, tanques, vedações).
- Texturas próprias (calçada portuguesa, granito, terra batida, telha, vinha, casca e folha de oliveira) ocupam lugares de texturas que o molde já tinha; não há lugares livres a mais.

## Regras visuais aprendidas (não repetir os erros)
- Uma caixa de altura h tapa 0,625·h linhas a norte: os prédios ficam a sul da sua pegada e as linhas atrás ficam fechadas.
- As copas tapam as duas linhas a norte de cada árvore: a erva que lá fica é fechada.
- Uma tira de erva de 1 mosaico entre duas ruas não tem peça de rebordo: encostar ou afastar.
- Onde a calçada toca na terra leva lancil de granito; a terra batida leva franja para a erva.
- O que está fechado nas colisões tem de se ver fechado (vedação, muro, árvore).
- Cenas antigas do jogo mexem o jogador sem olhar a colisões: deixar chão livre onde acontecem.
- A gravação guarda as personagens do mapa: depois de mudar eventos, entrar e sair de um prédio antes de ver ou gravar.

## Emulador por comandos (`ferramentas/play.py`)
Comandos: `wait:N`, `hold:TECLA:N`, `mash:TECLA:N:INTERVALO`, `touch:x:y`, `shot:nome`, `pos`, `achar:x0:x1:y0:y1`, `ir:X:Y`, `exportar:ficheiro.sav*`; opções `--load`, `--save`, `--importar`.
- `evid_guim.py ROM PASTA`: percurso completo de Guimarães com fotografias (caminhos calculados pelas colisões). `folhas.py PASTA`: folhas legendadas.
- `gravar_guim.sh ROM PASTA NOME`: gravação dentro da cidade (.sav e estado).
- `perder_guim.py`: cura no Centro, perde um combate e confirma onde se acorda.
- O dia e a noite seguem o relógio da máquina (mudar `TZ` para fotografar de dia).

## Guimarães: dados
- Usa o cabeçalho, os eventos (ficheiro 64), os guiões (850) e os textos (550) da antiga Cherrygrove. O guião novo é `data/scr_seq/scr_seq_00850_guimaraes.s` (ficheiros com cinco algarismos são sempre montados).
- Centro e Loja são os prédios do jogo; as três casas, o castelo, o Paço, a igreja, a capela e as muralhas são formas próprias. As casas mantêm a porta do jogo, que leva ao interior.
- Tabela de regresso (onde se acorda depois de perder) está no `arm9.bin`, corrigida pelo `guim_jogo.py`.

## Por decidir
Língua dos textos antigos (estão em inglês), lista de Pokémon selvagens por zona, interiores e cenas da história de Guimarães.
