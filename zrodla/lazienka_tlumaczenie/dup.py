import json,io,urllib.request,cv2,numpy as np,os
from concurrent.futures import ThreadPoolExecutor as T
from PIL import Image
M=json.load(open('mini.json'));G=json.load(open('galerie.json'));m=json.load(open('mapa.json'))
def arr(im):
    im=im.convert('RGBA');b=Image.new('RGBA',im.size,'white');b.alpha_composite(im);return np.array(b.convert('RGB'))
def odc(a):
    g=a.min(2)<245;r=np.where(g.any(1))[0];c=np.where(g.any(0))[0]
    if len(r) and len(c):a=a[r[0]:r[-1]+1,c[0]:c[-1]+1]
    return cv2.resize(a,(24,24),interpolation=cv2.INTER_AREA).astype(float)
def dl(x):
    p='mini/'+x[0];
    if not os.path.exists(p):open(p,'wb').write(urllib.request.urlopen(urllib.request.Request(x[1],headers={'User-Agent':'Mozilla/5.0'}),timeout=60).read())
    return x[0],odc(arr(Image.open(p)))
os.makedirs('mini',exist_ok=True)
with T(6) as q:H=dict(q.map(dl,M.items()))
def o(u):return odc(arr(Image.open('ex/'+u.split('/')[-1] if 'baselinker' in u else '/home/claude/ag/'+u.split('/main/')[1])))
R=[]
for e,h in H.items():
    c,F=G[e];R.append((round(np.abs(h-o(c)).mean(),1),m[e][0],e))
    for u in F:
        x=np.abs(h-o(u)).mean()
        if x<8:print('galeria dup',m[e][0],round(x,1),u[-20:])
R.sort();print([r[:2] for r in R[:70]])
S=[]
for r in R[::2][:40]:
    for p in('mini/'+r[2],None):
        im=arr(Image.open(p) if p else Image.open('ex/'+G[r[2]][0].split('/')[-1] if 'baselinker' in G[r[2]][0] else '/home/claude/ag/'+G[r[2]][0].split('/main/')[1]))
        k=Image.new('RGB',(150,150),'white');i=Image.fromarray(im);i.thumbnail((146,146));k.paste(i,(2,2));S.append(np.array(k)[:,:,::-1])
cv2.imwrite('a.jpg',np.vstack([np.hstack(S[i:i+10]) for i in range(0,80,10)]))
D={r[2] for r in R if r[0]<8}
for l in('PL','CS','SK','IT'):
    O=[]
    for x in open(f'/home/claude/ag/zadania/lazienka_{l}_galeria.txt'):
        e,u=x.strip().split(' | ');u=u.split(' ')
        if e in D:assert u[0]==G[e][0];u=u[1:]
        assert len(u)>=3,(e,len(u));O.append(e+' | '+' '.join(u))
    open(f'/home/claude/ag/zadania/lazienka_{l}_galeria_v2.txt','w').write('\n'.join(O)+'\n');print(l,len(O),min(len(x.split())-2 for x in O))
