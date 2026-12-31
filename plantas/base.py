"""Grelha comum das plantas: cada planta da as listas de retangulos e a ordem e sempre a mesma."""
def fazer(P, fundo='erva'):
    W, H = P['W'], P['H']; g = [[fundo] * W for _ in range(H)]; L = lambda n: P.get(n, [])
    def ret(t, x0, y0, x1, y1, so=None):
        for y in range(max(0, y0), min(H, y1 + 1)):
            for x in range(max(0, x0), min(W, x1 + 1)):
                if so is None or g[y][x] in so: g[y][x] = t
    if fundo == 'arvore':
        for (x0, y0, x1, y1) in L('CAM') + L('LARGO'): ret('erva', x0 - 2, y0 - 2, x1 + 2, y1 + 2)
    for t, n in (('erva', 'CLAREIRAS'), ('arvore', 'MATA'), ('penhasco', 'PENHASCO'), ('agua', 'AGUA'), ('queda', 'QUEDA'), ('areia', 'AREIA'), ('salina', 'SALINA'), ('carril', 'CARRIL'), ('terra', 'CAM'), ('terra', 'LARGO'), ('calcada', 'CALCADA'), ('passadico', 'PASSADICO'), ('escada', 'ESCADA'), ('ponte', 'PONTE')):
        for r in L(n): ret(t, *r)
    for t, n in (('jardim', 'JARDINS'), ('vinha', 'VINHA'), ('sebe', 'SEBE'), ('alta', 'ALTA')):
        for r in L(n): ret(t, *r, so=['erva', 'terra'] if t == 'alta' else ['erva'])
    return g
