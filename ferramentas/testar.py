import sys, subprocess; sys.path.insert(0, '.')
from por_textura import *
import calcada
from PIL import Image
def construir(variante, saida, extra=None):
    rom = bytearray(open('/home/claude/hg/hg-engine/test.nds', 'rb').read())
    pos, n = localizar(rom, 2)
    por(rom, pos, 'road01', 'road01', calcada.textura(variante), calcada.PAL)
    if extra: extra(rom, pos)
    open(saida, 'wb').write(rom)
def jogar(rom, nome, cmds=('hold:D:130', 'wait:150')):
    subprocess.run(['python3', 'play.py', rom, '--load', 'casa.dst', '--shot', nome, *cmds], check=True, capture_output=True)
    return Image.open(nome + '.png')
if __name__ == '__main__':
    ims = []
    for v in 'AB':
        construir(v, f'/tmp/calc_{v}.nds'); ims.append(jogar(f'/tmp/calc_{v}.nds', f'depois_{v}'))
    s = Image.new('RGB', (2 * 522, 384))
    for i, im in enumerate(ims): s.paste(im.crop((0, 0, 256, 192)).resize((512, 384), Image.NEAREST), (i * 522, 0))
    s.save('depois_AB.png')
