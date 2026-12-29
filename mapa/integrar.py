"""Insere os nove iniciais no hg-engine, nos lugares das especies 650-658 (que o jogo nao vai usar: so ha Pokemon reais ate a gen 5).
Idempotente: pode correr-se varias vezes. Uso: python3 integrar.py"""
import json, os, re, shutil
from PIL import Image

HG = '/home/claude/hg/hg-engine'
PK = '/home/claude/sprites/out/jogo'
SPR = f'{HG}/data/graphics/sprites'

# linha, fase -> (constante, pasta, nome, classificacao, texto da Pokedex, tipos, stats, altura dm, peso hg, cor, sombra)
MONS = [
 ('leao', 1, 'CHESPIN',    'Rebentim',  'Rebento',   'Nasce com um rebento na cabeça que\\ncresce ao sol. Segue o treinador para\\ntodo o lado e adormece na relva.',
  ('GRASS', 'GRASS'),  (55, 65, 50, 40, 50, 55),   4,   62, 'GREEN', 1),
 ('leao', 2, 'QUILLADIN',  'Folhuba',   'Juba Verde', 'A juba de folhas muda de cor com as\\nestações. Marca o território com\\nflores que só ele sabe fazer abrir.',
  ('GRASS', 'FAIRY'),  (70, 85, 65, 50, 65, 75),  10,  245, 'GREEN', 2),
 ('leao', 3, 'CHESNAUGHT', 'Silvarrei', 'Rei do Bosque', 'Ergue-se nas patas traseiras e ruge\\naté as silvas crescerem à sua volta.\\nDiz-se que guarda as matas antigas.',
  ('GRASS', 'FAIRY'),  (90, 110, 85, 65, 85, 95), 17,  890, 'GREEN', 3),
 ('aguia', 1, 'FENNEKIN',  'Brasito',   'Brasa',     'As penas da cabeça ardem sem o\\nqueimar. Ainda não voa, mas salta\\nde pedra em pedra atrás do treinador.',
  ('FIRE', 'FIRE'),    (45, 60, 42, 56, 45, 65),   3,   48, 'RED', 1),
 ('aguia', 2, 'BRAIXEN',   'Chamiço',   'Asa Acesa', 'As pontas das asas acendem-se quando\\nse zanga. Treina o voo nas falésias,\\nonde o vento é mais forte.',
  ('FIRE', 'FLYING'),  (58, 80, 55, 74, 58, 85),   9,  190, 'RED', 2),
 ('aguia', 3, 'DELPHOX',   'Ardáguia',  'Águia de Fogo', 'Mergulha do céu com as asas em chama\\ne deixa um rasto que se vê a léguas.\\nSó pousa nos picos mais altos.',
  ('FIRE', 'FLYING'),  (75, 105, 70, 95, 75, 110), 16, 520, 'RED', 3),
 ('dragao', 1, 'FROAKIE',  'Gotiço',    'Gota',      'Vive nas poças das rochas à beira-mar.\\nAs barbatanas da cabeça abrem-se\\nquando sente chuva a chegar.',
  ('WATER', 'WATER'),  (50, 48, 50, 66, 55, 45),   4,   85, 'BLUE', 1),
 ('dragao', 2, 'FROGADIER', 'Vagalhão', 'Onda',      'As asas ainda são pequenas, mas já\\nlevanta ondas com a cauda. Gosta de\\nnadar contra a corrente dos rios.',
  ('WATER', 'DRAGON'), (65, 62, 63, 88, 70, 62),  11,  310, 'BLUE', 2),
 ('dragao', 3, 'GRENINJA', 'Dragastor', 'Tormenta',  'Os marinheiros contam que se ergue\\ndo mar nas noites de tempestade, ao\\nlargo do cabo onde a terra acaba.',
  ('WATER', 'DRAGON'), (85, 80, 80, 115, 90, 80), 20, 1320, 'BLUE', 3),
]
ABIL = {'leao': 'OVERGROW', 'aguia': 'BLAZE', 'dragao': 'TORRENT'}
EV = {  # ganhos de esforco: (hp, atq, def, atqE, defE, vel)
 'leao': [(0, 1, 0, 0, 0, 0), (0, 2, 0, 0, 0, 0), (0, 3, 0, 0, 0, 0)],
 'aguia': [(0, 0, 0, 0, 0, 1), (0, 0, 0, 0, 0, 2), (0, 1, 0, 0, 0, 2)],
 'dragao': [(0, 0, 0, 1, 0, 0), (0, 0, 0, 2, 0, 0), (0, 0, 0, 3, 0, 0)],
}
LV = [1, 1, 6, 10, 13, 16, 20, 24, 28, 32, 36, 41, 46, 51, 56]
MOVES = {
 'leao': 'SCRATCH GROWL LEAFAGE BITE CHARM FAIRY_WIND RAZOR_LEAF ROAR SEED_BOMB SYNTHESIS PLAY_ROUGH LEAF_BLADE CRUNCH SWORDS_DANCE WOOD_HAMMER',
 'dragao': 'TACKLE LEER WATER_GUN FOCUS_ENERGY BITE TWISTER WATER_PULSE DRAGON_BREATH RAIN_DANCE BRINE DRAGON_PULSE MUDDY_WATER SCARY_FACE HYDRO_PUMP DRACO_METEOR',
 'aguia': 'PECK GROWL EMBER QUICK_ATTACK FLAME_WHEEL WING_ATTACK AGILITY FLAME_CHARGE AERIAL_ACE ROOST FLAMETHROWER AIR_SLASH TAILWIND FLARE_BLITZ BRAVE_BIRD',
}
FOLDER = {m[2]: m[2].lower() for m in MONS}


def block(text, const):
    """devolve (inicio, fim) da entrada [SPECIES_const] = { ... }, num ficheiro .c"""
    a = text.index(f'    [SPECIES_{const}] = {{')
    depth, i = 0, text.index('{', a)
    while True:
        if text[i] == '{':
            depth += 1
        elif text[i] == '}':
            depth -= 1
            if depth == 0:
                return a, i + 1
        i += 1


def sub1(pattern, repl, s, raw=True):
    out, n = re.subn(pattern, (lambda m: repl) if raw else repl, s, count=1, flags=re.S)
    assert n == 1, pattern
    return out


# ---------- 1. dados das especies ----------
p = f'{HG}/data/Species.c'
src = open(p, encoding='utf-8').read()
for key, st, const, name, cls, dex, types, stats, hdm, whg, color, shadow in MONS:
    a, b = block(src, const)
    e = src[a:b]
    e = sub1(r'\.name = "[^"]*"', f'.name = "{name}"', e)
    e = sub1(r'\.pokedexEntry = "[^"]*"', '.pokedexEntry = "%s"' % dex.replace('\\n', '\\\\n'), e)
    e = sub1(r'\.classification = "[^"]*"', f'.classification = "Pokémon {cls}"', e)
    e = sub1(r'\.height = "[^"]*"', f'.height = "{hdm / 10:.1f} m"'.replace('.', ',', 1) if False else f'.height = "{hdm / 10:.1f} m"', e)
    e = sub1(r'\.weight = "[^"]*"', f'.weight = "{whg / 10:.1f} kg"', e)
    hp, at, de, sa, sd, sp = stats
    e = sub1(r'\.baseStats = \{.*?\}', '.baseStats = {\n                .hp = %d,\n                .attack = %d,\n                .defense = %d,\n'
             '                .spAttack = %d,\n                .spDefense = %d,\n                .speed = %d,\n            }' % (hp, at, de, sa, sd, sp), e)
    e = sub1(r'\.types = \{[^}]*\}', f'.types = {{ TYPE_{types[0]}, TYPE_{types[1]} }}', e)
    ev = EV[key][st - 1]
    e = sub1(r'\.evYields = \{.*?\}', '.evYields = {\n                .hp = %d,\n                .attack = %d,\n                .defense = %d,\n'
             '                .spAttack = %d,\n                .spDefense = %d,\n                .speed = %d,\n            }' % ev, e)
    e = sub1(r'\.catchRate = \d+', '.catchRate = 45', e)
    e = sub1(r'\.genderRatio = \d+', '.genderRatio = 31', e)
    e = sub1(r'\.abilities = \{[^}]*\}', f'.abilities = {{ ABILITY_{ABIL[key]}, ABILITY_NONE }}', e)
    e = sub1(r'\.eggGroups = \{[^}]*\}', '.eggGroups = { EGG_GROUP_%s, EGG_GROUP_%s }' % (('FIELD', 'FIELD') if key == 'leao' else ('DRAGON', 'WATER_1') if key == 'dragao' else ('FLYING', 'FLYING')), e)
    e = sub1(r'\.bodyColor = \w+', f'.bodyColor = BODY_COLOR_{color}', e)
    e = sub1(r'\.heightDecimetres = \d+', f'.heightDecimetres = {hdm}', e)
    e = sub1(r'\.weightHectograms = \d+', f'.weightHectograms = {whg}', e)
    src = src[:a] + e + src[b:]
open(p, 'w', encoding='utf-8').write(src)

# ---------- 2. ataques por nivel ----------
p = f'{HG}/data/learnsets/learnsets.json'
L = json.load(open(p))
for key, st, const, *_ in MONS:
    mv = MOVES[key].split()
    # cada fase aprende tudo; as fases 2 e 3 reaprendem no nivel 1 o ataque ganho ao evoluir (como nos jogos oficiais)
    lm = [{'Level': l, 'Move': 'MOVE_' + m} for l, m in zip(LV, mv)]
    L['SPECIES_' + const]['LevelMoves'] = lm
json.dump(L, open(p, 'w'), indent=2)

# ---------- 3. evolucoes 16 e 36 ----------
p = f'{HG}/data/Evolutions.c'
src = open(p, encoding='utf-8').read()
for a_, b_, lv in (('CHESPIN', 'QUILLADIN', 16), ('QUILLADIN', 'CHESNAUGHT', 36), ('FENNEKIN', 'BRAIXEN', 16), ('BRAIXEN', 'DELPHOX', 36),
                   ('FROAKIE', 'FROGADIER', 16), ('FROGADIER', 'GRENINJA', 36)):
    a, b = block(src, a_)
    assert f'{{ EVO_LEVEL, {lv}, SPECIES_{b_} }}' in src[a:b], (a_, src[a:a + 200])

# ---------- 4. sprites de combate, com medida da folga por baixo ----------
def gap(png, frame=0):
    im = Image.open(png)
    px = im.load()
    for y in range(79, -1, -1):
        if any(px[x + frame * 80, y] != 0 for x in range(80)):
            return 79 - y
    return 0

heights = {}
for key, st, const, *_ in MONS:
    d = f'{SPR}/{const.lower()}'
    for sex in ('male', 'female'):
        for f in ('front.png', 'back.png'):
            im = Image.open(f'{PK}/{key}_{st}/{sex}/{f}')
            assert im.mode == 'P' and im.size == (160, 80)
            pal = im.getpalette()[:48]
            pal[0:3] = [0, 0, 0] if False else pal[0:3]
            out = Image.new('P', (160, 80))
            out.putpalette(pal + [0] * (768 - len(pal)))
            out.putdata(list(im.getdata()))
            out.save(f'{d}/{sex}/{f}', bits=4, transparency=0)
    heights[const] = (gap(f'{PK}/{key}_{st}/female/back.png'), gap(f'{PK}/{key}_{st}/male/back.png'),
                      gap(f'{PK}/{key}_{st}/female/front.png'), gap(f'{PK}/{key}_{st}/male/front.png'))

p = f'{HG}/data/HeightTable.c'
src = open(p).read()
for const, h in heights.items():
    src = sub1(r'    \[SPECIES_%s\] = \{[^}]*\},' % const, '    [SPECIES_%s] = { %d, %d, %d, %d },' % ((const,) + h), src)
open(p, 'w').write(src)

p = f'{HG}/data/SpriteOffsets.c'
src = open(p).read()
for key, st, const, *rest in MONS:
    a, b = block(src, const)
    e = src[a:b]
    e = sub1(r'\.spriteYOffset = -?\d+', '.spriteYOffset = %d' % (8 if const == 'DELPHOX' else 0), e)
    e = sub1(r'\.shadowXOffset = -?\d+', '.shadowXOffset = 0', e)
    e = sub1(r'\.shadowSize = \d+', '.shadowSize = %d' % rest[-1], e)
    src = src[:a] + e + src[b:]
open(p, 'w').write(src)

# ---------- 5. icones: escolher a melhor das tres paletas partilhadas ----------
def pal_of(f):
    return [tuple(Image.open(f).getpalette()[i * 3:i * 3 + 3]) for i in range(16)]

orig = '/home/claude/hg/orig_icons'
os.makedirs(orig, exist_ok=True)
for n, sp in ((0, 'delphox'), (1, 'chespin'), (2, 'wartortle')):
    if not os.path.exists(f'{orig}/{n}.png'):
        shutil.copy(f'{SPR}/{sp}/icon.png', f'{orig}/{n}.png')
PALS = [pal_of(f'{orig}/{n}.png') for n in range(3)]

p = f'{HG}/data/IconPaletteTable.c'
tab = open(p).read()
for key, st, const, *_ in MONS:
    im = Image.open(f'{PK}/{key}_{st}/icon.png').convert('RGB')
    bg = im.getpixel((0, 0))
    best = None
    for n, pal in enumerate(PALS):
        err, data = 0, []
        for c in im.getdata():
            if c == bg:
                data.append(0)
                continue
            j = min(range(1, 16), key=lambda k: sum((a - b) ** 2 for a, b in zip(pal[k], c)))
            err += sum((a - b) ** 2 for a, b in zip(pal[j], c))
            data.append(j)
        if best is None or err < best[0]:
            best = (err, n, data)
    err, n, data = best
    out = Image.new('P', (32, 64))
    out.putpalette([v for c in PALS[n] for v in c] + [0] * (768 - 48))
    out.putdata(data)
    out.save(f'{SPR}/{const.lower()}/icon.png', bits=4)
    tab = sub1(r'\[SPECIES_%s\](\s*)= \d,' % const, r'[SPECIES_%s]\g<1>= %d,' % (const, n), tab, raw=False)
    print('icone', const, 'paleta', n, 'erro', err // max(1, sum(1 for v in data if v)))
open(p, 'w').write(tab)

# ---------- 6. seguidores ----------
for key, st, const, *_ in MONS:
    d = f'{SPR}/{const.lower()}'
    im = Image.open(f'{PK}/{key}_{st}/overworld/seguidor.png')
    assert im.mode == 'P' and im.size == (32, 256)
    im.save(f'{d}/overworld.png', bits=4)
    shutil.copy(f'{PK}/{key}_{st}/overworld/normal.pal', f'{d}/overworld-tsure_poke0.pal')
    shutil.copy(f'{PK}/{key}_{st}/overworld/shiny.pal', f'{d}/overworld-tsure_poke1.pal')

# ---------- 7. escolha inicial ----------
p = f'{HG}/src/starters.c'
src = open(p).read()
src = re.sub(r'static const u16 sStarterChoices\[3\] = \{.*?\};', 'static const u16 sStarterChoices[3] = {\n    SPECIES_CHESPIN,  // Rebentim (Planta)\n'
             '    SPECIES_FENNEKIN, // Brasito (Fogo)\n    SPECIES_FROAKIE,  // Gotiço (Água)\n};', src, count=1, flags=re.S)
open(p, 'w').write(src)
print('alturas', heights)

# ---------- 8. texto da escolha inicial (arquivo 190): feito a mao em data/text/custom/190.txt (CHIKORITA->REBENTIM, CYNDAQUIL->BRASITO, TOTODILE->GOTICO)
