# Midea 800GPD Smart – próbka DE zestawu 5908027502475 (HighFlex Gold gebürstet). Bez kranika, bez TDS-Display (jest na kraniku).
import cv2,numpy as np,base64,re
from PIL import Image,ImageDraw
from playwright.sync_api import sync_playwright
RP='/home/claude/repo/arizone-grafiki/';R=RP+'de/';src=open('../build.py').read()
exec(src[src.index('def clean('):src.index("clean('Midea_Red")])
V=[(18.8,179),(492,21.6),(676,70.8),(671.2,1024.2),(489.3,1082.6),(20,849.4)]
im=Image.open('c.png').convert('RGB');S4=4;m=Image.new('L',(im.width*4,im.height*4),0);ImageDraw.Draw(m).polygon([(x*4,y*4) for x,y in V],fill=255);m=m.resize(im.size,Image.LANCZOS)
c=im.convert('RGBA');c.putalpha(m);x0,y0,x1,y1=18,20,678,1084;c.crop((x0,y0,x1,y1)).save('m800s_cut.png')
clean(R+'Filtr_M800S_de_RC_08.jpg','bg_w.jpg',[(880,170,1995,650)])
b=lambda f:'data:image/%s;base64,'%('png' if f.endswith('png') else 'jpeg')+base64.b64encode(open(f,'rb').read()).decode()
CSS=src.split("CSS='''")[1].split("'''")[0]
P=lambda w,h,bg,x:(w,h,f'<style>{CSS}body{{width:{w}px;height:{h}px;background:{bg}}}</style>{x}')
pan='#e2ebf4';z=cv2.imread(R+'Zestaw_5907246687222_de_galeria_01.jpg');pg='#%02x%02x%02x'%tuple(int(v) for v in z[20,20][::-1]);cut=b('m800s_cut.png');J={}
tz=src.split("J['Zestaw_5908027503229_de_galeria_01']=")[1].split('# wymiary')[0].strip()
tz=tz.replace('height:920px;left:389px;top:430px;filter:drop-shadow(0 14px 18px rgba(20,40,70,.18))','height:940px;left:339px;top:420px').replace('Midea&nbsp;800&nbsp;GPD','Midea&nbsp;800&nbsp;GPD&nbsp;Smart').replace('ohne Tank, mit Netzteil, Wechselanzeige und Montagezubehör','ohne Tank, mit WLAN, Netzteil und Montagezubehör')
J['Zestaw_5908027502475_de_galeria_01_v2']=eval(tz)
H=1000;k=H/(y1-y0);X=330;Y=520;p=lambda x,y,dx=0,dy=0:(X+(x-x0)*k+dx,Y+(y-y0)*k+dy)
def ln(q,r):
    q=np.array(q);r=np.array(r);t=(r-q)/np.linalg.norm(r-q);o=np.array([-t[1],t[0]])*24
    L=lambda u,v:f'<line x1={u[0]} y1={u[1]} x2={v[0]} y2={v[1]} />'
    return L(q,r)+L(q-o,q+o)+L(r-o,r+o)
sv=ln(p(*V[2],70),p(*V[3],74))+ln(p(*V[4],14,58),p(*V[3],14,58))+ln(p(*V[5],-22,56),p(*V[4],-22,56))
lab=lambda x,y,t,s='':f'<div class="a b" style="left:{x-150}px;top:{y}px;width:300px;text-align:center;font-weight:700;font-size:42px{";transform:rotate(-90deg)" if not s else ""}">{t}</div>'+(f'<div class="a g" style="left:{x-150}px;top:{y+56}px;width:300px;text-align:center;font-size:32px">{s}</div>' if s else '')
J['Filtr_M800S_de_galeria_Masse']=P(2000,2000,pg,f'''
<h1 class=a style="top:145px;width:2000px;text-align:center;font-size:80px">Passt <span class=b>unter Ihre Spüle</span></h1>
<div class="a g" style="top:260px;width:2000px;text-align:center;font-size:40px">Platzsparender Einbau im Küchenunterschrank</div>
<div class="a" style="left:100px;top:400px;width:1140px;height:1480px;border-radius:44px;background:{pan}"></div>
<img class=a src="{cut}" style="left:{X}px;top:{Y}px;height:{H}px">
<svg class=a style="left:0;top:0" width=2000 height=2000 stroke="#046afa" stroke-width=6 stroke-linecap=round>{sv}</svg>
{lab(1085,1000,'414 mm')}{lab(930,1600,'105 mm','Breite')}{lab(420,1530,'444 mm','Tiefe')}
<div class="a c f" style="left:1290px;top:400px;width:610px;height:720px"><div class=g style="font-size:40px">Filtereinheit</div><div style="font-weight:700;font-size:54px;margin:26px 0">105 × 444 × 414</div><div class=b style="font-size:40px;font-weight:500">mm (B × T × H)</div></div>
<div class="a c f" style="left:1290px;top:1160px;width:610px;height:720px"><div class=g style="font-size:40px">Bauweise</div><div style="font-weight:700;font-size:54px;margin-top:26px">Ohne Tank</div></div>''')
rd=src[src.index('ci=lambda'):src.index('hd=lambda')].replace('Filtr_M800_de','Filtr_M800S_de').replace("b('bg_red.jpg')","b('../bg_red.jpg')").replace('durch Umkehrosmose-Membran und PAC-Filter','durch zwei Umkehrosmose-Membranen und PCB-Filter');exec(rd)
q=src[src.index('hd=lambda'):src.index('with sync_playwright')].replace('Filtr_M800_de','Filtr_M800S_de').replace('1–6,9 bar','1–4 bar').replace('126 l/h','120 l/h').replace('85 W, Netzteil','80 W, Netzteil').replace('PAC-Filter, bis','PCB-Filter, bis').replace("'Membran, bis","'Membranen, bis");exec(q)
with sync_playwright() as pw:
    br=pw.chromium.launch(executable_path='/usr/bin/google-chrome')
    for n,(w,h,x) in J.items():
        g_=br.new_page(viewport={'width':w,'height':h});g_.set_content('<!DOCTYPE html><meta charset=utf8><body>'+x);g_.evaluate('document.fonts.ready');g_.wait_for_timeout(300);g_.screenshot(path=n+'.jpg',type='jpeg',quality=92)
B=R+'Bateria_HighFlex_Gold_gebuerstet_de_';K=R+'Bateria_5907246683965_de_galeria_';o=lambda f,s:Image.open(f).convert('RGB').resize(s,Image.LANCZOS)
S=Image.new('RGB',(1400,586*5-12),'white')
for i,f in enumerate([R+'Filtr_M800S_de_RC_02.jpg',B+'RC_01.jpg','Filtr_M800S_de_RC_07_Zestaw.jpg',B+'RC_02.jpg','Filtr_M800S_de_RC_08_Zestaw.jpg']):S.paste(o(f,(1400,574)),(0,i*586))
S.save('Midea_800GPD_Smart_Rich_Content_DE.jpg',quality=90)
S=Image.new('RGB',(2720,1800),'white')
for i,f in enumerate(['Zestaw_5908027502475_de_galeria_01_v2.jpg','Filtr_M800S_de_galeria_Reduziert.jpg','Filtr_M800S_de_galeria_Masse.jpg',K+'Kueche.jpg',K+'Masse.jpg']):S.paste(o(f,(893,893)),(i%3*913,i//3*907))
S.save('Midea_800GPD_Smart_galeria_DE.jpg',quality=90)
