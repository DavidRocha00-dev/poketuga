import struct, sys
import mem
a = mem.ram('/tmp/g2.nds', 'v_castelo.dst'); b = mem.ram('/tmp/g2.nds', 'v_entrada.dst'); c = mem.ram('/tmp/g2.nds', 'v_er.dst')
ach = []
for i in range(0, len(a) - 16, 2):
    for fmt, sz in (('<I', 4), ('<H', 2)):
        xa = struct.unpack_from(fmt, a, i)[0]
        if not (684 <= xa <= 690): continue
        for k in (sz, 2 * sz):
            ya = struct.unpack_from(fmt, a, i + k)[0]
            if not (298 <= ya <= 306): continue
            xb, yb = struct.unpack_from(fmt, b, i)[0], struct.unpack_from(fmt, b, i + k)[0]
            xc, yc = struct.unpack_from(fmt, c, i)[0], struct.unpack_from(fmt, c, i + k)[0]
            if 684 <= xb <= 690 and 336 <= yb <= 346 and 690 <= xc <= 705 and 385 <= yc <= 400: ach.append((hex(0x02000000 + i), fmt, k, (xa, ya), (xb, yb), (xc, yc)))
open('procura.txt', 'w').write('\n'.join(map(str, ach)) + '\n%d\n' % len(ach))
