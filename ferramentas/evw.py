A_=__import__('sys').argv[1:]
exec(open('/home/claude/dbg/r3exp.py').read().split("from collections")[0])
arm=open(E.ORIG+'arm9.bin','rb').read(); ev=E.eventos
H=lambda k: struct.unpack_from('<BBHHHHHHHBBBBH' if 0 else '<2B11H',arm,0xF6BE0+24*k)
def evs(b):
    q=0;o={}
    for n,t,f in (('placas',20,'<HH4i'),('gente',32,'<16H'),('portas',12,'<6H'),('gat',16,'<8H')):
        c,=struct.unpack_from('<I',b,q); q+=4; o[n]=[struct.unpack_from(f,b,q+t*i) for i in range(c)]; q+=t*c
    return o
def mostra(k):
    h=H(k); print('CAB',k,'enc',h[0],'area',h[1],'matriz',h[3],'gui',h[4],'niv',h[5],'txt',h[6],'mus',h[7:9],'ev',h[9],'resto',h[10:]); 
    if h[9]<len(ev): e=evs(ev[h[9]]); print('   portas',[p[:4] for p in e['portas']],'gente',len(e['gente']))
if __name__=='__main__':
    for a in A_: mostra(int(a))
    if not A_:
        ms=E.matrizes
        for k in range(540):
            h=H(k)
            if h[3]>=len(ms) or h[3]==0: continue
            m=ms[h[3]]; w,hh=m[0],m[1]
            print(k,h[3],f'{w}x{hh}',h[1],h[9],end=' | ')
