# Miniatury 3M: na wspólnej etykiecie C401-SG -> C405-SG, nr części wg etykiety ze zdjęcia studyjnego (Base 7c709485cac233ce7c42a7e230fd9871.jpg).
import cv2,json,os,sys,glob,numpy as np
from PIL import Image,ImageDraw,ImageFont
B,N=sys.argv[1:3]
ref=cv2.imread('mini/5907246680032');r=ref.astype(np.float32).copy()
def digit(x0,x1,y0,y1,txt,font,h,ink,cx=None,bl=.8):
    # tło: interpolacja między czystymi kolumnami po bokach
    a,b=r[y0:y1,x0-1:x0+1].mean(1),r[y0:y1,x1:x1+2].mean(1)
    a,b=[cv2.GaussianBlur(v[:,None],(1,5),0)[:,0] for v in(a,b)]
    t=np.linspace(0,1,x1-x0)[None,:,None];r[y0:y1,x0:x1]=a[:,None]*(1-t)+b[:,None]*t
    S=8;f=ImageFont.truetype(font,100*S);l,tp,rr,bt=f.getbbox('0');size=int(100*S*h*S/(bt-tp));f=ImageFont.truetype(font,size);l,tp,rr,bt=f.getbbox(txt)
    W,H=(x1-x0)*S,(y1-y0)*S;m=Image.new('L',(W,H));g=Image.new('L',(rr-l,bt-tp));ImageDraw.Draw(g).text((-l,-tp),txt,font=f,fill=255)
    w,top,hh=cx;g=g.resize((int(w*S),int(hh*S)));m.paste(g,(int((W-w*S)/2),int((top-y0)*S)))
    m=cv2.GaussianBlur(np.array(m.resize((x1-x0,y1-y0),Image.BOX)).astype(np.float32)/255,(0,0),bl)[...,None]
    r[y0:y1,x0:x1]=r[y0:y1,x0:x1]*(1-m)+np.array(ink,np.float32)*m
digit(751,782,927,982,'5',B,45,(46,28,26),(28,931.5,45),.9)
digit(768,781,1016,1045,'1',N,20,(85,70,68),(7,1020.5,20.5),.7)
digit(891,924,1016,1045,'162',N,20,(100,86,84),(28,1020.5,20.5),.7)
digit(885,900,1056,1082,'5',N,18,(95,80,78),(9.5,1060,18.5),.7)
P=np.clip(r,0,255).astype(np.uint8);os.makedirs('mini/out',exist_ok=True);d=np.abs(P.astype(int)-ref).max(2)>2
U=json.load(open('mini/u.json'))
for e in U:
    a=cv2.imread('mini/'+e);a=a if a.shape[1]==2560 else cv2.resize(a,(2560,2560),interpolation=cv2.INTER_CUBIC)
    q=cv2.GaussianBlur(np.abs(a.astype(np.float32)-ref).max(2),(3,3),0);k=np.clip((45-q)/20,0,1)*d;k=k[...,None]
    o=(a*(1-k)+P*k).round().astype(np.uint8);cv2.imwrite(f'mini/out/Zestaw_{e}_Miniatur.jpg',o,[cv2.IMWRITE_JPEG_QUALITY,94])
    if (k[...,0]<.9)[d].mean()>.02:print('zaslonieta',e,round(float((k[...,0]<.9)[d].mean()),2))
T=[cv2.resize(cv2.imread(f'mini/out/Zestaw_{e}_Miniatur.jpg'),(400,400),interpolation=cv2.INTER_AREA) for e in sorted(U)]
cv2.imwrite('mini/3M_miniatury.jpg',np.vstack([np.hstack(T[i:i+7]) for i in range(0,42,7)]),[cv2.IMWRITE_JPEG_QUALITY,88])
Z=[cv2.imread(f'mini/out/Zestaw_{e}_Miniatur.jpg') for e in('5907246680032','5907246680117','5907246680193','5907246682128')]
S=np.hstack([cv2.resize(z[780:1300,430:1050],None,fx=.8,fy=.8,interpolation=cv2.INTER_AREA) for z in Z]);cv2.imwrite('chk.jpg',S);cv2.imwrite('chk2.jpg',cv2.resize(Z[0][840:1240,540:980],None,fx=2.6,fy=2.6))
