import json,cv2,pytesseract,re,numpy as np
from multiprocessing import Pool
from PIL import Image
m=json.load(open('mapa.json'));L=[]
for e,(n,g) in sorted(m.items(),key=lambda x:x[1][0]):
    for u in g:
        if 'baselinker' in u and u not in L:L.append(u)
def f(u):
    im=Image.open('ex/'+u.split('/')[-1]).convert('RGBA');b=Image.new('RGBA',im.size,'white');b.alpha_composite(im);b=b.convert('RGB')
    s=b.copy();s.thumbnail((1000,1000));d=pytesseract.image_to_data(s,config='--psm 11',output_type=pytesseract.Output.DICT)
    w=[t for t,c in zip(d['text'],d['conf']) if float(c)>65 and len(re.sub(r'\W','',t))>1]
    b.thumbnail((150,150));k=Image.new('RGB',(156,172),'red' if w else 'white');k.paste(b,(3,19));a=np.array(k);cv2.putText(a,str(L.index(u)),(3,14),0,.45,(0,0,0),1);return a,w
if __name__=='__main__':
    with Pool(2) as q:R=q.map(f,L,8)
    json.dump([[u,r[1]] for u,r in zip(L,R)],open('ex.json','w'))
    N=133
    for s in range(0,len(L),N):
        r=[x[0] for x in R[s:s+N]];r+=[np.full((172,156,3),255,np.uint8)]*(N-len(r))
        cv2.imwrite('ex_%d.jpg'%(s//N),cv2.cvtColor(np.vstack([np.hstack(r[i:i+14] if len(r[i:i+14])==14 else r[i:i+14]+[r[-1]*0+255]*(14-len(r[i:i+14]))) for i in range(0,N,14)]),cv2.COLOR_RGB2BGR))
    print(len(L),sum(bool(x[1]) for x in R))
