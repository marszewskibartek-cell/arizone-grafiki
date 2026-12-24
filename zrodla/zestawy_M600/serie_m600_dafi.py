# Serie zestawów Midea 600GPD (9) i DAFI (46): plansze DE/PL/IT, banery i treści RC w 8 językach. Bez kranika.
import json,re,os,subprocess,openpyxl
from PIL import Image,ImageDraw
from playwright.sync_api import sync_playwright
RP='/home/claude/repo/arizone-grafiki/';RAW='https://raw.githubusercontent.com/marszewskibartek-cell/arizone-grafiki/main/'
F=set(subprocess.run(['git','ls-tree','-r','--name-only','HEAD'],cwd=RP,capture_output=True,text=True).stdout.split('\n'))
Q=json.load(open('dafi/mapa.json'))
M6=dict(zip('5908027503694 5908027503700 5908027505766 5908027505773 5908027505780 5908027506008 5908027506107 5908027506206 5908027506312'.split(),'5908027503229 5908027503236 5908027505940 5908027505957 5908027505964 5908027506060 5908027506169 5908027506268 5908027506299'.split()))
S8={str(r[0]):str(r[1]) for r in list(openpyxl.load_workbook('RC_M800_DE.xlsx').active.values)[1:]}
MOD={'M600':dict(mp=M6,sku={e:S8[v].replace('CK.00036','CK.00019') for e,v in M6.items()},pl='Midea600',t='Midea 600GPD',zr='m600'),'DAFI':dict(mp=Q['mp'],sku=Q['sku'],pl='DAFI',t='DAFI Flow Comfort',zr='dafi')}
base=lambda l,o:f'{l}/Zestaw_{o}_{l}_galeria_01'+('_v2' if l=='de' else '')+'.jpg'
B0=sorted({base(l,o) for l in('de','pl','it') for m in MOD.values() for o in m['mp'].values()});assert not [x for x in B0 if x not in F],[x for x in B0 if x not in F]
subprocess.run(['git','checkout','HEAD','--']+B0,cwd=RP,check=True,capture_output=True)
src0=open('build_m600_dafi.py').read();head,rest=src0.split("D=lambda n:",1)[0],None
head=head.replace("b(R+'Zestaw_5907246687222_de_galeria_01.jpg')","b(BASE)")
TR={'pl':[('Umkehrosmose-Anlage Midea&nbsp;600&nbsp;GPD','Filtr odwróconej osmozy Midea&nbsp;600&nbsp;GPD'),('ohne Tank, mit WLAN, Netzteil, Filterkartuschen und Montagezubehör','bez zbiornika, z WiFi, zasilaczem, wkładami i elementami montażowymi'),('durch zwei Umkehrosmose-Membranen und PCB-Vorfilter','dzięki dwóm membranom osmotycznym i filtrowi PCB'),('Nur 15 cm breit – stehend oder liegend eingebaut','Tylko 15 cm szerokości – montaż w pionie lub poziomie'),
('Wasserfilter DAFI Flow&nbsp;Comfort','Filtr do wody DAFI Flow&nbsp;Comfort'),('mit LED-Wechselanzeige (inkl. 2 × AAA), Timestrip und Filteranschluss','ze wskaźnikiem LED (z 2 bateriami AAA), Timestrip i złączką do filtra'),('durch Ionenaustauscherharz und Aktivkohle aus Kokosschalen','dzięki żywicy jonowymiennej i węglowi z łupin kokosa'),('Kompakter Filter für den Küchenunterschrank','Kompaktowy filtr do szafki pod zlewem'),
('Kupfer und Blei','Miedź i ołów'),('Sand und Partikel','Piasek i zawiesiny'),('Schwermetalle','Metale ciężkie'),('Sand und Rost','Piasek i rdza'),("'Kalk'","'Kamień'"),('<span class=b>Reduziert</span> unerwünschte Stoffe','<span class=b>Redukuje</span> niepożądane substancje'),('Die Reduktion hängt von der Wasserqualität und vom Zustand der Filter ab.','Redukcja zależy od jakości wody i stanu filtrów.'),
('Passt <span class=b>unter Ihre Spüle</span>','Mieści się <span class=b>pod zlewem</span>'),("'Tiefe'","'Głębokość'"),("'Breite'","'Szerokość'"),("'Durchmesser'","'Średnica'"),('Filtereinheit','Jednostka filtrująca'),('(B × T × H)','(szer. × gł. × wys.)'),("'Bauweise','Ohne Tank'","'Konstrukcja','Bez zbiornika'"),('ca. 9 kg','ok. 9 kg'),("('Filterkartusche'","('Wkład filtrujący'"),('mm (Ø × H)','mm (Ø × wys.)'),("'Montage','Unter der Spüle','ohne Installateur'","'Montaż','Pod zlewem','bez hydraulika'")],
'it':[('Umkehrosmose-Anlage Midea&nbsp;600&nbsp;GPD','Impianto a osmosi inversa Midea&nbsp;600&nbsp;GPD'),('ohne Tank, mit WLAN, Netzteil, Filterkartuschen und Montagezubehör','senza serbatoio, con WiFi, alimentatore, cartucce e accessori di montaggio'),('durch zwei Umkehrosmose-Membranen und PCB-Vorfilter','con due membrane a osmosi inversa e prefiltro PCB'),('Nur 15 cm breit – stehend oder liegend eingebaut','Largo solo 15 cm – installazione verticale o orizzontale'),
('Wasserfilter DAFI Flow&nbsp;Comfort','Filtro acqua DAFI Flow&nbsp;Comfort'),('mit LED-Wechselanzeige (inkl. 2 × AAA), Timestrip und Filteranschluss','con indicatore LED (2 pile AAA incluse), Timestrip e raccordo per filtro'),('durch Ionenaustauscherharz und Aktivkohle aus Kokosschalen','con resina a scambio ionico e carbone da gusci di cocco'),('Kompakter Filter für den Küchenunterschrank','Filtro compatto per il mobile sotto il lavello'),
('Kupfer und Blei','Rame e piombo'),('Sand und Partikel','Sabbia e particelle'),('Schwermetalle','Metalli pesanti'),('Sand und Rost','Sabbia e ruggine'),("'Kalk'","'Calcare'"),("'Chlor'","'Cloro'"),('<span class=b>Reduziert</span> unerwünschte Stoffe','<span class=b>Riduce</span> le sostanze indesiderate'),('Die Reduktion hängt von der Wasserqualität und vom Zustand der Filter ab.','La riduzione dipende dalla qualità dell’acqua e dallo stato dei filtri.'),
('Passt <span class=b>unter Ihre Spüle</span>','Sta <span class=b>sotto il lavello</span>'),("'Tiefe'","'Profondità'"),("'Breite'","'Larghezza'"),("'Durchmesser'","'Diametro'"),('Filtereinheit','Unità filtrante'),('(B × T × H)','(L × P × A)'),("'Bauweise','Ohne Tank'","'Struttura','Senza serbatoio'"),("('Filterkartusche'","('Cartuccia filtrante'"),('mm (Ø × H)','mm (Ø × A)'),("'Montage','Unter der Spüle','ohne Installateur'","'Montaggio','Sotto il lavello','senza idraulico'")]}
def boards(l):
    s=head
    for a,c in TR.get(l,[]):
        assert a in s,(l,a);s=s.replace(a,c)
    ns={'BASE':RP+'de/Zestaw_5907246687222_de_galeria_01.jpg'};exec(s,ns);return ns
J0=open('jezyki.py').read();T8=eval(J0[J0.index("T={\n")+2:J0.index('hd=lambda')])
X6={'cs':('2 × membrána 300 GPD','chrání membrány','Ovládání přes WiFi','stav filtrů v aplikaci','Membrány, až 7 200 l'),'sk':('2 × membrána 300 GPD','chráni membrány','Ovládanie cez WiFi','stav filtrov v aplikácii','Membrány, až 7 200 l'),'pl':('2 × membrana 300 GPD','chroni membrany','Sterowanie przez WiFi','stan filtrów w aplikacji','Membrany, do 7200 l'),'it':('2 × membrana 300 GPD','protegge le membrane','Controllo via WiFi',"stato dei filtri nell'app",'Membrane, fino a 7.200 l'),'fr':('2 × membrane 300 GPD','protège les membranes','Contrôle par WiFi',"état des filtres dans l'appli","Membranes, jusqu'à 7 200 l"),'nl':('2 × membraan 300 GPD','beschermt de membranen','Bediening via wifi','filterstatus in de app','Membranen, tot 7.200 l'),'es':('2 × membrana 300 GPD','protege las membranas','Control por WiFi','estado de los filtros en la app','Membranas, hasta 7.200 l')}
# DAFI: h, [prefiltr, włóknina, opis, żywica, opis, włóknina2, opis], [węgiel, blok, opis, hasło], [wyposażenie, LED, opis, regulacja, opis, bez ścieków, opis], [przepływ, wkład], [LED przypomina, 12 mies., opis, 1500 l, opis, przypis]
XD={
'cs':('4 filtrační vrstvy v jedné kartuši',['Předfiltr a změkčení','Netkaná textilie','Písek, nečistoty, částice','Iontoměničová pryskyřice','Tvrdost vody, měď a olovo','Jemná textilie','zachytí zbylé částice'],['Aktivní uhlí','Blok z kokosového uhlí','snižuje obsah chloru a organických látek','Vše v jedné kartuši'],['Výbava','LED ukazatel výměny','připomene výměnu kartuše','Nastavitelné změkčení','stupeň podle tvrdosti vody','Žádná odpadní voda','využije se všechna voda'],['Průtok podle tlaku vody','Filtrační kartuše','až 4,3 l/min'],['LED ukazatel připomene výměnu kartuše','až 12 měsíců*','Životnost kartuše','až 1 500 l*','Kapacita kartuše','* údaj výrobce, podle tvrdosti a kvality vody a spotřeby']),
'sk':('4 filtračné vrstvy v jednej kartuši',['Predfilter a zmäkčenie','Netkaná textília','Piesok, nečistoty, častice','Iónomeničová živica','Tvrdosť vody, meď a olovo','Jemná textília','zachytí zvyšné častice'],['Aktívne uhlie','Blok z kokosového uhlia','znižuje obsah chlóru a organických látok','Všetko v jednej kartuši'],['Výbava','LED ukazovateľ výmeny','pripomenie výmenu kartuše','Nastaviteľné zmäkčenie','stupeň podľa tvrdosti vody','Žiadna odpadová voda','využije sa všetka voda'],['Prietok podľa tlaku vody','Filtračná kartuša','až 4,3 l/min'],['LED ukazovateľ pripomenie výmenu kartuše','až 12 mesiacov*','Životnosť kartuše','až 1 500 l*','Kapacita kartuše','* údaj výrobcu, podľa tvrdosti a kvality vody a spotreby']),
'pl':('4 warstwy filtracji w jednym wkładzie',['Filtr wstępny i zmiękczanie','Włóknina','Piasek, zawiesiny, cząstki','Żywica jonowymienna','Twardość wody, miedź i ołów','Druga włóknina','zatrzymuje pozostałe cząstki'],['Węgiel aktywny','Blok z łupin kokosa','redukuje chlor i zanieczyszczenia organiczne','Wszystko w jednym wkładzie'],['Wyposażenie','Wskaźnik wymiany LED','przypomina o wymianie wkładu','Regulacja zmiękczania','stopień do twardości wody','Bez ścieków','cała woda jest wykorzystana'],['Przepływ, zależnie od ciśnienia','Wkład filtrujący','do 4,3 l/min'],['Wskaźnik LED przypomina o wymianie wkładu','do 12 miesięcy*','Czas pracy wkładu','do 1500 l*','Wydajność wkładu','* dane producenta, zależnie od twardości i jakości wody oraz zużycia']),
'it':('4 strati filtranti in una cartuccia',['Prefiltro e addolcimento','Tessuto non tessuto','Sabbia, sospensioni, particelle','Resina a scambio ionico','Durezza, rame e piombo','Tessuto fine','trattiene le particelle residue'],['Carbone attivo','Blocco di carbone di cocco','riduce cloro e sostanze organiche','Tutto in una cartuccia'],['Dotazione','Indicatore LED','ricorda il cambio della cartuccia','Addolcimento regolabile',"livello in base alla durezza",'Nessuno scarico',"tutta l'acqua viene utilizzata"],['Portata, in base alla pressione','Cartuccia filtrante','fino a 4,3 l/min'],["L'indicatore LED ricorda il cambio della cartuccia",'fino a 12 mesi*','Durata della cartuccia','fino a 1.500 l*','Capacità della cartuccia',"* dato del produttore, in base a durezza, qualità dell'acqua e consumo"]),
'fr':('4 couches de filtration dans une cartouche',['Préfiltre, adoucissement','Non-tissé','Sable, particules en suspension',"Résine échangeuse d'ions",'Dureté, cuivre et plomb','Non-tissé fin','retient les particules restantes'],['Charbon actif','Bloc de charbon de coco','réduit le chlore et les substances organiques','Tout dans une cartouche'],['Équipement','Indicateur LED','rappelle le changement de cartouche','Adoucissement réglable',"niveau selon la dureté de l'eau",'Sans eau rejetée',"toute l'eau est utilisée"],['Débit, selon la pression','Cartouche filtrante',"jusqu'à 4,3 l/min"],["L'indicateur LED rappelle le changement de cartouche","jusqu'à 12 mois*",'Durée de la cartouche',"jusqu'à 1 500 l*",'Capacité de la cartouche',"* selon le fabricant, la dureté et la qualité de l'eau et la consommation"]),
'nl':('4 filterlagen in één cartridge',['Voorfilter en ontharding','Vlies','Zand, zwevende deeltjes','Ionenwisselaarhars','Waterhardheid, koper en lood','Fijn vlies','houdt resterende deeltjes tegen'],['Actieve kool','Koolblok van kokos','vermindert chloor en organische stoffen','Alles in één cartridge'],['Uitrusting','Led-indicator','herinnert aan het vervangen','Instelbare ontharding','stand passend bij de hardheid','Geen afvalwater','al het water wordt gebruikt'],['Doorstroming, naar waterdruk','Filtercartridge','tot 4,3 l/min'],['De led-indicator herinnert aan het vervangen van de cartridge','tot 12 maanden*','Levensduur cartridge','tot 1.500 l*','Capaciteit cartridge','* opgave fabrikant, afhankelijk van hardheid, waterkwaliteit en verbruik']),
'es':('4 capas de filtración en un cartucho',['Prefiltro y ablandamiento','Tejido no tejido','Arena, partículas en suspensión','Resina de intercambio iónico','Dureza, cobre y plomo','Tejido fino','retiene las partículas restantes'],['Carbón activo','Bloque de carbón de coco','reduce el cloro y las sustancias orgánicas','Todo en un cartucho'],['Equipamiento','Indicador LED','avisa del cambio de cartucho','Ablandamiento regulable','nivel según la dureza del agua','Sin agua residual','se aprovecha toda el agua'],['Caudal, según la presión','Cartucho filtrante','hasta 4,3 l/min'],['El indicador LED avisa del cambio de cartucho','hasta 12 meses*','Duración del cartucho','hasta 1.500 l*','Capacidad del cartucho','* dato del fabricante, según la dureza, la calidad del agua y el consumo'])}
A6={'de':['3 Filterstufen – PCB-Vorfilter und zwei Membranen, ohne Tank','Technik','Wartung: PCB-Vorfilter 6–12 Monate, Membranen 12–24 Monate'],'cs':['3 stupně filtrace – PCB filtr a dvě membrány, bez nádrže','údaje','údržba: PCB 6–12 měsíců, membrány 12–24 měsíců'],'sk':['3 stupne filtrácie – PCB filter a dve membrány, bez nádrže','údaje','údržba: PCB 6–12 mesiacov, membrány 12–24 mesiacov'],'pl':['3 stopnie filtracji – filtr PCB i dwie membrany, bez zbiornika','dane','konserwacja: PCB 6–12 miesięcy, membrany 12–24 miesiące'],'it':['3 stadi – prefiltro PCB e due membrane, senza serbatoio','dati','manutenzione: PCB 6–12 mesi, membrane 12–24 mesi'],'fr':['3 étapes – préfiltre PCB et deux membranes, sans réservoir','données','entretien : PCB 6–12 mois, membranes 12–24 mois'],'nl':['3 filterfasen – PCB-voorfilter en twee membranen, zonder tank','gegevens','onderhoud: PCB 6–12 maanden, membranen 12–24 maanden'],'es':['3 etapas – prefiltro PCB y dos membranas, sin depósito','datos','mantenimiento: PCB 6–12 meses, membranas 12–24 meses']}
AD={'de':['4 Filterschichten – Vlies, Harz, Feinvlies und Aktivkohle in einer Kartusche','Technik','Wartung: Kartusche bis 12 Monate oder 1.500 l']}
for l,x in XD.items():AD[l]=[x[0],A6[l][1],f'{x[5][2]} {x[5][1]}, {x[5][3]}'.replace('*','')]
new=[]
with sync_playwright() as pw:
    g=pw.chromium.launch(executable_path='/usr/bin/google-chrome').new_page()
    def shot(t,p,chk=1):
        w,h,x=t;assert p not in F,p
        g.set_viewport_size({'width':w,'height':h});g.set_content('<!DOCTYPE html><meta charset=utf8><body>'+x);g.evaluate('document.fonts.ready');g.wait_for_timeout(110);os.makedirs(os.path.dirname(RP+p),exist_ok=True);g.screenshot(path=RP+p,type='jpeg',quality=92);new.append(p)
        q=g.evaluate("""(()=>{let r=[];for(const c of document.querySelectorAll('.c')){const b=c.getBoundingClientRect();for(const d of [...c.querySelectorAll('div'),...c.children]){if(!d.innerText)continue;const R=document.createRange();R.selectNodeContents(d);const z=R.getBoundingClientRect();if(z.right>b.right-8||z.bottom>b.bottom-4||z.left<b.left)r.push(d.innerText.slice(0,50))}}for(const d of document.querySelectorAll('h1,.f')){const R=document.createRange();R.selectNodeContents(d);const z=R.getBoundingClientRect();if(z.right>1975||z.left<20)r.push('H '+d.innerText.slice(0,50))}return [...new Set(r)]})()""")
        if q:print('SPRAWDZ',p,q)
    for l in('de','pl','it'):
        ns=boards(l);J=ns['J'];v='_v2' if l=='de' else ''
        for m,c in MOD.items():
            for k in('Reduziert','Masse'):shot(J[f'Filtr_{m}_de_galeria_{k}'],f'{l}/Filtr_{m}_{l}_galeria_{k}.jpg')
            if l=='de':
                for k in(('07','08') if m=='M600' else('02','07','08')):shot(J[f'Filtr_{m}_de_RC_{k}_Zestaw'],f'de/Filtr_{m}_de_RC_{k}_Zestaw.jpg')
            key=[k for k in J if k.startswith('Zestaw_')][0 if m=='M600' else 1];img0='data:image/jpeg;base64,'+__import__('base64').b64encode(open(ns['BASE'],'rb').read()).decode()
            g8={x[:13]:re.findall(r'\S+Bateria_\d+_de_galeria_\w+\.jpg',x) for x in open(RP+'zadania/zestawy_M800_DE_galeria.txt')};gal=[]
            for e,o in sorted(c['mp'].items()):
                w,h,x=J[key];assert img0 in x;n=f'{l}/Zestaw_{e}_{l}_galeria_01{v}.jpg'
                shot((w,h,x.replace(img0,ns['b'](RP+base(l,o)))),n);assert len(g8[o])==2
                gal.append(f'{e} | '+' '.join([RAW+n]+[RAW+f'{l}/Filtr_{m}_{l}_galeria_{k}.jpg' for k in('Reduziert','Masse')]+g8[o]))
            open(RP+f'zadania/zestawy_{m}_{l.upper()}_galeria.txt','w').write('\n'.join(gal)+'\n');new.append(f'zadania/zestawy_{m}_{l.upper()}_galeria.txt')
            E=sorted(c['mp']);S=Image.new('RGB',(9*300,-(-len(E)//9)*318),'white')
            for i,e in enumerate(E):S.paste(Image.open(RP+f'{l}/Zestaw_{e}_{l}_galeria_01{v}.jpg').resize((294,294)),(i%9*300,i//9*318+18));ImageDraw.Draw(S).text((i%9*300+4,i//9*318+3),e+'  '+c['sku'][e],fill='black')
            S.save(f"{c['zr']}/zestawy_{m}_{l.upper()}.jpg",quality=88)
    ns=boards('de');P,tech,rc2,rc8,it,b,hd=(ns[k] for k in('P','tech','rc2','rc8','it','b','hd'))
    def T(h1,h2,v):
        w,h,x=tech(v);return w,h,x.replace('BETRIEB &amp; TECHNIK',h1).replace('Technische Daten auf einen Blick',h2)
    for l,x in T8.items():
        d=x['d'];y=X6[l];z=XD[l];w=x['w'];a=[s.replace('PAC','PCB') for s in x['a'][:6]]+[y[1]];assert 'PCB' in a[5] and '2 l/min' in x['t'][3] and '85 W' in d[5] and 'PAC' in w[4]
        t=x['t'][:];t[3]=t[3].replace('2 l/min','1,5 l/min');t[5:7]=y[2:4];q=lambda n,m:f'{l}/{n}_RC_{m}_Zestaw.jpg'
        shot(P(2000,820,f"url({b('bg2.jpg')})",rc2(dict(k=x['k'],h=x['h'],a=a,o=[x['o'][0],y[0],x['o'][2],x['o'][3]],t=t))),q('Midea600','02'))
        shot(T(d[0],d[1],[('1,5–6 bar',d[2]),('5–38 °C',d[3]),(t[3][0].lower()+t[3][1:],d[4]+' (600 GPD)'),('230 V',d[5].replace('85 W','50 Hz'))]),q('Midea600','07'))
        shot(P(2000,820,f"url({b('bg8.jpg')})",rc8(dict(w=[w[0],w[1],w[2],w[3],w[4].replace('PAC','PCB'),w[5],y[4],w[7]]))),q('Midea600','08'))
        r=rc2(dict(k=x['k'],h=z[0],a=z[1][:5]+['',''],o=z[2],t=z[3]));old='<div class=a style="left:40px;top:408px;right:20px">';i=r.index(old);j=r.index('</div></div>',i)+12
        r=(r[:i]+it(400,3,z[1][5],z[1][6])+r[j:]).replace('font-size:32px">3</div><div class=a style="left:122px;top:106px','font-size:32px">4</div><div class=a style="left:122px;top:106px')
        shot(P(2000,820,f"url({b('bg2.jpg')})",r),q('DAFI','02'))
        shot(T(d[0],d[1],[('2–6 bar',d[2]),('4–30 °C',d[3]),(z[4][2],z[4][0]),('275 × 110 mm',z[4][1])]),q('DAFI','07'))
        shot(P(2000,820,f"url({b('bg8.jpg')})",rc8(dict(w=[w[0],w[1]]+z[5]))),q('DAFI','08'))
for l in XD:AD[l]=[XD[l][0],A6[l][1],f'{XD[l][5][2]} {XD[l][5][1]}, {XD[l][5][3]}'.replace('*','')]
Fn=F|set(new);zle=[]
for L in('DE','PL','CS','SK','IT','FR','NL','ES'):
    l=L.lower();W=openpyxl.load_workbook(f'RC_M800_{L}.xlsx').active;v=list(W.values);h=list(v[0]);A={str(r[0]):list(r) for r in v[1:]};wb=openpyxl.Workbook();s=wb.active;s.title=W.title;s.append(h);i=h.index('rich_content')
    for m,c in MOD.items():
        al=(A6 if m=='M600' else AD)[l];nm='Midea 600 GPD' if m=='M600' else 'DAFI Flow Comfort'
        da=['1,5–6 bar, 5–38 °C, 1,5 l/min, 230 V','2–6 bar, 4–30 °C, 4,3 l/min, 275 × 110 mm'][m=='DAFI']
        for e,o in sorted(c['mp'].items()):
            r=A[o][:];j=json.loads(r[i]);assert len(j['blocks'])==5
            for q,n,t in((0,'02',al[0]),(2,'07',f'{al[1]}: {da}'),(4,'08',al[2])):
                p=(f'de/Filtr_{m}_de_RC_{n}'+('' if m=='M600' and n=='02' else '_Zestaw')+'.jpg') if l=='de' else f"{l}/{c['pl']}_RC_{n}_Zestaw.jpg"
                j['blocks'][q]['data'].update(url=RAW+p,mobileUrl=RAW+p,alt=f'{nm}: {t}')
            for x in j['blocks']:
                d=x['data'];p=d['url'].split('/main/')[1]
                if p not in Fn or not d['alt'] or len(d['alt'])>100 or '800' in d['alt'] or 'M800' in p or d['url']!=d['mobileUrl']:zle.append((l,e,p,d['alt'],len(d['alt'])))
            r[0],r[1],r[i]=e,c['sku'][e],json.dumps(j,ensure_ascii=False);r[-1]=f"24.12: zestaw {c['t']}, bez kranika"
            if 'tytul' in h:r[h.index('tytul')]=str(r[h.index('tytul')]).replace('Midea 800GPD',c['t']).replace('MIDEA 800GPD',c['t'])
            s.append(r)
    for c_ in s['A']:c_.number_format='@'
    wb.save(f'dafi/RC_M600_DAFI_{L}.xlsx');print(L,s.title,s.max_row-1)
print('bledy RC',len(zle),*zle[:10],sep='\n');open('dafi/new.txt','w').write('\n'.join(new)+'\n');print(len(new))
S=Image.new('RGB',(2130,300*14),'white')
for i,(l,n) in enumerate([(l,n) for n in('Midea600','DAFI') for l in T8]):
    for k,m in enumerate(('02','07','08')):S.paste(Image.open(RP+f'{l}/{n}_RC_{m}_Zestaw.jpg').resize((705,289),Image.LANCZOS),(k*710,i*300))
S.crop((0,0,2130,2100)).save('/tmp/v/j1.jpg',quality=90);S.crop((0,2100,2130,4200)).save('/tmp/v/j2.jpg',quality=90)
