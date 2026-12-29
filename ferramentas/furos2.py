import json, sys, numpy as np
from PIL import Image
from scipy import ndimage
src=sys.argv[1]+'/'
fot=json.load(open(src+'fotos.json'))
def A(n): return np.array(Image.open(src+n+'.png').convert('RGB'))[:192].astype(int)
TP=[(88,104,56),(120,160,40),(96,120,48),(80,88,64),(104,136,40),(128,176,48),(72,64,56),(72,80,56),(144,192,56),(72,72,56),(72,96,32),(96,128,40)]
GRs=[(112,216,168),(112,208,168)]
def inpal(a,P):
    m=np.zeros(a.shape[:2],bool)
    for c in P: m|=(a==np.array(c)).all(-1)
    return m
tot=0;big=0
for n,_ in fot:
    if n.endswith('_dentro') or n.startswith(('43','w2','w3','w6','47','48','49','50','44')): continue
    try: a=A(n)
    except Exception as e: continue
    g=inpal(a,GRs); tr=inpal(a,TP)
    lab,k=ndimage.label(g); out=[]
    for i in range(1,k+1):
        m=(lab==i); sz=int(m.sum())
        if sz>150: continue
        ys,xs=np.nonzero(m)
        if ys.min()<2 or ys.max()>189 or xs.min()<2 or xs.max()>253: continue
        ring=ndimage.binary_dilation(m,iterations=3)&~m
        fr=tr[ring].mean()
        if fr>0.7: out.append((int(xs.mean()),int(ys.mean()),sz))
    tot+=len(out); big+=sum(1 for o in out if o[2]>=3)
    if out: print(n,out)
print('total',tot,'com 3+ px',big)
