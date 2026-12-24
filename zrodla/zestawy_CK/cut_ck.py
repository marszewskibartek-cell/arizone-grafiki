# Wycięcie obudowy Czysta Kropla UF ze zdjęć Base (tylko tło, produkt bez zmian): p10 = front, p12 = zdjęcie z wymiarami
import cv2,numpy as np
from PIL import Image
for f,o,cr in(('ck/p10','ck/filtr.png',None),('ck/p12','ck/masse.png',(0,0,955,1200))):
    a=np.array(Image.open(f).convert('RGBA'));al=a[...,3:]/255.;a=(a[...,:3]*al+255*(1-al)).astype(np.uint8)[...,::-1].copy()
    if cr:a=a[cr[1]:cr[3],cr[0]:cr[2]]
    hsv=cv2.cvtColor(a,cv2.COLOR_BGR2HSV);k=((a.max(2)<120)|(hsv[...,1]>130)).astype(np.uint8)*255
    k=cv2.morphologyEx(k,cv2.MORPH_CLOSE,np.ones((9,9),np.uint8));k=cv2.morphologyEx(k,cv2.MORPH_OPEN,np.ones((15,15),np.uint8))
    n,l,st,_=cv2.connectedComponentsWithStats(k);k=((l==1+st[1:,4].argmax())*255).astype(np.uint8)
    c,_=cv2.findContours(k,cv2.RETR_EXTERNAL,cv2.CHAIN_APPROX_NONE);m=np.zeros_like(k);c=[cv2.convexHull(c[0])] if cr else c;cv2.drawContours(m,c,-1,255,-1)
    m=cv2.GaussianBlur(cv2.erode(m,np.ones((3,3),np.uint8)),(0,0),1.1)
    y,x=np.where(m>8);r=np.dstack([a,m])[y.min():y.max()+1,x.min():x.max()+1];cv2.imwrite(o,r);print(o,r.shape,x.min(),y.min())
S=Image.new('RGB',(2000,1180),(150,170,200))
for i,n in enumerate(('filtr','masse')):
    p=Image.open(f'ck/{n}.png');S.paste(p,(20+i*1050,20),p)
S.save('cut.jpg')
