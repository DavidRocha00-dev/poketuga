"""Imprime a grelha de pixeis de uma zona de um sprite (coordenadas ja centradas), com letras por cor."""
import sys
sys.path.insert(0, '/home/claude/sprites')
import preview, designs, designs3d
from designs import *

NAMES = {
    'leao': {LO: 'K', WHITE: 'W', AMBER: 'I', NOSE: 'N', CRM[0]: 'c', CRM[1]: 'd', FUR[0]: 'f', FUR[1]: 's', FUR[2]: 'h',
             FUR_DEEP: 'D', LEAF[0]: 'l', LEAF[1]: 'L', LEAF[2]: 'i', PINK: 'P', MOUTH: 'M'},
    'dragao': {DO: 'K', WHITE: 'W', DYEL: 'Y', MOUTH: 'M', BLU[0]: 'b', BLU[1]: 's', BLU[2]: 'h', BLU_DEEP: 'D', BEL[0]: 'c',
               BEL[1]: 'd', FIN[0]: 'f', FIN[1]: 'g', FIN_DEEP: 'G', HORN[0]: 'o', HORN[1]: 'p', PINK: 'P'},
    'aguia': {EO: 'K', WHITE: 'W', RED[0]: 'r', RED[1]: 's', RED[2]: 'h', RED_DEEP: 'D', ECR[0]: 'c', ECR[1]: 'd',
              YEL[0]: 'y', YEL[1]: 'Y', FLM[0]: 'o', FLM[1]: 'O', FLY: 'l'},
}


def h(c):
    return '#%02x%02x%02x' % c[:3]


def show(name, box, frame=0, mod=None):
    fn = getattr(mod or designs3d, name)
    ims, wh, ext, off = preview.fit(fn)
    im = ims[frame]
    nm = NAMES[name[:-1]]
    x0, y0, x1, y1 = box
    print('   ' + ''.join(str((x // 10) % 10) for x in range(x0, x1)))
    print('   ' + ''.join(str(x % 10) for x in range(x0, x1)))
    for y in range(y0, y1):
        print('%2d ' % y + ''.join((nm.get(h(im.getpixel((x, y))), '?') if im.getpixel((x, y))[3] else '.') for x in range(x0, x1)))
    print('desloc (design -> centrado):', off, ' tamanho', wh)
    return im, off


if __name__ == '__main__':
    a = sys.argv
    show(a[1], tuple(int(v) for v in a[2].split(',')), int(a[3]) if len(a) > 3 else 0)
