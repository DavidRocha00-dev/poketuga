exec(open('/home/claude/dbg/r3exp2.py').read().split("for n in ['0/4/0'")[0])
sets=G.narc_ler(open(R+'0/4/3','rb').read()); ar=G.narc_ler(open(R+'0/4/2','rb').read())
print('areas',[(i,struct.unpack('<4H',a)) for i,a in enumerate(ar)][:40])
for i,s in enumerate(sets):
    v=struct.unpack('<%dH'%(len(s)//2),s); q=[k for k in (28,36,35,170,152,144,319,320,43) if k in v[1:]]
    if q or i<4: print(i,v[0],len(v),q, v if i==0 else '')
for n in ['0/7/0','0/7/1','0/7/2','0/7/3']:
    d=open(R+n,'rb').read(); l=G.narc_ler(d); print(n,len(d),len(l),[len(x) for x in l[:6]],l[0][:8])
l=G.narc_ler(open(R+'0/7/0','rb').read())
def nomes(b): return sorted(set(x.decode() for x in re.findall(rb'[a-z_A-Z0-9]{3,16}',b[:6000])))
print([x for x in nomes(l[0]) ][:200])
mods=G.narc_ler(open(R+'0/4/0','rb').read())
for k in (28,36,170,152,144,319): print(k,nomes(mods[k]))
print('=====')
for k in (28,36,43,144,152,170,319,320):
    b=mods[k]; o=struct.unpack_from('<I',b,16)[0]; assert b[o:o+4]==b'MDL0'
    import nsbmd
    M=nsbmd.Modelo(b); m=M.m
    ps,=struct.unpack_from('<i',b,m+0x14+8); box=struct.unpack_from('<6h',b,m+0x14+0x1c-0); bs=struct.unpack_from('<2i',b,m+0x14+0x28)
    print(k,'n',struct.unpack_from('<H',b,14)[0],'pscale',ps/4096,'box',[round(x/4096*bs[0]/4096/16,2) for x in box],bs)
bt=G.narc_ler(open(R+'0/7/0','rb').read())
for s in (0,18,45,62): print(s,len(bt[s]),b'wfall' in bt[s],b'wind' in bt[s])
pl=open(R+'1/4/8','rb').read()
for i,o in enumerate(maps):
    p,b=ler(o)
    for k in range(len(b)//48):
        r=struct.unpack_from('<I11i',b,48*k)
        if r[0] in (28,170,152,144,319,320): print('mapa',i,r[0],[round(z/4096/16,2) for z in r[1:4]],r[4:])
