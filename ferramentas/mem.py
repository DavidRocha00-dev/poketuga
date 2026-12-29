"""Guarda num ficheiro a memoria principal do jogo a partir de um estado gravado. uso: mem.py rom estado saida.bin"""
import sys, os
os.environ.setdefault('SDL_VIDEODRIVER', 'dummy'); os.environ.setdefault('SDL_AUDIODRIVER', 'dummy')
from desmume.emulator import DeSmuME
emu = DeSmuME(); emu.open(sys.argv[1]); emu.volume_set(0); emu.savestate.load_file(sys.argv[2])
for _ in range(4): emu.cycle(False)
open(sys.argv[3], 'wb').write(bytes(emu.memory.unsigned[0x02000000:0x02400000]))
