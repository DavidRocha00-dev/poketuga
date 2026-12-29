"""Aumenta a cabeca de um desenho em alta resolucao (hi/<nome>.png -> hi/<nome>_cab.png): recorta o poligono da cabeca,
apaga-o, e volta a cola-lo ampliado a volta de um ponto de ancora (pescoco). O fundo fica magenta puro para o conversor."""
import sys
import numpy as np
from PIL import Image, ImageDraw
sys.path.insert(0, '/home/claude/sprites')
from gen2sprite import background

CAB = {
}


def run(n, pad=140):
    poly, (ax, ay), s = CAB[n]
    a = np.asarray(Image.open(f'hi/{n}.png').convert('RGB')).astype(float)
    mag, bg = background(a)
    rgba = np.dstack([a.astype(np.uint8), np.where(mag, 0, 255).astype(np.uint8)])
    H, W = mag.shape
    big = Image.new('RGBA', (W + 2 * pad, H + 2 * pad), (0, 0, 0, 0))
    big.paste(Image.fromarray(rgba, 'RGBA'), (pad, pad))
    P = [(x + pad, y + pad) for x, y in poly]
    m = Image.new('L', big.size, 0)
    ImageDraw.Draw(m).polygon(P, fill=255)
    head = Image.composite(big, Image.new('RGBA', big.size, (0, 0, 0, 0)), m)
    body = Image.composite(Image.new('RGBA', big.size, (0, 0, 0, 0)), big, m)
    bw, bh = big.size
    hs = head.resize((round(bw * s), round(bh * s)), Image.NEAREST)
    ox, oy = round((ax + pad) - (ax + pad) * s), round((ay + pad) - (ay + pad) * s)
    body.alpha_composite(hs.crop((-ox, -oy, -ox + bw, -oy + bh)))
    out = Image.new('RGB', big.size, (255, 0, 255))
    out.paste(body, (0, 0), body)
    out.save(f'hi/{n}_cab.png')
    return out


if __name__ == '__main__':
    for n in sys.argv[1].split(','):
        run(n).resize((512, 512)).save(f'/tmp/cab_{n}.png')
