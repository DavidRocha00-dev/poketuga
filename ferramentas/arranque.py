"""Do arranque ate a Rota 1, no melonDS, guiado pelo mapa. uso: arranque.py rom pasta_estados pasta_fotos
Estados: lab.st (dentro do laboratorio, com inicial), fora.st (cena da Lyra feita), pokegear.st, pronto.st (numero do professor), rota.st (cena da Rota 1 feita)."""
import sys, glob, shutil
from jogador import *
rom, E, V = sys.argv[1:4]; E += '/'; V += '/'; shutil.rmtree(V, ignore_errors=True); os.makedirs(E, exist_ok=True)
for f in glob.glob('/home/claude/melon_sys/*.sav'): os.remove(f)
j = Jogo(rom); D = lambda *a: print('>', *a, flush=True)
def filme(nome, n, passo, a=False):
    for i in range(n):
        j.espera(passo); j.foto(f'{V}{nome}_{i:02d}.png')
        if a and i % 2: j.tecla('A', 4, 4)
def parar(n=12): j.martela('B', n, 34); j.espera(60)
j.comandos('wait:900 mash:A:13:30 wait:150 touch:130:152 wait:60 mash:A:40:30 mash:A:120:30 wait:60 hold:L:52 wait:20 hold:U:30 wait:90 mash:A:25:30 mash:A:25:30 hold:L:40 wait:120 mash:A:30:30 mash:A:30:30 mash:A:20:30')
j.tecla('D', 130, 2); filme('a_casa', 24, 22); filme('a_casa2', 40, 14, True); parar(); D('rua', j.achar(ordem='DLR'), j.local())
D('lab', j.ir(('entre', 36, 21))); j.comandos('hold:U:30 wait:220 hold:U:200 wait:60 mash:A:45:30 mash:A:45:30 mash:A:30:30 hold:R:72 wait:10 hold:U:40 wait:10 A:200 A:120 A:120 hold:L:20 wait:10 hold:U:12 wait:10 A:240 A:150 A:150 wait:60'); j.foto(V + 'b_escolha.png', True)
j.comandos('touch:128:100 wait:120 A:150 mash:B:20:30 mash:B:40:30 mash:B:40:30 wait:60'); j.foto(V + 'b_com_inicial.png'); j.guardar(E + 'lab.st')
j.comandos('hold:D:200 wait:30'); j.martela('B', 45, 30); j.tecla('D', 120, 2); filme('c_lab', 30, 14); filme('c_lab2', 40, 14, True); parar(20)
D('fora', j.achar(ordem='LRUD'), j.local()); j.guardar(E + 'fora.st')
D('guarda', j.ir(('entre', 27, 2))); j.tecla('L'); filme('d_guarda', 14, 20, True); parar(16); D('empurrado', j.local())
D('casa', j.ir(('entre', 15, 9))); j.tecla('U', 40, 300)
def ate(x, y):
    for _ in range(40):
        a, b = j.pos()
        if (a, b) == (x, y): return True
        j.tecla('U' if b > y else 'D' if b < y else 'R' if a < x else 'L'); j.espera(6)
ate(j.pos()[0], 6); ate(6, 6); j.tecla('D', 4, 20); j.tecla('A', 6, 100); j.foto(V + 'e_mae.png'); j.martela('A', 90, 34); j.martela('B', 30, 34); j.foto(V + 'e_pokegear.png', True)
ate(5, 6) or None; ate(5, 9); ate(3, 9); j.tecla('D', 40, 300); j.tecla('D'); D('rua', j.achar(ordem='DLR'), j.local()); j.guardar(E + 'pokegear.st')
D('gatilho', j.ir(('entre', 27, 2))); j.tecla('L'); filme('f_prof', 24, 24, True); parar(20); D(j.local()); j.guardar(E + 'pronto.st')
D('passagem', j.ir(('rota', 24, 127))); j.foto(V + 'g_porta.png'); j.tecla('U', 40, 350); j.atravessar('U'); D('norte', j.local())
D('rio', j.ir(('rota', 24, 110))); j.tecla('U', 12, 2); filme('h_lyra', 30, 14); j.martela('A', 8, 40)
for i in range(60):
    j.martela('A', 5, 34)
    if j._verde() and i > 8: break
j.foto(V + 'h_fim.png'); parar(20); j.espera(200); D('rota', j.achar(ordem='LRUD'), j.local()); j.guardar(E + 'rota.st')
