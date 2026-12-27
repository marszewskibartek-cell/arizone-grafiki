import cv2,numpy as np
M='/tmp/bs/m/'
def tnij(a,m=14):
    a=cv2.copyMakeBorder(a,m,m,m,m,cv2.BORDER_CONSTANT,value=(255,)*3)
    g=a.min(2)<236;r=np.where(g.sum(1)>3)[0];c=np.where(g.sum(0)>3)[0];return a[max(0,r[0]-m):r[-1]+m,max(0,c[0]-m):c[-1]+m]
def f(x0,x1,wyt,src):
    a=cv2.imread(M+src+'.jpg');H,W=a.shape[:2]
    for X0,Y0,X1,Y1 in wyt:a[int(Y0*H):int(Y1*H),int(X0*W):int(X1*W)]=255
    return a[:,int(x0*W):int(x1*W)]
def cien(a,y):
    # usuwa szary cien pod produktem (jasny, bez koloru) od wysokosci y
    H=a.shape[0];s=a[int(y*H):];mx=s.max(2).astype(int);mn=s.min(2).astype(int);m=(mn>105)&(mx-mn<40);s[m]=255;return a
def odsz(a,y,prog):
    H=a.shape[0];s=a[int(y*H):];s[s.min(2)>prog]=255;return a
O={}
O['wanna_chrom']=f(.63,1,[],'Bad_Wanne_frei_WATERFALL_Chrom')
O['wanna_gold']=f(.585,1,[],'_frei_WATERFALL_Gold_glaenzend')
def zalej(a,y):
    # tlo + szary cien polaczony z tlem -> biel
    a=cv2.copyMakeBorder(a,3,3,3,3,cv2.BORDER_CONSTANT,value=(255,)*3);h,w=a.shape[:2];m=np.zeros((h+2,w+2),np.uint8);b=cv2.GaussianBlur(a,(3,3),0)
    for p in((0,0),(w-1,h-1),(0,h-1)):cv2.floodFill(b,m,p,0,(5,)*3,(5,)*3,4|(255<<8)|cv2.FLOODFILL_MASK_ONLY)
    q=cv2.dilate(m[1:-1,1:-1],np.ones((3,3)));q[:int(y*h)]=0;q[a.min(2)<70]=0;a[q>0]=255;return a
O['wanna_black']=zalej(f(.716,1,[(.71,.45,.7625,.72),(.71,0,.735,.12)],'ne_frei_WATERFALL_Schwarz_matt'),.80)
O['low_black']=f(0,.645,[(.36,.40,1,1)],'WATERFALL_niedrig_Schwarz_matt')
O['high_black']=f(0,.60,[(.325,.37,1,1)],'ch_WATERFALL_hoch_Schwarz_matt')
O['high_chrom']=f(0,.575,[(.345,.385,1,1)],'aschtisch_WATERFALL_hoch_Chrom')
O['low_chrom']=f(0,1,[],'htisch_WATERFALL_niedrig_Chrom')
O['low_gold']=cien(f(.27,1,[(0,.47,.62,1)],'5907246688960'),.70)
O['bidet_black']=f(0,.412,[],'Bad_Bidet_CLASSIC_Schwarz_matt')
O['prysznic_black']=f(0,1,[(.5,.2,1,.60),(.68,.0,1,.2)],'sche_UP_Thermostat_Box_Schwarz')
for k,s in(('korek_chrom','5907246684382'),('korek_gold','5907246684405'),('korek_black','5907246684726')):O[k]=cv2.imread(f'/tmp/bs/k/korek_{s}.jpg')
T=np.full((3*330,5*330,3),(0,0,255),np.uint8)
for i,(k,a) in enumerate(O.items()):
    a=tnij(a.copy());cv2.imwrite('el/'+k+'.png',a);z=300/max(a.shape[:2]);b=cv2.resize(a,None,fx=z,fy=z,interpolation=3);y,x=i//5*330,i%5*330;T[y:y+b.shape[0],x:x+b.shape[1]]=b;cv2.putText(T,k,(x,y+322),0,.55,(255,255,255),1)
cv2.imwrite('/tmp/bs/el.png',T)
