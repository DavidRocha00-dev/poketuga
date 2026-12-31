# poe_mapa.py ENTRADA.sav SAIDA.sav : mete o objeto Mapa (442) nos objetos importantes da gravacao e refaz a soma de controlo
import sys,struct
def crc(b):
    c=0xFFFF
    for x in b:
        c^=x<<8
        for _ in range(8): c=(c<<1^0x1021 if c&0x8000 else c<<1)&0xFFFF
    return c
def blocos(d):
    r=[]
    for base in (0,0x40000):
        for i in range(base+0x1000,base+0x20000,4):
            if d[i:i+4]==b'\x23\x06\x06\x20':      # numero magico do rodape (0x20060623)
                r.append((base,i-8)); break
    return r
if __name__=='__main__':
    if sys.argv[1]=='ver':
        a,b=[open(f,'rb').read() for f in sys.argv[2:4]]
        for n,d in (('antes',a),('depois',b)):
            for base,f in blocos(d): print(n,hex(base),'rodape',hex(f),d[f:f+16].hex(' '),[hex(k) for k in (0,) ])
        k=struct.pack('<HH',442,1)
        for base,f in blocos(b): 
            i=b.find(k,base); 
            while 0<=i<f: print('442 em',hex(i-base),b[i-8:i+12].hex(' ')); i=b.find(k,i+1)
    else:
        d=bytearray(open(sys.argv[1],'rb').read()); L=blocos(d); assert L
        for base,f in L:
            t=struct.unpack_from('<I',d,f+4)[0]; assert f-base==t-16,(hex(f),hex(t)); assert crc(d[base:f])==struct.unpack_from('<H',d,f+14)[0],'soma antiga nao bate'
            tem=[struct.unpack_from('<HH',d,base+0xa18+4*i) for i in range(40)]
            if 442 not in [a for a,_ in tem]: i=[a for a,_ in tem].index(0); struct.pack_into('<HH',d,base+0xa18+4*i,442,1); struct.pack_into('<H',d,f+14,crc(d[base:f]))
            print(hex(base),'objetos importantes',[a for a,_ in tem if a],'-> mapa')
        open(sys.argv[2],'wb').write(d)
