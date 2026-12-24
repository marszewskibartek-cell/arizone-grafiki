import cv2,numpy as np,base64
from PIL import Image,ImageDraw
from playwright.sync_api import sync_playwright
R='/home/claude/repo/arizone-grafiki/de/'
# --- wycięcie filtra (tylko obrys, bez zmian produktu)
im=Image.open('m800.png').convert('RGB');s=4
m=Image.new('L',(1024*s,1024*s),0);d=ImageDraw.Draw(m)
d.polygon([(x*s,y*s) for x,y in [(245,57),(564,83),(566,931),(245,956),(101,837),(100,149)]],fill=255)
m=np.array(m.resize((1024,1024),Image.LANCZOS))
g=np.array(im.convert('L'));feet=np.zeros_like(m)
for x0,y0,x1,y1 in [(108,838,134,862),(200,922,232,950)]: feet[y0:y1,x0:x1]=np.where(g[y0:y1,x0:x1]<140,255,0)
m=np.maximum(m,cv2.GaussianBlur(feet,(3,3),0))
c=im.convert('RGBA');c.putalpha(Image.fromarray(m));c.crop((95,50,572,962)).save('m800_cut.png')
# --- czyste tła
def clean(src,out,boxes,thr=None):
    a=cv2.imread(src);sm=cv2.resize(a,None,fx=.125,fy=.125,interpolation=cv2.INTER_AREA)
    k=np.zeros(sm.shape[:2],np.uint8)
    for x0,y0,x1,y1 in boxes:k[y0//8:-(-y1//8),x0//8:-(-x1//8)]=255
    f=cv2.inpaint(sm,k,9,cv2.INPAINT_TELEA);f=cv2.GaussianBlur(f,(0,0),6)
    F=cv2.resize(f,(a.shape[1],a.shape[0]),interpolation=cv2.INTER_CUBIC).astype(np.float32)
    M=cv2.GaussianBlur(cv2.resize(k,(a.shape[1],a.shape[0]),interpolation=cv2.INTER_LINEAR),(0,0),8).astype(np.float32)[...,None]/255
    M=np.clip(M*1.6,0,1);cv2.imwrite(out,(a*(1-M)+F*M).astype(np.uint8),[1,96])
clean('Midea_Reduziert.jpg','bg_red.jpg',[(320,130,1680,320),(520,440,1480,1100),(360,1860,1640,1930)])
clean(R+'Filtr_M800_de_RC_08.jpg','bg_w.jpg',[(880,170,1985,650)])
b=lambda f:'data:image/%s;base64,'%('png' if f.endswith('png') else 'jpeg')+base64.b64encode(open(f,'rb').read()).decode()
CSS='''*{box-sizing:border-box;margin:0}body{font-family:Montserrat;color:#0b1f3a;position:relative;overflow:hidden;background-size:100% 100%}
.a{position:absolute}.c{background:#fff;border-radius:36px}.b{color:#046afa}.g{color:#5b6b80}.n{background:#046afa;color:#fff;border-radius:50%;display:flex;align-items:center;justify-content:center;font-weight:700}
.f{display:flex;flex-direction:column;align-items:center;justify-content:center;text-align:center}h1{font-weight:700}'''
P=lambda w,h,bg,x:(w,h,f'<style>{CSS}body{{width:{w}px;height:{h}px;background:{bg}}}</style>{x}')
z=cv2.imread(R+'Zestaw_5907246687222_de_galeria_01.jpg');hexc=lambda y,x:'#%02x%02x%02x'%tuple(int(v) for v in z[y,x][::-1])
pan=hexc(1300,200);pg=hexc(20,20);print(pan,pg)
cut=b('m800_cut.png');J={}
J['Zestaw_5908027503229_de_galeria_01']=P(2000,2000,f"url({b(R+'Zestaw_5907246687222_de_galeria_01.jpg')})",f'''
<div class=a style="left:80px;top:330px;width:1100px;height:1120px;background:{pan};border-radius:44px"></div>
<div class="a n" style="left:110px;top:360px;width:70px;height:70px;font-size:34px">1</div>
<img class=a src="{cut}" style="height:920px;left:389px;top:430px;filter:drop-shadow(0 14px 18px rgba(20,40,70,.18))">
<div class="a c" style="left:80px;top:1490px;width:908px;height:250px"></div>
<div class="a n" style="left:108px;top:1583px;width:64px;height:64px;font-size:32px">1</div>
<div class=a style="left:192px;top:1490px;width:770px;height:250px;display:flex;flex-direction:column;justify-content:center"><div style="font-weight:700;font-size:38px;line-height:1.2">Umkehrosmose-Anlage Midea&nbsp;800&nbsp;GPD</div><div class=g style="font-size:30px;line-height:1.25;margin-top:8px;font-weight:500">ohne Tank, mit Netzteil, Wechselanzeige und Montagezubehör</div></div>''')
# wymiary: zdjęcie 477x912, skala
k=1000/912;X=290;Y=530;p=lambda x,y:(X+(x-95)*k,Y+(y-50)*k)
def ln(q,r):
    q=np.array(q);r=np.array(r);t=(r-q)/np.linalg.norm(r-q);o=np.array([-t[1],t[0]])*24
    L=lambda u,v:f'<line x1={u[0]} y1={u[1]} x2={v[0]} y2={v[1]} />'
    return L(q,r)+L(q-o,q+o)+L(r-o,r+o)
off=lambda q,dx,dy:(q[0]+dx,q[1]+dy)
sv=ln(off(p(566,83),70,0),off(p(566,931),70,0))+ln(off(p(245,956),8,56),off(p(566,931),0,56))+ln(off(p(101,837),-34,44),off(p(245,956),-34,44))
J['Filtr_M800_de_galeria_Masse']=P(2000,2000,pg,f'''
<h1 class=a style="top:145px;width:2000px;text-align:center;font-size:80px">Passt <span class=b>unter Ihre Spüle</span></h1>
<div class="a g" style="top:260px;width:2000px;text-align:center;font-size:40px">Platzsparender Einbau im Küchenunterschrank</div>
<div class="a" style="left:100px;top:400px;width:1140px;height:1480px;border-radius:44px;background:{pan}"></div>
<img class=a src="{cut}" style="left:{X}px;top:{Y}px;height:1000px">
<svg class=a style="left:0;top:0" width=2000 height=2000 stroke="#046afa" stroke-width=6 stroke-linecap=round>{sv}</svg>
<div class="a b" style="left:805px;top:1030px;width:240px;text-align:center;font-weight:700;font-size:42px;transform:rotate(-90deg)">370 mm</div>
<div class="a b" style="left:485px;top:1625px;width:300px;text-align:center;font-weight:700;font-size:42px">125 mm</div>
<div class="a b" style="left:135px;top:1560px;width:220px;text-align:center;font-weight:700;font-size:42px">375 mm</div>
<div class="a g" style="left:485px;top:1682px;width:300px;text-align:center;font-size:32px">Breite</div><div class="a g" style="left:135px;top:1617px;width:220px;text-align:center;font-size:32px">Tiefe</div>
<div class="a c f" style="left:1290px;top:400px;width:610px;height:720px"><div class=g style="font-size:40px">Filtereinheit</div><div style="font-weight:700;font-size:54px;margin:26px 0">125 × 375 × 370</div><div class=b style="font-size:40px;font-weight:500">mm (B × T × H)</div></div>
<div class="a c f" style="left:1290px;top:1160px;width:610px;height:720px"><div class=g style="font-size:40px">Bauweise</div><div style="font-weight:700;font-size:54px;margin-top:26px">Ohne Tank</div></div>''')
ci=lambda x,t,l:f'<div class="a f" style="left:{x}px;top:470px;width:360px"><div class="f b" style="width:360px;height:360px;border:12px solid #046afa;border-radius:50%;font-weight:700;font-size:{84 if len(t)>3 else 150}px;background:rgba(255,255,255,.55)"><span>{t}</span></div><div style="font-weight:700;font-size:64px;margin-top:34px">{l}</div></div>'
pi=lambda x,w,t:f'<div class="a f" style="left:{x}px;top:1040px;width:{w}px;height:160px;border-radius:80px;background:#046afa;color:#fff;font-weight:700;font-size:62px">{t}</div>'
J['Filtr_M800_de_galeria_Reduziert']=P(2000,2000,f"url({b('bg_red.jpg')})",f'''
<h1 class=a style="top:150px;width:2000px;text-align:center;font-size:88px"><span class=b>Reduziert</span> unerwünschte Stoffe</h1>
<div class="a g" style="top:285px;width:2000px;text-align:center;font-size:44px">durch Umkehrosmose-Membran und PAC-Filter</div>
{ci(530,'CaCO<sub style="font-size:48px;line-height:0">3</sub>','Kalk')}{ci(1110,'Cl','Chlor')}{pi(330,650,'Schwermetalle')}{pi(1020,650,'Sand und Rost')}
<div class=a style="top:1872px;width:2000px;text-align:center;font-size:36px">Die Reduktion hängt von der Wasserqualität und vom Zustand der Filter ab.</div>''')
hd=lambda t,h:f'<div class="a b" style="left:100px;top:62px;font-weight:700;font-size:30px;letter-spacing:.2em">{t}</div><h1 class=a style="left:100px;top:104px;font-size:58px">{h}</h1>'
td=[('1–6,9 bar','Betriebsdruck'),('4–38 °C','Wassertemperatur'),('126 l/h','Filterleistung'),('100–240 V','85 W, Netzteil im Set')]
J['Filtr_M800_de_RC_07_Zestaw']=P(2000,820,pg,hd('BETRIEB &amp; TECHNIK','Technische Daten auf einen Blick')+''.join(f'<div class="a c" style="left:{100+i%2*910}px;top:{230+i//2*260}px;width:890px;height:240px;padding:44px 56px"><div class=b style="font-weight:700;font-size:78px;line-height:1.1">{a}</div><div style="font-size:38px;margin-top:14px;font-weight:500">{t}</div></div>' for i,(a,t) in enumerate(td)))
J['Filtr_M800_de_RC_08_Zestaw']=P(2000,820,f"url({b('bg_w.jpg')})",''.join(f'<div class="a c f" style="left:{x}px;top:190px;width:490px;height:440px"><div class=b style="font-weight:700;font-size:54px;white-space:nowrap">{a}</div><div style="font-size:36px;margin-top:34px;font-weight:500">{t}</div></div>' for x,a,t in [(900,'6–12 Monate*','PAC-Filter, bis 3.600 l'),(1410,'12–24 Monate*','Membran, bis 7.200 l')]))
with sync_playwright() as pw:
    br=pw.chromium.launch(executable_path='/usr/bin/google-chrome')
    for n,(w,h,x) in J.items():
        g_=br.new_page(viewport={'width':w,'height':h});g_.set_content('<!DOCTYPE html><meta charset=utf8><body>'+x);g_.evaluate('document.fonts.ready');g_.wait_for_timeout(300)
        g_.screenshot(path=n+'.jpg',type='jpeg',quality=92)
B=R+'Bateria_HighFlex_Gold_gebuerstet_de_';K=R+'Bateria_5907246683965_de_galeria_'
o=lambda f,s:Image.open(f).convert('RGB').resize(s,Image.LANCZOS)
S=Image.new('RGB',(1400,586*5-12),'white')
for i,f in enumerate(['Midea_RC_02.jpg',B+'RC_01.jpg','Filtr_M800_de_RC_07_Zestaw.jpg',B+'RC_02.jpg','Filtr_M800_de_RC_08_Zestaw.jpg']):S.paste(o(f,(1400,574)),(0,i*586))
S.save('Midea_800GPD_Rich_Content_DE.jpg',quality=90)
S=Image.new('RGB',(2720,1800),'white')
for i,f in enumerate(['Zestaw_5908027503229_de_galeria_01.jpg','Filtr_M800_de_galeria_Reduziert.jpg','Filtr_M800_de_galeria_Masse.jpg',K+'Kueche.jpg',K+'Masse.jpg']):S.paste(o(f,(893,893)),(i%3*913,i//3*907))
S.save('Midea_800GPD_galeria_DE.jpg',quality=90)
