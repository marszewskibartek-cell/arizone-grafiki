import cv2,numpy as np,glob,os
R=[]
for f in sorted(glob.glob('/home/claude/ag/de/Bad_*_de_galeria_01.jpg')+glob.glob('/home/claude/ag/de/Bateria2_*_de_galeria_01.jpg')):
    im=cv2.imread(f);H,W=im.shape[:2];bg=im[60,60].astype(int)
    d=(np.abs(im.astype(int)-bg).max(2)>7);d[:300]=0
    r=np.where(d.mean(1)>.5)[0];c=np.where(d[r[0]:r[-1]].mean(0)>.5)[0]
    k=im[r[0]+3:r[-1]-2,c[0]+3:c[-1]-2]
    # białe pasy przy krawędziach (zdjęcie węższe niż ramka)
    w=(k.min(2)>=250)
    def brzeg(v):
        n=0
        while n<len(v) and v[n]>.995:n+=1
        return n
    rw,cw=w.mean(1),w.mean(0);a,b,l,p=brzeg(rw),brzeg(rw[::-1]),brzeg(cw),brzeg(cw[::-1])
    biale=np.concatenate([k[a+4:a+8].reshape(-1,3),k[-b-8:-b-4 or None].reshape(-1,3)]).min(1).mean()>247
    if not biale:k=k[a+(3 if a else 0):k.shape[0]-b-(3 if b else 0),l+(3 if l else 0):k.shape[1]-p-(3 if p else 0)]
    n=os.path.basename(f).replace('_de_galeria_01','_zdjecie');cv2.imwrite('czyste/'+n,k,[1,94]);R.append((n,k.shape[1],k.shape[0],biale))
print(len(R),'białe tło',sum(r[3] for r in R),'najmniejsze',sorted((min(r[1],r[2]),r[0]) for r in R)[:5])
