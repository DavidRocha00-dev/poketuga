"""Fase 3 nova ao lado da fase 2 aprovada e da fase 3 do rascunho 10, a 4x, 2x e 1x."""
import sys
sys.path.insert(0, '/home/claude/sprites')
from PIL import Image
import preview, fase3


def cmp3(key, path, frame=0, **kw):
    fase3.P.clear(); fase3.P.update(kw)
    ims, wh, ext, off = preview.fit(getattr(fase3, key + '3'))
    new = ims[frame]
    st2 = Image.open('/home/claude/sprites/out/r10/frente_%s_2.png' % key).convert('RGBA')
    old = Image.open('/home/claude/sprites/out/r10/frente_%s_3.png' % key).convert('RGBA')
    W = 3 * (80 * 4 + 10) + 3 * (80 * 2 + 10) + 3 * 90 + 20
    sheet = Image.new('RGB', (W, 80 * 4 + 20), '#ffffff')
    x = 10
    for z in (4, 2, 1):
        for im in (st2, old, new):
            big = im.resize((80 * z, 80 * z), Image.NEAREST)
            sheet.paste(big, (x, 10 + 80 * 4 - 80 * z), big)
            x += 80 * z + 10
    sheet.save(path)
    print(key, wh)


if __name__ == '__main__':
    cmp3(sys.argv[1], sys.argv[2], int(sys.argv[3]) if len(sys.argv) > 3 else 0)
