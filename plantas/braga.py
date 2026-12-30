"""Planta de Braga, 2.a versao: 96 x 96 mosaicos (9 blocos), celulas (18..20, 3..5), a norte da Rota 2. Fonte unica para o jogo.
O dono gostou da cidade mas pediu os edificios grandes maiores: monumentos a cerca de 1,5 vezes e casas com a largura da loja; os sitios mantem-se uns em relacao aos outros."""
W, H = 96, 96
CALCADA = [(73, 52, 76, 95), (6, 52, 95, 53), (58, 52, 84, 61),                                  # Avenida da Liberdade; Rua do Souto e Avenida Central; Praca da Republica
           (8, 70, 90, 72), (14, 81, 91, 82), (14, 54, 16, 82), (0, 76, 13, 77),                  # rua da Se e do Centro; rua do rio; Arco e Campo das Hortas; estrada de Viana
           (26, 31, 42, 32), (33, 33, 35, 51), (52, 51, 54, 51),                                  # largo do ginasio, passeio do Jardim de Santa Barbara, porta da Torre
           (81, 37, 85, 51), (77, 19, 90, 19),                                                    # alameda do Bom Jesus e terreiro da igreja
           (43, 57, 55, 66), (48, 54, 50, 56), (48, 67, 50, 69)]                                  # Largo do Paco
ESCADA = [(80, 20, 86, 24), (80, 26, 86, 30), (80, 32, 86, 36)]
PONTE = [(73, 86, 76, 89)]
AGUA = [(0, 86, 95, 89)]
JARDINS = [(26, 34, 31, 37), (37, 34, 42, 37), (26, 40, 31, 44), (37, 40, 42, 44), (24, 47, 31, 49), (37, 47, 44, 49),       # Santa Barbara
           (60, 55, 61, 59), (80, 55, 81, 59), (62, 63, 70, 64), (79, 63, 87, 64), (87, 55, 92, 57),                         # Praca e Avenida
           (78, 39, 79, 43), (87, 39, 88, 43),                                                                               # alameda do Bom Jesus
           (45, 59, 46, 64), (52, 59, 53, 64),                                                                               # Largo do Paco
           (4, 73, 11, 74), (4, 79, 11, 81), (19, 75, 21, 79), (49, 75, 56, 77),
           (21, 55, 29, 55), (33, 55, 41, 55)]                                             # Campo das Hortas e rua do rio
PREDIOS = [dict(n=2, tipo='centro', nome='Centro Pokémon', x=79, y=66, w=6, h=4, portas=[(81, 70)]), dict(n=3, tipo='loja', nome='Loja', x=64, y=66, w=6, h=4, portas=[(65, 70)]),
           dict(n=4, tipo='palacio', nome='Palácio do Raio', x=79, y=74, w=11, h=7, portas=[(84, 81)]), dict(n=5, tipo='teatro', nome='Theatro Circo', x=59, y=74, w=11, h=7, portas=[(64, 81)]),
           dict(n=7, tipo='arcada', nome='Arcada', x=61, y=44, w=17, h=8, portas=[(69, 52)]), dict(n=8, tipo='torre', nome='Torre de Menagem', x=50, y=42, w=7, h=9, portas=[(53, 51)]),
           dict(n=10, tipo='se', nome='Sé de Braga', x=24, y=57, w=15, h=13, portas=[(31, 70)]), dict(n=12, tipo='estufa', nome='Ginásio de Braga (Planta)', x=26, y=22, w=17, h=9, portas=[(34, 31)]),
           dict(n=13, tipo='arco', nome='Arco da Porta Nova', x=11, y=60, w=9, h=2, portas=[(14, 62), (15, 62), (16, 62)], passa=[14, 15, 16]),
           dict(n=15, tipo='casa', nome='Casa da Dona do jardim', x=8, y=47, w=5, h=5, portas=[(10, 52)]), dict(n=16, tipo='azul', nome='Casa de azulejo', x=15, y=47, w=5, h=5, portas=[(17, 52)]),
           dict(n=17, tipo='casa', nome='Casa da Avenida Central', x=87, y=47, w=5, h=5, portas=[(89, 52)]), dict(n=0, tipo='casa', nome='', x=24, y=76, w=5, h=5, portas=[(26, 81)]), dict(n=0, tipo='azul', nome=' ', x=32, y=76, w=5, h=5, portas=[(34, 81)]), dict(n=0, tipo='casa', nome='  ', x=40, y=76, w=5, h=5, portas=[(42, 81)]),
           dict(n=19, tipo='bomjesus', nome='Bom Jesus do Monte', x=77, y=10, w=13, h=9, portas=[(83, 19)])]
FUNICULAR = [(91, 17, 92, 39)]
MATA = [(0, 0, 23, 43), (24, 0, 75, 19), (44, 20, 75, 39), (66, 40, 75, 41), (76, 0, 93, 7), (94, 0, 95, 47), (0, 44, 5, 49), (0, 56, 7, 69), (0, 82, 1, 83), (92, 60, 95, 69), (94, 74, 95, 83), (0, 92, 71, 95), (78, 92, 95, 95),
        (6, 44, 23, 45), (20, 58, 23, 67), (58, 44, 59, 49), (46, 40, 47, 45), (46, 76, 47, 79), (58, 66, 61, 67), (88, 66, 91, 69)]
PONTOS = [(1, 'Avenida da Liberdade e ponte do rio Este', 74, 88), (6, 'Praça da República, com chafariz', 69, 58), (9, 'Rua do Souto', 45, 53), (11, 'Jardim de Santa Bárbara', 34, 41), (14, 'Campo das Hortas', 15, 76), (18, 'Escadório do Bom Jesus', 83, 28),
          (20, 'Elevador do Bom Jesus', 91, 33), (21, 'Saída leste: Rota 3 (abre com o 1.º crachá)', 94, 53), (22, 'Saída oeste, para Viana (mais tarde)', 1, 77), (23, 'Fonte do Ídolo, romana', 92, 78), (24, 'Três casas na rua do rio', 34, 78), (25, 'Largo do Paço, com fonte', 49, 61)]
CHAFARIZ = [(69, 56), (48, 61), (78, 22), (88, 22), (78, 28), (88, 28)]; PEDRA = [(91, 76, 92, 77)]
INICIO = (74, 95)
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
def verificar():
    """predios sem se pisarem nem em cima de ruas; cada porta da para a rua."""
    g = grelha(); dono = {}
    for q in PREDIOS:
        for y in range(q['y'], q['y'] + q['h']):
            for x in range(q['x'], q['x'] + q['w']):
                assert (x, y) not in dono, (q['nome'], dono[(x, y)], x, y); dono[(x, y)] = q['nome']
                assert g[y][x] in ('erva',) or q['tipo'] == 'arco', (q['nome'], g[y][x], x, y)
        for (x, y) in q['portas']: assert g[y][x] == 'calcada', ('porta sem rua', q['nome'], x, y)
if __name__ == '__main__':
    verificar(); g = grelha(); S = {'erva': '.', 'arvore': 'T', 'calcada': 'c', 'agua': '~', 'jardim': '*', 'escada': 'E', 'ponte': '=', 'carril': 'I'}; o = {}
    for q in PREDIOS:
        for y in range(q['y'], q['y'] + q['h']):
            for x in range(q['x'], q['x'] + q['w']): o[(x, y)] = '#'
    for (x, y) in CHAFARIZ: o[(x, y)] = o[(x + 1, y)] = o[(x, y + 1)] = o[(x + 1, y + 1)] = 'O'
    print('\n'.join('%2d %s' % (y, ''.join(o.get((x, y), S[g[y][x]]) for x in range(W))) for y in range(H)))
