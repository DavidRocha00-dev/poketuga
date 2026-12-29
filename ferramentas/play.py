"""Joga um .nds sem janela, por comandos. uso: play.py rom [--load est] [--save est] --shot nome cmd...
cmds: A:30 (carrega A, espera 30 frames) | hold:U:32 | wait:120 | touch:x:y | mash:A:20:40 (20 vezes, de 40 em 40 frames) | shot:nome"""
import sys, os
os.environ.setdefault('SDL_VIDEODRIVER', 'dummy'); os.environ.setdefault('SDL_AUDIODRIVER', 'dummy')
from desmume.emulator import DeSmuME
from desmume.controls import Keys, keymask
K = dict(A=Keys.KEY_A, B=Keys.KEY_B, U=Keys.KEY_UP, D=Keys.KEY_DOWN, L=Keys.KEY_LEFT, R=Keys.KEY_RIGHT, S=Keys.KEY_START, X=Keys.KEY_X, Y=Keys.KEY_Y)
args = sys.argv[1:]
rom = args.pop(0)
load = save = imp = None
shot = 'out'
while args and args[0].startswith('--'):
    o = args.pop(0)
    if o == '--load': load = args.pop(0)
    elif o == '--save': save = args.pop(0)
    elif o == '--shot': shot = args.pop(0)
    elif o == '--importar': imp = args.pop(0)
emu = DeSmuME(); emu.open(rom); emu.volume_set(0)
if load: emu.savestate.load_file(load)
if imp: print('IMPORTAR', emu.backup.import_file(imp), flush=True); emu.reset()
def run(n):
    for _ in range(n): emu.cycle(False)
def press(k, hold=6, after=30):
    emu.input.keypad_add_key(keymask(K[k])); run(hold); emu.input.keypad_rm_key(keymask(K[k])); run(after)
import struct
POS = [0x0227d650]
def pos():
    b = bytes(emu.memory.unsigned[POS[0]:POS[0] + 8]); return struct.unpack('<II', b)
def achar(x0, x1, y0, y1):
    """procura na memoria o par (x, y) do jogador dentro de uma janela conhecida e confirma-o dando um passo; o endereco muda de versao para versao."""
    def cand():
        ram = bytes(emu.memory.unsigned[0x02200000:0x02400000]); c = {}
        for i in range(0, len(ram) - 8, 4):
            x, y = struct.unpack_from('<II', ram, i)
            if x0 - 2 <= x <= x1 + 2 and y0 - 2 <= y <= y1 + 2: c[0x02200000 + i] = (x, y)
        return c
    antes = cand(); assert antes, 'posicao do jogador nao encontrada'
    for k, (dx, dy) in (('D', (0, 1)), ('U', (0, -1)), ('L', (-1, 0)), ('R', (1, 0))):
        press(k, 10, 10); run(8); depois = cand()
        ok = [a for a, (x, y) in antes.items() if depois.get(a) == (x + dx, y + dy)]
        if ok:
            # o jogador e o primeiro a mexer; o companheiro vai um passo atras e fica onde o jogador estava
            POS[0] = min(ok); print('ACHAR', hex(POS[0]), pos(), len(ok), 'de', len(antes), 'candidatos', flush=True); return
        antes = depois
    raise SystemExit('posicao do jogador nao confirmada')
n = 0
for c in args:
    p = c.split(':')
    if p[0] == 'wait': run(int(p[1]))
    elif p[0] == 'hold': press(p[1], int(p[2]), 8)
    elif p[0] == 'touch':
        emu.input.touch_set_pos(int(p[1]), int(p[2])); run(8); emu.input.touch_release(); run(30)
    elif p[0] == 'mash':
        for _ in range(int(p[2])): press(p[1], 6, int(p[3]) - 6)
    elif p[0] == 'pos': print('POS', pos(), flush=True)
    elif p[0] == 'exportar': print('EXPORTAR', emu.backup.export_file(':'.join(p[1:])), flush=True)
    elif p[0] == 'achar': achar(*map(int, p[1:5]))
    elif p[0] == 'em': POS[0] = int(p[1], 16)
    elif p[0] == 'ir':                      # ir:X:Y[:xy|yx] em coordenadas do mundo; anda passo a passo e confirma na memoria
        tx, ty = int(p[1]), int(p[2]); ordem = p[3] if len(p) > 3 else 'xy'
        for eixo in ordem:
            parado = 0
            while parado < 14:
                x, y = pos(); d = (tx - x) if eixo == 'x' else (ty - y)
                if d == 0: break
                k = ('R' if d > 0 else 'L') if eixo == 'x' else ('D' if d > 0 else 'U')
                press(k, 10, 10); run(4)
                parado = parado + 1 if pos() == (x, y) else 0
                if parado: run(24)              # pode ser uma personagem a passar: espera e tenta outra vez
        print('IR', (tx, ty), '->', pos(), flush=True)
    elif p[0] == 'shot':
        emu.screenshot().save(f'{p[1]}.png')
    else: press(p[0], 6, int(p[1]) if len(p) > 1 else 30)
emu.screenshot().save(f'{shot}.png')
if save: emu.savestate.save_file(save)
