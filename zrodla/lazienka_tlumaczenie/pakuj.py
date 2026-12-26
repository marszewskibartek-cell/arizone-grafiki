import json,glob,os,re,subprocess
from PIL import Image
from multiprocessing import Pool
AG='/home/claude/ag/'
def f(p):
    im=Image.open(p).convert('RGB');im.save(AG+p[4:],'JPEG',quality=82,optimize=True,progressive=True);return p[4:]
if __name__=='__main__':
    m=json.load(open('mapa.json'));K=[]
    for l in 'pl cs sk it fr nl es'.split():
        E=set(open(f'laz/{l}_ean.txt').read().split());N={m[e][0] for e in E}
        for p in glob.glob(f'out/{l}/*.jpg'):
            if os.path.basename(p).split(f'_{l}_')[0] in N:K.append(p)
            elif os.path.exists(AG+p[4:]):os.remove(AG+p[4:])
    with Pool(2) as q:R=q.map(f,K,16)
    open('dodaj.txt','w').write('\n'.join(R)+'\n');print(len(R),sum(os.path.getsize(AG+r) for r in R)/1e6)
