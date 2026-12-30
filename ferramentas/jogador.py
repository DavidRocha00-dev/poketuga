"""Joga sozinho: conhece as colisoes de Entre-os-Rios, da Rota 1 e de Guimaraes (lidas dos geradores) e anda por caminhos calculados.
    from jogador import Jogo;  j = Jogo(rom, estado);  j.ir(('rota', 24, 110));  j.foto('x.png');  j.guardar('y.dst')
Sitios: ('entre', x, y), ('rota', x, y), ('guim', x, y) em mosaicos da planta."""
import os, sys, struct, io, contextlib, time
os.environ['TZ'] = os.environ.get('HORA_TZ', 'Etc/GMT+12'); time.tzset()      # o dia e a noite seguem o relogio: mudar HORA_TZ
from collections import deque
os.environ.setdefault('SDL_VIDEODRIVER', 'dummy'); os.environ.setdefault('SDL_AUDIODRIVER', 'dummy')
from desmume.emulator import DeSmuME
from desmume.controls import Keys, keymask
sys.path[:0] = ['/home/claude/hg/portugal/mapa', '/home/claude/plantas', '/home/claude/hg/calcada']
_a = sys.argv; sys.argv = ['x', '--so-ver']
with contextlib.redirect_stdout(io.StringIO()): import guim_jogo as GJ
sys.argv = _a
K = dict(A=Keys.KEY_A, B=Keys.KEY_B, U=Keys.KEY_UP, D=Keys.KEY_DOWN, L=Keys.KEY_LEFT, R=Keys.KEY_RIGHT, S=Keys.KEY_START, X=Keys.KEY_X, Y=Keys.KEY_Y)
ORIGEM = {'entre': (672, 384), 'rota': (672, 256), 'guim': (672, 192)}
MUNDO = {}
for nome, P in (('entre', GJ.E.perm), ('rota', GJ.rtperm), ('guim', GJ.perm)):
    ox, oy = ORIGEM[nome]
    for y, l in enumerate(P):
        for x, v in enumerate(l): MUNDO[(ox + x, oy + y)] = v
GENTE = set()
def _gente():
    for k in (57,):
        ev = bytes(GJ.E.out); n = struct.unpack_from('<I', ev, 0)[0]; q = 4 + 20 * n; m = struct.unpack_from('<I', ev, q)[0]
        for i in range(m): GENTE.add(struct.unpack_from('<HH', ev, q + 4 + 32 * i + 24))
    for ev in (GJ.R1.eventos(GJ.ROTA_PLACAS)[30], bytes(GJ.out)):
        n = struct.unpack_from('<I', ev, 0)[0]; q = 4 + 20 * n; m = struct.unpack_from('<I', ev, q)[0]
        for i in range(m): GENTE.add(struct.unpack_from('<HH', ev, q + 4 + 32 * i + 24))
_gente()
def livre(q, erva=True): return MUNDO.get(q, 0x8000) in ((0, 2) if erva else (0,)) and q not in GENTE
class Jogo:
    def __init__(s, rom, estado=None, registo=True):
        s.e = DeSmuME(); s.e.open(rom); s.e.volume_set(0); s.a = None; s.reg = registo; s.n_comb = 0; s.barrado = set()
        if estado: s.e.savestate.load_file(estado); s.espera(40)
    def espera(s, n):
        for _ in range(n): s.e.cycle(False)
    def tecla(s, k, dura=10, depois=14): s.e.input.keypad_add_key(keymask(K[k])); s.espera(dura); s.e.input.keypad_rm_key(keymask(K[k])); s.espera(depois)
    def martela(s, k, n, cada=34):
        for _ in range(n): s.tecla(k, 6, cada - 6)
    def toca(s, x, y): s.e.input.touch_set_pos(x, y); s.espera(8); s.e.input.touch_release(); s.espera(30)
    def foto(s, f, inteira=False):
        os.makedirs(os.path.dirname(os.path.abspath(f)), exist_ok=True); i = s.e.screenshot(); (i if inteira else i.crop((0, 0, 256, 192))).convert('RGB').save(f)
    def guardar(s, f): s.e.savestate.save_file(f)
    def ram(s): return bytes(s.e.memory.unsigned[0x02200000:0x02400000])
    def pos(s): return struct.unpack('<II', bytes(s.e.memory.unsigned[s.a:s.a + 8]))
    def achar(s, xm=2000, ordem='UDLRDULR'):
        """encontra na memoria a posicao do jogador, a andar um passo."""
        def cand():
            r = s.ram(); c = {}
            for i in range(0, len(r) - 8, 4):
                x, y = struct.unpack_from('<II', r, i)
                if 0 <= x < xm and 0 <= y < xm and (x or y): c[i] = (x, y)
            return c
        for k in ordem:
            c0 = cand(); s.tecla(k); s.espera(10); c1 = cand(); d = dict(U=(0, -1), D=(0, 1), L=(-1, 0), R=(1, 0))[k]
            ok = [i for i, p in c0.items() if c1.get(i) == (p[0] + d[0], p[1] + d[1]) and 0x7d000 <= i <= 0x7e000]
            if ok: s.a = 0x02200000 + min(ok); return s.pos()
        return None
    def local(s):
        x, y = s.pos()
        for n, (ox, oy) in ORIGEM.items():
            h = {'entre': 32, 'rota': 128, 'guim': 64}[n]
            if oy <= y < oy + h: return (n, x - ox, y - oy)
        return ('?', x, y)
    def caminho(s, a, b, erva):
        ant = {a: None}; f = deque([a])
        while f:
            p = f.popleft()
            if p == b: break
            for dx, dy in ((0, -1), (0, 1), (-1, 0), (1, 0)):
                q = (p[0] + dx, p[1] + dy)
                if q not in ant and (livre(q, erva) or q == b): ant[q] = p; f.append(q)
        if b not in ant: return None
        c = b
        while ant[c] != a: c = ant[c]
        return c
    def ir(s, sitio, combate=None, max_parado=40):
        """anda ate ao sitio. Devolve True, ou False com o motivo no registo."""
        n, x, y = sitio; b = (ORIGEM[n][0] + x, ORIGEM[n][1] + y); parado = 0
        while True:
            a = s.pos()
            if a == b: return True
            c = s.caminho(a, b, False) or s.caminho(a, b, True)
            if c is None: s.diz('SEM CAMINHO', s.local(), sitio); return False
            k = {(0, -1): 'U', (0, 1): 'D', (-1, 0): 'L', (1, 0): 'R'}[(c[0] - a[0], c[1] - a[1])]
            s.tecla(k, 10, 8); s.espera(4)
            if s.pos() == a:
                parado += 1; s.espera(20)
                if parado == 3 and s.na_rua() and c not in s.barrado: s.barrado.add(c); GENTE.add(c)      # personagem que mudou de sitio: contorna-a
                if parado % 5 == 0: s.sair_de_combate()
                if parado >= max_parado: s.diz('PRESO', s.local(), 'a caminho de', sitio); return False
            else: parado = 0
    def sair_de_combate(s):
        if s.na_rua(): s.martela('B', 6, 30); return
        s.n_comb += 1; s.martela('B', 6, 30); s.toca(128, 175); s.espera(200); s.martela('B', 6, 30)
    def diz(s, *a):
        if s.reg: print(*a, flush=True)
    # --- acoes de alto nivel ---
    def falar(s, sitio, k, passos=6, foto=None, cada=60):
        """vai ao sitio, vira-se para k, fala; fotografa cada fala."""
        ok = s.ir(sitio); s.tecla(k, 4, 16); s.tecla('A', 6, 80)
        for i in range(passos):
            if foto: s.foto(f'{foto}_{i}.png')
            s.tecla('A', 6, cada)
        s.martela('B', 8, 34); return ok
    def livre_para_andar(s):
        a = s.pos()
        for k, v in (('L', 'R'), ('R', 'L'), ('U', 'D'), ('D', 'U')):
            s.tecla(k, 10, 14); s.espera(8)
            if s.pos() != a: s.tecla(v, 10, 14); s.espera(8); return True
        return False
    def na_rua(s):
        """ecra de baixo com o menu verde: nao ha combate."""
        for k in range(3):                        # tres vezes seguidas: num combate ha fundos verdes a passar
            if not s._verde(): return False
            s.espera(12)
        return True
    def _verde(s):
        i = s.e.screenshot().convert('RGB'); return all(abs(a - b) < 12 for p in ((10, 292), (80, 300), (150, 250)) for a, b in zip(i.getpixel(p), (24, 200, 112)))
    def vencer(s, foto=None, limite=60):
        """combate de treinador: ataca sempre com o primeiro ataque, pelo ecra tatil, ate voltar ao mapa."""
        for _ in range(40):                       # conversa ate o combate comecar
            if not s.na_rua(): break
            s.tecla('A', 6, 30)
        s.espera(300)
        for i in range(limite):
            if s.na_rua():
                s.espera(90)
                if s.na_rua(): s.martela('B', 6, 40); return i
            if foto and i in (1, 4): s.foto(f'{foto}_{i}.png', True)
            s.toca(128, 90); s.espera(30)
            if not s.na_rua(): s.toca(64, 50); s.martela('B', 5, 40)
        return -1
    def atravessar(s, k, n=24):
        """anda sempre para k dentro de um interior ate mudar de mapa."""
        for _ in range(n):
            p = s.pos(); s.tecla(k, 12, 12); s.espera(8)
            if abs(s.pos()[0] - p[0]) + abs(s.pos()[1] - p[1]) > 3: break
        s.espera(200)
