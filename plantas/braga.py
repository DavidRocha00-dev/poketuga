"""Planta de Braga, proposta. 64 x 64 mosaicos (4 blocos), celulas (19..20, 4..5), a norte da Rota 2. Fonte unica para a app e para o jogo."""
W, H = 64, 64
CALCADA = [(41, 32, 44, 63), (4, 30, 63, 31), (34, 26, 50, 33), (30, 44, 55, 45), (33, 51, 53, 52),                    # Avenida, Rua do Souto e Avenida Central, Praca da Republica, rua do Centro, frente do Theatro e do palacio
           (9, 32, 10, 51), (4, 42, 13, 43), (13, 42, 29, 44), (18, 19, 20, 29), (14, 19, 24, 20), (28, 28, 30, 29), (53, 24, 55, 29), (50, 8, 58, 8), (2, 46, 8, 47), (0, 46, 1, 47), (9, 51, 32, 52), (50, 13, 58, 13), (50, 18, 58, 18)]
ESCADA = [(52, 9, 56, 12), (52, 14, 56, 17), (52, 19, 56, 23)]
PONTE = [(41, 55, 44, 58)]
AGUA = [(0, 55, 63, 58)]
JARDINS = [(14, 22, 17, 23), (21, 22, 24, 23), (14, 25, 17, 27), (21, 25, 24, 27), (52, 33, 55, 34), (57, 33, 60, 34), (4, 45, 7, 45), (12, 46, 16, 49), (4, 49, 7, 50), (46, 34, 50, 35), (34, 35, 39, 36), (37, 28, 38, 31), (46, 28, 47, 31)]
PREDIOS = [dict(n=2, tipo='centro', nome='Centro Pokémon', x=47, y=40, w=6, h=4, portas=[(49, 44)]), dict(n=3, tipo='loja', nome='Loja', x=33, y=40, w=6, h=4, portas=[(34, 44)]),
           dict(n=4, tipo='palacio', nome='Palácio do Raio', x=47, y=47, w=7, h=4, portas=[(50, 51)]), dict(n=5, tipo='teatro', nome='Theatro Circo', x=33, y=47, w=7, h=4, portas=[(36, 51)]),
           dict(n=7, tipo='arcada', nome='Arcada', x=37, y=21, w=11, h=5, portas=[(42, 26)]), dict(n=8, tipo='torre', nome='Torre de Menagem', x=27, y=22, w=5, h=6, portas=[(29, 28)]),
           dict(n=10, tipo='se', nome='Sé de Braga', x=15, y=33, w=11, h=9, portas=[(20, 42)]), dict(n=12, tipo='estufa', nome='Ginásio de Braga (Planta)', x=14, y=13, w=11, h=6, portas=[(19, 19)]),
           dict(n=13, tipo='arco', nome='Arco da Porta Nova', x=7, y=36, w=6, h=2, portas=[(9, 38), (10, 38)], passa=[9, 10]),
           dict(n=15, tipo='casa', nome='Casa da Dona do jardim', x=4, y=25, w=4, h=5, portas=[(5, 30)]), dict(n=16, tipo='azul', nome='Casa de azulejo', x=9, y=25, w=4, h=5, portas=[(10, 30)]),
           dict(n=17, tipo='casa', nome='Casa da Avenida Central', x=56, y=25, w=4, h=5, portas=[(57, 30)]), dict(n=0, tipo='casa', nome='', x=18, y=46, w=4, h=5, portas=[(19, 51)]), dict(n=0, tipo='azul', nome=' ', x=23, y=46, w=4, h=5, portas=[(24, 51)]), dict(n=0, tipo='casa', nome='  ', x=28, y=46, w=4, h=5, portas=[(29, 51)]),
           dict(n=19, tipo='bomjesus', nome='Bom Jesus do Monte', x=50, y=2, w=9, h=6, portas=[(54, 8)])]
FUNICULAR = [(60, 6, 61, 27)]
MATA = [(0, 0, 11, 23), (12, 0, 49, 11), (26, 12, 49, 17), (26, 18, 35, 19), (50, 0, 59, 1), (62, 0, 63, 27), (46, 10, 49, 23), (0, 24, 1, 43), (0, 50, 1, 53), (56, 40, 63, 53), (0, 60, 37, 63), (48, 60, 63, 63), (46, 36, 55, 37), (60, 0, 61, 5), (56, 36, 63, 39)]
PONTOS = [(1, 'Avenida da Liberdade e ponte do rio Este', 42, 57), (6, 'Praça da República, com chafariz', 40, 29), (9, 'Rua do Souto', 24, 31), (11, 'Jardim de Santa Bárbara', 19, 25), (14, 'Campo das Hortas', 10, 48), (18, 'Escadório do Bom Jesus', 54, 17),
          (20, 'Elevador do Bom Jesus', 60, 24), (21, 'Saída leste: Rota 3 (abre com o 1.º crachá)', 62, 31), (22, 'Saída oeste, para Viana (mais tarde)', 1, 47), (23, 'Fonte do Ídolo, romana', 55, 48), (24, 'Três casas na rua do rio', 24, 48)]
CHAFARIZ = [(42, 29), (50, 11), (57, 11), (50, 16), (57, 16)]; PEDRA = [(54, 47, 55, 48)]
INICIO = (42, 63)
def grelha():
    g = [['erva'] * W for _ in range(H)]
    def ret(t, x0, y0, x1, y1, so=None):
        for y in range(max(0, y0), min(H, y1 + 1)):
            for x in range(max(0, x0), min(W, x1 + 1)):
                if so is None or g[y][x] in so: g[y][x] = t
    for r in MATA: ret('arvore', *r)
    for r in AGUA: ret('agua', *r)
    for r in CALCADA: ret('calcada', *r)
    for r in ESCADA: ret('escada', *r)
    for r in PONTE: ret('ponte', *r)
    for r in JARDINS: ret('jardim', *r, so=['erva', 'calcada'])
    for r in FUNICULAR: ret('carril', *r, so=['erva', 'arvore'])
    return g
