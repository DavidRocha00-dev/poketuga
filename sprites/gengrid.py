"""Vista com grelha e coordenadas de sprites convertidos (gen/<nome>.png). uso: gengrid.py nome1,nome2 saida.png [Z]"""
import sys
from PIL import Image, ImageDraw


def one(name, Z):
    im = Image.open(f'gen/{name}.png').convert('RGBA')
    x0, y0, x1, y1 = im.getbbox()
    c = im.crop((x0, y0, x1, y1))
    M = 20
    s = Image.new('RGB', (c.size[0] * Z + M, c.size[1] * Z + M), '#ffffff')
    s.paste(Image.new('RGB', (c.size[0] * Z, c.size[1] * Z), '#d4dee4'), (M, M))
    b = c.resize((c.size[0] * Z, c.size[1] * Z), Image.NEAREST)
    s.paste(b, (M, M), b)
    d = ImageDraw.Draw(s)
    for x in range(x0, x1 + 1):
        if x % 5 == 0:
            X = M + (x - x0) * Z
            d.line((X, M, X, s.size[1]), fill='#8a96a0' if x % 10 == 0 else '#c0cad2')
            d.text((X + 1, 4), str(x), fill='#000000')
    for y in range(y0, y1 + 1):
        if y % 5 == 0:
            Y = M + (y - y0) * Z
            d.line((M, Y, s.size[0], Y), fill='#8a96a0' if y % 10 == 0 else '#c0cad2')
            d.text((1, Y + 1), str(y), fill='#000000')
    return s


if __name__ == '__main__':
    names = sys.argv[1].split(',')
    Z = int(sys.argv[3]) if len(sys.argv) > 3 else 7
    ims = [one(n, Z) for n in names]
    s = Image.new('RGB', (sum(i.size[0] + 8 for i in ims), max(i.size[1] for i in ims)), '#ffffff')
    x = 0
    for i in ims:
        s.paste(i, (x, 0)); x += i.size[0] + 8
    s.save(sys.argv[2])
