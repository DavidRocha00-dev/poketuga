#!/usr/bin/env python3
"""Mete os Pokemon inventados no hg-engine.
Uso, na raiz do hg-engine (ja com o alteracoes.patch aplicado):  python3 caminho/aplicar.py
Ocupa lugares de Pokemon da 6.a geracao em diante. Pode correr mais do que uma vez."""
import json,os,re,shutil,sys
AQUI=os.path.dirname(os.path.abspath(__file__)); D=json.load(open(AQUI+'/pokemon.json',encoding='utf8')); P=D['pokemon']
if not os.path.exists('data/Species.c'): sys.exit('Corre isto na raiz do hg-engine.')
le=lambda f:open(f,encoding='utf8',newline='').read()
def grava(f,s): open(f,'w',encoding='utf8',newline='').write(s)
def bloco(s,chave):
    i=s.index(f'    [SPECIES_{chave}] = {{'); j=s.index('\n    },',i)+7; return i,j
def linha(s,chave,novo):
    r,n=re.subn(r'(\[SPECIES_%s\s*\] *= *)[^\n]*?,(?=\s*(//.*)?\n)'%re.escape(chave),lambda m:m[1]+novo+',',s,count=1)
    if n!=1: sys.exit(f'nao encontrei {chave}')
    return r
# ---- Species.c
s=le('data/Species.c')
S6=('hp','attack','defense','spAttack','spDefense','speed')
for p in P:
    x=p['dex']; i,j=bloco(s,p['slot']); g=p['genero']; alt=f"{x['alt']/10:.1f} m"; pes=f"{x['peso']/10:.1f} kg"; esc=max(256,min(700,round(256+ (12-x['alt'])*10))) if x['alt']<12 else 256
    tsc=256 if x['alt']<=20 else min(900,round(256*x['alt']/16))
    b=f'''    [SPECIES_{p['slot']}] = {{
        .textData = {{
            .name = "{p['nome'] if len(p['nome'])<=10 else '-----'}",
            .pokedexEntry = "{chr(92)+chr(92)+'n' if 0 else (chr(92)*2+'n').join(x['texto']) if x['texto']!=[''] else ''}",
            .classification = "Pokémon {x['classe']}",
            .height = "{alt}",
            .weight = "{pes}",
        }},
        .speciesData = {{
            .baseStats = {{
'''+''.join(f"                .{k} = {v},\n" for k,v in zip(S6,p['stats']))+f'''            }},
            .types = {{ TYPE_{p['tipos'][0]}, TYPE_{p['tipos'][1]} }},
            .catchRate = {p['captura']},
            .baseExpRewardPadding = 0,
            .evYields = {{
'''+''.join(f"                .{k} = {v},\n" for k,v in zip(S6,p['ev']))+f'''            }},
            .wildHeldItems = {{
                .common = ITEM_NONE,
                .rare = ITEM_NONE,
            }},
            .genderRatio = {g},
            .hatchCycles = {p['choque']},
            .baseFriendship = {p['amizade']},
            .expRate = {p['cresce']},
            .eggGroups = {{ EGG_GROUP_{x['ovo'][0]}, EGG_GROUP_{x['ovo'][1]} }},
            .abilities = {{ ABILITY_{p['ab'][0]}, ABILITY_{p['ab'][1] or 'NONE'} }},
            .safariFleeRate = 0,
            .bodyColor = BODY_COLOR_{x['cor']},
            .flipSprite = 0,
        }},
        .metricsData = {{
            .heightDecimetres = {x['alt']},
            .weightHectograms = {x['peso']},
            .bodyType = DEX_SEARCH_BODYTYPE_{x['corpo']},
            .femaleTrainerScale = {tsc},
            .femalePokemonScale = {esc},
            .maleTrainerScale = {tsc},
            .malePokemonScale = {esc},
            .femaleTrainerYOffset = 8,
            .femalePokemonYOffset = {8 if x['alt']<12 else 2},
            .maleTrainerYOffset = 9,
            .malePokemonYOffset = {8 if x['alt']<12 else 2},
        }},
    }},'''
    s=s[:i]+b+s[j:]
grava('data/Species.c',s)
# ---- Evolutions.c
s=le('data/Evolutions.c'); N=9; slots={p['slot'] for p in P}
for p in P:
    if p['slot'].startswith('MEGA_'): continue
    i,j=bloco(s,p['slot']); e=p['evolui']; l=[f"            {{ {e[0]}, {e[1]}, SPECIES_{e[2]} }},\n"] if e else []
    l+=["            { EVO_NONE, 0, SPECIES_NONE },\n"]*(N-len(l)); s=s[:i]+f"    [SPECIES_{p['slot']}] = {{\n        .entries = {{\n"+''.join(l)+"        },\n    },"+s[j:]
dono=None; o=[]
for l in s.split('\n'):                                  # quem ainda evoluia para um lugar que mudou de dono
    m=re.match(r'    \[SPECIES_(\w+)\] = \{',l); dono=m[1] if m else dono; m=re.search(r'\{ EVO_\w+, [^,]+, (?:MON_WITH_FORM\()?SPECIES_(\w+)',l)
    if m and m[1] in slots and dono not in slots: print('evolucao antiga retirada:',dono,'->',m[1]); l='            { EVO_NONE, 0, SPECIES_NONE },'
    o.append(l)
grava('data/Evolutions.c','\n'.join(o))
# ---- ataques
L=json.load(open('data/learnsets/learnsets.json',encoding='utf8'))
for p in P:
    if p['ataques'] is None: continue
    L['SPECIES_'+p['slot']]={'LevelMoves':p['ataques'],'MachineMoves':p['tm'],'EggMoves':[],'TutorMoves':[]}
grava('data/learnsets/learnsets.json',json.dumps(L,indent=2,ensure_ascii=False)+'\n')
# ---- tabelas de uma linha
for f,v in (('HiddenAbilityTable',lambda p:'ABILITY_'+p['oculta']),('IconPaletteTable',lambda p:str(p['icone'])),('HeightTable',lambda p:'{ %d, %d, %d, %d }'%(p['fundo'][0],p['fundo'][0],p['fundo'][1],p['fundo'][1])),('BaseExperienceTable',lambda p:str(p['exp'])),('BabyMons',lambda p:None if p['slot'].startswith('MEGA_') else 'SPECIES_'+p['bebe'])):
    s=le(f'data/{f}.c')
    for p in P:
        if v(p) is not None: s=linha(s,p['slot'],v(p))
    grava(f'data/{f}.c',s)
# ---- SpriteOffsets: o molde e o dos iniciais
s=le('data/SpriteOffsets.c'); i,j=bloco(s,'CHESPIN'); mol=s[i:j]
for p in P:
    i,j=bloco(s,p['slot']); b=mol.replace('SPECIES_CHESPIN','SPECIES_'+p['slot']); b=re.sub(r'spriteYOffset = -?\d+','spriteYOffset = %d'%p['y'],b); b=re.sub(r'shadowXOffset = -?\d+','shadowXOffset = 0',b); b=re.sub(r'shadowSize = \d+','shadowSize = %d'%p['sombra'],b); s=s[:i]+b+s[j:]
grava('data/SpriteOffsets.c',s)
# ---- iniciais: nome em ingles e imagens novas; o resto fica como estava
I=D['iniciais']; s=le('data/Species.c')
for p in I: i,j=bloco(s,p['slot']); s=s[:i]+re.sub(r'\.name = "[^"]*"','.name = "%s"'%p['nome'],s[i:j],count=1)+s[j:]
grava('data/Species.c',s)
for f,v in (('IconPaletteTable',lambda p:str(p['icone'])),('HeightTable',lambda p:'{ %d, %d, %d, %d }'%(p['fundo'][0],p['fundo'][0],p['fundo'][1],p['fundo'][1]))):
    s=le(f'data/{f}.c')
    for p in I: s=linha(s,p['slot'],v(p))
    grava(f'data/{f}.c',s)
# ---- imagens
for p in P+I:
    a=AQUI+'/sprites/'+p['slot'].lower(); d='data/graphics/sprites/'+p['slot'].lower()
    for r,_,fs in os.walk(a):
        for f in fs: k=os.path.join(d,os.path.relpath(r,a)); os.makedirs(k,exist_ok=True); shutil.copyfile(os.path.join(r,f),os.path.join(k,f))
# cada imagem precisa de um .key; os Pokemon sem genero ou de um so sexo nao traziam os dois
for p in P+I:
    d='data/graphics/sprites/'+p['slot'].lower()
    for f in ('front','back'):
        k=[f'{d}/{g}/{f}.png.key' for g in ('male','female')]; t=[x for x in k if os.path.exists(x) and os.path.getsize(x)==4]
        b=open(t[0],'rb').read() if t else bytes([0x1d,0x5a,0x3c,0x27])
        for x in k:
            if x not in t: open(x,'wb').write(b)
# ---- nomes dos itens
h=le('include/constants/item.h')
for it,n in D['itens'].items():
    k=int(re.search(r'#define %s\s+(\d+)'%it,h)[1])
    for f,t in (('222',n),('831','um {COLOR 255}%s{COLOR 0}'%n),('832','{COLOR 255}%s{COLOR 0}'%n),('833','um {COLOR 255}%s{COLOR 0}'%n)):
        s=le(f'data/text/{f}.txt').split('\n')
        if k<len(s) and s[k].strip(): s[k]=t+('\r' if s[k].endswith('\r') else ''); grava(f'data/text/{f}.txt','\n'.join(s))
print(len(P),'Pokemon metidos e',len(I),'iniciais atualizados.')
