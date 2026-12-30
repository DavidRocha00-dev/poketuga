"""Formas em volume feitas no modelo do terreno: paredes de granito, telhados de telha, chamines de tijolo, portas e janelas.
Coordenadas em mosaicos da planta (podem ter casas decimais); alturas em mosaicos acima do chao. Cada funcao junta quads a um dicionario
{material: [quads]}. Materiais: wall01_g (face de granito), wall01_d (topo de granito), egrass_ri (telha), egrass_ro (tijolo),
egrass_u (porta), egrass_v (janela). As quatro texturas pequenas (16x16) NAO repetem: cada quad usa a textura inteira ou parte dela."""
from genmapa import Y0, M_, orientar
G, D, TELHA, TIJOLO, PORTA, JANELA = 'wall01_g', 'wall01_d', 'sea_rock', 'sea_line02', 'bridge_b', 'bridge_c'
class Forma:
    def __init__(self, zo=0): self.q = {}; self.zo = zo
    def X(self, x): return int(round((x - 16) * M_))
    def Z(self, z): return int(round((z - self.zo - 16) * M_))
    def Y(self, h): return Y0 + int(round(h * M_))
    def junta(self, mat, normal, vs, fora): self.q.setdefault(mat, []).append((normal, orientar(vs, fora)))
    # --- faces verticais ---
    def sul(self, mat, x0, x1, z, h0, h1, uv=None, norte=False):
        u0, u1, v0, v1 = uv or (int(x0 * 256) % 512, int(x0 * 256) % 512 + int((x1 - x0) * 256), 0, int((h1 - h0) * 256))
        vs = [(self.X(x0), self.Y(h1), self.Z(z), u0, v0), (self.X(x1), self.Y(h1), self.Z(z), u1, v0), (self.X(x1), self.Y(h0), self.Z(z), u1, v1), (self.X(x0), self.Y(h0), self.Z(z), u0, v1)]
        self.junta(mat, (0, 0, -511 if norte else 511), vs, (0, 0, -1 if norte else 1))
    def lado(self, mat, x, z0, z1, h0, h1, leste=True, uv=None):
        u0, u1, v0, v1 = uv or ((40, 44, 40, 44) if mat == G else None) or (int(z0 * 256) % 512, int(z0 * 256) % 512 + int((z1 - z0) * 256), 0, int((h1 - h0) * 256))
        vs = [(self.X(x), self.Y(h1), self.Z(z0), u0, v0), (self.X(x), self.Y(h1), self.Z(z1), u1, v0), (self.X(x), self.Y(h0), self.Z(z1), u1, v1), (self.X(x), self.Y(h0), self.Z(z0), u0, v1)]
        self.junta(mat, (511 if leste else -511, 0, 0), vs, (1 if leste else -1, 0, 0))
    def tampo(self, mat, x0, z0, x1, z1, h, uv=None):
        u0, u1, v0, v1 = uv or (int(x0 * 256) % 512, int(x0 * 256) % 512 + int((x1 - x0) * 256), int(z0 * 256) % 512, int(z0 * 256) % 512 + int((z1 - z0) * 256))
        vs = [(self.X(x0), self.Y(h), self.Z(z1), u0, v1), (self.X(x1), self.Y(h), self.Z(z1), u1, v1), (self.X(x1), self.Y(h), self.Z(z0), u1, v0), (self.X(x0), self.Y(h), self.Z(z0), u0, v0)]
        self.junta(mat, (0, 511, 0), vs, (0, 1, 0))
    def caixa(self, x0, z0, x1, z1, h, base=0, sul=True, leste=True, oeste=True, topo=True):
        if sul: self.sul(G, x0, x1, z1, base, base + h)
        if leste: self.lado(G, x1, z0, z1, base, base + h, True)
        if oeste: self.lado(G, x0, z0, z1, base, base + h, False)
        if topo: self.tampo(D, x0, z0, x1, z1, base + h)
    # --- empenas (triangulos de granito, feitos com um quad de dois vertices iguais) ---
    def empena_sul(self, x0, x1, z, h0, h1):
        xm = (x0 + x1) / 2; u0 = int(x0 * 256) % 512; w = int((x1 - x0) * 256); v = int((h1 - h0) * 256)
        vs = [(self.X(x0), self.Y(h0), self.Z(z), u0, v), (self.X(x1), self.Y(h0), self.Z(z), u0 + w, v), (self.X(xm), self.Y(h1), self.Z(z), u0 + w // 2, 0), (self.X(xm), self.Y(h1), self.Z(z), u0 + w // 2, 0)]
        self.junta(G, (0, 0, 511), vs, (0, 0, 1))
    def empena_lado(self, x, z0, z1, h0, h1, leste=True):
        zm = (z0 + z1) / 2; u0 = int(z0 * 256) % 512; w = int((z1 - z0) * 256); v = int((h1 - h0) * 256)
        vs = [(self.X(x), self.Y(h0), self.Z(z0), u0, v), (self.X(x), self.Y(h0), self.Z(z1), u0 + w, v), (self.X(x), self.Y(h1), self.Z(zm), u0 + w // 2, 0), (self.X(x), self.Y(h1), self.Z(zm), u0 + w // 2, 0)]
        self.junta(G, (511 if leste else -511, 0, 0), vs, (1 if leste else -1, 0, 0))
    # --- telhados de duas aguas, em pecas de um mosaico (a telha nao repete) ---
    def _agua(self, a, b, eixo, h0, h1, fora, n):
        """uma agua do telhado: a = (x, z) do beiral inicio/fim ao longo do eixo; b = deslocamento ate a cumeeira."""
        (xa, za), (xb, zb) = a; dx, dz = b
        comp = (xb - xa) if eixo == 'x' else (zb - za); pecas = max(1, int(round(abs(comp)))); corr = max(1, int(round((dx * dx + dz * dz + (h1 - h0) ** 2) ** .5)))
        for i in range(pecas):
            for j in range(corr):
                t0, t1 = i / pecas, (i + 1) / pecas; s0, s1 = j / corr, (j + 1) / corr
                def pt(t, s): return (xa + (xb - xa) * t + dx * s, h0 + (h1 - h0) * s, za + (zb - za) * t + dz * s)
                p = [pt(t0, s0), pt(t1, s0), pt(t1, s1), pt(t0, s1)]; uv = [(0, 256), (256, 256), (256, 0), (0, 0)]
                self.junta(TELHA, n, [(self.X(x), self.Y(h), self.Z(z), u, v) for (x, h, z), (u, v) in zip(p, uv)], fora)
    def telhado_ew(self, x0, z0, x1, z1, h0, h1, empenas=True):
        """cumeeira de oeste a leste: uma agua virada a sul e outra a norte."""
        zm = (z0 + z1) / 2
        self._agua(((x0, z1), (x1, z1)), (0, zm - z1), 'x', h0, h1, (0, 1, 1), (0, 443, 256))
        self._agua(((x0, z0), (x1, z0)), (0, zm - z0), 'x', h0, h1, (0, 1, -1), (0, 443, -256))
        if empenas: self.empena_lado(x0, z0, z1, h0, h1, False); self.empena_lado(x1, z0, z1, h0, h1, True)
    def telhado_ns(self, x0, z0, x1, z1, h0, h1, empena=True):
        """cumeeira de norte a sul: aguas viradas a leste e a oeste; empena de granito virada a sul."""
        xm = (x0 + x1) / 2
        self._agua(((x1, z0), (x1, z1)), (xm - x1, 0), 'z', h0, h1, (1, 1, 0), (256, 443, 0))
        self._agua(((x0, z0), (x0, z1)), (xm - x0, 0), 'z', h0, h1, (-1, 1, 0), (-256, 443, 0))
        if empena: self.empena_sul(x0, x1, z1, h0, h1)
    # --- pormenores ---
    def painel(self, mat, x0, x1, z, h0, h1):
        """porta ou janela pousada numa parede virada a sul (um pouco a frente dela, para nao piscar)."""
        self.sul(mat, x0, x1, z + .06, h0, h1, uv=(0, 256, 0, 256))
    def chamine(self, x, z, h0, h1, l=.5):
        a = l / 2; alt = h1 - h0; v = min(256, int(alt * 128))
        self.sul(G, x - a, x + a, z + a, h0, h1); self.lado(G, x + a, z - a, z + a, h0, h1, True); self.lado(G, x - a, z - a, z + a, h0, h1, False)      # chamines de granito (a textura de tijolo passou a oliveira + inscricao)
        self.tampo(D, x - a - .06, z - a - .06, x + a + .06, z + a + .06, h1, uv=(16, 240, 16, 240))

    # --- mais pecas ---
    def piramide(self, x0, z0, x1, z1, h0, h1, mat=G):
        xm, zm = (x0 + x1) / 2, (z0 + z1) / 2; w = int((x1 - x0) * 256); v = int((h1 - h0) * 256) or 64
        def tri(a, b, n, fora):
            vs = [(self.X(a[0]), self.Y(h0), self.Z(a[1]), 0, v), (self.X(b[0]), self.Y(h0), self.Z(b[1]), w, v), (self.X(xm), self.Y(h1), self.Z(zm), w // 2, 0), (self.X(xm), self.Y(h1), self.Z(zm), w // 2, 0)]
            self.junta(mat, n, vs, fora)
        tri((x0, z1), (x1, z1), (0, 256, 443), (0, 1, 1)); tri((x1, z1), (x1, z0), (443, 256, 0), (1, 1, 0)); tri((x0, z0), (x0, z1), (-443, 256, 0), (-1, 1, 0)); tri((x1, z0), (x0, z0), (0, 256, -443), (0, 1, -1))
    def caixa_de(self, mat, uv, x0, z0, x1, z1, h, base=0, norte=False):
        """caixa toda do mesmo material, com a mesma zona da textura em todas as faces (madeira, tijolo...)."""
        self.sul(mat, x0, x1, z1, base, base + h, uv=uv); self.lado(mat, x1, z0, z1, base, base + h, True, uv=uv); self.lado(mat, x0, z0, z1, base, base + h, False, uv=uv); self.tampo(mat, x0, z0, x1, z1, base + h, uv=uv)
        if norte: self.sul(mat, x0, x1, z0, base, base + h, uv=uv, norte=True)
    MADEIRA = (56, 184, 72, 216)          # zona de tabuas dentro da textura da porta
    def ameias(self, x0, z0, x1, z1, h, n=2, l=.5, alt=.36):
        """dentes de granito no topo de uma torre: n por lado."""
        xs = [x0 + (x1 - x0 - l) * i / (n - 1) for i in range(n)]; zs = [z0 + (z1 - z0 - l) * i / (n - 1) for i in range(n)]
        for i, x in enumerate(xs):
            for j, z in enumerate(zs):
                if 0 < i < n - 1 and 0 < j < n - 1: continue
                self.caixa(x, z, x + l, z + l, alt, base=h)
    def estatua(self, x, z):
        """pedestal alto com uma figura de pedra, de espada e escudo (mais alta do que as personagens)."""
        cx, cz = x + .5, z + .5
        self.caixa(cx - .46, cz - .46, cx + .46, cz + .46, .18); self.caixa(cx - .36, cz - .36, cx + .36, cz + .36, .8, base=.18)
        self.caixa(cx - .27, cz - .16, cx + .27, cz + .16, 1.05, base=.98); self.caixa(cx - .15, cz - .13, cx + .15, cz + .13, .3, base=2.03)
        self.caixa(cx - .47, cz + .04, cx - .27, cz + .2, .62, base=1.2); self.caixa(cx + .3, cz + .05, cx + .39, cz + .14, 1.4, base=.98); self.caixa(cx + .22, cz + .05, cx + .47, cz + .14, .08, base=1.85)
    def padrao(self, x, z):
        """Padrao do Salado, 2x2: degrau, quatro pilares grossos, cobertura em piramide e cruzeiro ao meio."""
        self.caixa(x + .04, z + .04, x + 1.96, z + 1.96, .16)
        for a in (.12, 1.52):
            for b in (.12, 1.52): self.caixa(x + a, z + b, x + a + .36, z + b + .36, 1.5, base=.16)
        self.caixa(x + .04, z + .04, x + 1.96, z + 1.96, .22, base=1.66); self.piramide(x + .04, z + .04, x + 1.96, z + 1.96, 1.88, 3.1)
        self.caixa(x + .9, z + .9, x + 1.1, z + 1.1, 1.15, base=.16); self.caixa(x + .62, z + .92, x + 1.38, z + 1.08, .16, base=.9)
    def agua(self, x0, z0, x1, z1, h):
        """agua do HeartGold (sea_un + sea_on, que o jogo anima), a escala do mundo; h = altura da superficie."""
        uv = (int(x0 * 256) % 512, int(x0 * 256) % 512 + int((x1 - x0) * 256), int(z0 * 256) % 512, int(z0 * 256) % 512 + int((z1 - z0) * 256))
        self.tampo('sea_un', x0, z0, x1, z1, h - .09, uv=uv); self.tampo('sea_on', x0, z0, x1, z1, h, uv=uv)
    def bacia(self, x0, z0, x1, z1, h, b=.2, base=0, fundo=.14):
        """tanque de granito: quatro muretes e a agua um pouco abaixo do rebordo."""
        self.sul(G, x0, x1, z1, base, base + h); self.lado(G, x1, z0, z1, base, base + h, True); self.lado(G, x0, z0, z1, base, base + h, False); t = base + h
        self.tampo(D, x0, z0, x1, z0 + b, t); self.tampo(D, x0, z1 - b, x1, z1, t); self.tampo(D, x0, z0 + b, x0 + b, z1 - b, t); self.tampo(D, x1 - b, z0 + b, x1, z1 - b, t)
        self.sul(G, x0 + b, x1 - b, z0 + b, t - fundo - .1, t)
        self.agua(x0 + b, z0 + b, x1 - b, z1 - b, t - fundo)
    def chafariz(self, x, z):
        """chafariz 2x2: tanque de granito com agua, coluna, taca e remate."""
        self.bacia(x + .06, z + .06, x + 1.94, z + 1.94, .5, b=.24)
        self.caixa(x + .82, z + .82, x + 1.18, z + 1.18, 1.0, base=.3); self.bacia(x + .52, z + .52, x + 1.48, z + 1.48, .26, b=.16, base=1.3, fundo=.1)
        self.caixa(x + .9, z + .9, x + 1.1, z + 1.1, .5, base=1.4)
    def oliveira(self, x, z, l=3):
        """oliveira velha, l x l mosaicos: tronco grosso e torcido, pernadas e copa larga em varias almofadas (textura propria na metade de cima de egrass_ro)."""
        cx, cz = x + l / 2, z + l / 2 + .25; fol = (0, 256, 0, 92); casca = (0, 256, 100, 124)
        def c(a, b, a1, b1, h, base, uv=fol): self.caixa_de(TIJOLO, uv, cx + a, cz + b, cx + a1, cz + b1, h, base=base)
        c(-.42, -.2, .42, .4, .5, 0, casca); c(-.3, -.16, .3, .3, 1.5, .5, casca)                       # cepo e tronco
        c(-.62, .02, -.42, .3, .28, 0, casca); c(.42, -.05, .66, .25, .22, 0, casca)                    # raizes
        c(-.72, -.1, -.3, .16, .5, 1.45, casca); c(.3, -.14, .74, .12, .5, 1.55, casca)                 # pernadas
        c(-1.35, -1.1, 1.35, .42, .62, 1.9); c(-1.75, -.8, -1.1, .2, .5, 2.05); c(1.1, -.9, 1.78, .12, .46, 2.1)
        c(-1.05, -.85, 1.1, .2, .5, 2.52); c(-1.4, -.6, -.9, .02, .3, 2.5); c(.95, -.62, 1.42, .0, .3, 2.5)
        c(-.6, -.6, .68, .02, .36, 3.02)
    def tanques(self, x0, z0, x1, z1):
        """tanques de curtir: um macico de granito com tres tanques de agua em cima."""
        n = 3; l = (x1 - x0) / n
        for i in range(n): self.bacia(x0 + i * l, z0, x0 + (i + 1) * l, z1, .46, b=.18)
    def cancela(self, x, z0, z1):
        """barreira a toda a largura de uma estrada que corre de oeste para leste: tres marcos de granito e duas traves vermelhas."""
        for z in (z0 + .16, (z0 + z1) / 2, z1 - .16): self.caixa(x - .15, z - .15, x + .15, z + .15, 1.05)
        for h in (.36, .72): self.caixa_de(TELHA, (0, 120, 0, 120), x - .1, z0 + .16, x + .1, z1 - .16, .16, base=h)
