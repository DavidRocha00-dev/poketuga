"""Recolhe as provas de Guimaraes para a vistoria: joga a partir da gravacao e fotografa cada sitio. uso: evid_guim.py rom pasta"""
import sys, subprocess, os, shutil
rom, pasta = sys.argv[1:3]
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
# --- sul
entrar(7, 52, '01_centro', 'Centro Pokemon (13)')
cmd.append(ir(5, 54)); foto('02_braga', 'Saida para Braga: a calcada acaba na barreira; guarda e placa da Rota 2')
falar(3, 53, 'L', '03_guarda_braga', 'Falar com o guarda da saida de Braga (texto completo)')
ler(3, 53, 'U', '04_placa_rota2', 'Placa da Rota 2, lida de frente (de (3,53) virado a norte)')
cmd.extend([ir(2, 54), 'hold:L:40', 'pos', ir(2, 55), 'hold:L:40', 'pos']); foto('05_braga_fechada', 'Vedacao de Braga forcada por (2,54) e (2,55): ver POS no registo')
ler(12, 52, 'U', '06_muralha', 'Porta da vila no Toural (7): muralha com inscricao')
cmd.append(ir(15, 53)); foto('06b_porta_vila', 'Porta da vila vista do meio do Toural')
cmd.append(ir(11, 57)); foto('07_chafariz', 'Chafariz do Toural (15), visto de sul')
ler(11, 56, 'U', '07b_chafariz_txt', 'Ler o chafariz')
entrar(21, 52, '08_loja', 'Loja (14)')
cmd.append(ir(27, 54)); foto('09_penha', 'Caminho da Penha (18): barreira, guarda e placa')
falar(28, 53, 'R', '10_guarda_penha', 'Falar com o guarda da Penha (texto completo)')
ler(28, 53, 'U', '10b_placa_penha', 'Placa do Caminho da Penha')
cmd.extend([ir(29, 54), 'hold:R:40', 'pos', ir(29, 55), 'hold:R:40', 'pos']); foto('10c_penha_baixo', 'Vedacao da Penha forcada por (29,54) e (29,55): ver POS')
cmd.append(ir(23, 55)); foto('11_couros', 'Tanques de Couros (17), vistos do Toural')
falar(22, 55, 'D', '12_curtidor', 'Falar com o homem dos tanques (1.a vez)')
cmd.append('mash:A:10:70'); cmd.append('mash:B:14:60')
falar(22, 55, 'D', '12b_curtidor', 'Falar outra vez com o homem dos tanques')
cmd.extend([ir(21, 56), 'hold:D:30', 'pos']); foto('12c_tanque_fechado', 'Tentar entrar no tanque a partir de (21,56): ver POS')
ler(19, 58, 'U', '13_placa_couros', 'Placa dos Tanques de Couros')
cmd.append(ir(18, 58)); foto('13b_couros_sul', 'Tanques vistos de sudoeste')
entrar(7, 62, '14_casa_couros', 'Casa de Couros (16)')
ler(16, 61, 'R', '15_placa_cidade', 'Placa da cidade, junto a porta sul')
cmd.append(ir(16, 62)); foto('16_porta_sul', 'Porta sul: marcos de granito e lancil')
cmd.append(ir(16, 65)); foto('17_rota1', 'Costura com a Rota 1: duas linhas dentro da Rota 1')
cmd.append(ir(16, 72)); foto('18_rota1_b', 'Rota 1, mais abaixo: caminho de terra com remate')
cmd.append(ir(16, 60))
# --- centro
cmd.extend([ir(16, 53), ir(16, 47)]); foto('19_rua', 'Rua de Santa Maria, entre a porta da vila e as pracas')
cmd.append(ir(8, 43)); foto('20_santiago', 'Praca de Santiago (10)')
cmd.append(ir(4, 42)); foto('20a_santiago_oeste', 'Praca de Santiago: lado oeste (rebordo e faixa de erva)')
falar(6, 42, 'U', '20b_gente_santiago', 'Falar com a pessoa da Praca de Santiago (texto completo)')
entrar(5, 39, '21_casa_troca', 'Casa da troca (11)')
entrar(10, 39, '22_casa_quinas', 'Casa do velho das quinas (12)')
cmd.extend([ir(16, 43), ir(21, 43)]); foto('23_oliveira', 'Largo da Oliveira (9): igreja, oliveira e padrao')
ler(19, 42, 'U', '24_oliveira_txt', 'Ler a oliveira')
falar(22, 44, 'U', '24b_gente_oliveira', 'Falar com a pessoa do Largo da Oliveira (texto completo)')
ler(24, 39, 'U', '25_igreja_txt', 'Porta da Igreja da Oliveira (8)')
ler(25, 44, 'U', '26_padrao_txt', 'Ler o Padrao do Salado')
cmd.append(ir(27, 43)); foto('26b_oliveira_leste', 'Largo da Oliveira: lado leste (rebordo e faixa de erva)')
# --- norte
cmd.extend([ir(16, 43), ir(16, 35)]); foto('27_r35', 'Rua a norte das pracas: quintais com vinha atras das casas')
cmd.extend([ir(16, 31)]); foto('28_porta_norte', 'Porta da muralha norte, vista de sul')
cmd.extend([ir(16, 29), 'hold:L:30', 'pos']); foto('28b_muralha_norte', 'Atras da muralha norte (tentou ir para oeste: ver POS)')
cmd.append(ir(16, 27)); foto('29_r27', 'Acima da muralha norte')
cmd.extend([ir(24, 27), ir(24, 26)]); foto('30_paco', 'Paco dos Duques (6)')
ler(24, 26, 'U', '31_paco_txt', 'Porta do Paco')
ler(24, 26, 'R', '32_paco_placa', 'Placa do Paco')
cmd.append(ir(13, 24)); foto('32b_vinha', 'Vinha entre a capela e a muralha, e caminho da capela')
cmd.extend([ir(12, 22), ir(12, 21)]); foto('33_estatua', 'Estatua do rei fundador (5)')
ler(12, 21, 'U', '34_estatua_txt', 'Ler a estatua')
cmd.append(ir(13, 21)); foto('34b_estatua_lado', 'Estatua vista de lado (sem o jogador a frente)')
cmd.append(ir(7, 23)); foto('35_capela', 'Capela de Sao Miguel (4)')
ler(5, 23, 'U', '36_capela_txt', 'Porta da capela')
cmd.extend([ir(15, 22), ir(15, 19)]); foto('36b_castelo_longe', 'Castelo visto do largo da estatua (linha 19)')
for r in (20, 18, 17, 16, 15): cmd.append(ir(15, r)); foto(f'36c_portao_l{r}', f'Portao do castelo visto da linha {r}')
cmd.extend([ir(15, 16), ir(9, 16)]); foto('37_castelo_o', 'Castelo (1): lado oeste, Terreiro da Ordem (2) e placa')
ler(8, 16, 'U', '38_castelo_placa', 'Placa do castelo')
cmd.append(ir(15, 14)); foto('39_castelo', 'Castelo: portao')
ler(15, 14, 'U', '40_portao_txt', 'Portao do castelo')
cmd.append(ir(8, 10)); foto('40b_castelo_flanco_o', 'Flanco oeste do castelo (linha 10)')
cmd.append(ir(22, 16)); foto('41_castelo_e', 'Castelo: lado leste e Campo de Sao Mamede (3)')
ler(23, 17, 'U', '41b_campo_placa', 'Placa do Campo de Sao Mamede')
cmd.append(ir(23, 9)); foto('41c_castelo_flanco_e', 'Flanco leste do castelo (linha 9)')
cmd.extend([ir(26, 14)]); foto('42_erva', 'Dentro da erva alta do Campo de Sao Mamede')
cmd.extend(['hold:U:50', 'hold:D:50', 'hold:U:50', 'hold:D:50', 'hold:U:50', 'wait:400']); foto('43_combate', 'Depois de andar na erva alta (combate selvagem)')
cmd = [p for c in cmd if c for p in c.split()]
os.makedirs(pasta, exist_ok=True)
shutil.copy(rom, '/tmp/sv/t_guim.nds')
if os.path.exists('/root/.config/desmume/t_guim.dsv'): os.remove('/root/.config/desmume/t_guim.dsv')
env = dict(os.environ, TZ='Etc/GMT+12')
r = subprocess.run(['python3', 'play.py', '/tmp/sv/t_guim.nds', '--importar', '/tmp/sv/guim.sav', '--shot', pasta + '/fim', 'wait:900', 'mash:A:6:60', 'mash:A:8:60', 'wait:300', 'achar:676:684:338:344'] + cmd, env=env, capture_output=True, text=True)
reg = [l for l in r.stdout.split('\n') if l.startswith(('IR', 'ACHAR', 'POS'))]
open(pasta + '/registo.txt', 'w').write('\n'.join(reg) + '\n'); print('\n'.join(reg)); print(r.stderr[-600:])
import json; json.dump(P, open(pasta + '/fotos.json', 'w'), ensure_ascii=False)
