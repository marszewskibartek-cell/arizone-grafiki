import json,cv2,numpy as np,glob
from PIL import Image
G=json.load(open('galerie.json'));m=json.load(open('mapa.json'))
def t(u):
    p='ex/'+u.split('/')[-1] if 'baselinker' in u else '/home/claude/ag/'+u.split('/main/')[1]
    im=Image.open(p).convert('RGBA');b=Image.new('RGBA',im.size,'white');b.alpha_composite(im);b=b.convert('RGB');b.thumbnail((180,150));k=Image.new('RGB',(186,154),'white');k.paste(b,(2,2));return np.array(k)[:,:,::-1]
I=[]
for e,(c,F) in sorted(G.items(),key=lambda x:m[x[0]][0]):
    I.append(t(c))
while len(I)%12:I.append(I[0]*0+255)
cv2.imwrite('a.jpg',np.vstack([np.hstack(I[i:i+12]) for i in range(0,len(I),12)]))
