import cv2,numpy as np
a=cv2.imread('/tmp/m4/3.png');h,w=a.shape[:2]
f=a.copy();m=np.zeros((h+2,w+2),np.uint8)
for p in((2,2),(w-3,2),(2,h-3),(w-3,h-3)):
    if m[p[1]+1,p[0]+1]==0:cv2.floodFill(f,m,p,(0,0,0),(3,)*3,(3,)*3,4|cv2.FLOODFILL_MASK_ONLY|cv2.FLOODFILL_FIXED_RANGE|(255<<8))
k=255-m[1:-1,1:-1];k=cv2.morphologyEx(k,cv2.MORPH_CLOSE,np.ones((9,9),np.uint8))
c,_=cv2.findContours(k,cv2.RETR_EXTERNAL,cv2.CHAIN_APPROX_NONE);c=max(c,key=cv2.contourArea);k[:]=0;cv2.drawContours(k,[c],-1,255,-1)
k=cv2.erode(k,np.ones((3,3),np.uint8));k=cv2.GaussianBlur(k,(0,0),1.2)
x,y,W,H=cv2.boundingRect(c);print(x,y,W,H,cv2.approxPolyDP(c,12,True).reshape(-1,2).tolist())
o=np.dstack([a,k])[y:y+H,x:x+W];cv2.imwrite('m400_cut.png',o)
v=o[...,:3]*(o[...,3:]/255.)+np.array([200,150,110])*(1-o[...,3:]/255.);cv2.imwrite('/tmp/m4/cut.jpg',cv2.resize(v.astype(np.uint8),None,fx=.45,fy=.45,interpolation=cv2.INTER_AREA))
