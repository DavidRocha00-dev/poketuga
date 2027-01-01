"""Entre-os-Rios (antiga New Bark Town): calcada no chao + casas caiadas com telha + laboratorio de granito com telha.
uso: entre_os_rios.py rom_entrada rom_saida   (muda so cores e pixeis; nenhum ficheiro muda de tamanho)"""
import sys, struct
sys.path.insert(0, '/home/claude/hg/calcada'); sys.path.insert(0, '/home/claude/hg/portugal/mapa')
from nitro import narc_files, btx_tex0
from por_textura import bgr555
import aplicar, cores

BASE = '/home/claude/hg/hg-engine/base/root/a/'
def localizar(rom, narc, n):
    d = open(BASE + narc, 'rb').read(); s, e = narc_files(d)[n]; blob = d[s:e]
    iguais = [i for i, (a, b) in enumerate(narc_files(d)) if d[a:b] == blob]; pos = -1      # pacotes iguais (duas zonas com as mesmas pecas): cada um tem o seu lugar, pela ordem
    for _ in range(iguais.index(n) + 1): pos = rom.find(blob, pos + 1); assert pos >= 0, (narc, n)
    return pos
def paleta(rom, pos, nome, regra, n=16):
    """regra(i, cor) -> cor nova ou None."""
    t = btx_tex0(rom, pos); p = next((x for x in t.pal if x['name'] == nome), None); mud = 0
    if p is None: return 0                                              # cada zona so leva as texturas que usa
    a = t.pal_abs(p); cs = t.colors(p, n)
    for i, c in enumerate(cs):
        nv = regra(i, c)
        if nv and tuple(nv) != tuple(c): struct.pack_into('<H', rom, a + 2 * i, bgr555(nv)); mud += 1
    return mud

SOCO = {0: (128, 126, 118), 1: (152, 150, 140)}      # soco de granito das casas pequenas
CAL_A, CAL_B = cores.cal(.47, .75), cores.cal(.63, .94)
def predios(rom, pos):
    r = {}
    # casa do jogador: telhado azul -> telha; tabuas -> cal (as traves escuras ficam cor de granito)
    r['wk_hh_a'] = paleta(rom, pos, 'wk_hh_a_pl', lambda i, c: cores.telha(c) if 3 <= i <= 7 else CAL_A(c) if 8 <= i <= 13 else None)
    r['wk_hh_b'] = paleta(rom, pos, 'wk_hh_b_pl', lambda i, c: cores.telha(c) if 8 <= i <= 12 else None)
    # casas dos vizinhos: telhado verde-agua -> telha; paredes -> cal; a barra azul passa a soco de granito
    r['wak_h01_a'] = paleta(rom, pos, 'wak_h01_a_pl', lambda i, c: cores.telha(c) if 4 <= i <= 8 else CAL_B(c) if 10 <= i <= 13 else SOCO.get(i - 2))
    # laboratorio: telhado -> telha; paredes cinzentas ficam (granito)
    r['wk_labo_a'] = paleta(rom, pos, 'wk_labo_a_pl', lambda i, c: cores.telha(c) if i <= 4 else None)
    r['wk_labo_b'] = paleta(rom, pos, 'wk_labo_b_pl', lambda i, c: {3: (92, 100, 96), 4: (116, 124, 118), 5: (152, 160, 152)}.get(i))      # canos azuis -> zinco
    # porta azul das casas -> verde-garrafa
    r['wk_door2'] = paleta(rom, pos, 'wk_door2_pl', lambda i, c: cores.verde_porta(c) if i <= 3 else None)
    return r

def ponte_de_pedra(rom, pos2):
    """tabuas de madeira -> lajes de granito (texturas bridge_c e bridge_b; so 8 cores, porque as paletas vizinhas ficam logo a seguir)."""
    import pedra
    from por_textura import por
    por(rom, pos2, 'bridge_c', 'bridge_c_pl', pedra.lajes(32, 16, 8)); por(rom, pos2, 'bridge_b', 'bridge_b_pl', pedra.lajes(16, 8, 8))
    t = btx_tex0(rom, pos2)
    for nome in ('bridge_c_pl', 'bridge_b_pl'):
        p = next(x for x in t.pal if x['name'] == nome); a = t.pal_abs(p)
        for i, c in enumerate(pedra.PAL): struct.pack_into('<H', rom, a + 2 * i, bgr555(c))

def vinhas(rom, pos2):
    """socalcos de vinha na textura 'slope' (32x32, opaca, paleta propria de 16 cores)."""
    import vinha
    from por_textura import por
    por(rom, pos2, 'slope', 'slope_pl', vinha.textura(), vinha.PAL)

def granito_e_terra(rom, pos2):
    """Guimaraes: terra batida na textura do penhasco (cliff01gs) e granito nas duas texturas de parede (wall01_g = face, wall01_d = topo)."""
    import granito
    from por_textura import por
    por(rom, pos2, 'cliff01gs', 'cliff01', granito.terra(), granito.PAL_TERRA)
    por(rom, pos2, 'wall01_g', 'wall01_g', granito.lado(), granito.PAL_GRAN)
    por(rom, pos2, 'wall01_d', 'wall01_d', granito.topo(), granito.PAL_GRAN)

def telhas_e_pormenores(rom, pos2):
    """Formas novas: telha e janela (paleta partilhada) nas texturas egrass_ri e egrass_v, tijolo em egrass_ro, porta em egrass_u."""
    import telha, struct
    from por_textura import por, bgr555
    from nitro import btx_tex0
    for tex, pl, f in (('beach_sub', 'beach_sub_pl', telha.telha), ('pond_un', 'pond_un', telha.janela), ('r_climb', 'r_climb_pl', telha.oliva_letreiro), ('pond_edge', 'pond_edge', telha.porta)):
        por(rom, pos2, tex, pl, f(), None)
    t = btx_tex0(rom, pos2)
    for nome, cores in (('beach_sub_pl', telha.PAL_TJ), ('r_climb_pl', telha.PAL_OL), ('pond_edge', telha.PAL_PORTA)):
        a = t.pal_abs(next(p for p in t.pal if p['name'] == nome))
        for i, c in enumerate(cores): struct.pack_into('<H', rom, a + 2 * i, bgr555(c))

def remate_da_terra(rom, pos2):
    """a franja de terra vai para road01_sub (16x16, 4 cores), que a calcada deixou vazia."""
    import telha
    from por_textura import por
    por(rom, pos2, 'road01_sub', 'road01_sub_pl', telha.franja(), telha.PAL_FRANJA)

def casas_de_guimaraes(rom, pos):
    """casas que vieram de Cherrygrove: telhado cor-de-rosa -> telha de barro; tabuas -> cal; porta vermelha -> verde-garrafa."""
    CAL = cores.cal(.56, .9); r = {}
    TELHA = {0: (150, 62, 40), 1: (176, 78, 48), 2: (198, 96, 58), 3: (214, 116, 72), 13: (228, 140, 92), 5: (228, 140, 92)}      # rampa de telha de barro, do escuro para o claro
    r['yo_h01_a'] = paleta(rom, pos, 'yo_h01_a_pl', lambda i, c: TELHA[i] if i in (0, 1, 2, 3, 13) else CAL(c) if 9 <= i <= 12 else SOCO.get(i - 6))
    r['yo_h01_b'] = paleta(rom, pos, 'yo_h01_b_pl', lambda i, c: TELHA[i] if i in (0, 1, 2, 3, 5) else None)
    r['yo_door1'] = paleta(rom, pos, 'yo_door1_pl', lambda i, c: cores.verde_porta(c) if i in (0, 1, 2, 6) else None)
    return r

def aplicar_tudo(rom):
    pos2, _ = aplicar.localizar(rom, 2); aplicar.calcada_completa(rom, pos2); vinhas(rom, pos2); granito_e_terra(rom, pos2); telhas_e_pormenores(rom, pos2); remate_da_terra(rom, pos2)
    r = {}
    n = len(narc_files(open(BASE + '0/7/0', 'rb').read()))
    for pos7 in [localizar(rom, '0/7/0', k) for k in [0] + list(range(104, n))]: r = predios(rom, pos7); r.update(casas_de_guimaraes(rom, pos7))
    return r

if __name__ == '__main__':
    rom = bytearray(open(sys.argv[1], 'rb').read()); n0 = len(rom)
    print(aplicar_tudo(rom)); assert len(rom) == n0
    open(sys.argv[2], 'wb').write(rom)
