import json,re,os,base64,subprocess,shutil,openpyxl,glob,cv2,sys
import numpy as np
from PIL import Image,ImageDraw
from playwright.sync_api import sync_playwright
RP='/home/claude/repo/arizone-grafiki/';F=set(open('/tmp/l.txt').read().split('\n'));RAW='https://raw.githubusercontent.com/marszewskibartek-cell/arizone-grafiki/main/'
m=json.load(open('m800s/meta.json'));E=sorted(m['don'])
b=lambda f:'data:image/%s;base64,'%('png' if f.endswith('png') else 'jpeg')+base64.b64encode(open(f,'rb').read()).decode()
src=open('build.py').read();CSS=src.split("CSS='''")[1].split("'''")[0]
P=lambda w,h,bg,x:f'<!DOCTYPE html><meta charset=utf8><body><style>{CSS}body{{width:{w}px;height:{h}px;background:{bg}}}</style>{x}'
bs=open('m800s/build_s.py').read();pan='#e2ebf4';cut=b('m800s/m800s_cut.png')
V=[(18.8,179),(492,21.6),(676,70.8),(671.2,1024.2),(489.3,1082.6),(20,849.4)];x0,y0,x1,y1=18,20,678,1084
z=cv2.imread(RP+'de/Zestaw_5907246687222_de_galeria_01.jpg');pg='#%02x%02x%02x'%tuple(int(v) for v in z[20,20][::-1])
tz=src.split("J['Zestaw_5908027503229_de_galeria_01']=")[1].split('# wymiary')[0].strip();exec(bs[bs.index('tz=tz.replace'):bs.index("J['Zestaw_5908027502475")])
masse=bs[bs.index('H=1000'):bs.index('rd=src')]
red=src[src.index('ci=lambda'):src.index('hd=lambda')].replace('Filtr_M800_de','Filtr_M800S_de').replace('durch Umkehrosmose-Membran und PAC-Filter','durch zwei Umkehrosmose-Membranen und PCB-Filter')
G=open('galerie_pl_it.py').read();T=eval(G[G.index("T={'pl'")+2:G.index('def tr(')])
T['pl'].update({'Umkehrosmose-Anlage Midea&nbsp;800&nbsp;GPD&nbsp;Smart':'Filtr odwróconej osmozy Midea&nbsp;800&nbsp;GPD&nbsp;Smart','ohne Tank, mit WLAN, Netzteil und Montagezubehör':'bez zbiornika, z Wi-Fi, zasilaczem i&nbsp;elementami montażowymi','durch zwei Umkehrosmose-Membranen und PCB-Filter':'dzięki dwóm membranom osmotycznym i filtrowi PCB','Breite':'Szerokość','Tiefe':'Głębokość'})
T['it'].update({'Umkehrosmose-Anlage Midea&nbsp;800&nbsp;GPD&nbsp;Smart':'Impianto a osmosi inversa Midea&nbsp;800&nbsp;GPD&nbsp;Smart','ohne Tank, mit WLAN, Netzteil und Montagezubehör':'senza serbatoio, con Wi-Fi, alimentatore e accessori di montaggio','durch zwei Umkehrosmose-Membranen und PCB-Filter':'con due membrane a osmosi inversa e filtro PCB','Breite':'Larghezza','Tiefe':'Profondità'})
def tr(s,l):
    for a,c in sorted(T.get(l,{}).items(),key=lambda t:-len(t[0])):s=s.replace(a,c.replace("ll'acqua","ll’acqua"))
    return s
don={}
for l in('de','pl','it'):
    for e in E:
        d=m['don'][e];c=[f'{l}/Zestaw_{x}_{l}_galeria_01{v}.jpg' for x in(d,{'5908027506039':'5908027505551','5908027506138':'5908027505568','5908027506237':'5908027505575','5908027506282':'5908027505582'}.get(d,d)) for v in(('','_v2') if l=='de' else ('_v2',''))]
        h=[x for x in c if x in F]
        if h:don[l,e]=h[0]
        else:print('brak bazy',l,e,d)
subprocess.run(['git','checkout','HEAD','--']+sorted(set(don.values())),cwd=RP,check=True,capture_output=True)
# --- banery językowe
J0=open('jezyki.py').read();T8=eval(J0[J0.index("T={\n")+2:J0.index('hd=lambda')])
U={'cs':dict(m=('Obojí v kartuši PCB','chrání membrány'),o=('2 × membrána 400 GPD','celkem 800 GPD – rozpuštěné látky odcházejí do odpadu'),w=('Ovládání přes Wi-Fi','stav filtrů a TDS v aplikaci'),p='80 W, zdroj v sadě',s='Aplikace ukazuje stav filtrů',k='Filtr PCB, až 3 600 l',r='Membrány, až 7 200 l',a=['Midea 800 GPD Smart: 3 stupně filtrace – PP pěna, aktivní uhlí a 2 membrány, bez nádrže','technické údaje','údržba: filtr PCB 6–12 měsíců, membrány 12–24 měsíců']),
'sk':dict(m=('Oboje v kartuši PCB','chráni membrány'),o=('2 × membrána 400 GPD','spolu 800 GPD – rozpustené látky odchádzajú do odpadu'),w=('Ovládanie cez Wi-Fi','stav filtrov a TDS v aplikácii'),p='80 W, zdroj v súprave',s='Aplikácia ukazuje stav filtrov',k='Filter PCB, až 3 600 l',r='Membrány, až 7 200 l',a=['Midea 800 GPD Smart: 3 stupne filtrácie – PP pena, aktívne uhlie a 2 membrány, bez nádrže','technické údaje','údržba: filter PCB 6–12 mesiacov, membrány 12–24 mesiacov']),
'pl':dict(m=('Oba we wkładzie PCB','chroni membrany'),o=('2 × membrana 400 GPD','razem 800 GPD – rozpuszczone substancje trafiają do odpływu'),w=('Sterowanie przez Wi-Fi','stan filtrów i TDS w aplikacji'),p='80 W, zasilacz w zestawie',s='Aplikacja pokazuje stan filtrów',k='Filtr PCB, do 3600 l',r='Membrany, do 7200 l',a=['Midea 800 GPD Smart: 3 stopnie filtracji – pianka PP, węgiel aktywny i 2 membrany, bez zbiornika','dane techniczne','konserwacja: filtr PCB 6–12 miesięcy, membrany 12–24 miesiące']),
'it':dict(m=('Entrambi nella cartuccia PCB','protegge le membrane'),o=('2 × membrana 400 GPD','in totale 800 GPD – le sostanze disciolte vanno allo scarico'),w=('Controllo via Wi-Fi',"stato dei filtri e TDS nell'app"),p='80 W, alimentatore incluso',s="L'app mostra lo stato dei filtri",k='Filtro PCB, fino a 3.600 l',r='Membrane, fino a 7.200 l',a=['Midea 800 GPD Smart: 3 stadi di filtrazione – PP, carbone attivo e 2 membrane, senza serbatoio','dati tecnici','manutenzione: filtro PCB 6–12 mesi, membrane 12–24 mesi']),
'fr':dict(m=('Les deux dans la cartouche PCB','protège les membranes'),o=('2 × membrane 400 GPD',"800 GPD au total – les substances dissoutes partent à l'égout"),w=('Contrôle par Wi-Fi',"état des filtres et TDS dans l'appli"),p='80 W, bloc secteur fourni',s="L'application affiche l'état des filtres",k="Filtre PCB, jusqu'à 3 600 l",r="Membranes, jusqu'à 7 200 l",a=['Midea 800 GPD Smart : 3 étapes de filtration – PP, charbon actif et 2 membranes, sans réservoir','données techniques','entretien : filtre PCB 6–12 mois, membranes 12–24 mois']),
'nl':dict(m=('Beide in de PCB-cartridge','beschermt de membranen'),o=('2 × membraan 400 GPD','samen 800 GPD – opgeloste stoffen gaan naar de afvoer'),w=('Bediening via wifi','filterstatus en TDS in de app'),p='80 W, voeding meegeleverd',s='De app toont de filterstatus',k='PCB-filter, tot 3.600 l',r='Membranen, tot 7.200 l',a=['Midea 800 GPD Smart: 3 filterfasen – PP-schuim, actieve kool en 2 membranen, zonder tank','technische gegevens','onderhoud: PCB-filter 6–12 maanden, membranen 12–24 maanden']),
'es':dict(m=('Ambos en el cartucho PCB','protege las membranas'),o=('2 × membrana 400 GPD','800 GPD en total – las sustancias disueltas van al desagüe'),w=('Control por wifi','estado de los filtros y TDS en la app'),p='80 W, fuente de alimentación incluida',s='La app muestra el estado de los filtros',k='Filtro PCB, hasta 3.600 l',r='Membranas, hasta 7.200 l',a=['Midea 800 GPD Smart: 3 etapas de filtración – PP, carbón activo y 2 membranas, sin depósito','datos técnicos','mantenimiento: filtro PCB 6–12 meses, membranas 12–24 meses'])}
fn=J0[J0.index('hd=lambda'):J0.index("M={'fr'")].replace("'1–6,9 bar'","'1–4 bar'").replace("'126 l/h'","'120 l/h'");exec(fn)
zapas=open('zapas.py').read()
alt={};D='/tmp/claude-tool-results/906e0207-50a1-5d2f-a399-01b32e2c2f6d/'
srcs=glob.glob(D+'mcp-Google_Drive-blob-1798105*.xlsx')+['RC_M800_%s.xlsx'%k for k in('PL','CS','SK','IT','FR','NL','ES')]
for f in srcs:
    for s in openpyxl.load_workbook(f):
        for r in s.values:
            for c in r:
                if c and '"blocks"' in str(c):
                    for q in json.loads(c)['blocks']:
                        u=q['data'].get('url','')
                        if 'Bateria' in u and re.search(r'(?:/main/|ADRES}/)\w\w/',u):alt[re.split(r'/main/|ADRES}/',u)[1]]=q['data']['alt']
def za(p):
    if p in alt:return alt[p]
    n=re.search(r'Bateria_(FLEXIBLE|Pizaro|Vera|LINKO|RETRO_2)_',p)
    for w in('VENOM_2','HighFlex','NORDIC'):
        v=n and alt.get(p.replace(n[1],w,1))
        if v:return v.replace(w.replace('_',' '),n[1].replace('_',' '))
new=[];zle=[]
with sync_playwright() as pw:
    g=pw.chromium.launch(executable_path='/usr/bin/google-chrome').new_page()
    def shot(h,p,w=2000,hh=2000):
        g.set_viewport_size({'width':w,'height':hh});g.set_content(h);g.evaluate('document.fonts.ready');g.wait_for_timeout(150);g.screenshot(path=RP+p,type='jpeg',quality=92);new.append(p)
        return g.evaluate("[...document.querySelectorAll('h1,.c')].filter(e=>e.scrollWidth>e.clientWidth+1||e.scrollHeight>e.clientHeight+1||e.getBoundingClientRect().right>1960).map(e=>e.innerText.slice(0,60))")
    if 'banery' in sys.argv or len(sys.argv)<2:
      for l,u in U.items():
        x=T8[l];x['a'][5:7]=u['m'];x['o'][1:3]=u['o'];x['t'][5:7]=u['w'];x['d'][5]=u['p'];x['w'][2]=u['s'];x['w'][4]=u['k'];x['w'][6]=u['r']
        for n,h in(('02',P(2000,820,f"url({b('bg2.jpg')});background-size:100% 100%",rc2(x))),('07',P(2000,820,'#eef3f9',rc7(x))),('08',P(2000,820,f"url({b('bg8.jpg')});background-size:100% 100%",rc8(x)))):
            o=shot(h,f'{l}/Midea800S_RC_{n}_Zestaw.jpg',2000,820)
            if o:print('ZA DLUGIE',l,n,o)
    if 'galerie' in sys.argv or len(sys.argv)<2:
      for l in('de','pl','it'):
        J={};exec(tr(masse,l));exec(tr(red,l))
        for k in('Masse','Reduziert'):
            o=shot(J[f'Filtr_M800S_de_galeria_{k}'],f'{l}/Filtr_M800S_{l}_galeria_{k}.jpg')
        t=re.sub(r"b\(R\+'Zestaw_5907246687222_de_galeria_01.jpg'\)","b(RP+DON)",tr(tz,l));gal=[];v='_v2' if l=='de' else ''
        for e in E:
            DON=don[l,e];n=f'{l}/Zestaw_{e}_{l}_galeria_01{v}.jpg';o=shot(eval(t),n)
            gal.append(f'{e} | '+' '.join([RAW+n,RAW+f'{l}/Filtr_M800S_{l}_galeria_Reduziert.jpg',RAW+f'{l}/Filtr_M800S_{l}_galeria_Masse.jpg']+[RAW+'de/'+k for k in m['ke'][e]]))
        if l!='de':open(RP+f'zadania/zestawy_M800S_{l.upper()}_galeria.txt','w').write('\n'.join(gal)+'\n')
        else:assert open(RP+'zadania/zestawy_M800S_DE_galeria.txt').read()=='\n'.join(gal)+'\n'
        S=Image.new('RGB',(9*300,6*318),'white')
        for i,e in enumerate(E):S.paste(Image.open(RP+f'{l}/Zestaw_{e}_{l}_galeria_01{v}.jpg').resize((294,294)),(i%9*300,i//9*318+18));ImageDraw.Draw(S).text((i%9*300+4,i//9*318+3),e+'  '+m['sku'][e],fill='black')
        S.save(f'm800s/Midea_800GPD_Smart_54_zestawy_{l.upper()}.jpg',quality=88);print(l,len(gal))
for l in('07','08'):shutil.copy(f'm800s/Filtr_M800S_de_RC_{l}_Zestaw.jpg',RP+'de/');new.append(f'de/Filtr_M800S_de_RC_{l}_Zestaw.jpg')
Fn=F|set(new)
for l,u in U.items():
    wb=openpyxl.Workbook();s=wb.active;s.title='tresci';s.append(['ean','sku','rich_content','wersja'])
    A=[u['a'][0],('Midea 800 GPD Smart : ' if l=='fr' else 'Midea 800 GPD Smart, ')+u['a'][1]+(' ' if l=='fr' else ': ').replace(' ',' – ')+'1–4 bar, 4–38 °C, 120 l/h, 100–240 V','Midea 800 GPD Smart, '+u['a'][2]]
    for e in E:
        t=m['MAP'][m['tap'][e]];fs=[f'{l}/Midea800S_RC_02_Zestaw.jpg',f'{l}/{t}_{l}_RC_01.jpg',f'{l}/Midea800S_RC_07_Zestaw.jpg',f'{l}/{t}_{l}_RC_02.jpg',f'{l}/Midea800S_RC_08_Zestaw.jpg'];B=[]
        for i,f in enumerate(fs):
            a=A[i//2] if i%2==0 else za(f)
            if f not in Fn or not a or len(a)>100:zle.append((l,f,a))
            B.append({'type':'image','data':{'url':RAW+f,'mobileUrl':RAW+f,'alt':a},'separator':False})
        s.append([e,m['sku'][e],json.dumps({'version':'1.0','blocks':B},ensure_ascii=False),'24.12: zestawy Midea 800GPD Smart'])
    for c in s['A']:c.number_format='@'
    wb.save(f'm800s/RC_M800S_{l.upper()}.xlsx')
print('bledy RC:',len(zle),*sorted(set(map(str,zle)))[:20],sep='\n')
open('m800s/new.txt','w').write('\n'.join(sorted(set(new)))+'\n');print(len(set(new)))
kol=[p for p in new if p in F];print('nadpisane istniejace:',kol[:10])
S=Image.new('RGB',(2130,2100),'white')
for i,l in enumerate(U):
    for k,n in enumerate(('02','07','08')):S.paste(Image.open(f'{RP}{l}/Midea800S_RC_{n}_Zestaw.jpg').resize((705,289),Image.LANCZOS),(k*710,i*300))
S.save('/tmp/j.jpg',quality=90)
