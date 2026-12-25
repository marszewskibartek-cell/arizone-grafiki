# Seria: 3M AP2-C405-SG, 42 zestawy. Plansze DE/PL/IT, banery i treści RC w 8 językach. Bez kranika. Nic nie wysyła.
import json,re,os,subprocess,openpyxl
from PIL import Image,ImageDraw
from playwright.sync_api import sync_playwright
RP='/home/claude/ag/';Z=RP+'zrodla/';RAW='https://raw.githubusercontent.com/marszewskibartek-cell/arizone-grafiki/main/'
F=set(subprocess.run(['git','ls-tree','-r','--name-only','HEAD'],cwd=RP,capture_output=True,text=True).stdout.split('\n'))
mp=json.load(open('m3/mp.json'));O={}
fz=lambda j:re.search(r'/Bateria_([^/]+?)_de_RC_01\.jpg',j)[1]
for s in('M800','M800S'):
    subprocess.run(['git','checkout','-q','HEAD','--','zrodla/zestawy_'+s],cwd=RP,check=True)
    p=[Z+f'zestawy_{s}/{f}' for f in sorted(os.listdir(Z+'zestawy_'+s)) if re.fullmatch(r'RC_M800S?_DE\.xlsx',f)][0]
    v=list(openpyxl.load_workbook(p).active.values);i=v[0].index('rich_content')
    for r in v[1:]:O.setdefault(fz(r[i]),(s,str(r[0])))
HF='HighFlex_Gold_gebuerstet';PAR='5907246682845'
M={e:(x[0],x[1],*O[HF if e==PAR else x[1]]) for e,x in mp.items()};assert len(M)==42
print('spoza M800:',[(e,x) for e,x in M.items() if x[2]!='M800'])
def base(l,o):
    for n in(f'{l}/Zestaw_{o}_{l}_galeria_01_v2.jpg',f'{l}/Zestaw_{o}_{l}_galeria_01.jpg'):
        if n in F:return n
    raise SystemExit('brak bazy '+l+o)
B0=sorted({base(l,x[3]) for l in('de','pl','it') for x in M.values()});subprocess.run(['git','checkout','-q','HEAD','--']+B0,cwd=RP,check=True)
ck=open('build_ck.py').read().replace("exec(head);J={}","head=head.replace(\"b(R+'Zestaw_5907246687222_de_galeria_01.jpg')\",\"b(BASE)\")\nfor _a,_c in TR:head=head.replace(_a,_c)\nexec(head,globals());J={}")
open('_ck.py','w').write(ck);b3=open('build_3m.py').read();b3=b3[:b3.index('t=src[')].replace("open('build_ck.py')","open('_ck.py')")
HD=open(Z+'zestawy_M600/build_m600_dafi.py').read()
TR={'de':[],
'pl':[('3M Wasserfilter AP2-C405-SG','Filtr do wody 3M AP2-C405-SG'),('mit Filterkopf, Kartusche, Schläuchen und T-Stück mit Ventil','z głowicą, wkładem, wężykami i trójnikiem z zaworem'),('durch Aktivkohle und Feinfiltration','dzięki węglowi aktywnemu i filtracji dokładnej'),('Sand und Rost','Piasek i rdza'),('Schwebstoffe','Zawiesiny'),('Kalkansatz','Kamień'),('Schmale Bauform für den Unterschrank','Smukła konstrukcja do szafki pod zlewem'),('Breite mit Anschlüssen','Szerokość z przyłączami'),('Filter mit Kopf','Filtr z głowicą'),('mm (Breite × Höhe)','mm (szer. × wys.)'),('Freiraum nach unten','Wolne miejsce pod filtrem'),('ca. 80 mm','ok. 80 mm'),('für den Kartuschenwechsel','na wymianę wkładu'),
('<span class=b>Reduziert</span> unerwünschte Stoffe','<span class=b>Redukuje</span> niepożądane substancje'),('Die Reduktion hängt von der Wasserqualität und vom Zustand der Filter ab.','Redukcja zależy od jakości wody i stanu filtrów.'),('Passt <span class=b>unter Ihre Spüle</span>','Mieści się <span class=b>pod zlewem</span>')],
'it':[('3M Wasserfilter AP2-C405-SG','Filtro acqua 3M AP2-C405-SG'),('mit Filterkopf, Kartusche, Schläuchen und T-Stück mit Ventil','con testata, cartuccia, tubi e raccordo a T con valvola'),('durch Aktivkohle und Feinfiltration','con carbone attivo e filtrazione fine'),('Sand und Rost','Sabbia e ruggine'),('Schwebstoffe','Sospensioni'),('Kalkansatz','Incrostazioni'),("'Chlor'","'Cloro'"),('Schmale Bauform für den Unterschrank','Forma sottile per il mobile sottolavello'),('Breite mit Anschlüssen','Larghezza con attacchi'),('Filter mit Kopf','Filtro con testata'),('mm (Breite × Höhe)','mm (larg. × alt.)'),('Freiraum nach unten','Spazio libero sotto'),('ca. 80 mm','circa 80 mm'),('für den Kartuschenwechsel','per il cambio cartuccia'),
('<span class=b>Reduziert</span> unerwünschte Stoffe','<span class=b>Riduce</span> le sostanze indesiderate'),('Die Reduktion hängt von der Wasserqualität und vom Zustand der Filter ab.','La riduzione dipende dalla qualità dell’acqua e dallo stato dei filtri.'),('Passt <span class=b>unter Ihre Spüle</span>','Sta <span class=b>sotto il lavello</span>')]}
def boards(l):
    t=b3
    for a,c in TR[l]:
        assert a in t or a in HD,(l,a);t=t.replace(a,c)
    ns={'BASE':RP+'de/Zestaw_5907246687222_de_galeria_01.jpg','TR':TR[l],'__name__':'x'};exec(t,ns);return ns
PT={'de':('3-Wege-Küchenarmatur PARMA','Gold gebürstet, mit Anschlussschläuchen und Montageteilen'),'pl':('3-drożna bateria kuchenna PARMA','Szczotkowane złoto, z wężykami przyłączeniowymi i elementami montażowymi'),'it':('Rubinetto da cucina a 3 vie PARMA','Oro spazzolato, con tubi flessibili e accessori di montaggio')}
subprocess.run(['git','checkout','-q','HEAD','--','de/Zestaw_5907246682876_de_galeria_01.jpg'],cwd=RP,check=True)
Image.open(RP+'de/Zestaw_5907246682876_de_galeria_01.jpg').crop((1322,437,1905,1430)).save('m3/parma.png')
def parma(l,b):
    n,u=PT[l];return f'<div class=a style="left:1240px;top:436px;width:660px;height:1000px;background:#e2ebf4"></div><img class=a src="{b("m3/parma.png")}" style="left:1278px;top:437px"><div class="a c" style="left:1012px;top:1490px;width:908px;height:250px"></div><div class="a n" style="left:1040px;top:1583px;width:64px;height:64px;font-size:32px">2</div><div class=a style="left:1124px;top:1490px;width:770px;height:250px;display:flex;flex-direction:column;justify-content:center"><div style="font-weight:700;font-size:38px;line-height:1.2">{n}</div><div class=g style="font-size:30px;line-height:1.25;margin-top:8px;font-weight:500">{u}</div></div>'
# tytuł | filtracja: h,1,opis,✓,opis,hasło | węgiel | kamień | ciśnienie, temperatura, przepływ, przyłącze, do, cal | serwis
X={
'pl':['Jeden wkład, trzy zadania',['Filtracja dokładna','Dokładność 0,5 µm','zatrzymuje piasek, rdzę i zawiesiny','Wielostopniowa','w jednym wkładzie','Klarowna woda'],['Węgiel aktywny','Blok węgla aktywnego','redukuje chlor w wodzie pitnej','Zapach i smak','stają się lepsze','Dobry smak'],['Ochrona przed kamieniem','Inhibitor kamienia','ogranicza osadzanie się kamienia','Bez prądu i zbiornika','działa na ciśnieniu z sieci','Bez ścieków'],['Ciśnienie robocze','Temperatura (zimna woda)','Przepływ, zależnie od ciśnienia','Szybkozłączka do wężyków','do 1,9 l/min','1/4 cala'],['Obróć wkład, zdejmij go i załóż nowy','6 miesięcy*','lub po 4000 litrów','1/4 obrotu','Wymiana bez narzędzi','* co nastąpi wcześniej. Zależy od jakości i zużycia wody.']],
'cs':['Jedna kartuše, tři úkoly',['Jemná filtrace','Jemnost filtrace 0,5 µm','zachytí písek, rez a nečistoty','Vícestupňová','v jediné kartuši','Čirá voda'],['Aktivní uhlí','Blok aktivního uhlí','snižuje obsah chloru v pitné vodě','Vůně a chuť','se zlepší','Dobrá chuť'],['Ochrana proti kameni','Inhibitor kamene','omezuje usazování kamene','Bez proudu a nádrže','stačí tlak z vodovodu','Žádná odpadní voda'],['Provozní tlak','Teplota vody (studená voda)','Průtok podle tlaku vody','Rychlospojka pro hadičky','až 1,9 l/min','1/4 palce'],['Kartuši otočte, sejměte a nasaďte novou','6 měsíců*','nebo po 4000 litrech','1/4 otáčky','Výměna bez nářadí','* podle toho, co nastane dříve. Závisí na kvalitě a spotřebě vody.']],
'sk':['Jedna kartuša, tri úlohy',['Jemná filtrácia','Jemnosť filtrácie 0,5 µm','zachytí piesok, hrdzu a nečistoty','Viacstupňová','v jedinej kartuši','Číra voda'],['Aktívne uhlie','Blok aktívneho uhlia','znižuje obsah chlóru v pitnej vode','Vôňa a chuť','sa zlepšia','Dobrá chuť'],['Ochrana proti kameňu','Inhibítor kameňa','obmedzuje usadzovanie kameňa','Bez prúdu a nádrže','stačí tlak z vodovodu','Žiadna odpadová voda'],['Prevádzkový tlak','Teplota vody (studená voda)','Prietok podľa tlaku vody','Rýchlospojka pre hadičky','až 1,9 l/min','1/4 palca'],['Kartušu otočte, vyberte a nasaďte novú','6 mesiacov*','alebo po 4000 litroch','1/4 otáčky','Výmena bez náradia','* podľa toho, čo nastane skôr. Závisí od kvality a spotreby vody.']],
'it':['Una cartuccia, tre funzioni',['Filtrazione fine','Finezza 0,5 µm','trattiene sabbia, ruggine e sospensioni','Multistadio','in una sola cartuccia','Acqua limpida'],['Carbone attivo','Blocco di carbone attivo',"riduce il cloro nell'acqua potabile",'Odore e gusto','migliorano','Buon gusto'],['Protezione dal calcare','Inibitore del calcare','limita le incrostazioni','Senza corrente né serbatoio','funziona con la pressione di rete','Nessuno scarico'],['Pressione di esercizio','Temperatura (acqua fredda)','Portata, in base alla pressione','Attacco rapido per i tubi','fino a 1,9 l/min','1/4 di pollice'],['Ruotare la cartuccia, toglierla e inserire la nuova','6 mesi*','o dopo 4.000 litri','1/4 di giro','Cambio senza attrezzi',"* a seconda di cosa avviene prima. Dipende dalla qualità e dal consumo dell'acqua."]],
'fr':['Une cartouche, trois fonctions',['Filtration fine','Finesse 0,5 µm','retient le sable, la rouille et les particules','Plusieurs étapes','dans une seule cartouche','Eau claire'],['Charbon actif','Bloc de charbon actif',"réduit le chlore dans l'eau potable",'Odeur et goût','sont améliorés','Bon goût'],['Protection anticalcaire','Inhibiteur de tartre','limite les dépôts de calcaire','Sans courant ni réservoir','fonctionne à la pression du réseau','Sans eau rejetée'],['Pression de service','Température (eau froide)','Débit, selon la pression','Raccord rapide pour les tuyaux',"jusqu'à 1,9 l/min",'1/4 de pouce'],['Tourner la cartouche, la retirer, insérer la neuve','6 mois*','ou après 4 000 litres','1/4 de tour','Changement sans outil',"* selon la première échéance. Dépend de la qualité et de la consommation d'eau."]],
'nl':['Eén cartridge, drie taken',['Fijnfiltratie','Filterfijnheid 0,5 µm','houdt zand, roest en deeltjes tegen','Meertraps','in één cartridge','Helder water'],['Actieve kool','Blok actieve kool','vermindert chloor in drinkwater','Geur en smaak','worden beter','Goede smaak'],['Bescherming tegen kalk','Kalkremmer','beperkt kalkaanslag','Zonder stroom of tank','werkt op leidingdruk','Geen afvalwater'],['Werkdruk','Watertemperatuur (koud water)','Doorstroming, naar waterdruk','Snelkoppeling voor de slangen','tot 1,9 l/min','1/4 inch'],['Cartridge draaien, verwijderen, nieuwe plaatsen','6 maanden*','of na 4.000 liter','1/4 slag','Zonder gereedschap','* afhankelijk van wat eerst komt. Hangt af van waterkwaliteit en verbruik.']],
'es':['Un cartucho, tres funciones',['Filtración fina','Precisión de 0,5 µm','retiene arena, óxido y partículas','Varias etapas','en un solo cartucho','Agua clara'],['Carbón activo','Bloque de carbón activo','reduce el cloro del agua potable','Olor y sabor','mejoran','Buen sabor'],['Protección contra la cal','Inhibidor de cal','reduce los depósitos de cal','Sin corriente ni depósito','funciona con la presión de la red','Sin agua residual'],['Presión de trabajo','Temperatura (agua fría)','Caudal, según la presión','Conexión rápida para los tubos','hasta 1,9 l/min','1/4 de pulgada'],['Gire el cartucho, retírelo y coloque el nuevo','6 meses*','o tras 4.000 litros','1/4 de vuelta','Cambio sin herramientas','* lo que ocurra primero. Depende de la calidad y del consumo de agua.']]}
A={'de':['Feinfiltration 0,5 µm, Aktivkohle und Kalkhemmer in einer Kartusche','Technik','Wartung: Kartusche nach 6 Monaten oder 4.000 Litern wechseln'],'pl':['filtracja 0,5 µm, węgiel aktywny i inhibitor kamienia w jednym wkładzie','dane','serwis: wkład co 6 miesięcy lub po 4000 litrów'],'cs':['filtrace 0,5 µm, aktivní uhlí a inhibitor kamene v jedné kartuši','údaje','údržba: kartuše po 6 měsících nebo 4000 litrech'],'sk':['filtrácia 0,5 µm, aktívne uhlie a inhibítor kameňa v jednej kartuši','údaje','údržba: kartuša po 6 mesiacoch alebo 4000 litroch'],'it':['filtrazione 0,5 µm, carbone attivo e anticalcare in una cartuccia','dati','manutenzione: cartuccia ogni 6 mesi o 4.000 litri'],'fr':['filtration 0,5 µm, charbon actif et anticalcaire en une cartouche','données','entretien : cartouche tous les 6 mois ou 4 000 litres'],'nl':['filtratie 0,5 µm, actieve kool en kalkremmer in één cartridge','gegevens','onderhoud: cartridge na 6 maanden of 4.000 liter'],'es':['filtración 0,5 µm, carbón activo y antical en un cartucho','datos','mantenimiento: cartucho cada 6 meses o 4.000 litros']}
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
        for k in('Reduziert','Masse'):shot(J[f'Filtr_3M_de_galeria_{k}'],f'{l}/Filtr_3M_{l}_galeria_{k}.jpg')
        if l=='de':
            for k in('02','07','08'):shot(J[f'Filtr_3M_de_RC_{k}_Zestaw'],f'de/Filtr_3M_de_RC_{k}_Zestaw.jpg')
        img0='data:image/jpeg;base64,'+__import__('base64').b64encode(open(ns['BASE'],'rb').read()).decode();w,h,x=J['Zestaw_5907246680070_de_galeria_01_v2'];assert img0 in x;gal=[]
        for e,c in sorted(M.items()):
            n=f'{l}/Zestaw_{e}_{l}_galeria_01_v2.jpg';shot((w,h,x.replace(img0,ns['b'](RP+base(l,c[3])))+(parma(l,ns['b']) if e==PAR else '')),n);bg=[u.replace(re.search(r'Bateria_(\d+)',u)[1],'5907246682791') for u in g8[c[3]]] if e==PAR else g8[c[3]];assert len(bg)==2 and all(u.split('/main/')[1] in F for u in bg)
            gal.append(f'{e} | '+' '.join([RAW+n]+[RAW+f'{l}/Filtr_3M_{l}_galeria_{k}.jpg' for k in('Reduziert','Masse')]+bg))
        t=f'zadania/zestawy_3M_{l.upper()}_galeria.txt';open(RP+t,'w').write('\n'.join(gal)+'\n');new.append(t)
        S=Image.new('RGB',(7*300,6*318),'white')
        for i,e in enumerate(sorted(M)):S.paste(Image.open(RP+f'{l}/Zestaw_{e}_{l}_galeria_01_v2.jpg').resize((294,294)),(i%7*300,i//7*318+18));ImageDraw.Draw(S).text((i%7*300+4,i//7*318+3),e+'  '+M[e][1],fill='black')
        S.save(f's/3M_zestawy_{l.upper()}.jpg',quality=88)
    ns=boards('de');P,tech,rc8,it,b,hd,col,W=(ns[k] for k in('P','tech','rc8','it','b','hd','col','W'))
    for l,z in X.items():
        k=T8[l];a,o,u,d,s=z[1:]
        shot(P(2000,820,f"url({b('bg2.jpg')})",hd(k['k'],z[0])+col(100,*W,a[0],it(110,1,a[1],a[2])+it(265,'✓',a[3],a[4]),a[5])+col(710,'#0b1f3a','#fff','#7fb0ff',o[0],it(110,2,o[1],o[2],1)+it(265,'✓',o[3],o[4],1),o[5])+col(1320,*W,u[0],it(110,3,u[1],u[2])+it(265,'✓',u[3],u[4]),u[5])),f'{l}/Filtr_3M_{l}_RC_02_Zestaw.jpg')
        t=tech([('1,7–8,6 bar',d[0]),('4,4–37,8 °C',d[1]),(d[4],d[2]),(d[5],d[3])]);shot((t[0],t[1],t[2].replace('BETRIEB &amp; TECHNIK',k['d'][0]).replace('Technische Daten auf einen Blick',k['d'][1])),f'{l}/Filtr_3M_{l}_RC_07_Zestaw.jpg')
        shot(P(2000,820,f"url({b('bg8.jpg')})",rc8(dict(w=[k['w'][0],k['w'][1]]+s)).replace('font-size:34px;margin-top:34px','font-size:33px;margin-top:34px')),f'{l}/Filtr_3M_{l}_RC_08_Zestaw.jpg')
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
        da='1,7–8,6 bar, 4,4–37,8 °C, 1,9 l/min, 1/4"'
        for q,n,t in((0,'02',A[l][0]),(2,'07',f'{A[l][1]}: {da}'),(4,'08',A[l][2])):
            p=f'de/Filtr_3M_de_RC_{n}_Zestaw.jpg' if l=='de' else f'{l}/Filtr_3M_{l}_RC_{n}_Zestaw.jpg'
            j['blocks'][q]['data'].update(url=RAW+p,mobileUrl=RAW+p,alt=f'3M AP2-C405-SG: {t}')
        if e==PAR:
            for q in(1,3):
                y=j['blocks'][q]['data'];u=y['url'].replace(HF,'PARMA_Gold_gebuerstet');assert u!=y['url'] and 'HighFlex' in y['alt'];y.update(url=u,mobileUrl=u,alt=y['alt'].replace('HighFlex','PARMA'))
        for i,x in enumerate(j['blocks']):
            y=x['data'];p=y['url'].split('/main/')[1]
            if p not in Fn or not y['alt'] or len(y['alt'])>100 or re.search('800|Midea|GPD',y['alt']+p) or y['url']!=y['mobileUrl'] or (i in(1,3) and c[1].lower().replace('edelstahloptik','edelstahl-optik')+'_'+l+'_rc_' not in p.lower().replace('edelstahloptik','edelstahl-optik')):zle.append((l,e,p,y['alt'],len(y['alt'])))
        r.update(ean=e,sku=c[0],rich_content=json.dumps(j,ensure_ascii=False));
        if 'tytul' in h:r['tytul']=mp[e][3]
        r[h[-1]]='25.12: zestaw 3M AP2-C405-SG, bez kranika';ws.append([r.get(k) for k in h])
    for c_ in ws['A']:c_.number_format='@'
    wb.save(f's/RC_3M_{L}.xlsx');print(L,ws.max_row-1)
print('bledy RC',len(zle),*zle[:10],sep='\n');open('s/new_3m.txt','w').write('\n'.join(new)+'\n');print('nowe pliki',len(new))
S=Image.new('RGB',(2130,300*7),'white')
for i,l in enumerate(X):
    for k,m in enumerate(('02','07','08')):S.paste(Image.open(RP+f'{l}/Filtr_3M_{l}_RC_{m}_Zestaw.jpg').resize((705,289),Image.LANCZOS),(k*710,i*300))
S.save('s/rc_jezyki_3m.jpg',quality=90)
