# Wycięcia: Midea 600 (z pokrywą i bez), DAFI (filtr z głowicą, LED, Timestrip, wkład). Bez kranika. Tylko obrys.
import cv2,numpy as np
from PIL import Image,ImageDraw
def poly(im,pts,out,gc=0,s=4,rad=None):
    h,w=im.shape[:2];m=Image.new('L',(w*2,h*2),0);d=ImageDraw.Draw(m)
    if rad:d.rounded_rectangle([v*2 for v in pts],rad*2,fill=255)
    else:d.polygon([(x*2,y*2) for x,y in pts],fill=255)
    m=np.array(m.resize((w,h),Image.LANCZOS))
    if gc:
        k=np.ones((3,3),np.uint8);hard=(m>127).astype(np.uint8);inn=cv2.erode(hard,k,iterations=gc);outr=cv2.dilate(hard,k,iterations=2)
        g=np.where(inn>0,1,np.where(outr>0,np.where(hard>0,3,2),0)).astype(np.uint8)
        cv2.grabCut(im,g,None,np.zeros((1,65)),np.zeros((1,65)),4,cv2.GC_INIT_WITH_MASK)
        m=((g==1)|(g==3)).astype(np.uint8)*255;m=cv2.morphologyEx(m,cv2.MORPH_OPEN,np.ones((7,7),np.uint8));m=cv2.GaussianBlur(m,(0,0),1.6);m=np.clip((m.astype(float)-90)*1.55,0,255).astype(np.uint8)
    y,x=np.where(m>8);o=np.dstack([im,m])[y.min():y.max()+1,x.min():x.max()+1];cv2.imwrite(out,o);print(out,o.shape,x.min(),y.min())
a=cv2.imread('m600/zrodlo.png',cv2.IMREAD_UNCHANGED);print(a.shape,a[...,3].min() if a.shape[2]==4 else '-')
a=cv2.cvtColor(a,cv2.COLOR_BGRA2BGR) if a.shape[2]==4 and a[...,3].min()==255 else (a[...,:3]*(a[...,3:]/255.)+255*(1-a[...,3:]/255.)).astype(np.uint8) if a.shape[2]==4 else a
f=a.shape[1]/1000;S=lambda p:[(x*f,y*f) for x,y in p]
body=[(104,157),(541,18),(714,63),(714,906),(708,910),(708,942),(541,1000),(105,786)]
poly(a,S(body),'m600/m600_body.png')
# z pokrywą: floodfill od białego tła
h,w=a.shape[:2];m=np.zeros((h+2,w+2),np.uint8);q=a.copy()
for p in((2,2),(w-3,2),(2,h-3),(w-3,h-3),(int(716*f),int(500*f)),(int(730*f),int(800*f))):
    if m[p[1]+1,p[0]+1]==0 and q[p[1],p[0]].min()>235:cv2.floodFill(q,m,p,0,(6,)*3,(6,)*3,4|cv2.FLOODFILL_MASK_ONLY|cv2.FLOODFILL_FIXED_RANGE|(255<<8))
k=255-m[1:-1,1:-1];B=np.zeros((h,w),np.uint8);cv2.fillPoly(B,[np.int32(S(body))],255);k|=B
c,_=cv2.findContours(k,cv2.RETR_CCOMP,cv2.CHAIN_APPROX_NONE);n,l,st,_=cv2.connectedComponentsWithStats(k);k=((l==1+st[1:,4].argmax())*255).astype(np.uint8)
k=cv2.GaussianBlur(cv2.erode(k,np.ones((3,3),np.uint8)),(0,0),1.2);y,x=np.where(k>8);o=np.dstack([a,k])[y.min():y.max()+1,x.min():x.max()+1];cv2.imwrite('m600/m600_cut.png',o);print(o.shape)
d=cv2.imread('dafi/zrodlo.png');T=lambda p:[(x+400,y+60) for x,y in p]
flt=[(48,108),(62,104),(82,118),(133,126),(133,75),(140,58),(160,48),(205,38),(285,38),(330,48),(420,50),(427,60),(424,100),(428,150),(425,188),(380,193),(405,198),(407,268),(388,271),(402,284),(418,310),(421,340),(426,600),(432,940),(439,965),(438,990),(430,1008),(434,1080),(430,1100),(400,1118),(330,1130),(250,1132),(180,1128),(120,1115),(92,1098),(88,1080),(92,1010),(82,995),(80,970),(91,950),(90,330),(98,300),(125,268),(110,262),(52,262),(48,200)]
poly(d,T(flt),'dafi/filtr.png')
poly(d,[866,936,1248,1182],'dafi/led.png',rad=62)
poly(d,[883,537,1037,863],'dafi/timestrip.png',rad=16)
e=cv2.imread('dafi/zrodlo_wklad.png');u=2560/900
p=[(232,97),(250,94),(270,94),(290,95),(309,99),(311,154),(330,160),(335,142),(345,133),(357,129),(370,128),(383,132),(393,141),(399,152),(400,163),(396,176),(388,186),(377,192),(366,193),(316,193),(340,199),(360,207),(375,218),(386,235),(392,256),(393,300),(397,560),(400,702),(405,712),(407,722),(405,732),(401,740),(402,808),(397,816),(384,823),(360,830),(320,836),(275,838),(230,836),(190,830),(165,822),(152,814),(149,806),(148,745),(143,735),(142,725),(145,714),(149,706),(150,256),(155,238),(166,220),(185,206),(205,198),(228,194),(225,158),(233,152)]
poly(e,[(x*u,y*u) for x,y in p],'dafi/wklad.png')
i=cv2.imread('dafi/wklad.png',cv2.IMREAD_UNCHANGED);m=np.zeros(i.shape[:2],np.uint8);cx,cy=int(368*u-405),int(161*u-269)
q=((i[...,:3].min(2)>200)*255).astype(np.uint8);m[cy-95:cy+95,cx-95:cx+95]=q[cy-95:cy+95,cx-95:cx+95];n,l,_,_=cv2.connectedComponentsWithStats(m);h=cv2.dilate(((l==l[cy,cx])*255).astype(np.uint8),np.ones((5,5),np.uint8))
# białe resztki poza obrysem: tylko ramiona (y<250) i dół (y>800) w skali 900
z=((i[...,:3].min(2)>243)&(i[...,3]>8)).astype(np.uint8);H=np.arange(z.shape[0]);z[(H>250*u-269)&(H<790*u-269)]=0
edge=cv2.dilate((i[...,3]<=8).astype(np.uint8),np.ones((5,5),np.uint8));edge[0]=edge[-1]=1;edge[:,0]=edge[:,-1]=1
n2,l2,_,_=cv2.connectedComponentsWithStats(z);ids=np.unique(l2[(edge>0)&(z>0)]);rm=np.isin(l2,ids[ids>0]);rm=cv2.dilate((rm*255).astype(np.uint8),np.ones((9,9),np.uint8))
i[...,3]=np.minimum(i[...,3],255-cv2.GaussianBlur(rm,(0,0),1.5))
i[...,3]=np.minimum(i[...,3],255-cv2.GaussianBlur(h,(0,0),1.5));cv2.imwrite('dafi/wklad.png',i)
C=Image.new('RGB',(2400,900),(150,170,200));X=10
for n in('m600/m600_cut','m600/m600_body','dafi/filtr','dafi/led','dafi/timestrip','dafi/wklad'):
    i=Image.open(n+'.png');i.thumbnail((700,880));C.paste(i,(X,10),i);X+=i.width+12
C.save('/tmp/v/cut.jpg')
