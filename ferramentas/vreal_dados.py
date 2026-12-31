"""Treinadores e selvagens de Vila Real no hg-engine (data/Trainers.c e data/Encounters.c). Pode correr-se quantas vezes for preciso."""
import re, os
R = '/home/claude/hg/hg-engine/data/'
T = {72: ('Lino', 'BIRD_KEEPER_GS', [('PIDGEY', 12), ('SPEAROW', 12), ('NATU', 13)], 'Daqui veem-se os melros-d’água.\\nE eles também te veem a ti!\\r', 'Voaram todos...\\n', 'A cidade fica lá em cima.\\nAqui em baixo só se ouve o rio.\\n'),
     76: ('Rita', 'PICNICKER', [('MARILL', 12), ('ODDISH', 13)], 'Vim só apanhar sol à beira-rio.\\nMas um combate cai sempre bem!\\r', 'Olha, fiquei encharcada!\\n', 'Se seguires o passadiço, vais dar\\nàs escadas da Vila Velha.\\n'),
     37: ('Duarte', 'GENTLEMAN', [('GROWLITHE', 14), ('MEOWTH', 14)], 'Em Mateus combate-se com maneiras.\\nMostra-me as tuas.\\r', 'Muito bem jogado.\\n', 'Faltam os outros dois.\\nNão te fies nos bons modos deles.\\n'),
     45: ('Graça', 'POKEFAN', [('CLEFAIRY', 14), ('EEVEE', 15)], 'Os meus Pokémon têm almofadas\\nde veludo. E garras também!\\r', 'As minhas almofadas!\\n', 'Quando me canso da sala, vou dar a\\nvolta ao lago.\\n'),
     46: ('Rodrigo', 'GENTLEMAN', [('PONYTA', 15), ('SMEARGLE', 14), ('GLIGAR', 16)], 'Sou o último da sala.\\nE nunca ninguém passou por mim!\\r', 'Nunca... até hoje.\\n', 'Fala com a dona da casa.\\nEla gosta de premiar quem ganha.\\n')}
s = open(R + 'Trainers.c', encoding='utf-8').read()
for k, (nome, classe, eq, a, b, c) in T.items():
    if os.environ.get('FRACO'): eq = [(eq[0][0], 3)]      # copia de teste: para ganhar todos os combates
    i = s.index('\n    [%d] = {' % k); j = s.index('\n    },\n', i) + 8
    mon = ''.join('            {\n                .ivs = 20,\n                .abilitySlot = TRAINER_POKEMON_ABILITY_1,\n                .level = %d,\n                .species = SPECIES_%s,\n                .ballSeal = 0,\n            },\n' % (n, e) for e, n in eq)
    txt = ''.join('            {\n                .type = TRMSG_%s,\n                .text = "%s",\n            },\n' % (q[0], q[1].replace('\\', '\\\\')) for q in (('INTRO', a), ('LOSE', b), ('AFTER', c)))      # as falas levam duas barras: \\\\n
    s = s[:i] + '\n    [%d] = {\n        .name = "%s",\n        .data = {\n            .trainerType = TRAINER_DATA_TYPE_NOTHING,\n            .trainerClass = TRAINERCLASS_%s,\n            .items = { ITEM_NONE, ITEM_NONE, ITEM_NONE, ITEM_NONE },\n            .aiFlags = F_PRIORITIZE_SUPER_EFFECTIVE,\n            .battleType = SINGLE_BATTLE,\n        },\n        .party = {\n%s        },\n        .text = {\n%s        },\n    },\n' % (k, nome, classe, mon, txt) + s[j:]
open(R + 'Trainers.c', 'w', encoding='utf-8').write(s)
e = open(R + 'Encounters.c', encoding='utf-8').read(); i = e.index('    [ENCDATA_R33_ROUTE_33] = {'); j = e.index('\n    },\n', i); b = e[i:j]
def lista(nome, l):
    global b
    b = re.sub(r'(\.%s = \{\n)(?:\s+SPECIES_\w+,\n)+' % nome, lambda m: m.group(1) + ''.join('                SPECIES_%s,\n' % x for x in l), b)
b = re.sub(r'\.levels = \{\n[^}]*\}', '.levels = {\n                10, 11, 10, 11, 11, 12, 11, 12, 13, 11, 13, 12\n            }', b)
lista('speciesMorning', ['MARILL', 'PIDGEY', 'WOOPER', 'HOPPIP', 'YANMA', 'PSYDUCK', 'PIDGEY', 'MARILL', 'NATU', 'YANMA', 'NATU', 'DRATINI'])
lista('speciesDay', ['MARILL', 'PIDGEY', 'HOPPIP', 'PSYDUCK', 'YANMA', 'ODDISH', 'PIDGEY', 'MARILL', 'NATU', 'YANMA', 'NATU', 'DRATINI'])
lista('speciesNight', ['WOOPER', 'ZUBAT', 'HOOTHOOT', 'WOOPER', 'ZUBAT', 'PSYDUCK', 'HOOTHOOT', 'MARILL', 'WOOPER', 'NATU', 'NATU', 'DRATINI'])
for r, v in (('Surf', 15), ('OldRod', 35), ('GoodRod', 50), ('SuperRod', 75)): b = re.sub(r'\.rate%s = \d+' % r, '.rate%s = %d' % (r, v), b)
def slots(nome, l):
    global b
    b = re.sub(r'(\.%s = \{\n)(?:\s+\{[^\n]*\},\n)+' % nome, lambda m: m.group(1) + ''.join('            { %d, %d, SPECIES_%s },\n' % x for x in l), b)
slots('surfSlots', [(12, 15, 'MARILL'), (12, 15, 'PSYDUCK'), (13, 16, 'WOOPER'), (14, 16, 'MARILL'), (14, 17, 'DRATINI')]); slots('oldRodSlots', [(9, 11, 'MAGIKARP'), (9, 11, 'MAGIKARP'), (10, 12, 'GOLDEEN'), (10, 12, 'MAGIKARP'), (10, 12, 'GOLDEEN')])
slots('goodRodSlots', [(18, 20, 'GOLDEEN'), (18, 20, 'MAGIKARP'), (18, 20, 'GOLDEEN'), (20, 20, 'POLIWAG'), (20, 20, 'DRATINI')]); slots('superRodSlots', [(35, 40, 'GOLDEEN'), (35, 40, 'SEAKING'), (35, 40, 'POLIWHIRL'), (40, 40, 'GYARADOS'), (40, 40, 'DRAGONAIR')])
open(R + 'Encounters.c', 'w', encoding='utf-8').write(e[:i] + b + e[j:]); print('ok')
