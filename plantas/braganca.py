"""Planta de Braganca, proposta. 64 x 64 mosaicos, celulas (28..29, 1..2), a leste da Rota 4: entra em (0,40); sai a sul por (28,64) para a Rota 5 (Miranda do Douro).
Duas alturas: a cidade em baixo (0) e a cidadela em cima (1), que ocupa sozinha o bloco nordeste."""
W, H = 64, 64
CALCADA = [(0, 40, 60, 41), (28, 42, 29, 46), (17, 36, 18, 39), (12, 30, 25, 35), (2, 30, 29, 31), (10, 21, 11, 29), (2, 19, 28, 20), (44, 32, 45, 39),
           (44, 15, 45, 28), (34, 14, 61, 15), (34, 23, 61, 24), (41, 16, 43, 20)]
TERRA = [(1, 45, 60, 46), (20, 6, 21, 18), (6, 52, 58, 53), (28, 54, 29, 54)]
PONTE = [(28, 47, 29, 51)]
AGUA = [(0, 47, 63, 51)]
PENHASCO = [(30, 29, 63, 31), (30, 0, 31, 31)]
ESCADA = [(44, 29, 45, 31)]
JARDINS = [(13, 32, 14, 34), (23, 32, 24, 34), (4, 42, 12, 43), (14, 42, 24, 43), (33, 43, 42, 43), (47, 43, 58, 43), (47, 20, 47, 22), (38, 26, 42, 26), (47, 26, 51, 26)]
MATA = [(0, 0, 17, 11), (24, 0, 29, 11), (0, 12, 1, 29), (0, 58, 25, 63), (32, 58, 63, 63), (0, 54, 1, 57), (62, 54, 63, 57), (32, 0, 63, 3), (62, 4, 63, 26), (62, 32, 63, 46), (0, 52, 3, 53), (60, 52, 63, 53)]
ALTA = [(18, 5, 19, 12), (22, 5, 23, 12), (6, 54, 16, 55), (38, 54, 56, 55)]
CASTANHEIROS = [(18, 0), (22, 0)]
PREDIOS = [dict(n=1, tipo='centro', nome='Centro Pokémon', x=4, y=36, w=6, h=4, portas=[(6, 40)]), dict(n=2, tipo='loja', nome='Loja', x=22, y=36, w=6, h=4, portas=[(23, 40)]),
           dict(n=4, tipo='se', nome='Antiga Sé', x=13, y=21, w=9, h=9, portas=[(17, 30)]), dict(n=5, tipo='museu', nome='Museu do Abade de Baçal', x=2, y=24, w=7, h=6, portas=[(5, 30)]), dict(n=0, tipo='azul', nome='a', x=24, y=25, w=5, h=5, portas=[(26, 30)]),
           dict(n=0, tipo='casa', nome='b', x=3, y=14, w=5, h=5, portas=[(5, 19)]), dict(n=0, tipo='casa', nome='c', x=11, y=14, w=5, h=5, portas=[(13, 19)]), dict(n=6, tipo='museu', nome='Centro de Arte Graça Morais', x=23, y=13, w=7, h=6, portas=[(26, 19)]),
           dict(n=8, tipo='igreja', nome='Igreja de São Vicente', x=34, y=33, w=7, h=7, portas=[(37, 40)]), dict(n=0, tipo='casa', nome='d', x=48, y=35, w=5, h=5, portas=[(50, 40)]), dict(n=0, tipo='azul', nome='e', x=55, y=35, w=5, h=5, portas=[(57, 40)]),
           dict(n=10, tipo='arco', nome='Porta da Vila', x=40, y=27, w=10, h=2, portas=[(44, 26), (45, 26)], passa=[44, 45]), dict(n=12, tipo='domus', nome='Domus Municipalis', x=33, y=9, w=7, h=5, portas=[(36, 14)]),
           dict(n=13, tipo='igreja', nome='Igreja de Santa Maria', x=41, y=8, w=5, h=6, portas=[(43, 14)]), dict(n=14, tipo='castelo', nome='Castelo e Torre de Menagem', x=48, y=5, w=13, h=9, portas=[(54, 14)]),
           dict(n=15, tipo='mascara', nome='Ginásio de Bragança (Fantasma), oficina de máscaras', x=48, y=17, w=9, h=6, portas=[(52, 23)]), dict(n=16, tipo='casa', nome='Museu da Máscara e do Traje', x=34, y=18, w=5, h=5, portas=[(36, 23)]),
           dict(n=19, tipo='passagem', nome='Casa de passagem para a Rota 5', x=26, y=55, w=6, h=9, portas=[(28, 54), (28, 64)])]
FIGURAS = [('cruzeiro', 18, 33), ('berrao', 42, 18)]
MUROS = [(32, 28, 39, 28), (50, 28, 61, 28)]
ITENS = [(20, 5), (59, 9 + 7), (5, 55), (58, 55)]
PONTOS = [(3, 'Praça da Sé, com cruzeiro', 21, 33), (7, 'Souto a norte: erva alta e um treinador', 21, 9), (9, 'Escadas para a cidadela', 45, 31), (11, 'Pelourinho em cima de um berrão', 43, 20), (17, 'Rio Fervença, com caminho nas duas margens', 40, 46), (18, 'Ponte do Fervença', 28, 49)]
INICIO = (0, 40)
def altura(x, y): return None if (x >= 30 and 29 <= y <= 31) or (30 <= x <= 31 and y <= 31) else 1 if x >= 32 and y <= 28 else 0
def grelha():
    g = [['erva'] * W for _ in range(H)]
    def ret(t, x0, y0, x1, y1, so=None):
        for y in range(max(0, y0), min(H, y1 + 1)):
            for x in range(max(0, x0), min(W, x1 + 1)):
                if so is None or g[y][x] in so: g[y][x] = t
    for t, L in (('arvore', MATA), ('penhasco', PENHASCO), ('agua', AGUA), ('terra', TERRA), ('calcada', CALCADA), ('escada', ESCADA), ('ponte', PONTE)):
        for r in L: ret(t, *r)
    for t, L in (('jardim', JARDINS), ('alta', ALTA)):
        for r in L: ret(t, *r, so=['erva'])
    return g
