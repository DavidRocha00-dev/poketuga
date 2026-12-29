"""Regras de cor para dar as casas do jogo um ar portugues: telha de barro, cal, granito."""
import colorsys
def hsv(c): return colorsys.rgb_to_hsv(*[x / 255 for x in c])
def rgb(h, s, v): return tuple(int(round(max(0, min(1, x)) * 255)) for x in colorsys.hsv_to_rgb(h % 1, max(0, min(1, s)), max(0, min(1, v))))
def telha(c):
    """azul ou verde-agua de telhado -> barro: mesma luz, tom de telha."""
    h, s, v = hsv(c); return rgb(14 / 360, .74 - .22 * (v - .5) / .4, v + .08)
def cal(vmin, vmax):
    """madeira -> parede caiada: o tom mais claro da parede fica quase branco, o mais escuro fica granito."""
    def f(c):
        h, s, v = hsv(c); t = max(0, min(1, (v - vmin) / (vmax - vmin)))
        return rgb(42 / 360, .08 - .04 * t, .58 + .39 * t ** .8)
    return f
def verde_porta(c):
    h, s, v = hsv(c); return rgb(150 / 360, min(.7, s * .9), v * .78)
def e_azul(c): h, s, v = hsv(c); return s > .4 and 150 <= h * 360 <= 215
def e_madeira(c): h, s, v = hsv(c); return s > .25 and 10 <= h * 360 <= 50
