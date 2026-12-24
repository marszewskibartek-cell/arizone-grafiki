# Midea 400GPD – próbka DE zestawu 5907246688274 (HighFlex Gold gebürstet). Bez kranika. Wzór: zestawy M800.
import cv2,numpy as np,base64,re
from PIL import Image,ImageDraw
from playwright.sync_api import sync_playwright
R='/home/claude/repo/arizone-grafiki/de/';src=open('../zestawy_M800/build.py').read()
b=lambda f:'data:image/%s;base64,'%('png' if f.endswith('png') else 'jpeg')+base64.b64encode(open(f,'rb').read()).decode()
CSS=src.split("CSS='''")[1].split("'''")[0]
P=lambda w,h,bg,x:(w,h,f'<style>{CSS}body{{width:{w}px;height:{h}px;background:{bg}}}</style>{x}')
z=cv2.imread(R+'Zestaw_5907246687222_de_galeria_01.jpg');hexc=lambda y,x:'#%02x%02x%02x'%tuple(int(v) for v in z[y,x][::-1])
pan='#e2ebf4';pg=hexc(20,20);cut=b('m400_cut.png');J={}
S0='NETZTEIL'
tz=src.split("J['Zestaw_5908027503229_de_galeria_01']=")[1].split('# wymiary')[0].strip()
tz=tz.replace('Midea&nbsp;800&nbsp;GPD','Midea&nbsp;400&nbsp;GPD').replace('ohne Tank, mit Netzteil, Wechselanzeige und Montagezubehör','ohne Tank, mit Pumpe, Wechselanzeige und Montagezubehör').replace('left:389px','left:381px')
J['Zestaw_5907246688274_de_galeria_01_v2']=eval(tz)
H=1000;k=H/2230;X=290;Y=530;p=lambda x,y,dx=0,dy=0:(X+(x-206)*k+dx,Y+(y-9)*k+dy)
def ln(q,r):
    q=np.array(q);r=np.array(r);t=(r-q)/np.linalg.norm(r-q);o=np.array([-t[1],t[0]])*24
    L=lambda u,v:f'<line x1={u[0]} y1={u[1]} x2={v[0]} y2={v[1]} />'
    return L(q,r)+L(q-o,q+o)+L(r-o,r+o)
sv=ln(p(1408,28,70),p(1408,2150,70))+ln(p(638,2237,8,56),p(1400,2155,0,56))+ln(p(207,1850,-34,44),p(638,2237,-34,44))
ms=src.split("J['Filtr_M800_de_galeria_Masse']=")[1].split('\nci=lambda')[0]
J['Filtr_M400_de_galeria_Masse']=eval(ms.replace('left:805px;top:1030px','left:835px;top:1080px'))
rd=src[src.index('ci=lambda'):src.index('hd=lambda')].replace('Filtr_M800_de','Filtr_M400_de').replace("b('bg_red.jpg')","b('../zestawy_M800/bg_red.jpg')");exec(rd)
q=src[src.index('hd=lambda'):src.index('with sync_playwright')].replace('Filtr_M800_de','Filtr_M400_de').replace("b('bg_w.jpg')","b('../zestawy_M800/bg_w.jpg')").replace('126 l/h','63 l/h').replace('85 W, Netzteil im Set','Leistung 60 W');exec(q)
# RC_02: jak baner M800, z danymi 400
js=open('../zestawy_M800/jezyki.py').read();ns=dict(b=b)
exec(js[js.index('hd=lambda'):js.index('def rc7(')],ns)
x=dict(k="SO FUNKTIONIERT'S",h='3 Filterstufen – frisch gefiltert ohne Tank',a=['Vorfiltration','PP-Schaum','Sand, Rost, Schwebstoffe','Aktivkohleblock','Chlor, Geruch, Geschmack','Beides in der PAC-Kartusche','schützt die Membran'],o=['Umkehrosmose','Membran 400 GPD','gelöste Stoffe werden in den Abfluss gespült','Das Herzstück der Anlage'],t=['Ohne Tank','Direct Flow','gefiltert beim Zapfen','Bis 63 l/h','frisches Filterwasser','Eingebaute Pumpe','erzeugt den nötigen Druck'])
J['Filtr_M400_de_RC_02_Zestaw']=P(2000,820,f"url({b('../zestawy_M800/bg2.jpg')})",ns['rc2'](x))
with sync_playwright() as pw:
    br=pw.chromium.launch(executable_path='/usr/bin/google-chrome')
    for n,(w,h,x) in J.items():
        g_=br.new_page(viewport={'width':w,'height':h});g_.set_content('<!DOCTYPE html><meta charset=utf8><body>'+x);g_.evaluate('document.fonts.ready');g_.wait_for_timeout(300);g_.screenshot(path=n+'.jpg',type='jpeg',quality=92)
B=R+'Bateria_HighFlex_Gold_gebuerstet_de_';K=R+'Bateria_5907246683965_de_galeria_';o=lambda f,s:Image.open(f).convert('RGB').resize(s,Image.LANCZOS)
S=Image.new('RGB',(1400,586*5-12),'white')
for i,f in enumerate(['Filtr_M400_de_RC_02_Zestaw.jpg',B+'RC_01.jpg','Filtr_M400_de_RC_07_Zestaw.jpg',B+'RC_02.jpg','Filtr_M400_de_RC_08_Zestaw.jpg']):S.paste(o(f,(1400,574)),(0,i*586))
S.save('Midea_400GPD_Rich_Content_DE.jpg',quality=90)
S=Image.new('RGB',(2720,1800),'white')
for i,f in enumerate(['Zestaw_5907246688274_de_galeria_01_v2.jpg','Filtr_M400_de_galeria_Reduziert.jpg','Filtr_M400_de_galeria_Masse.jpg',K+'Kueche.jpg',K+'Masse.jpg']):S.paste(o(f,(893,893)),(i%3*913,i//3*907))
S.save('Midea_400GPD_galeria_DE.jpg',quality=90)
