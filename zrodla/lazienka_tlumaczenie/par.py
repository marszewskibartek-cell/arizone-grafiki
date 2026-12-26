import json,re,collections,cv2,numpy as np
from multiprocessing import Pool
D=json.load(open('ocr.json'))
def f(p):
    im=cv2.imread('/home/claude/ag/'+p);H,W=im.shape[:2];L=[]
    for t,x0,y0,x1,y1 in D[p]:
        if not re.search(r'[A-Za-zÄÖÜäöüß0-9]',t) or y1-y0>90 or y1-y0<14:continue
        c=im[max(0,y0-6):y1+6,max(0,x0-10):x1+10];edge=np.concatenate([c[0],c[-1],c[:,0],c[:,-1]]);bg=np.median(edge,0)
        foto=(np.abs(edge-bg).max(1)>12).mean()>.03
        if foto and not('_RC_01' in p and x0<1150 and y1<560 and len(t)>3):continue
        d=np.abs(c.astype(int)-bg).sum(2);m=d>d.max()*(.8 if not foto else .85)
        if d.max()<120:continue
        col=np.median(c[m],0);b,g,r=col
        k='N' if b>200 and r<90 else 'W' if min(b,g,r)>200 else 'G' if (r+g+b)/3>60 and max(col)-min(col)<45 else 'D'
        L.append([t,x0,y0,x1,y1,k,[int(v) for v in bg],bool(foto)])
    L.sort(key=lambda l:(l[2],l[1]));P=[]
    for l in L:
        for q in P:
            e=q[-1]
            if not(l[2]>92 and e[2]<=75 and '_RC_0' in p) and e[5]==l[5] and abs(q[0][1]-l[1])<=8 and 0<l[2]-e[2]<68 and l[2]-e[2]>18 and max(abs(a-b) for a,b in zip(e[6],l[6]))<=10 and e[7]==l[7]:q.append(l);break
        else:P.append([l])
    return p,P
if False:
    with Pool(2) as q:R=dict(q.imap_unordered(f,list(D),8))
    json.dump(R,open('par.json','w'),ensure_ascii=False)
    c=collections.Counter((k[1],k[0]) for v in R.values() for k in v)
    print(len(c),sum(c.values()));open('frazy.txt','w').write('\n'.join(f'{n}\t{k}\t{t}' for (k,t),n in c.most_common()))
