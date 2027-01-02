# Pokémon do Poketuga: pacote para o hg-engine

96 Pokémon novos (95 e a Mega) com sprites, stats, habilidades, ataques, TM, evoluções e textos da Pokédex. Atualiza também os 9 iniciais: nome em inglês e imagens novas.

## Como meter
1. Hg-engine no commit de sempre, com o `alteracoes.patch` aplicado e as pastas `data/` copiadas.
2. Na raiz do hg-engine: `python3 caminho/para/pacote/aplicar.py`
3. `make`, como de costume.

Pode correr mais do que uma vez. Corre-o depois do `mapa/integrar.py`, que volta a pôr os iniciais antigos.

## O que foi verificado
Aplicado sobre o commit 7ddbf00 com as alterações do Teste 27: as tabelas mudadas compilam, as 840 imagens convertem com as ferramentas do motor e os ataques são lidos pelo gerador. **A ROM não foi montada nem jogada.**

## O que falta fazer no jogo
- Encontros, missões e hidden grottos: este pacote não mexe em `Encounters.c` nem nos guiões.
- **Tirar SPECIES_MUDBRAY da erva em `Encounters.c`.** Esse lugar agora é o Mirandonk, que só deve aparecer na hidden grotto, uma vez.
- Textos do laboratório (`texto/comuns.json`): trocar REBENTIM, BRASITO e GOTIÇO por LEAFUB, EMBERCHICK e DROPLING.
- O mestre do pau em Guimarães ensina Branch Poke só a partir do nível 30.
- A Pedra de Fogo e o Chocalho só se arranjam do Ato 2 em diante.
- Gritos: cada Pokémon usa o grito do que lá estava antes.
- Os TM são uma primeira proposta automática, pelos tipos e pelos ataques de cada um.
- A Pokédex regional ainda não os lista.

## Itens com nome novo
| Item | Nome do motor | Para |
|---|---|---|
| Chocalho | ITEM_SOOTHE_BELL | Maskid, e amizade do Flurripup |
| Espada Real (a Espada do Fundador) | ITEM_TART_APPLE | Cubsquire |
| Coroa da Rainha | ITEM_SWEET_APPLE | Sorrowisp |
| Tidehoundite | ITEM_DIANCITE | Mega do Tidehound |

## Lugares ocupados
As sete formas do lince são espécies separadas. O Mirandonk ficou no lugar do Mudbray, por isso os dois treinadores da Rota 5 já passam a usá-lo.

| Pokémon | SPECIES_ | Evolui |
|---|---|---|
| Glimgrub | BUNNELBY | nível 18, de noite |
| Voltfly | DIGGERSBY |  |
| Tadstick | FLETCHLING | nível 16 |
| Staffrog | FLETCHINDER | sabe Branch Poke |
| Toadmaster | TALONFLAME |  |
| Pebblade | SCATTERBUG | nível 36 |
| Granitor | SPEWPA |  |
| Cubsquire | SKIDDO | usa a Espada Real |
| Bearoyal | GOGOAT |  |
| Hobblin | PANCHAM | Pedra de Fogo |
| Hobblaze | PANGORO |  |
| Burrlet | HONEDGE | nível 24 |
| Hedgenut | DOUBLADE |  |
| Maskid | SPRITZEE | de noite, a segurar o Chocalho |
| Rattlemask | AROMATISSE |  |
| Mirandonk | MUDBRAY |  |
| Gryphlet | SWIRLIX | nível 38 |
| Gryphguard | SLURPUFF |  |
| Pilfret | BINACLE | nível 32, de noite |
| Banditoat | SKRELP |  |
| Rustling | CLAUNCHER | nível 40 |
| Bridgeboa | CLAWITZER |  |
| Pinember | HELIOPTILE | nível 26 |
| Squirflare | HELIOLISK | Pedra de Fogo |
| Infernut | TYRUNT |  |
| Storklet | TYRANTRUM | nível 28 |
| Grandstork | AMAURA |  |
| Sardinky | AURORUS | nível 30 |
| Sardagger | DEDENNE |  |
| Venosail | GOOMY |  |
| Genkit | KLEFKI | nível 30 |
| Genekick | PHANTUMP |  |
| Howlpup | TREVENANT | nível 30 |
| Duskwolf | BERGMITE | nível 55 |
| Umbrawolf | NOIBAT |  |
| Flurripup | NOIVERN | amizade |
| Mastifrost | ROWLET |  |
| Snowlamb | DARTRIX | nível 36 |
| Glaciram | LITTEN |  |
| Freshbat | TORRACAT | nível 34, de noite |
| Professbat | INCINEROAR |  |
| Sorrowisp | POPPLIO | usa a Coroa da Rainha |
| Queenshade | BRIONNE |  |
| Ripplet | PRIMARINA | nível 36 |
| Swellbrute | PIKIPEK | nível 50 |
| Tsunamight | TRUMBEAK |  |
| Skullet | TOUCANNON | nível 42 |
| Ossadrake | YUNGOOS |  |
| Plateling | GRUBBIN | nível 42 |
| Steelosaur | CHARJABUG |  |
| Calfire | CRABRAWLER | nível 34 |
| Bullaze | CUTIEFLY | nível 55 |
| Infernox | MAREANIE |  |
| Sapkin | TOXAPEX | nível 34 |
| Drakoroot | DEWPIDER | nível 50 |
| Dracaenor | FOMANTIS |  |
| Inklet | MORELULL | nível 34 |
| Heronym | SALANDIT | nível 48 |
| Heteronym | STUFFUL |  |
| Barcelord | TAPU_KOKO |  |
| Corkid | BEWEAR | nível 42 |
| Corkeeper | BOUNSWEET |  |
| Bonegrub | STEENEE | nível 44 |
| Ossipede | TSAREENA |  |
| Menhirtle | COMFEY | nível 42 |
| Tortolith | ORANGURU |  |
| Endoboar | TAPU_LELE |  |
| Tidepup | CARBINK | nível 36 |
| Tidehound | DIANCIE |  |
| Dolphlet | PASSIMIAN | nível 40 |
| Regalphin | WIMPOD |  |
| Mistallion | SOLGALEO |  |
| Helmling | PYUKUMUKU | nível 30 |
| Knightwyrm | KOMALA | nível 55 |
| Fogwyvern | TURTONATOR |  |
| Sealet | BRUXISH | nível 44 |
| Wolfseal | DHELMISE |  |
| Hydranling | JANGMO_O | nível 42 |
| Lakedrake | HAKAMO_O | nível 55 |
| Twinlagoon | GROOKEY |  |
| Volcawhale | LUNALA |  |
| Lynxlet (Seara) | THWACKEY | nível 30 |
| Ibelynx (Seara) | SCORBUNNY |  |
| Lynxlet (Conquistador) | RABOOT | nível 30 |
| Ibelynx (Conquistador) | SOBBLE |  |
| Lynxlet (Noite) | DRIZZILE | nível 30 |
| Ibelynx (Noite) | SKWOVET |  |
| Lynxlet (Fantasma) | GREEDENT | nível 30 |
| Ibelynx (Fantasma) | ROOKIDEE |  |
| Lynxlet (Navegador) | CORVISQUIRE | nível 30 |
| Ibelynx (Navegador) | BLIPBUG |  |
| Lynxlet (Moura Encantada) | DOTTLER | nível 30 |
| Ibelynx (Moura Encantada) | NICKIT |  |
| Lynxlet (Tormentas) | THIEVUL | nível 30 |
| Ibelynx (Tormentas) | GOSSIFLEUR |  |
| Mega Tidehound | MEGA_DIANCIE |  |

| Inicial | SPECIES_ |
|---|---|
| Leafub | CHESPIN |
| Bloomane | QUILLADIN |
| Sylvaleo | CHESNAUGHT |
| Emberchick | FENNEKIN |
| Flarebeak | BRAIXEN |
| Pyraquila | DELPHOX |
| Dropling | FROAKIE |
| Surgewyrm | FROGADIER |
| Drakastorm | GRENINJA |
