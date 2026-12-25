# 3M AP2-C401-SG: wkład (m3/p11 = Base 72bbfc04ba2d55104dc8e5538c66bec1.png), głowica (m3/p12, tylko część nad wkładem). Tylko tło usunięte.
import cv2,numpy as np
src=open('cut_3m.py').read();exec(src[:src.index("a=cv2.imread('m3/p12')")])
a=cv2.imread('m3/p11')[:,:,:3]
D=[(107,43),(178,43),(181,60),(174,68),(186,153),(202,158),(202,180),(197,190),(198,221),(219,222),(220,272),(212,277),(213,293),(232,306),(250,322),(257,345),(260,700),(260,1240),(255,1262),(254,1325),(243,1330),(183,1311),(105,1311),(60,1334),(36,1334),(32,1275),(27,1255),(25,700),(26,345),(32,325),(56,311),(74,298),(74,278),(60,272),(61,225),(80,221),(82,188),(79,176),(80,158),(95,153),(104,68),(100,60),(101,47)]
P=[(300+x/.9325,y/.9333) for x,y in D]
m=(poly(a.shape,P)>128).astype(np.uint8)
g=np.full(a.shape[:2],2,np.uint8);k=np.ones((3,3),np.uint8);g[:]=0;g[cv2.dilate(m,k,iterations=4)>0]=2;g[cv2.erode(m,k,iterations=5)>0]=1
cv2.grabCut(a,g,None,np.zeros((1,65)),np.zeros((1,65)),4,cv2.GC_INIT_WITH_MASK)
cut(a,poly(a.shape,P),'m3/wklad401.png')
q=np.where((g==1)|(g==3),255,0).astype(np.uint8);cut(a,q,'m3/wklad401_gc.png')
s2=src;i=s2.index('F=[');F=eval(s2[i+2:s2.index('\n',i)])
a=cv2.imread('m3/p12')[:,:,:3]
H=F[:F.index((400,548))+1]+[(379,556),(376,425),(370,408),(330,418),(280,424),(230,425),(180,424),(140,418),(106,408)]+F[F.index((101,383)):]
cut(a,poly(a.shape,H),'m3/glowica.png')
