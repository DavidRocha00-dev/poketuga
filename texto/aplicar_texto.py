"""Textos de Entre-os-Rios: gera data/text/custom/NNN.txt a partir dos originais extraidos (orig_NNN.txt)."""
import os, re
T = '/home/claude/hg/portugal/texto'; DEST = '/home/claude/hg/hg-engine/data/text/custom'
GLOBAL = ['046', '066', '097', '129', '267', '279', '369', '373', '395', '415', '451', '375', '542', '543', '550', '631', '662', '663', '664', '691']
def ler(n): return open(f'{T}/orig_{n}.txt', encoding='utf-8', newline='').read().split('\r\n')
def gravar(n, msgs): open(f'{DEST}/{n}.txt', 'w', encoding='utf-8', newline='').write('\r\n'.join(msgs))
rel = []
for n in GLOBAL:
    m = ler(n); antes = list(m)
    m = [x.replace('New Bark Town', 'Entre-os-Rios') for x in m]          # mesmo numero de letras: nenhuma linha cresce
    m = [x.replace('Cherrygrove City', 'Guimarães').replace('Cherrygrove', 'Guimarães') for x in m]          # a segunda cidade passa a ser Guimaraes (nome mais curto)
    if n == '279': m = [{'Route 29': 'Rota 1', 'Route 30': 'Rota 2', 'Route 31': 'Rota 3'}.get(x, x) for x in m]
    if n == '550':
        troca5 = {'Guimarães\\nThe City of Fragrant Flowers': 'Guimarães\\nO berço da nação', 'Guide Gent’s House\\nFull-of-Energy, High-Speed Old Man': 'AQUI NASCEU PORTUGAL'}
        assert sum(x in troca5 for x in m) == 2, [x for x in m if 'House' in x or 'City' in x]
        m = [troca5.get(x, x) for x in m]
        fim = m.pop() if m and m[-1] == '' else None; assert len(m) == 25, len(m)
        m[20] = 'Andava a limpar os tanques e\\nencontrei isto no fundo.\\rAcho que é uma Mystic Water.\\nA mim não me serve. Queres?\\r'
        m[21] = 'Bem, volto ao trabalho.\\nOs tanques não se limpam sozinhos.'; m[22] = 'Não tens espaço para isto.'
        m += ['Castelo de Guimarães\\nGuarda de honra da Ordem',                                   # 25
              'Paço dos Duques\\nCasa dos duques de Bragança',                                          # 26
              'Rota 2\\nGuimarães - Braga',                                                       # 27
              'Tanques de Couros\\nAqui curtiam-se as peles.',                                    # 28
              'Ao rei que fundou o reino.',                                                        # 29
              'Padrão do Salado\\nLembra a batalha de 1340.',                                     # 30
              'A oliveira do largo.\\nDizem que secou e tornou a dar folha.',                     # 31
              'A porta da igreja está trancada.\\nLá dentro, alguém reza baixinho.',                                        # 32
              'Capela de São Miguel\\nA porta está trancada.',                                      # 33
              'Braga é por aqui, pela Rota 2.\\rSegue o rio e não te perdes.',   # 34
              'O caminho da Penha está fechado.\\nAndam a arranjar o teleférico.',                # 35
              'Já subiste ao castelo?\\nDizem que foi ali que tudo começou.',                     # 36
              'Com um Pokémon ao lado,\\nqualquer caminho se faz bem.',                           # 37
              'O portão do castelo está fechado.\\nSó abre a quem a Ordem chamar.',               # 38
              'Caminho da Penha\\nFechado: obras no teleférico',                                 # 39
              'Chafariz do Toural\\nÁgua fresca da serra da Penha.',                             # 40
              'Campo de São Mamede\\nAqui se travou a batalha de 1128.',                         # 41
              'O Paço está guardado pela Ordem.\\nHoje ninguém entra.',                                  # 42
              'Sou o mestre do jogo do pau.\\nAprendi-o com o meu avô, neste campo.\\rPrecisa de mãos, de pernas\\ne de muita paciência.\\rQueres que ensine o golpe do ramo\\na um Pokémon teu?{YESNO 0}',
              'O pau não foge.\\nVolta quando quiseres.',
              'Esse não tem jeito para o pau.\\nEu procuro é um sapo de mãos hábeis!',
              'Ainda é muito verde.\\nTraz-mo quando chegar ao nível 30.',
              'Esse já sabe o golpe do ramo!\\nAgora é treinar, que o resto vem.',
              'Assim mesmo! Pulso solto e pé firme.\\rMais um combate ou dois\\ne ninguém o agarra.']  # 43 a 48: mestre do pau                          # 42
        if fim is not None: m.append(fim)
    if n == '691': m = [x.replace('Yesterday, I went out to New Bark\\nTown. There was a lady who looked a lot', 'Yesterday, I went to Entre-os-Rios.\\nThere was a lady who looked a lot') for x in m]
    if n == '542':
        troca = {'Entre-os-Rios\\nWinds of a New Beginning': 'Entre-os-Rios\\nEntre o Tâmega e o Douro',
                 'Elm Pokémon Lab': 'Laboratório Pokémon'}
        m = [troca.get(x, x) for x in m]
        m = [re.sub(r"^(\{STRVAR_1 3, 0, 0\})’s House$", r'Casa de \1', x) for x in m]
    mud = sum(a != b for a, b in zip(antes, m)); rel.append((n, mud))
    gravar(n, m)
    for a, b in zip(antes, m):
        if a != b and n in ('542', '691', '279', '550'): print(n, '|', a[:70], '->', b[:70])
print(rel)
