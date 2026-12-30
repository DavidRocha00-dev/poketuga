import sys; A_=sys.argv[1:]
exec(open('/home/claude/dbg/r3exp3.py').read().split("print('areas'")[0])
import nsbmd
mods=G.narc_ler(open(R+'0/4/0','rb').read())
NP={0x10:1,0x11:0,0x12:1,0x13:1,0x14:1,0x15:0,0x16:16,0x17:12,0x18:16,0x19:12,0x1a:9,0x1b:3,0x1c:3,0x20:1,0x21:1,0x22:1,0x23:2,0x24:1,0x25:1,0x26:1,0x27:1,0x28:1,0x29:1,0x2a:1,0x2b:1,0x30:1,0x31:1,0x32:1,0x33:1,0x34:32,0x40:1,0x41:0}
s16=lambda v:(v&0xffff)-(0x10000 if v&0x8000 else 0); s10=lambda v:(v&1023)-(1024 if v&512 else 0)
def verts(b):
    M=nsbmd.Modelo(b); m=M.m; ps=struct.unpack_from('<i',b,m+0x1c)[0]/4096; so=m+M.o_shp; res=[]
    for i in range(M.n_shp):
        off,tam=struct.unpack_from('<II',b,M.shp[i]['off']+8); d=b[M.shp[i]['off']+off:M.shp[i]['off']+off+tam]; q=0; x=y=z=0; V=[]; uv=(0,0)
        while q<len(d):
            cs=d[q:q+4]; q+=4
            for c in cs:
                if c==0: continue
                n=NP[c]; w=struct.unpack_from('<%dI'%n,d,q); q+=4*n
                if c==0x23: x,y,z=s16(w[0]),s16(w[0]>>16),s16(w[1])
                elif c==0x24: x,y,z=s10(w[0])<<6,s10(w[0]>>10)<<6,s10(w[0]>>20)<<6
                elif c==0x25: x,y=s16(w[0]),s16(w[0]>>16)
                elif c==0x26: x,z=s16(w[0]),s16(w[0]>>16)
                elif c==0x27: y,z=s16(w[0]),s16(w[0]>>16)
                elif c==0x28: x+=s10(w[0]);y+=s10(w[0]>>10);z+=s10(w[0]>>20)
                else: continue
                V.append((x*ps/4096/16,y*ps/4096/16,z*ps/4096/16))
        res.append(V)
    return res,[(M.mat_nomes[a],s) for a,s in nsbmd.pares_sbc(M.sbc)],ps
if __name__=='__main__':
    for k in map(int,A_):
        v,mt,ps=verts(mods[k]); print(k,'escala',ps)
        for i,V in enumerate(v):
            if V: print('  ',[a for a,s in mt if s==i],len(V),[tuple(round(f(p[j] for p in V),2) for j in range(3)) for f in (min,max)])
