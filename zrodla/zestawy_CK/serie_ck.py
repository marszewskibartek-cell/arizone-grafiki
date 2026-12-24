# Seria: Czysta Kropla UF, 54 zestawy. Plansze DE/PL/IT, banery i treści RC w 8 językach. Bez kranika. Nic nie wysyła.
import json,re,os,subprocess,openpyxl
from PIL import Image,ImageDraw
from playwright.sync_api import sync_playwright
RP='/home/claude/ag/';Z=RP+'zrodla/';RAW='https://raw.githubusercontent.com/marszewskibartek-cell/arizone-grafiki/main/'
F=set(subprocess.run(['git','ls-tree','-r','--name-only','HEAD'],cwd=RP,capture_output=True,text=True).stdout.split('\n'))
mp=json.load(open('ck/mp.json'));O={}
fz=lambda j:re.search(r'/Bateria_([^/]+?)_de_RC_01\.jpg',j)[1]
for s in('M800','M800S'):
    subprocess.run(['git','checkout','-q','HEAD','--','zrodla/zestawy_'+s],cwd=RP,check=True)
    p=[Z+f'zestawy_{s}/{f}' for f in sorted(os.listdir(Z+'zestawy_'+s)) if re.fullmatch(r'RC_M800S?_DE\.xlsx',f)][0]
    v=list(openpyxl.load_workbook(p).active.values);i=v[0].index('rich_content')
    for r in v[1:]:O.setdefault(fz(r[i]),(s,str(r[0])))
M={e:(x[0],x[1],*O[x[1]]) for e,x in mp.items()};assert len(M)==54
print('spoza M800:',[(e,x) for e,x in M.items() if x[2]!='M800'])
def base(l,o):
    for n in(f'{l}/Zestaw_{o}_{l}_galeria_01_v2.jpg',f'{l}/Zestaw_{o}_{l}_galeria_01.jpg'):
        if n in F:return n
    raise SystemExit('brak bazy '+l+o)
B0=sorted({base(l,x[3]) for l in('de','pl','it') for x in M.values()});subprocess.run(['git','checkout','-q','HEAD','--']+B0,cwd=RP,check=True)
src=open('build_ck.py').read();src=src[src.index('import re'):src.index("D=lambda n:")]
src=src.replace("exec(head);J={}","head=head.replace(\"b(R+'Zestaw_5907246687222_de_galeria_01.jpg')\",\"b(BASE)\")\nfor _a,_c in TR:head=head.replace(_a,_c)\nexec(head,globals());J={}")
TR={'de':[],
'pl':[('Wasserfilter Czysta&nbsp;Kropla&nbsp;UF','Filtr do wody Czysta&nbsp;Kropla&nbsp;UF'),('5-stufig, mit Kartuschen, Timestrip-Wechselanzeige, Schlauch und Montagezubehör','5-stopniowy, z wkładami, wskaźnikiem Timestrip, wężykiem i elementami montażowymi'),('durch Enthärtung, Aktivkohle und Ultrafiltration','dzięki zmiękczaniu, węglowi aktywnemu i ultrafiltracji'),("'Eisen'","'Żelazo'"),('Sand und Rost','Piasek i rdza'),("'Kalk'","'Kamień'"),('5 Filterstufen in einem kompakten Gehäuse','5 stopni filtracji w kompaktowej obudowie'),("'Breite'","'Szerokość'"),("'Tiefe'","'Głębokość'"),('Filtergehäuse','Obudowa filtra'),('(B × T × H)','(szer. × gł. × wys.)'),("'Bauweise','Geschlossen','alle Kartuschen im Gehäuse'","'Konstrukcja','Zamknięta','wszystkie wkłady w środku'"),
('<span class=b>Reduziert</span> unerwünschte Stoffe','<span class=b>Redukuje</span> niepożądane substancje'),('Die Reduktion hängt von der Wasserqualität und vom Zustand der Filter ab.','Redukcja zależy od jakości wody i stanu filtrów.'),('Passt <span class=b>unter Ihre Spüle</span>','Mieści się <span class=b>pod zlewem</span>')],
'it':[('Wasserfilter Czysta&nbsp;Kropla&nbsp;UF','Filtro acqua Czysta&nbsp;Kropla&nbsp;UF'),('5-stufig, mit Kartuschen, Timestrip-Wechselanzeige, Schlauch und Montagezubehör','5 stadi, con cartucce, indicatore Timestrip, tubo e accessori di montaggio'),('durch Enthärtung, Aktivkohle und Ultrafiltration','con addolcimento, carbone attivo e ultrafiltrazione'),("'Eisen'","'Ferro'"),('Sand und Rost','Sabbia e ruggine'),("'Kalk'","'Calcare'"),("'Chlor'","'Cloro'"),('5 Filterstufen in einem kompakten Gehäuse','5 stadi di filtrazione in un corpo compatto'),("'Breite'","'Larghezza'"),("'Tiefe'","'Profondità'"),('Filtergehäuse','Corpo del filtro'),('(B × T × H)','(L × P × A)'),("'Bauweise','Geschlossen','alle Kartuschen im Gehäuse'","'Struttura','Chiusa','cartucce all’interno'"),
('<span class=b>Reduziert</span> unerwünschte Stoffe','<span class=b>Riduce</span> le sostanze indesiderate'),('Die Reduktion hängt von der Wasserqualität und vom Zustand der Filter ab.','La riduzione dipende dalla qualità dell’acqua e dallo stato dei filtri.'),('Passt <span class=b>unter Ihre Spüle</span>','Sta <span class=b>sotto il lavello</span>')]}
def boards(l):
    s=src
    for a,c in TR[l]:
        assert a in s or a in open(Z+'zestawy_M600/build_m600_dafi.py').read()+open(Z+'zestawy_M800/build.py').read(),(l,a);s=s.replace(a,c)
    ns={'BASE':RP+'de/Zestaw_5907246687222_de_galeria_01.jpg','TR':TR[l],'__name__':'x'};exec(s,ns);return ns
# h | wstępna, 1, opis, 2, opis, hasło | węgiel, 3, opis, 4, opis, hasło | UF, 5, opis, ciśnienie, opis, hasło | ciśnienie, temperatura, przepływ, przyłącze, max, do | serwis: podtytuł, 6 mies, 4 wkłady, 12 mies, UF, przypis
X={
'pl':['5 stopni filtracji – bez zbiornika, bez prądu',['Filtracja wstępna','Wkład z włókniny ACS-1','Piasek, rdza i zawiesiny','Zmiękczanie ACR-2','obniża twardość wody i zawartość żelaza','Mniej kamienia'],['Węgiel aktywny','Węgiel kokosowy ACC-2','redukuje chlor i substancje organiczne','Węgiel + KDF ACC-3','poprawia smak i zapach','Dobry smak'],['Ultrafiltracja','Membrana UF ACS-7','zatrzymuje najdrobniejsze cząstki','Na ciśnieniu z sieci','bez pompy i bez gniazdka','Bez ścieków'],['Ciśnienie, powyżej: reduktor','Temperatura (zimna woda)','Przepływ, zależnie od ciśnienia','Przyłącze wody','maks. 3,5 bar','do 1,9 l/min','1/2 cala'],['Timestrip pokazuje, kiedy wymienić wkłady','6 miesięcy*','4 wkłady filtrujące','12 miesięcy*','Membrana UF','* dane producenta, zależnie od jakości wody. Po wymianie płukać 10 minut, potem odstawić na 5–6 godzin.']],
'cs':['5 stupňů filtrace – bez nádrže, bez proudu',['Předfiltrace','Vláknitá kartuše ACS-1','Písek, rez a nečistoty','Změkčení ACR-2','snižuje tvrdost vody a obsah železa','Méně vodního kamene'],['Aktivní uhlí','Kokosové uhlí ACC-2','snižuje obsah chloru a organických látek','Uhlí + KDF ACC-3','zlepšuje chuť a vůni','Dobrá chuť'],['Ultrafiltrace','UF membrána ACS-7','zachytí nejjemnější částice','Tlak z vodovodu','bez čerpadla a bez zásuvky','Žádná odpadní voda'],['Provozní tlak, jinak reduktor','Teplota vody (studená voda)','Průtok podle tlaku vody','Připojení vody','max. 3,5 bar','až 1,9 l/min','1/2 palce'],['Timestrip ukáže, kdy je čas na výměnu','6 měsíců*','4 filtrační kartuše','12 měsíců*','UF membrána','* údaj výrobce, podle kvality vody. Po výměně 10 minut proplachujte, pak nechte 5 až 6 hodin odstát.']],
'sk':['5 stupňov filtrácie – bez nádrže, bez prúdu',['Predfiltrácia','Vláknitá kartuša ACS-1','Piesok, hrdza a nečistoty','Zmäkčenie ACR-2','znižuje tvrdosť vody a obsah železa','Menej vodného kameňa'],['Aktívne uhlie','Kokosové uhlie ACC-2','znižuje obsah chlóru a organických látok','Uhlie + KDF ACC-3','zlepšuje chuť a vôňu','Dobrá chuť'],['Ultrafiltrácia','UF membrána ACS-7','zachytí najjemnejšie častice','Tlak z vodovodu','bez čerpadla a bez zásuvky','Žiadna odpadová voda'],['Prevádzkový tlak, inak reduktor','Teplota vody (studená voda)','Prietok podľa tlaku vody','Pripojenie vody','max. 3,5 bar','až 1,9 l/min','1/2 palca'],['Timestrip ukáže, kedy je čas na výmenu','6 mesiacov*','4 filtračné kartuše','12 mesiacov*','UF membrána','* údaj výrobcu, podľa kvality vody. Po výmene 10 minút preplachujte, potom nechajte 5 až 6 hodín odstáť.']],
'it':['5 stadi di filtrazione – senza serbatoio, senza corrente',['Prefiltrazione','Cartuccia in TNT ACS-1','Sabbia, ruggine e sospensioni','Addolcimento ACR-2','riduce la durezza e il contenuto di ferro','Meno calcare'],['Carbone attivo','Carbone di cocco ACC-2','riduce cloro e sostanze organiche','Carbone + KDF ACC-3','migliora gusto e odore','Buon gusto'],['Ultrafiltrazione','Membrana UF ACS-7','trattiene le particelle più fini','Pressione di rete','senza pompa e senza presa elettrica','Nessuno scarico'],['Pressione, oltre serve un riduttore','Temperatura (acqua fredda)','Portata, in base alla pressione',"Attacco dell'acqua",'max 3,5 bar','fino a 1,9 l/min','1/2 pollice'],['Timestrip indica quando cambiare le cartucce','6 mesi*','4 cartucce filtranti','12 mesi*','Membrana UF',"* dato del produttore, in base alla qualità dell'acqua. Dopo il cambio sciacquare 10 minuti, poi lasciare riposare 5–6 ore."]],
'fr':['5 étapes de filtration – sans réservoir ni électricité',['Préfiltration','Non-tissé ACS-1','Sable, rouille et particules','Adoucissement ACR-2',"réduit la dureté de l'eau et le fer",'Moins de calcaire'],['Charbon actif','Charbon de coco ACC-2','réduit le chlore et les substances organiques','Charbon + KDF ACC-3',"améliore le goût et l'odeur",'Bon goût'],['Ultrafiltration','Membrane UF ACS-7','retient les particules les plus fines','Pression du réseau','sans pompe ni prise électrique','Sans eau rejetée'],['Pression, au-delà : réducteur',"Température (eau froide)",'Débit, selon la pression',"Raccord d'eau",'max. 3,5 bar',"jusqu'à 1,9 l/min",'1/2 pouce'],['Timestrip indique quand changer les cartouches','6 mois*','4 cartouches filtrantes','12 mois*','Membrane UF',"* selon le fabricant et la qualité de l'eau. Après le changement, rincer 10 minutes puis laisser reposer 5 à 6 heures."]],
'nl':['5 filterstappen – zonder tank, zonder stroom',['Voorfiltratie','Vliescartridge ACS-1','Zand, roest en zwevende deeltjes','Ontharding ACR-2','verlaagt de hardheid en het ijzergehalte','Minder kalk'],['Actieve kool','Kokoskool ACC-2','vermindert chloor en organische stoffen','Kool + KDF ACC-3','verbetert smaak en geur','Goede smaak'],['Ultrafiltratie','UF-membraan ACS-7','houdt de fijnste deeltjes tegen','Op leidingdruk','geen pomp en geen stopcontact nodig','Geen afvalwater'],['Werkdruk, anders drukregelaar','Watertemperatuur (koud water)','Doorstroming, naar waterdruk','Wateraansluiting','max. 3,5 bar','tot 1,9 l/min','1/2 inch'],['Timestrip toont wanneer u moet vervangen','6 maanden*','4 filtercartridges','12 maanden*','UF-membraan','* opgave fabrikant, afhankelijk van de waterkwaliteit. Na het vervangen 10 minuten spoelen, daarna 5 tot 6 uur laten rusten.']],
'es':['5 etapas de filtración – sin depósito ni electricidad',['Prefiltración','Cartucho no tejido ACS-1','Arena, óxido y partículas','Ablandamiento ACR-2','reduce la dureza del agua y el hierro','Menos cal'],['Carbón activo','Carbón de coco ACC-2','reduce el cloro y las sustancias orgánicas','Carbón + KDF ACC-3','mejora el sabor y el olor','Buen sabor'],['Ultrafiltración','Membrana UF ACS-7','retiene las partículas más finas','Presión de la red','sin bomba y sin enchufe','Sin agua residual'],['Presión; si es mayor, reductor','Temperatura (agua fría)','Caudal, según la presión','Conexión de agua','máx. 3,5 bar','hasta 1,9 l/min','1/2 pulgada'],['Timestrip indica cuándo cambiar los cartuchos','6 meses*','4 cartuchos filtrantes','12 meses*','Membrana UF','* dato del fabricante, según la calidad del agua. Tras el cambio, enjuagar 10 minutos y dejar reposar 5–6 horas.']]}
A={'de':['5 Filterstufen – Vorfilter, Aktivkohle und UF-Membran, ohne Tank','Technik','Wartung: Kartuschen alle 6 Monate, UF-Membran alle 12 Monate'],'pl':['5 stopni – filtr wstępny, węgiel aktywny i membrana UF, bez zbiornika','dane','serwis: wkłady co 6 miesięcy, membrana UF co 12 miesięcy'],'cs':['5 stupňů – předfiltr, aktivní uhlí a UF membrána, bez nádrže','technické údaje','údržba: kartuše po 6 měsících, UF membrána po 12 měsících'],'sk':['5 stupňov – predfilter, aktívne uhlie a UF membrána, bez nádrže','technické údaje','údržba: kartuše po 6 mesiacoch, UF membrána po 12 mesiacoch'],'it':['5 stadi – prefiltro, carbone attivo e membrana UF, senza serbatoio','dati tecnici','manutenzione: cartucce ogni 6 mesi, membrana UF ogni 12 mesi'],'fr':['5 étapes – préfiltre, charbon actif et membrane UF, sans réservoir','données techniques','entretien : cartouches tous les 6 mois, membrane UF tous les 12 mois'],'nl':['5 stappen – voorfilter, actieve kool en UF-membraan, zonder tank','technische gegevens','onderhoud: cartridges om de 6 maanden, UF-membraan om de 12'],'es':['5 etapas – prefiltro, carbón activo y membrana UF, sin depósito','datos técnicos','mantenimiento: cartuchos cada 6 meses, membrana UF cada 12 meses']}
J0=open(Z+'zestawy_M800/jezyki.py').read();T8=eval(J0[J0.index("T={\n")+2:J0.index('hd=lambda')]);new=[]
g8={}
for s in('M800','M800S'):
    for x in open(RP+f'zadania/zestawy_{s}_DE_galeria.txt'):g8[x[:13]]=re.findall(r'\S+Bateria_\d+_de_galeria_\w+\.jpg',x)
with sync_playwright() as pw:
    g=pw.chromium.launch(executable_path='/usr/bin/google-chrome').new_page()
    def shot(t,p):
        w,h,x=t;assert p not in F,p
        g.set_viewport_size({'width':w,'height':h});g.set_content('<!DOCTYPE html><meta charset=utf8><body>'+x);g.evaluate('document.fonts.ready');g.wait_for_timeout(110);g.screenshot(path=RP+p,type='jpeg',quality=92);new.append(p)
        q=g.evaluate("""(()=>{let r=[];const T=n=>{const R=document.createRange();R.selectNodeContents(n);return R.getBoundingClientRect()};for(const c of document.querySelectorAll('.c')){const b=c.getBoundingClientRect();const L=[...c.querySelectorAll('div')].filter(d=>d.innerText&&![...d.children].some(e=>e.innerText&&e.tagName=='DIV'));for(const d of L){const z=T(d);if(z.right>b.right-10||z.bottom>b.bottom-10||z.left<b.left)r.push(d.innerText.slice(0,50))}for(let i=0;i<L.length;i++)for(let k=i+1;k<L.length;k++){const u=T(L[i]),v=T(L[k]);if(u.left<v.right&&v.left<u.right&&u.top<v.bottom-3&&v.top<u.bottom-3)r.push('NAKLADA '+L[i].innerText.slice(0,25)+' / '+L[k].innerText.slice(0,25))}}for(const d of document.querySelectorAll('h1,.f')){const z=T(d);if(z.right>1975||z.left<20)r.push('H '+d.innerText.slice(0,50))}const c0=document.querySelector('.c');if(innerHeight==820&&document.querySelector('#h'))for(const d of document.querySelectorAll('.g')){const z=T(d);if(z.right>890||z.bottom>800)r.push('LEWY '+d.innerText.slice(0,40))}return [...new Set(r)]})()""")
        if q:print('SPRAWDZ',p,q)
    for l in('de','pl','it'):
        ns=boards(l);J=ns['J']
        for k in('Reduziert','Masse'):shot(J[f'Filtr_CK_de_galeria_{k}'],f'{l}/Filtr_CK_{l}_galeria_{k}.jpg')
        if l=='de':
            for k in('02','07','08'):shot(J[f'Filtr_CK_de_RC_{k}_Zestaw'],f'de/Filtr_CK_de_RC_{k}_Zestaw.jpg')
        img0='data:image/jpeg;base64,'+__import__('base64').b64encode(open(ns['BASE'],'rb').read()).decode();w,h,x=J['Zestaw_5907246680964_de_galeria_01_v2'];assert img0 in x;gal=[]
        for e,c in sorted(M.items()):
            n=f'{l}/Zestaw_{e}_{l}_galeria_01_v2.jpg';shot((w,h,x.replace(img0,ns['b'](RP+base(l,c[3])))),n);assert len(g8[c[3]])==2
            gal.append(f'{e} | '+' '.join([RAW+n]+[RAW+f'{l}/Filtr_CK_{l}_galeria_{k}.jpg' for k in('Reduziert','Masse')]+g8[c[3]]))
        t=f'zadania/zestawy_CK_{l.upper()}_galeria.txt';open(RP+t,'w').write('\n'.join(gal)+'\n');new.append(t)
        S=Image.new('RGB',(9*300,6*318),'white')
        for i,e in enumerate(sorted(M)):S.paste(Image.open(RP+f'{l}/Zestaw_{e}_{l}_galeria_01_v2.jpg').resize((294,294)),(i%9*300,i//9*318+18));ImageDraw.Draw(S).text((i%9*300+4,i//9*318+3),e+'  '+M[e][1],fill='black')
        S.save(f's/Czysta_Kropla_zestawy_{l.upper()}.jpg',quality=88)
    ns=boards('de');P,tech,rc8,it,b,hd,col,W=(ns[k] for k in('P','tech','rc8','it','b','hd','col','W'))
    for l,z in X.items():
        k=T8[l];a,o,u,d,s=z[1:]
        shot(P(2000,820,f"url({b('bg2.jpg')})",hd(k['k'],z[0])+col(100,*W,a[0],it(110,1,a[1],a[2])+it(265,2,a[3],a[4]),a[5])+col(710,'#0b1f3a','#fff','#7fb0ff',o[0],it(110,3,o[1],o[2],1)+it(265,4,o[3],o[4],1),o[5])+col(1320,*W,u[0],it(110,5,u[1],u[2])+it(265,'✓',u[3],u[4]),u[5])),f'{l}/CzystaKroplaUF_RC_02_Zestaw.jpg')
        t=tech([(d[4],d[0]),('5–42 °C',d[1]),(d[5],d[2]),(d[6],d[3])]);shot((t[0],t[1],t[2].replace('BETRIEB &amp; TECHNIK',k['d'][0]).replace('Technische Daten auf einen Blick',k['d'][1])),f'{l}/CzystaKroplaUF_RC_07_Zestaw.jpg')
        shot(P(2000,820,f"url({b('bg8.jpg')})",rc8(dict(w=[k['w'][0],k['w'][1]]+s)).replace('font-size:34px;margin-top:34px','font-size:33px;margin-top:34px')),f'{l}/CzystaKroplaUF_RC_08_Zestaw.jpg')
Fn=F|set(new);zle=[]
for L in('DE','PL','CS','SK','IT','FR','NL','ES'):
    l=L.lower();R={}
    for s in('M800','M800S'):
        v=list(openpyxl.load_workbook(Z+f'zestawy_{s}/RC_{s}_{L}.xlsx').active.values)
        if s=='M800':h=list(v[0])
        R.update({(s,str(r[0])):dict(zip(v[0],r)) for r in v[1:]})
    wb=openpyxl.Workbook();ws=wb.active;ws.title='nowe';ws.append(h)
    for e,c in sorted(M.items()):
        r=dict(R[(c[2],c[3])]);j=json.loads(r['rich_content']);assert len(j['blocks'])==5
        da='3,5 bar, 5–42 °C, 1,9 l/min, 420 × 200 × 400 mm'
        for q,n,t in((0,'02',A[l][0]),(2,'07',f'{A[l][1]}: max. {da}'),(4,'08',A[l][2])):
            p=f'de/Filtr_CK_de_RC_{n}_Zestaw.jpg' if l=='de' else f'{l}/CzystaKroplaUF_RC_{n}_Zestaw.jpg'
            j['blocks'][q]['data'].update(url=RAW+p,mobileUrl=RAW+p,alt=f'Czysta Kropla UF: {t}')
        for i,x in enumerate(j['blocks']):
            y=x['data'];p=y['url'].split('/main/')[1]
            if p not in Fn or not y['alt'] or len(y['alt'])>100 or re.search('800|Midea|GPD',y['alt']+p) or y['url']!=y['mobileUrl'] or (i in(1,3) and c[1].lower().replace('edelstahloptik','edelstahl-optik')+'_'+l+'_rc_' not in p.lower().replace('edelstahloptik','edelstahl-optik')):zle.append((l,e,p,y['alt'],len(y['alt'])))
        r.update(ean=e,sku=c[0],rich_content=json.dumps(j,ensure_ascii=False));
        if 'tytul' in h:r['tytul']=mp[e][3]
        r[h[-1]]='25.12: zestaw Czysta Kropla UF, bez kranika';ws.append([r.get(k) for k in h])
    for c_ in ws['A']:c_.number_format='@'
    wb.save(f's/RC_CK_{L}.xlsx');print(L,ws.max_row-1)
print('bledy RC',len(zle),*zle[:10],sep='\n');open('s/new.txt','w').write('\n'.join(new)+'\n');print('nowe pliki',len(new))
S=Image.new('RGB',(2130,300*7),'white')
for i,l in enumerate(X):
    for k,m in enumerate(('02','07','08')):S.paste(Image.open(RP+f'{l}/CzystaKroplaUF_RC_{m}_Zestaw.jpg').resize((705,289),Image.LANCZOS),(k*710,i*300))
S.save('s/rc_jezyki.jpg',quality=90)
