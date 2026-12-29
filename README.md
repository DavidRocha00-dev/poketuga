# Poketuga

ROM hack de Pokémon HeartGold com uma região feita de raiz a partir de Portugal. Projeto pessoal, para jogar em emulador; não é para vender nem distribuir.

**Este repositório não tem o jogo.** Não tem o ROM do HeartGold, nem jogos de teste montados, nem ficheiros tirados do jogo original, e não devem ser postos aqui (o `.gitignore` já recusa `.nds`, `.dst`, `base/`, `build/` e `orig/`). Cada pessoa monta o jogo a partir do seu próprio ROM, com os programas daqui.

## Estado
- **Entre-os-Rios** (vila inicial) e **Rota 1**: no jogo.
- **Guimarães**: no jogo, em vistoria (5 rondas feitas; falta fechar o acabamento da orla da mata). Relatórios em `docs/vistorias/guimaraes/`.
- Iniciais próprios (Rebentim, Gotiço, Brasito e evoluções) nos lugares das espécies 650–658.
- A seguir: Rota 2 e Braga.

## O que há em cada pasta
| Pasta | O que é |
|---|---|
| `mapa/` | Programas que geram os mapas (chão, prédios, colisões, eventos) e as texturas próprias. `guim_jogo.py` faz tudo: Entre-os-Rios, Rota 1 e Guimarães. |
| `texto/` | Programas que tiram e voltam a pôr os textos do jogo (nomes de sítios, placas, falas novas). |
| `ferramentas/` | Jogar no emulador por comandos, tirar fotografias, recolher provas para as vistorias, fazer gravações dentro de cada cidade. |
| `plantas/` | Código da app "Plantas das localidades". `guim.py` e `entre.py` são as plantas aprovadas. |
| `sprites/` | Programas que desenham os Pokémon inventados e as folhas mostradas para aprovação. |
| `hg-engine-alteracoes/` | O que muda no hg-engine: `alteracoes.patch`, os sprites trocados e o guião de Guimarães. |
| `gravacoes/` | Gravações do jogo já dentro de cada cidade, para testar sem fazer o percurso todo. |
| `docs/` | Guia técnico, regras do Vistoriador e relatórios das vistorias. |

## Como montar o jogo
Ver `docs/GUIA_TECNICO.md`. Em resumo: clonar o [hg-engine](https://github.com/BluRosie/hg-engine) na versão indicada em `hg-engine-alteracoes/VERSAO_DO_HG_ENGINE.txt`, pôr lá o vosso `rom.nds` (HeartGold dos EUA), aplicar as alterações, correr os geradores e fazer `make`.

## Regras do projeto
- Criaturas e gráficos novos são originais: nada de copiar ou decalcar Pokémon ou gráficos existentes.
- Sem Pokémon-comida, sem objetos com cara, poucas formas humanas.
- Cada cidade tem primeiro uma planta aprovada, depois vai para o jogo, e só é dada por pronta quando o Vistoriador a aprova (`docs/vistoriador.md`).
- Com cada cidade entrega-se uma gravação já dentro dela.
