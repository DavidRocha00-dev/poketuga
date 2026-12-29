"""Cores shiny dos iniciais (decididas em 2026-12-28): leao em tons de outono, dragao roxo com barbatanas douradas,
aguia azul-escura com chama azul-clara. Faz-se rodando o tom de cada cor da paleta; cremes, brancos e cinzas ficam."""
import colorsys


def shiny(key, c):
    r, g, b = [v / 255.0 for v in c]
    h, s, v = colorsys.rgb_to_hsv(r, g, b)
    d = h * 360.0
    if s < 0.22:
        return c
    if key == 'leao':
        if 70 <= d <= 170:                   # verdes -> dourado e laranja de outono (os mais escuros puxam ao ruivo)
            d = 40 - (1 - v) * 26
            s = min(1.0, s * 1.45)
    elif key == 'dragao':
        if 195 <= d <= 250:                  # azuis -> roxo
            d += 62
        elif 150 <= d < 195:                 # barbatanas verde-agua -> dourado
            d, s = 46, min(1.0, s * 1.1)
    elif key == 'aguia':
        if d <= 20 or d >= 340:              # vermelhos -> azul-escuro
            d, v = 228, v * 0.92
        elif 20 < d <= 62:                   # chama e bico -> azul-claro
            d = 188
    r, g, b = colorsys.hsv_to_rgb((d % 360) / 360.0, s, v)
    return (int(round(r * 255)), int(round(g * 255)), int(round(b * 255)))


def recolor(im, key):
    im = im.convert('RGBA')
    px = im.load()
    for y in range(im.size[1]):
        for x in range(im.size[0]):
            r, g, b, a = px[x, y]
            if a:
                px[x, y] = shiny(key, (r, g, b)) + (a,)
    return im
