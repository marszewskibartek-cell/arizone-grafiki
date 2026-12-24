# Próbka DE: Czysta Kropla UF (5907246680964, Z-1007), bateria HighFlex Gold gebürstet. Dane: opisy DE + zdjęcia Base. Bez osobnego kranika.
import re
R='/home/claude/ag/de/'
src0=open('/home/claude/ag/zrodla/zestawy_M600/build_m600_dafi.py').read()
head=src0.split("J={}\n",1)[0].replace("/home/claude/repo/arizone-grafiki/de/",R)
exec(head);J={}
E_='5907246680964';TS='/home/claude/ag/zrodla/zestawy_DAFI/timestrip.png'
J[f'Zestaw_{E_}_de_galeria_01_v2']=zest(f'<img class=a src="{b("ck/filtr.png")}" style="width:790px;left:115px;top:450px;{sh}"><img class=a src="{b(TS)}" style="height:330px;left:960px;top:1040px;{sh}">','Wasserfilter Czysta&nbsp;Kropla&nbsp;UF','5-stufig, mit Kartuschen, Timestrip-Wechselanzeige, Schlauch und Montagezubehör')
J['Filtr_CK_de_galeria_Reduziert']=red('durch Enthärtung, Aktivkohle und Ultrafiltration','Eisen',430,'Sand und Rost',650)
k=1000/1134;X,Y=300,540;p=lambda x,y,dx=0,dy=0:(X+x*k+dx,Y+y*k+dy)
J['Filtr_CK_de_galeria_Masse']=masse('5 Filterstufen in einem kompakten Gehäuse',f'<img class=a src="{b("ck/masse.png")}" style="left:{X}px;top:{Y}px;height:1000px;{sh}">',
 ln(p(803,100,70),p(803,1035,70))+ln(p(12,955,-14,70),p(655,1105,-14,70))+ln(p(690,1110,30,66),p(803,1035,30,66)),
 lb(1010,1040,'400 mm','',1)+lb(385,1650,'420 mm','Breite')+lb(925,1600,'200 mm','Tiefe'),('Filtergehäuse','420 × 200 × 400','mm (B × T × H)'),('Bauweise','Geschlossen','alle Kartuschen im Gehäuse'))
# RC 02: własny układ 2 + 2 + 1 stopień
col=lambda l,bg,fg,hc,h,i,foot:f'<div class="a c" style="left:{l}px;top:210px;width:580px;height:570px;background:{bg};color:{fg}"><div class=a style="left:40px;top:30px;font-weight:700;font-size:37px;color:{hc}">{h}</div>{i}<div class=a style="left:40px;bottom:46px;right:30px;font-weight:700;font-size:38px;line-height:1.2">{foot}</div></div>'
W=('#fff','#0b1f3a','#046afa')
J['Filtr_CK_de_RC_02_Zestaw']=P(2000,820,f"url({b('bg2.jpg')})",hd("SO FUNKTIONIERT'S",'5 Filterstufen – ohne Tank, ohne Strom')
 +col(100,*W,'Vorfiltration',it(110,1,'Vlies-Kartusche ACS-1','Sand, Rost und Schwebstoffe')+it(265,2,'Enthärtung ACR-2','senkt Wasserhärte und Eisengehalt'),'Weniger Kalk')
 +col(710,'#0b1f3a','#fff','#7fb0ff','Aktivkohle',it(110,3,'Kokos-Aktivkohle ACC-2','reduziert Chlor und organische Stoffe',1)+it(265,4,'Kohle + KDF ACC-3','verbessert Geschmack und Geruch',1),'Guter Geschmack')
 +col(1320,*W,'Ultrafiltration',it(110,5,'UF-Membran ACS-7','hält feinste Partikel zurück')+it(265,'✓','Mit Leitungsdruck','keine Pumpe, keine Steckdose nötig'),'Kein Abwasser'))
J['Filtr_CK_de_RC_07_Zestaw']=tech([('max. 3,5 bar','Betriebsdruck, sonst Druckminderer'),('5–42 °C','Wassertemperatur (Kaltwasser)'),('bis 1,9 l/min','Durchfluss, je nach Wasserdruck'),('1/2 Zoll','Wasseranschluss')])
J['Filtr_CK_de_RC_08_Zestaw']=P(2000,820,f"url({b('bg8.jpg')})",rc8(dict(w=['WARTUNG','Einfache Wartung','Timestrip zeigt, wann der Wechsel fällig ist','6 Monate*','4 Filterkartuschen','12 Monate*','UF-Membran','* Herstellerangabe, abhängig von Wasserqualität. Nach dem Wechsel 10 Minuten spülen, dann 5 bis 6 Stunden ruhen lassen.'])).replace('font-size:34px;margin-top:34px','font-size:33px;margin-top:34px'))
D=lambda n:'ck/'+n+'.jpg'
with sync_playwright() as pw:
    g=pw.chromium.launch(executable_path='/usr/bin/google-chrome').new_page()
    for n,(w,h,x) in J.items():
        g.set_viewport_size({'width':w,'height':h});g.set_content('<!DOCTYPE html><meta charset=utf8><body>'+x);g.evaluate('document.fonts.ready');g.wait_for_timeout(250);g.screenshot(path=D(n),type='jpeg',quality=92)
        q=g.evaluate("[...document.querySelectorAll('h1,.c')].filter(e=>e.scrollWidth>e.clientWidth+1||e.scrollHeight>e.clientHeight+1).map(e=>e.innerText.slice(0,60))")
        if q:print('ZA DLUGIE',n,q)
B=R+'Bateria_HighFlex_Gold_gebuerstet_de_';K=R+'Bateria_5907246683965_de_galeria_';o=lambda f,s:Image.open(f).convert('RGB').resize(s,Image.LANCZOS)
S=Image.new('RGB',(1400,586*5-12),'white')
for i,f in enumerate([D('Filtr_CK_de_RC_02_Zestaw'),B+'RC_01.jpg',D('Filtr_CK_de_RC_07_Zestaw'),B+'RC_02.jpg',D('Filtr_CK_de_RC_08_Zestaw')]):S.paste(o(f,(1400,574)),(0,i*586))
S.save('ck/Czysta_Kropla_Rich_Content_DE.jpg',quality=90)
S=Image.new('RGB',(2720,1800),'white')
for i,f in enumerate([D(f'Zestaw_{E_}_de_galeria_01_v2'),D('Filtr_CK_de_galeria_Reduziert'),D('Filtr_CK_de_galeria_Masse'),K+'Kueche.jpg',K+'Masse.jpg']):S.paste(o(f,(893,893)),(i%3*913,i//3*907))
S.save('ck/Czysta_Kropla_galeria_DE.jpg',quality=90)
