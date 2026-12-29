"""As tres fases 3 novas ao lado das fases 2 aprovadas: 4x em cima, 2x e 1x em baixo."""
import sys
sys.path.insert(0, '/home/claude/sprites')
from PIL import Image
import preview, fase3


def trio(path, frame=0, Z=4):
    keys = ('leao', 'dragao', 'aguia')
    new = {}
    for k in keys:
        fase3.P.clear()
        ims, wh, ext, off = preview.fit(getattr(fase3, k + '3'))
        new[k] = ims[frame]
        print(k, wh, 'FORA' if (wh[0] > 80 or wh[1] > 79) else 'ok')
    W = 3 * (2 * 80 * Z + 24) + 8
    H = 80 * Z + 80 * 2 + 40
    sheet = Image.new('RGB', (W, H), '#ffffff')
    for i, k in enumerate(keys):
        st2 = Image.open('/home/claude/sprites/out/r10/frente_%s_2.png' % k).convert('RGBA')
        x = 8 + i * (2 * 80 * Z + 24)
        for j, im in enumerate((st2, new[k])):
            big = im.resize((80 * Z, 80 * Z), Image.NEAREST)
            sheet.paste(big, (x + j * 80 * Z, 8), big)
            b2 = im.resize((160, 160), Image.NEAREST)
            sheet.paste(b2, (x + j * 170, 80 * Z + 24), b2)
            sheet.paste(im, (x + 350 + j * 90, 80 * Z + 24 + 80), im)
    sheet.save(path)


if __name__ == '__main__':
    trio(sys.argv[1], int(sys.argv[2]) if len(sys.argv) > 2 else 0, int(sys.argv[3]) if len(sys.argv) > 3 else 4)
