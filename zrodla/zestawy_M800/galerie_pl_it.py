# Galerie Midea 800GPD PL i IT (bez kranika) na bazie plansz Morion 102S w tym samym języku
import json,re,subprocess,base64,os
from PIL import Image
from playwright.sync_api import sync_playwright
RP='/home/claude/repo/arizone-grafiki/';O=json.load(open('m800.json'));F=set(open('/tmp/l.txt').read().split('\n'))
for e,s in (('5908027505940','5908027505384'),('5908027505957','5908027505391'),('5908027505964','5908027505407')):O.setdefault(e,{})['don']=s
for e,s in (('5908027506060','5908027505551'),('5908027506169','5908027505568'),('5908027506268','5908027505575'),('5908027506299','5908027505582')):O.setdefault(e,{})['don']=s
src=open('build.py').read();b=lambda f:'data:image/%s;base64,'%('png' if f.endswith('png') else 'jpeg')+base64.b64encode(open(f,'rb').read()).decode()
CSS=src.split("CSS='''")[1].split("'''")[0];pan='#e2ebf4';pg='#dfe6f3';cut=b('m800_cut.png')
P=lambda w,h,bg,x:f'<!DOCTYPE html><meta charset=utf8><body><style>{CSS}body{{width:{w}px;height:{h}px;background:{bg}}}</style>{x}'
tz=src.split("J['Zestaw_5908027503229_de_galeria_01']=")[1].split('# wymiary')[0].strip()
import numpy as np
blok=src[src.index('k=1000/912'):src.index("J['Filtr_M800_de_RC_07_Zestaw']")].split("hd=lambda")[0]
import cv2;z=cv2.imread(RP+'de/Zestaw_5907246687222_de_galeria_01.jpg') if os.path.exists(RP+'de/Zestaw_5907246687222_de_galeria_01.jpg') else None
if z is not None:pg='#%02x%02x%02x'%tuple(int(v) for v in z[20,20][::-1])
T={'pl':{'Umkehrosmose-Anlage Midea&nbsp;800&nbsp;GPD':'Filtr odwróconej osmozy Midea&nbsp;800&nbsp;GPD','ohne Tank, mit Netzteil, Wechselanzeige und Montagezubehör':'bez zbiornika, z zasilaczem, wskaźnikiem wymiany i elementami montażowymi',
'Passt <span class=b>unter Ihre Spüle</span>':'Mieści się <span class=b>pod zlewem</span>','Platzsparender Einbau im Küchenunterschrank':'Kompaktowy montaż w szafce kuchennej','>Breite<':'>Szerokość<','>Tiefe<':'>Głębokość<','Filtereinheit':'Jednostka filtrująca','(B × T × H)':'(szer. × gł. × wys.)','Bauweise':'Konstrukcja','Ohne Tank':'Bez zbiornika',
'<span class=b>Reduziert</span> unerwünschte Stoffe':'<span class=b>Redukuje</span> niepożądane substancje','durch Umkehrosmose-Membran und PAC-Filter':'dzięki membranie osmotycznej i filtrowi PAC',"'Kalk'":"'Kamień'","'Schwermetalle'":"'Metale ciężkie'","'Sand und Rost'":"'Piasek i rdza'",'Die Reduktion hängt von der Wasserqualität und vom Zustand der Filter ab.':'Redukcja zależy od jakości wody i stanu filtrów.'},
'it':{'Umkehrosmose-Anlage Midea&nbsp;800&nbsp;GPD':'Impianto a osmosi inversa Midea&nbsp;800&nbsp;GPD','ohne Tank, mit Netzteil, Wechselanzeige und Montagezubehör':'senza serbatoio, con alimentatore, indicatore di cambio filtri e accessori di montaggio',
'Passt <span class=b>unter Ihre Spüle</span>':'Sta <span class=b>sotto il lavello</span>','Platzsparender Einbau im Küchenunterschrank':'Installazione salvaspazio nel mobile della cucina','>Breite<':'>Larghezza<','>Tiefe<':'>Profondità<','Filtereinheit':'Unità filtrante','(B × T × H)':'(L × P × A)','Bauweise':'Struttura','Ohne Tank':'Senza serbatoio',
'<span class=b>Reduziert</span> unerwünschte Stoffe':'<span class=b>Riduce</span> le sostanze indesiderate','durch Umkehrosmose-Membran und PAC-Filter':'con membrana a osmosi inversa e filtro PAC',"'Kalk'":"'Calcare'","'Chlor'":"'Cloro'","'Schwermetalle'":"'Metalli pesanti'","'Sand und Rost'":"'Sabbia e ruggine'",'Die Reduktion hängt von der Wasserqualität und vom Zustand der Filter ab.':"La riduzione dipende dalla qualità dell'acqua e dallo stato dei filtri."}}
def tr(s,l):
    for a,c in T[l].items(): s=s.replace(a,c.replace("dall'acqua","dall’acqua").replace("dell'acqua","dell’acqua"))
    return s
don={};brak=[]
for l in T:
    for e,o in O.items():
        c=[f'{l}/Zestaw_{o["don"]}_{l}_galeria_01{v}.jpg' for v in('_v2','')];h=[x for x in c if x in F]
        if h:don[l,e]=h[0]
        else:brak.append((l,e,o['don']))
print(len(don),'brak:',brak)
subprocess.run(['git','checkout','HEAD','--']+sorted(set(don.values())),cwd=RP,check=True,capture_output=True)
from PIL import ImageDraw
with sync_playwright() as pw:
    g=pw.chromium.launch(executable_path='/usr/bin/google-chrome').new_page(viewport={'width':2000,'height':2000})
    def shot(h,p):g.set_content(h);g.evaluate('document.fonts.ready');g.wait_for_timeout(150);g.screenshot(path=p,type='jpeg',quality=92)
    for l in T:
        R=RP+l+'/';J={};exec(tr(blok,l),globals())
        shot(J['Filtr_M800_de_galeria_Masse'],R+f'Filtr_M800_{l}_galeria_Masse.jpg');shot(J['Filtr_M800_de_galeria_Reduziert'],R+f'Filtr_M800_{l}_galeria_Reduziert.jpg')
        ts=re.sub(r"b\(R\+'Zestaw_5907246687222_de_galeria_01.jpg'\)","b(RP+DON)",tr(tz,l));gal=[]
        RAW='https://raw.githubusercontent.com/marszewskibartek-cell/arizone-grafiki/main/'
        ke={x[:13]:re.findall(r'\S+Bateria_\d+_de_galeria_\w+\.jpg',x) for x in open('zestawy_M800_DE_galeria.txt')}
        for e in sorted(O):
            if (l,e) not in don: continue
            DON=don[l,e];shot(eval(ts),R+f'Zestaw_{e}_{l}_galeria_01.jpg')
            gal.append(f'{e} | '+' '.join([RAW+f'{l}/{n}' for n in(f'Zestaw_{e}_{l}_galeria_01.jpg',f'Filtr_M800_{l}_galeria_Reduziert.jpg',f'Filtr_M800_{l}_galeria_Masse.jpg')]+ke[e]))
        open(RP+f'zadania/zestawy_M800_{l.upper()}_galeria.txt','w').write('\n'.join(gal)+'\n');print(l,len(gal))
        L=[x[:13] for x in gal];S=Image.new('RGB',(9*300,6*318),'white')
        for i,e in enumerate(L):S.paste(Image.open(R+f'Zestaw_{e}_{l}_galeria_01.jpg').resize((294,294)),(i%9*300,i//9*318+18));ImageDraw.Draw(S).text((i%9*300+4,i//9*318+3),e,fill='black')
        S.save(f'M800_53_zestawy_{l.upper()}.jpg',quality=88)
