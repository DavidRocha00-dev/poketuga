"""Converte a coroa gerada (sk/coroa7_src.jpg) numa peca pequena sk/coroa7.png: python3 coroa.py largura altura"""
import sys
sys.path.insert(0, '/home/claude/sprites')
from PIL import Image
from gen2sprite import convert
w, h = int(sys.argv[1]), int(sys.argv[2])
src = Image.open('sk/coroa7_src.jpg').convert('RGB')
# achatar na vertical para caber por cima da cabeca sem perder largura
k = float(sys.argv[3]) if len(sys.argv) > 3 else 0.68
src.resize((256, round(256 * k)), Image.LANCZOS).save('/tmp/coroa_sq.png')
im = convert('/tmp/coroa_sq.png', w, h, mode=True, ink=1.0, ncol=10)
im = im.crop(im.getbbox())
im.save('sk/coroa7.png')
print(im.size, len({p[:3] for p in im.getdata() if p[3]}))
