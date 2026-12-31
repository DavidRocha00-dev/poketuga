"""Planta de Vila Real, proposta. 64 x 64 mosaicos, celulas (24..25, 3..4), a leste da Rota 3: entra em (0,44-45). Fonte unica para a folha e para o jogo.
Duas alturas: a cidade e Mateus em cima (0), a margem do Corgo e do Cabril em baixo (-1). So se muda de altura nas escadas."""
W, H = 64, 64
CALCADA = [(0, 44, 33, 45),                                              # largo da Camara, da portaria ate ao cimo da Vila Velha
           (10, 11, 11, 34), (15, 11, 16, 34), (10, 33, 21, 34), (20, 33, 21, 44), (10, 9, 32, 10),       # Avenida Carvalho Araujo
           (2, 16, 9, 17), (2, 24, 9, 25), (1, 32, 9, 33),               # ruas a poente
           (24, 11, 25, 20), (31, 11, 32, 32), (17, 18, 32, 20), (33, 14, 36, 15), (17, 31, 39, 32), (33, 22, 39, 23),        # Rua Central, Rua Direita, largo da Capela Nova, Ferreiros
           (22, 35, 32, 37), (25, 33, 29, 34),                                             # largo do Pelourinho
           (18, 46, 19, 55), (10, 54, 31, 55),                           # Vila Velha
           (50, 11, 62, 12), (50, 13, 51, 23), (61, 13, 62, 23), (50, 20, 62, 23)]
ASFALTO = [(50, 24, 63, 25)]
TERRA = [(55, 26, 56, 52)]
PASSADICO = [(39, 36, 40, 60), (18, 59, 40, 60)]
PONTE = [(40, 22, 49, 23)]
AGUA = [(42, 0, 47, 63), (0, 61, 47, 63)]
LAGO = [(52, 14, 60, 18)]
QUEDA = [(42, 12, 47, 14)]
PENHASCO = [(40, 0, 41, 32), (36, 33, 41, 35), (36, 36, 37, 58), (0, 56, 37, 58), (48, 0, 49, 63)]
ESCADA = [(38, 33, 39, 35), (18, 56, 19, 58)]
JARDINS = [(17, 11, 23, 12), (22, 34, 24, 34), (30, 34, 32, 34), (29, 40, 32, 42), (12, 11, 14, 32), (7, 35, 19, 35), (52, 27, 53, 30), (58, 27, 59, 30), (52, 33, 53, 36), (58, 33, 59, 36)]
SEBE = [(54, 38, 54, 43), (57, 38, 57, 43), (51, 26, 51, 37), (60, 26, 60, 37)]
VINHA = [(51, 46, 54, 46), (51, 48, 54, 48), (51, 50, 54, 50), (57, 46, 61, 46), (57, 48, 61, 48), (57, 50, 61, 50)]
ALTA = [(38, 37, 38, 43), (41, 40, 41, 47), (38, 48, 38, 55), (22, 59, 27, 60), (32, 59, 36, 60), (59, 53, 62, 54), (51, 53, 54, 54)]
MATA = [(0, 0, 9, 11), (0, 46, 7, 55), (0, 59, 13, 60), (63, 0, 63, 23), (50, 0, 63, 1), (62, 26, 63, 63), (50, 56, 63, 63), (32, 0, 39, 7), (28, 48, 35, 51), (34, 36, 35, 47)]
PREDIOS = [dict(n=1, tipo='centro', nome='Centro Pokémon', x=0, y=40, w=6, h=4, portas=[(2, 44)]), dict(n=2, tipo='camara', nome='Câmara Municipal', x=7, y=37, w=13, h=7, portas=[(13, 44)]),
           dict(n=3, tipo='solar', nome='Casa de Diogo Cão', x=23, y=39, w=5, h=5, portas=[(25, 44)]),
           dict(n=5, tipo='se', nome='Sé, antigo convento de São Domingos', x=19, y=22, w=11, h=9, portas=[(24, 31)]), dict(n=6, tipo='solar', nome='Casa dos Marqueses', x=1, y=27, w=7, h=5, portas=[(4, 32)]),
           dict(n=0, tipo='casa', nome='casa', x=2, y=19, w=5, h=5, portas=[(4, 24)]), dict(n=7, tipo='loja', nome='Loja', x=2, y=12, w=6, h=4, portas=[(3, 16)]),
           dict(n=8, tipo='capela', nome='Capela Nova', x=26, y=11, w=5, h=7, portas=[(28, 18)]), dict(n=9, tipo='igreja', nome='Igreja de São Pedro', x=18, y=2, w=7, h=7, portas=[(21, 9)]),
           dict(n=10, tipo='casa', nome='Confeitaria, com os doces da terra', x=26, y=4, w=5, h=5, portas=[(28, 9)]), dict(n=11, tipo='passagem', nome='Casa de passagem para a Rota 4', x=11, y=0, w=6, h=9, portas=[(13, 9), (13, -1)]),
           dict(n=12, tipo='casa', nome='Oleiro do barro negro de Bisalhães', x=33, y=17, w=5, h=5, portas=[(35, 22)]), dict(n=0, tipo='casa', nome='Ferreiros', x=33, y=26, w=5, h=5, portas=[(35, 31)]),
           dict(n=0, tipo='azul', nome='Direita', x=18, y=13, w=5, h=5, portas=[(20, 18)]), dict(n=0, tipo='azul', nome='azul', x=33, y=9, w=5, h=5, portas=[(35, 14)]), dict(n=16, tipo='igreja', nome='Igreja de São Dinis', x=22, y=48, w=5, h=6, portas=[(24, 54)]),
           dict(n=17, tipo='museu', nome='Museu da Vila Velha', x=10, y=48, w=7, h=6, portas=[(13, 54)]), dict(n=20, tipo='mateus', nome='Palácio de Mateus: entra-se', x=50, y=3, w=13, h=8, portas=[(56, 11)])]
ESTATUA = [(13, 14)]
PELOURINHO = [(27, 36)]
MUROS = [(8, 47, 16, 47), (21, 47, 27, 47)]
ITENS = [(34, 53), (14, 59), (41, 37), (61, 44)]
PONTOS = [(4, 'Avenida Carvalho Araújo, com jardim e estátua', 13, 22), (25, 'Largo do Pelourinho', 30, 36), (13, 'Bairro dos Ferreiros', 34, 24), (14, 'Ponte sobre o Corgo, com a queda de água à vista', 44, 23), (15, 'Vila Velha: muralha antiga', 19, 47),
          (18, 'Miradouro das escarpas', 30, 54), (19, 'Passadiços do Corgo: erva alta, pesca e 2 treinadores', 40, 45), (21, 'Lago de Mateus', 56, 17), (22, 'Meta do circuito de automóveis', 58, 25), (23, 'Jardins e túnel de cedros', 56, 34), (24, 'Vinha de Mateus', 59, 48)]
INICIO = (0, 44)
def altura(x, y):
    if x >= 50: return 0
    if 40 <= x <= 49 and 22 <= y <= 23: return 0
    if (x <= 39 and y <= 32) or (x <= 35 and y <= 55): return 0
    return -1 if (38 <= x <= 47 and y >= 36) or (x <= 47 and y >= 59) or 42 <= x <= 47 else None
def grelha():
    g = [['erva'] * W for _ in range(H)]
    def ret(t, x0, y0, x1, y1, so=None):
        for y in range(max(0, y0), min(H, y1 + 1)):
            for x in range(max(0, x0), min(W, x1 + 1)):
                if so is None or g[y][x] in so: g[y][x] = t
    for t, L in (('arvore', MATA), ('penhasco', PENHASCO), ('agua', AGUA + LAGO), ('queda', QUEDA), ('calcada', CALCADA), ('asfalto', ASFALTO), ('terra', TERRA), ('passadico', PASSADICO), ('escada', ESCADA), ('ponte', PONTE)):
        for r in L: ret(t, *r)
    for t, L in (('jardim', JARDINS), ('sebe', SEBE), ('vinha', VINHA), ('alta', ALTA)):
        for r in L: ret(t, *r, so=['erva'])
    return g
