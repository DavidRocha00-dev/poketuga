"""Percorre a Rota 1 nova desde a saida norte de Entre-os-Rios ate Guimaraes, pelo caminho calculado nas colisoes. uso: rota_teste.py rom estado pasta"""
import sys, subprocess, os, io, contextlib
from collections import deque
rom, estado, pasta = sys.argv[1:4]
sys.path.insert(0, '/home/claude/hg/portugal/mapa'); sys.path.insert(0, '/home/claude/plantas')
with contextlib.redirect_stdout(io.StringIO()): import guim_jogo as J
X0, Y0 = 21 * 32, 8 * 32
P = J.rtperm; livre = lambda x, y: 0 <= x < 64 and 0 <= y < 128 and P[y][x] in (0, 2)
a, b = (24, 127), (15, 0); ant = {a: None}; f = deque([a])
while f:
    p = f.popleft()
    if p == b: break
    for dx, dy in ((0, -1), (0, 1), (-1, 0), (1, 0)):
        q = (p[0] + dx, p[1] + dy)
        if q not in ant and livre(*q): ant[q] = p; f.append(q)
assert b in ant, 'sem caminho na rota'
c = [b]
while ant[c[-1]] is not None: c.append(ant[c[-1]])
c.reverse(); cantos = [c[i] for i in range(1, len(c)) if i == len(c) - 1 or (c[i][0] - c[i - 1][0], c[i][1] - c[i - 1][1]) != (c[i + 1][0] - c[i][0], c[i + 1][1] - c[i][1])]
print('passos', len(c) - 1, 'cantos', len(cantos))
os.makedirs(pasta, exist_ok=True); cmd = ['wait:30', 'mash:A:40:40', 'wait:300', 'mash:B:30:30', 'wait:100', f'achar:{X0 + 22}:{X0 + 30}:{Y0 + 126}:{Y0 + 134}', f'ir:{X0 + 24}:{Y0 + 128}:xy']
for k, (x, y) in enumerate(cantos):
    cmd.append(f'ir:{X0 + x}:{Y0 + y}:xy'); cmd.append(f'shot:{pasta}/r{k:02d}')
cmd += [f'ir:{X0 + 15}:{Y0 - 4}:xy', f'shot:{pasta}/guim', 'pos']
r = subprocess.run(['python3', 'play.py', rom, '--load', estado, '--save', pasta + '/fim.dst', '--shot', pasta + '/fim'] + cmd, env=dict(os.environ, TZ='Etc/GMT+12'), capture_output=True, text=True)
print('\n'.join(l for l in r.stdout.split('\n') if l.startswith(('IR', 'ACHAR', 'POS')))); print(r.stderr[-300:])
