A2=__import__('sys').argv[1:]
import sys; sys.argv=['x','999']
exec(open('/home/claude/dbg/evw.py').read().split("if __name__")[0])
for k in map(int,A2):
    m=E.matrizes[k]; w,h,hh,ha,nl=m[0],m[1],m[2],m[3],m[4]; nome=m[5:5+nl]; q=5+nl+(2*w*h if hh else 0)+(w*h if ha else 0); mp=struct.unpack_from('<%dH'%(w*h),m,q); print(k,w,h,nome,mp)
    for i in mp:
        if i==65535: continue
        p,b=ler(maps[i]); v=struct.unpack('<1024H',p[:2048]); print('mapa',i,[struct.unpack_from('<I',b,48*z)[0] for z in range(len(b)//48)])
        for y in range(32): print('%2d '%y+''.join('.' if x&0x80ff==0 or x&0x80ff==0x08 else '#' if x&0x8000 else '~' if x&255 in(0x10,0x15) else 'D' if x&255 in(0x6e,0x6f,0x6c,0x6d,0x69,0x67,0x65,0x5e) else '?' for x in v[y*32:y*32+32]))
