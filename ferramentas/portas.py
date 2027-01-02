# portas.py ROM : le o jogo montado e confirma que cada porta e a do outro lado apontam uma para a outra
import sys,struct; sys.path.insert(0,'/home/claude/poketuga/mapa')
import genmapa as G, ndspy.rom, ndspy.codeCompression as cc
rom=ndspy.rom.NintendoDSRom.fromFile(sys.argv[1]); arm=rom.arm9
if len(arm)<0xF6BE0+24*540 or struct.unpack_from('<H',arm,0xF6BE0+24*73+16)[0]>2000: arm=cc.decompress(arm)
ev=G.narc_ler(rom.getFileByName('a/0/3/2')); N=540
E_=lambda k: struct.unpack_from('<H',arm,0xF6BE0+24*k+16)[0]
def portas(f):
    e=ev[f]; p=0; n=struct.unpack_from('<I',e,p)[0]; p=4+20*n; n=struct.unpack_from('<I',e,p)[0]; p+=4+32*n; n=struct.unpack_from('<I',e,p)[0]; return [struct.unpack_from('<4H',e,p+4+12*i) for i in range(n)]
P={k:portas(E_(k)) for k in range(N)}; ZO={60:'Entre',33:'Rota 1',67:'Guimaraes',34:'Rota 2',73:'Braga',35:'Rota 3',74:'Vila Real',40:'Rota 4',132:'Tresminas',78:'Braganca',42:'Rota 5',89:'Miranda',43:'Rota 6',87:'Regua',44:'Rota 7',46:'Rota 8',77:'Porto',36:'Rota 9',75:'Aveiro',37:'Rota 10',76:'Viseu',38:'Rota 11',88:'Guarda',39:'Serra vale',41:'Serra',45:'Serra travessia',47:'Torre',237:'Gruta'}; visto=set(ZO); fila=list(ZO); mau=0
while fila:
    a=fila.pop(0)
    for i,(x,y,b,j) in enumerate(P[a]):
        if b>=N: continue
        volta=P[b][j] if j<len(P[b]) else None
        if volta is None or volta[2]!=a: mau+=1; print('MAU: cab',a,'(ev',E_(a),') porta',i,(x,y),'-> cab',b,'porta',j,'; de la volta-se para',volta)
        if b not in visto: visto.add(b); fila.append(b)
print('cabecalhos alcancados',len(visto),sorted(visto)); print('maus',mau)
import collections; c=collections.defaultdict(list)
for k in visto: c[E_(k)].append(k)
print('eventos partilhados',{e:k for e,k in c.items() if len(k)>1})

H=lambda k: struct.unpack_from('<BBHHHHHHHH',arm,0xF6BE0+24*k)
print('cab: matriz guiao textos eventos'); print({k:(H(k)[3],H(k)[4],H(k)[6],H(k)[9]) for k in sorted(visto)})
print('livres?',[k for k in range(N) if k not in visto])
def gente(f):
    e=ev[f]; p=4+20*struct.unpack_from('<I',e,0)[0]; n=struct.unpack_from('<I',e,p)[0]; return [struct.unpack_from('<16H',e,p+4+32*i) for i in range(n)]
tr=collections.defaultdict(list); fl=collections.defaultdict(list); it=collections.defaultdict(list)
for k in sorted(visto):
    for q in gente(E_(k)):
        if q[3] and 3000<=q[5]<7000: tr[(q[5]-3000)%2000].append((k,q[0],q[12],q[13]))
        if q[4]: fl[q[4]].append((k,q[0],q[1],q[5]))
        if 7000<=q[5]<8000: it[q[5]].append((k,q[0]))
print('TREINADOR REPETIDO',{a:b for a,b in tr.items() if len({x[0] for x in b})>1 or len(b)>1})
print('BANDEIRA REPETIDA',{a:b for a,b in fl.items() if len({x[0] for x in b})>1})
print('OBJETO REPETIDO',{a:b for a,b in it.items() if len(b)>1})
if '-c' in sys.argv:
    usados={E_(k) for k in visto}
    for k in range(200,400):
        if k not in visto and E_(k) not in usados: print(k,'mat',H(k)[3],'ev',E_(k),'portas',P[k][:3])
print('--- casas de passagem'); [print(k,' <-> '.join(sorted({ZO[p[2]] for p in P[k] if p[2] in ZO}))) for k in sorted(visto) if k not in ZO and len({p[2] for p in P[k] if p[2] in ZO})>1]
sys.exit(1 if mau else 0)
