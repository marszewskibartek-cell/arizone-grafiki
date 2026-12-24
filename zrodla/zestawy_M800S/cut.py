import cv2,numpy as np
from PIL import Image,ImageDraw
a=cv2.imread('wk.jpg');w=cv2.imread('wy.jpg');print(a.shape,w.shape)
s=a.shape[1]/2576
P=np.float32([(1743,63),(1326,202),(1327,793),(1741,997),(1901,947),(1905,106)])*s;Q=np.float32([(803,101),(463,215),(463,698),(801,865),(931,823),(935,137)])*(w.shape[1]/2576)
H,_=cv2.findHomography(Q,P);W=cv2.warpPerspective(w,H,(a.shape[1],a.shape[0]),flags=cv2.INTER_CUBIC)
for y in(213,432,648):
    m=np.zeros(a.shape[:2],np.float32);m[int((y-26)*s):int((y+26)*s),int(1876*s):int(1925*s)]=1;m=cv2.GaussianBlur(m,(0,0),3*s)[...,None];a=(a*(1-m)+W*m).astype(np.uint8)
S=4;x0,y0,x1,y1=[int(v*s) for v in(1310,45,1920,1015)];c=a[y0:y1,x0:x1];cv2.imwrite('c.png',c)
print(c.shape);np.save('off.npy',[x0,y0,s])
