# caixas.py ROM ESTADO SAIDA.sav PASTA : enche o PC com todos os Pokemon do pacote, sai para a Guarda e grava no jogo
import sys,ctypes,json,re,random,itertools,hashlib,shutil; sys.path.insert(0,'/home/claude/hg/calcada')
from jogador import *
rom,est,SA,V=sys.argv[1:5]; os.makedirs(V,exist_ok=True); j=Jogo(rom,est); H='/home/claude/hg/hg-engine/'
D=json.load(open('/home/claude/poketuga/pokemon/pokemon.json')); r=ctypes.string_at(j.mem,0x400000)
ids=lambda f,p:{a:int(b) for a,b in re.findall(r'#define %s_(\w+)\s+(\d+)\b'%p,open(H+f).read())}
SP,MV,AB=ids('include/constants/species.h','SPECIES'),ids('include/constants/moves.h','MOVE'),ids('include/constants/ability.h','ABILITY')
P24=[''.join(p) for p in itertools.permutations('ABCD')]
def crip(b,seed):
    o=bytearray()
    for i in range(0,len(b),2): seed=(seed*0x41C64E6D+0x6073)&0xffffffff; o+=struct.pack('<H',struct.unpack_from('<H',b,i)[0]^(seed>>16))
    return bytes(o)
def abre(b):
    pid,_,ck=struct.unpack_from('<IHH',b); d=crip(b[8:136],ck); ok=sum(struct.unpack('<64H',d))&0xffff==ck; ord_=P24[((pid>>13)&31)%24]; return ok,{c:bytearray(d[32*i:32*i+32]) for i,c in enumerate(ord_)}
def fecha(pid,B): d=b''.join(bytes(B[c]) for c in P24[((pid>>13)&31)%24]); ck=sum(struct.unpack('<64H',d))&0xffff; return struct.pack('<IHH',pid,0,ck)+crip(d,ck)
molde=None
for o in range(0,0x3fff00,4):
    pid=struct.unpack_from('<I',r,o)[0]
    if pid and r[o+4:o+6]==b'\0\0':
        ok,B=abre(r[o:o+136])
        if ok and struct.unpack_from('<H',B['A'],0)[0]==SP['DIANCIE']: molde=(pid,B); print('molde em',hex(o)); break
n=r.find(bytes.fromhex('2c0153015c01de012201ffff')); base=n-8-0x1e000; print('caixas',hex(base))
def exp(g,n):
    if g=='GROWTH_MEDIUM_FAST': return n**3
    if g=='GROWTH_FAST': return 4*n**3//5
    if g=='GROWTH_SLOW': return 5*n**3//4
    if g=='GROWTH_MEDIUM_SLOW': return 6*n**3//5-15*n*n+100*n-140
    raise SystemExit(g)
CH=lambda c: 0x12B+ord(c)-65 if 'A'<=c<='Z' else 0x145+ord(c)-97 if 'a'<=c<='z' else 0x1DE
PP={m:int(p) for m,p in re.findall(r'\[MOVE_(\w+)\]\s*=\s*\{.*?\.pp\s*=\s*(\d+)',open(H+'data/Moves.c').read(),re.S)}
todos=[p for p in D['pokemon'] if not p['slot'].startswith('MEGA_')]; pre={p['evolui'][2]:p for p in todos if p.get('evolui')}; random.seed(28); tab=[]
def nivel(p):
    e=p.get('evolui'); a=pre.get(p['slot'])
    if e: return max((e[1]-1) if e[0].startswith('EVO_LEVEL') and isinstance(e[1],int) else 30, nivel(a)+1 if a else 0)
    return max(50,nivel(a)+1) if a else 50
ESC={'CRUA':0}
import ctypes as C
def poe(k,b): C.memmove(j.mem+base+0x1000*(k//30)+136*(k%30),b,136)
ot=struct.unpack_from('<I',molde[1]['A'],4)[0]
for k,p in enumerate(todos):
    B={c:bytearray(v) for c,v in molde[1].items()}; L=nivel(p); g=p['genero']
    while True:
        pid=random.getrandbits(32)
        if (pid>>16)^(pid&0xffff)^(ot>>16)^(ot&0xffff)>=8: break
    sx=2 if g==255 else 1 if g==254 else 0 if g==0 else int((pid&255)<g); ab=[a for a in p['ab'] if a and a!='NONE']; a=AB[ab[pid&1 if len(ab)>1 else 0]]
    struct.pack_into('<HH',B['A'],0,SP[p['slot']],0); struct.pack_into('<I',B['A'],8,exp(p['cresce'],L)|((a>>8)&1)<<31); B['A'][12]=p['amizade']; B['A'][13]=a&255; B['A'][16:22]=bytes(6)
    mv=[]
    for q in p['ataques']:
        m=q['Move'][5:]
        if q['Level']<=L and m not in mv: mv.append(m)
    mv=(mv[-4:]+['NONE']*4)[:4]; struct.pack_into('<4H',B['B'],0,*[MV[m] for m in mv]); B['B'][8:12]=bytes(PP.get(m,0) if m!='NONE' else 0 for m in mv); B['B'][12:16]=bytes(4)
    iv=struct.unpack_from('<I',B['B'],16)[0]&0x3fffffff; struct.pack_into('<I',B['B'],16,iv); B['B'][24]=sx<<1|(B['B'][24]&1)
    nome=re.sub(r' *\(.*','',p['nome']); t=[CH(c) for c in nome][:10]+[0xffff]; struct.pack_into('<11H',B['C'],0,*(t+[0]*(11-len(t)))); B['D'][28]=L|(B['D'][28]&128)
    b=fecha(pid,B); assert abre(b)[0]; poe(k,b); tab.append((k//30+1,k%30+1,nome,L))
C.memmove(j.mem+n-8,struct.pack('<II',0,0),0); C.memmove(j.mem+n-4,struct.pack('<I',0x3fffffff),4)
open(V+'/lista.txt','w').write('\n'.join('Caixa %d, lugar %d: %s, nivel %d'%q for q in tab)); print(len(tab))
j.guardar('/tmp/cx.dst')
