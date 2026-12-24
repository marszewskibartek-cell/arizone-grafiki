# Próbki DE: Midea 600GPD (5908027503694) i DAFI Flow Comfort (5908027500747), bateria HighFlex Gold gebürstet. Bez kranika.
import cv2,numpy as np,base64
from PIL import Image
from playwright.sync_api import sync_playwright
R='/home/claude/repo/arizone-grafiki/de/';src=open('build.py').read()
b=lambda f:'data:image/%s;base64,'%('png' if f.endswith('png') else 'jpeg')+base64.b64encode(open(f,'rb').read()).decode()
CSS=src.split("CSS='''")[1].split("'''")[0]
P=lambda w,h,bg,x:(w,h,f'<style>{CSS}body{{width:{w}px;height:{h}px;background:{bg};background-size:100% 100%}}</style>{x}')
z=cv2.imread(R+'Zestaw_5907246687222_de_galeria_01.jpg');pan='#e2ebf4';pg='#%02x%02x%02x'%tuple(int(v) for v in z[20,20][::-1])
exec(src[src.index('ci=lambda'):src.index("J['Filtr_M800_de_galeria_Reduziert']")])
js=open('jezyki.py').read();exec(js[js.index('hd=lambda'):js.index("M={'fr'")]);sh='filter:drop-shadow(0 14px 18px rgba(20,40,70,.18))'
def zest(img,name,sub):return P(2000,2000,f"url({b(R+'Zestaw_5907246687222_de_galeria_01.jpg')})",f'''<div class=a style="left:80px;top:330px;width:1100px;height:1120px;background:{pan};border-radius:44px"></div>{img}
<div class="a n" style="left:110px;top:360px;width:70px;height:70px;font-size:34px">1</div><div class="a c" style="left:80px;top:1490px;width:908px;height:250px"></div><div class="a n" style="left:108px;top:1583px;width:64px;height:64px;font-size:32px">1</div>
<div class=a style="left:192px;top:1490px;width:770px;height:250px;display:flex;flex-direction:column;justify-content:center"><div style="font-weight:700;font-size:38px;line-height:1.2">{name}</div><div class=g style="font-size:30px;line-height:1.25;margin-top:8px;font-weight:500">{sub}</div></div>''')
def masse(sub,pic,lines,lab,c1,c2):
    k=lambda t,h,v,u:f'<div class="a c f" style="left:1290px;top:{t}px;width:610px;height:720px"><div class=g style="font-size:40px">{h}</div><div style="font-weight:700;font-size:54px;margin:26px 0">{v}</div>'+(f'<div class=b style="font-size:40px;font-weight:500">{u}</div>' if u else '')+'</div>'
    return P(2000,2000,pg,f'''<h1 class=a style="top:145px;width:2000px;text-align:center;font-size:80px">Passt <span class=b>unter Ihre Spüle</span></h1><div class="a g" style="top:260px;width:2000px;text-align:center;font-size:40px">{sub}</div>
<div class=a style="left:100px;top:400px;width:1140px;height:1480px;border-radius:44px;background:{pan}"></div>{pic}<svg class=a style="left:0;top:0" width=2000 height=2000 stroke="#046afa" stroke-width=6 stroke-linecap=round>{lines}</svg>{lab}{k(400,*c1)}{k(1160,*c2)}''')
def ln(q,r):
    q=np.array(q);r=np.array(r);t=(r-q)/np.linalg.norm(r-q);o=np.array([-t[1],t[0]])*24
    L=lambda u,v:f'<line x1={u[0]} y1={u[1]} x2={v[0]} y2={v[1]} />'
    return L(q,r)+L(q-o,q+o)+L(r-o,r+o)
lb=lambda x,y,t,s='',rot=0:f'<div class="a b" style="left:{x}px;top:{y}px;width:300px;text-align:center;font-weight:700;font-size:42px;{"transform:rotate(-90deg)" if rot else ""}">{t}</div>'+(f'<div class="a g" style="left:{x}px;top:{y+57}px;width:300px;text-align:center;font-size:32px">{s}</div>' if s else '')
def red(sub,p1,w1,p2,w2):
    x1=(2000-w1-w2-40)//2
    return P(2000,2000,f"url({b('bg_red.jpg')})",f'''<h1 class=a style="top:150px;width:2000px;text-align:center;font-size:88px"><span class=b>Reduziert</span> unerwünschte Stoffe</h1><div class="a g" style="top:285px;width:2000px;text-align:center;font-size:44px">{sub}</div>
{ci(530,'CaCO<sub style="font-size:48px;line-height:0">3</sub>','Kalk')}{ci(1110,'Cl','Chlor')}{pi(x1,w1,p1)}{pi(x1+w1+40,w2,p2)}<div class=a style="top:1872px;width:2000px;text-align:center;font-size:36px">Die Reduktion hängt von der Wasserqualität und vom Zustand der Filter ab.</div>''')
def tech(v):return P(2000,820,pg,hd('BETRIEB &amp; TECHNIK','Technische Daten auf einen Blick').replace('top:46px','top:62px').replace('top:90px','top:104px')+''.join(f'<div class="a c" style="left:{100+i%2*910}px;top:{230+i//2*260}px;width:890px;height:240px;padding:44px 56px"><div class=b style="font-weight:700;font-size:78px;line-height:1.1;white-space:nowrap">{a}</div><div style="font-size:38px;margin-top:14px;font-weight:500">{t}</div></div>' for i,(a,t) in enumerate(v)))
J={}
# --- Midea 600
J['Zestaw_5908027503694_de_galeria_01_v2']=zest(f'<img class=a src="{b("m600/m600_cut.png")}" style="height:940px;left:252px;top:420px;{sh}">','Umkehrosmose-Anlage Midea&nbsp;600&nbsp;GPD','ohne Tank, mit WLAN, Netzteil, Filterkartuschen und Montagezubehör')
J['Filtr_M600_de_galeria_Reduziert']=red('durch zwei Umkehrosmose-Membranen und PCB-Vorfilter','Schwermetalle',650,'Sand und Rost',650)
k=1090/2515;X,Y=300,520;f=2.56;p=lambda x,y,dx=0,dy=0:(X+(x*f-265)*k+dx,Y+(y*f-46)*k+dy)
J['Filtr_M600_de_galeria_Masse']=masse('Nur 15 cm breit – stehend oder liegend eingebaut',f'<img class=a src="{b("m600/m600_body.png")}" style="left:{X}px;top:{Y}px;height:1090px">',
 ln(p(714,63,62),p(708,942,68))+ln(p(105,786,-26,50),p(541,1000,-26,50))+ln(p(541,1000,14,54),p(708,942,14,54)),
 lb(975,1060,'400 mm','',1)+lb(275,1590,'420 mm','Tiefe')+lb(815,1690,'150 mm','Breite'),('Filtereinheit','150 × 420 × 400','mm (B × T × H)'),('Bauweise','Ohne Tank','ca. 9 kg'))
J['Filtr_M600_de_RC_07_Zestaw']=tech([('1,5–6 bar','Betriebsdruck'),('5–38 °C','Wassertemperatur'),('bis 1,5 l/min','Filterleistung (600 GPD)'),('230 V','50 Hz, Netzteil im Set')])
J['Filtr_M600_de_RC_08_Zestaw']=P(2000,820,f"url({b('bg8.jpg')})",rc8(dict(w=['WARTUNG','Einfache Wartung','Kartuschen ohne Werkzeug wechseln, die App erinnert','6–12 Monate*','PCB-Vorfilter, bis 3.600 l','12–24 Monate*','Membranen, bis 7.200 l','* Herstellerangabe, abhängig von Wasserqualität und Verbrauch'])))
# --- DAFI
J['Zestaw_5908027500747_de_galeria_01_v2']=zest(f'<img class=a src="{b("dafi/filtr.png")}" style="height:960px;left:215px;top:410px;{sh}"><img class=a src="{b("dafi/timestrip.png")}" style="height:300px;left:760px;top:640px;{sh}"><img class=a src="{b("dafi/led.png")}" style="width:400px;left:670px;top:1085px;{sh}">','Wasserfilter DAFI Flow&nbsp;Comfort','mit LED-Wechselanzeige (inkl. 2 × AAA), Timestrip und Filteranschluss')
J['Filtr_DAFI_de_galeria_Reduziert']=red('durch Ionenaustauscherharz und Aktivkohle aus Kokosschalen','Kupfer und Blei',690,'Sand und Partikel',740)
h=1120;w=h*752/2119;X,Y=430,530
J['Filtr_DAFI_de_galeria_Masse']=masse('Kompakter Filter für den Küchenunterschrank',f'<img class=a src="{b("dafi/wklad.png")}" style="left:{X}px;top:{Y}px;height:{h}px;{sh}">',
 ln((X+w+75,Y),(X+w+75,Y+h))+ln((X,Y+h+60),(X+w*.915,Y+h+60)),lb(int(X+w+15),1060,'275 mm','',1)+lb(int(X+w*.457-150),Y+h+95,'110 mm','Durchmesser'),('Filterkartusche','110 × 275','mm (Ø × H)'),('Montage','Unter der Spüle','ohne Installateur'))
x=dict(k="SO FUNKTIONIERT'S",h='4 Filterschichten in einer Kartusche',a=['Vorfilter &amp; Enthärtung','Vlies','Sand, Schwebstoffe, Partikel','Ionenaustauscherharz','Wasserhärte, Kupfer und Blei','',''],o=['Aktivkohle','Kokos-Kohleblock','reduziert Chlor und organische Stoffe','Alles in einer Kartusche'],t=['Ausstattung','LED-Wechselanzeige','erinnert an den Kartuschenwechsel','Einstellbare Enthärtung','Stufe passend zur Wasserhärte','Kein Abwasser','das gesamte Wasser wird genutzt'])
r=rc2(x);old='<div class=a style="left:40px;top:408px;right:20px">';i=r.index(old);j=r.index('</div></div>',i)+12
r=(r[:i]+it(400,3,'Feinvlies','hält restliche Partikel zurück')+r[j:]).replace('font-size:32px">3</div><div class=a style="left:122px;top:106px','font-size:32px">4</div><div class=a style="left:122px;top:106px')
J['Filtr_DAFI_de_RC_02_Zestaw']=P(2000,820,f"url({b('bg2.jpg')})",r)
J['Filtr_DAFI_de_RC_07_Zestaw']=tech([('2–6 bar','Betriebsdruck'),('4–30 °C','Wassertemperatur'),('bis 4,3 l/min','Durchfluss, je nach Wasserdruck'),('275 × 110 mm','Filterkartusche')])
J['Filtr_DAFI_de_RC_08_Zestaw']=P(2000,820,f"url({b('bg8.jpg')})",rc8(dict(w=['WARTUNG','Einfache Wartung','Die LED-Anzeige erinnert an den Kartuschenwechsel','bis 12 Monate*','Nutzungsdauer Kartusche','bis 1.500 l*','Kapazität der Kartusche','* Herstellerangabe, abhängig von Wasserhärte, Qualität und Verbrauch'])))
D=lambda n:('m600/' if 'M600' in n or '503694' in n else 'dafi/')+n+'.jpg'
with sync_playwright() as pw:
    g=pw.chromium.launch(executable_path='/usr/bin/google-chrome').new_page()
    for n,(w,h,x) in J.items():
        g.set_viewport_size({'width':w,'height':h});g.set_content('<!DOCTYPE html><meta charset=utf8><body>'+x);g.evaluate('document.fonts.ready');g.wait_for_timeout(250);g.screenshot(path=D(n),type='jpeg',quality=92)
        q=g.evaluate("[...document.querySelectorAll('h1,.c')].filter(e=>e.scrollWidth>e.clientWidth+1||e.scrollHeight>e.clientHeight+1).map(e=>e.innerText.slice(0,60))")
        if q:print('ZA DLUGIE',n,q)
B=R+'Bateria_HighFlex_Gold_gebuerstet_de_';K=R+'Bateria_5907246683965_de_galeria_';o=lambda f,s:Image.open(f).convert('RGB').resize(s,Image.LANCZOS)
for m,e,t in(('M600','5908027503694','Midea_600GPD'),('DAFI','5908027500747','DAFI')):
    S=Image.new('RGB',(1400,586*5-12),'white')
    for i,f in enumerate([R+'Filtr_M600_de_RC_02.jpg' if m=='M600' else D('Filtr_DAFI_de_RC_02_Zestaw'),B+'RC_01.jpg',D(f'Filtr_{m}_de_RC_07_Zestaw'),B+'RC_02.jpg',D(f'Filtr_{m}_de_RC_08_Zestaw')]):S.paste(o(f,(1400,574)),(0,i*586))
    S.save(f'{m.lower()}/{t}_Rich_Content_DE.jpg',quality=90)
    S=Image.new('RGB',(2720,1800),'white')
    for i,f in enumerate([D(f'Zestaw_{e}_de_galeria_01_v2'),D(f'Filtr_{m}_de_galeria_Reduziert'),D(f'Filtr_{m}_de_galeria_Masse'),K+'Kueche.jpg',K+'Masse.jpg']):S.paste(o(f,(893,893)),(i%3*913,i//3*907))
    S.save(f'{m.lower()}/{t}_galeria_DE.jpg',quality=90)
