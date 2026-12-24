import cv2,numpy as np
def L(e):
    a=cv2.imread(f'/tmp/kr/{e}.png',-1).astype(np.float32);k=a[...,3:]/255;return a[...,:3]*k+255*(1-k)
D=L('5907246687369');s=1382/900
P={'5908027501478':[(0,385),(709,385),(709,555),(706,585),(690,591),(660,593),(633,600),(631,622),(627,640),(627,680),(620,700),(620,900),(0,900)],
   '5908027501485':[(0,385),(720,385),(720,545),(652,545),(650,562),(644,566),(644,655),(626,665),(626,900),(0,900)]}
o=[]
for e,p in P.items():
    A=L(e);m=np.zeros(A.shape[:2],np.uint8);cv2.fillPoly(m,[np.int32(np.array(p)*s)],255)
    m=cv2.GaussianBlur(m,(0,0),1.6).astype(np.float32)[...,None]/255
    R=(D*m+A*(1-m)).clip(0,255).astype(np.uint8)
    cv2.imwrite(f'/tmp/kr/new_{e}.jpg',R,[1,95]);o.append(R)
cv2.imwrite('/tmp/kr/new.jpg',np.hstack([D.astype(np.uint8)]+o)[:, :])
cv2.imwrite('/tmp/kr/zoom.jpg',np.hstack([r[560:1300,600:1300] for r in [D.astype(np.uint8)]+o]))
