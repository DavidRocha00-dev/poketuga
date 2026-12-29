"""Recolhe as provas de Guimaraes para a vistoria: joga a partir da gravacao e fotografa cada sitio. uso: evid_guim.py rom pasta"""
import sys, subprocess, os, shutil
rom, pasta, grav = sys.argv[1:4]
GX, GY = 672, 288
sys.path.insert(0, '/home/claude/hg/portugal/mapa'); sys.path.insert(0, '/home/claude/plantas')
import io, contextlib
from collections import deque
with contextlib.redirect_stdout(io.StringIO()): import guim_jogo as J
PERM = [list(r) for r in J.perm] + [list(r) for r in J.rperm]          # linhas 0-63 = Guimaraes, 64-95 = Rota 1
GENTE = {(2, 53), (29, 53), (22, 56), (6, 41), (22, 43)}
livre = lambda x, y: 0 <= x < 32 and 0 <= y < 96 and PERM[y][x] in (0, 2) and (x, y) not in GENTE
cur = [None]
def caminho(a, b):
    ant = {a: None}; f = deque([a])
    while f:
        p = f.popleft()
        if p == b: break
        for dx, dy in ((0, -1), (0, 1), (-1, 0), (1, 0)):
            q = (p[0] + dx, p[1] + dy)
            if q not in ant and livre(*q): ant[q] = p; f.append(q)
    assert b in ant, ('sem caminho', a, b)
    c = [b]
    while ant[c[-1]] is not None: c.append(ant[c[-1]])
    c.reverse(); cantos = []
    for i in range(1, len(c)):
        if i == len(c) - 1 or (c[i][0] - c[i - 1][0], c[i][1] - c[i - 1][1]) != (c[i + 1][0] - c[i][0], c[i + 1][1] - c[i][1]): cantos.append(c[i])
    return cantos
def ir(x, y, o='xy'):
    if cur[0] is None: cur[0] = (x, y); return f'ir:{GX + x}:{GY + y}:yx'
    cs = caminho(cur[0], (x, y)); cur[0] = (x, y)
    return ' '.join(f'ir:{GX + a}:{GY + b}:xy' for a, b in cs) or None
P = []          # (nome, legenda)
cmd = []
def foto(nome, leg): P.append((nome, leg)); cmd.append(f'shot:{pasta}/{nome}')
def ler(x, y, d, nome, leg, o='yx', espera=260):
    cmd.extend([ir(x, y, o), f'hold:{d}:6', 'wait:20', f'A:{espera}']); foto(nome, leg); cmd.append('mash:B:6:40')
def falar(x, y, d, nome, leg): ler(x, y, d, nome, leg, espera=380)
def entrar(x, y, nome, leg):
    cmd.extend([ir(x, y), 'hold:U:40', 'wait:220']); foto(nome + '_dentro', leg + ': por dentro'); cmd.extend(['hold:D:70', 'wait:220', 'pos']); foto(nome + '_fora', leg + ': de volta a rua')

# perder um combate depois de curar no Centro de Guimaraes: onde se acorda?
cmd.extend([ir(7, 52), 'hold:U:40', 'wait:220', 'hold:U:120', 'wait:30']); foto('w1_balcao', 'Dentro do Centro, ao balcao')
cmd.extend(['mash:A:14:90', 'wait:200']); foto('w2_curado', 'Depois de curar os Pokemon no Centro de Guimaraes')
cmd.extend(['mash:B:6:60', 'hold:D:200', 'wait:220', 'pos'])
cmd.append(ir(26, 14)); cmd.extend(['hold:U:50', 'hold:D:50', 'hold:U:50', 'hold:D:50', 'hold:U:50', 'hold:D:50', 'wait:400']); foto('w3_combate', 'Combate selvagem no Campo de Sao Mamede')
cmd.extend(['mash:B:5:90'])
for k in range(8):
    for t in range(10): cmd.extend(['touch:200:90', 'wait:45', 'touch:192:44', 'wait:45', 'mash:B:8:60'])
    foto(f'w4_{k}', f'Combate a decorrer: {10 * (k + 1)} turnos a usar o ataque que nao faz dano')
cmd.extend(['wait:300', 'pos']); foto('w5_depois', 'Depois de perder o combate')
cmd.extend(['mash:B:12:90', 'wait:120', 'pos']); foto('w6_centro', 'Onde o jogador acorda')
cmd.extend(['hold:D:200', 'wait:220', 'pos']); foto('w7_rua', 'A sair para a rua depois de acordar')
cmd = [p for c in cmd if c for p in c.split()]
os.makedirs(pasta, exist_ok=True)
shutil.copy(rom, '/tmp/sv/w_guim.nds')
if os.path.exists('/root/.config/desmume/w_guim.dsv'): os.remove('/root/.config/desmume/w_guim.dsv')
env = dict(os.environ, TZ='Etc/GMT+8')
r = subprocess.run(['python3', 'play.py', '/tmp/sv/w_guim.nds', '--importar', grav, '--shot', pasta + '/w_fim', 'wait:900', 'mash:A:6:60', 'mash:A:8:60', 'wait:300', 'achar:676:684:338:344'] + cmd, env=env, capture_output=True, text=True)
reg = [l for l in r.stdout.split('\n') if l.startswith(('IR', 'ACHAR', 'POS'))]
open(pasta + '/registo_perder.txt', 'w').write('\n'.join(reg) + '\n'); print('\n'.join(reg)); print(r.stderr[-500:])
import json; json.dump(P, open(pasta + '/fotos_perder.json', 'w'), ensure_ascii=False)
