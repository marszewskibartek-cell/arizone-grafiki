# Plansze galerii zestawów w językach CZ, SK, FR, NL, ES: podmiana tekstów na gotowych planszach PL. Nic nie wysyła. Użycie: plansze.py [proba]
import json,re,os,sys,subprocess,openpyxl,io,cv2
from playwright.sync_api import sync_playwright
RP='/home/claude/repo/arizone-grafiki/';PROBA='proba' in sys.argv;F=set(open('/tmp/pliki.txt').read().split('\n'))
S0=open('serie_cz_sk.py').read()
ns={'RP':RP};exec("import json,re,os,glob,subprocess,base64,sys,cv2,numpy as np",ns)
exec(S0[S0.index("MODEL=lambda"):S0.index("FB={'RO7'")],ns);T=ns['T']
sh=lambda p:subprocess.run(['git','show','origin/main:'+p],cwd=RP,capture_output=True).stdout
nb='&nbsp;'
T['cs'].update(pb='Olovo',bz=('Konstrukce','Bez nádrže'),sre='Průměr',dv='mm (Ø × v)',dp='Kompaktní filtr do skříňky pod dřezem',mon=('Montáž','Pod dřezem','bez instalatéra'),mp='Šířka jen 15 cm – montáž svisle nebo vodorovně',c9='cca 9 kg',wk='Filtrační kartuše',wa='Hmotnost',
 RO202S=('Systém reverzní osmózy Aquaphor&nbsp;RO-202S&nbsp;PRO','s kartušemi PRO 1, PRO 2, PRO 100 a PRO M, zdrojem a připojovacím příslušenstvím'),CRA=('Filtr pod dřez Aquaphor&nbsp;Crystal&nbsp;A','s kartušemi K5, K2 a K7, ukazatelem výměny a připojovacím příslušenstvím'),CRH=('Filtr pod dřez Aquaphor&nbsp;Crystal&nbsp;H','s kartušemi K3, KH a K7, ukazatelem výměny a připojovacím příslušenstvím'),
 M800=('Filtr reverzní osmózy Midea&nbsp;800&nbsp;GPD','bez nádrže, se zdrojem, ukazatelem výměny a montážními díly'),M400=('Filtr reverzní osmózy Midea&nbsp;400&nbsp;GPD','bez nádrže, se zdrojem, ukazatelem výměny a montážními díly'),M800S=('Filtr reverzní osmózy Midea&nbsp;800&nbsp;GPD&nbsp;Smart','bez nádrže, s Wi-Fi, zdrojem a montážními díly'),M600=('Filtr reverzní osmózy Midea&nbsp;600&nbsp;GPD','bez nádrže, s Wi-Fi, zdrojem, kartušemi a montážními díly'),DAFI=('Vodní filtr DAFI Flow&nbsp;Comfort','s LED ukazatelem (vč. 2 baterií AAA), Timestripem a přípojkou k filtru'))
T['cs']['R'].update(CRA=('díky předfiltru, uhlíkovému bloku a jemnému filtru',['Organické látky','Fenoly','Písek a rez']),CRH=('díky kartuším K3, KH a K7',['Organické látky','Fenoly','Písek a rez']),PAC=('díky membráně reverzní osmózy a filtru PAC',['Těžké kovy','Písek a rez']),PCB=('díky dvěma membránám reverzní osmózy a filtru PCB',['Těžké kovy','Písek a rez']),DAFI=('díky iontoměničové pryskyřici a uhlí z kokosových skořápek',['Měď a olovo','Písek a nečistoty']))
T['sk'].update(pb='Olovo',bz=('Konštrukcia','Bez nádrže'),sre='Priemer',dv='mm (Ø × v)',dp='Kompaktný filter do skrinky pod drezom',mon=('Montáž','Pod drezom','bez inštalatéra'),mp='Šírka len 15 cm – montáž zvisle alebo vodorovne',c9='cca 9 kg',wk='Filtračná kartuša',wa='Hmotnosť',
 RO202S=('Systém reverznej osmózy Aquaphor&nbsp;RO-202S&nbsp;PRO','s kartušami PRO 1, PRO 2, PRO 100 a PRO M, zdrojom a pripojovacím príslušenstvom'),CRA=('Filter pod drez Aquaphor&nbsp;Crystal&nbsp;A','s kartušami K5, K2 a K7, ukazovateľom výmeny a pripojovacím príslušenstvom'),CRH=('Filter pod drez Aquaphor&nbsp;Crystal&nbsp;H','s kartušami K3, KH a K7, ukazovateľom výmeny a pripojovacím príslušenstvom'),
 M800=('Filter reverznej osmózy Midea&nbsp;800&nbsp;GPD','bez nádrže, so zdrojom, ukazovateľom výmeny a montážnymi dielmi'),M400=('Filter reverznej osmózy Midea&nbsp;400&nbsp;GPD','bez nádrže, so zdrojom, ukazovateľom výmeny a montážnymi dielmi'),M800S=('Filter reverznej osmózy Midea&nbsp;800&nbsp;GPD&nbsp;Smart','bez nádrže, s Wi-Fi, zdrojom a montážnymi dielmi'),M600=('Filter reverznej osmózy Midea&nbsp;600&nbsp;GPD','bez nádrže, s Wi-Fi, zdrojom, kartušami a montážnymi dielmi'),DAFI=('Vodný filter DAFI Flow&nbsp;Comfort','s LED ukazovateľom (vrátane 2 batérií AAA), Timestripom a prípojkou k filtru'))
T['sk']['R'].update(CRA=('vďaka predfiltru, uhlíkovému bloku a jemnému filtru',['Organické látky','Fenoly','Piesok a hrdza']),CRH=('vďaka kartušiam K3, KH a K7',['Organické látky','Fenoly','Piesok a hrdza']),PAC=('vďaka membráne reverznej osmózy a filtru PAC',['Ťažké kovy','Piesok a hrdza']),PCB=('vďaka dvom membránam reverznej osmózy a filtru PCB',['Ťažké kovy','Piesok a hrdza']),DAFI=('vďaka iónomeničovej živici a uhliu z kokosových škrupín',['Meď a olovo','Piesok a nečistoty']))
T['fr']=dict(top='CONTENU DU KIT',h='Filtre et robinet <span class=b>dans un seul kit</span>',st="+ 2 bandelettes pour mesurer la dureté de l'eau",bat='Robinet de cuisine 3 voies',bs='avec flexibles de raccordement et pièces de montage',
 RO7=("Système d'osmose inverse RO7",'avec accessoires de raccordement et de montage'),RO7SLIM=("Système d'osmose inverse RO7&nbsp;SLIM",'avec accessoires de raccordement et de montage'),tank=("Réservoir d'eau","stocke l'eau filtrée"),
 MOR101=("Système d'osmose inverse Aquaphor&nbsp;Morion&nbsp;101S",'avec réservoir 5 l, indicateur de remplacement et accessoires de montage'),MOR102=("Système d'osmose inverse Aquaphor&nbsp;Morion&nbsp;102S",'avec réservoir 5 l, indicateur de remplacement et accessoires de montage'),
 CK=('Filtre à eau Czysta&nbsp;Kropla&nbsp;UF','5 étapes, avec cartouches, indicateur Timestrip, tuyau et accessoires de montage'),**{'3M401':('Filtre à eau 3M AP2-C401-SG','avec tête, cartouche, tuyaux et raccord en T avec vanne')},
 RO202S=("Système d'osmose inverse Aquaphor&nbsp;RO-202S&nbsp;PRO",'avec cartouches PRO 1, PRO 2, PRO 100 et PRO M, adaptateur secteur et raccords'),CRA=('Filtre sous évier Aquaphor&nbsp;Crystal&nbsp;A','avec cartouches K5, K2 et K7, indicateur de remplacement et raccords'),CRH=('Filtre sous évier Aquaphor&nbsp;Crystal&nbsp;H','avec cartouches K3, KH et K7, indicateur de remplacement et raccords'),
 M800=("Filtre à osmose inverse Midea&nbsp;800&nbsp;GPD",'sans réservoir, avec adaptateur secteur, indicateur de remplacement et pièces de montage'),M400=("Filtre à osmose inverse Midea&nbsp;400&nbsp;GPD",'sans réservoir, avec adaptateur secteur, indicateur de remplacement et pièces de montage'),M800S=("Filtre à osmose inverse Midea&nbsp;800&nbsp;GPD&nbsp;Smart",'sans réservoir, avec Wi-Fi, adaptateur secteur et pièces de montage'),M600=("Filtre à osmose inverse Midea&nbsp;600&nbsp;GPD",'sans réservoir, avec Wi-Fi, adaptateur secteur, cartouches et pièces de montage'),DAFI=('Filtre à eau DAFI Flow&nbsp;Comfort','avec indicateur LED (2 piles AAA incluses), Timestrip et raccord pour filtre'),
 pod="Se place <span class=b>sous l'évier</span>",podp='Montage compact dans le meuble de cuisine',red='<span class=b>Réduit</span> les substances indésirables',redst="La réduction dépend de la qualité de l'eau et de l'état des filtres.",kam='Calcaire',cl='Chlore',pb='Plomb',
 R={'MOR101':("grâce à la membrane d'osmose inverse et au bloc de charbon actif",['Métaux lourds','Substances organiques','Sable et rouille']),'CK':("grâce à l'adoucissement, au charbon actif et à l'ultrafiltration",['Fer','Sable et rouille']),'3M401':('grâce au charbon actif et à la filtration fine',['Sable et rouille','Impuretés']),'CRA':('grâce au préfiltre, au bloc de charbon et au filtre fin',['Substances organiques','Phénols','Sable et rouille']),'CRH':('grâce aux cartouches K3, KH et K7',['Substances organiques','Phénols','Sable et rouille']),'PAC':("grâce à la membrane d'osmose inverse et au filtre PAC",['Métaux lourds','Sable et rouille']),'PCB':("grâce à deux membranes d'osmose inverse et au filtre PCB",['Métaux lourds','Sable et rouille']),'DAFI':("grâce à la résine échangeuse d'ions et au charbon de coco",['Cuivre et plomb','Sable et particules'])},
 jed='Unité de filtration',swh='mm (L × H × P)',shw='mm (L × P × H)',hsw='mm (P × L × H)',sw='mm (L × H)',nad="Réservoir d'eau",hl='Profondeur',si='Largeur',ca='env.',wag='Poids',wa='Poids',ck='5 étapes de filtration dans un boîtier compact',ob='Boîtier du filtre',kon=('Construction','Fermée',"toutes les cartouches à l'intérieur"),m3='Format étroit pour le meuble sous évier',gl='Avec tête',vol=('Espace libre sous le filtre','env. 80 mm','pour changer la cartouche'),kar='Cartouche',
 bz=('Construction','Sans réservoir'),sre='Diamètre',dv='mm (Ø × H)',dp='Filtre compact pour le meuble sous évier',mon=('Montage',"Sous l'évier",'sans plombier'),mp='Seulement 15 cm de large – pose verticale ou horizontale',c9='env. 9 kg',wk='Cartouche filtrante')
T['nl']=dict(top='INHOUD VAN DE SET',h='Filter en kraan <span class=b>in één set</span>',st='+ 2 teststrips voor de waterhardheid',bat='3-weg keukenkraan',bs='met aansluitslangen en montagemateriaal',
 RO7=('Omgekeerde-osmosesysteem RO7','met aansluit- en montagemateriaal'),RO7SLIM=('Omgekeerde-osmosesysteem RO7&nbsp;SLIM','met aansluit- en montagemateriaal'),tank=('Watertank','slaat gefilterd water op'),
 MOR101=('Omgekeerde-osmosesysteem Aquaphor&nbsp;Morion&nbsp;101S','met tank van 5 l, vervangingsindicator en montagemateriaal'),MOR102=('Omgekeerde-osmosesysteem Aquaphor&nbsp;Morion&nbsp;102S','met tank van 5 l, vervangingsindicator en montagemateriaal'),
 CK=('Waterfilter Czysta&nbsp;Kropla&nbsp;UF','5 fasen, met cartridges, Timestrip-indicator, slang en montagemateriaal'),**{'3M401':('Waterfilter 3M AP2-C401-SG','met kop, cartridge, slangen en T-stuk met kraan')},
 RO202S=('Omgekeerde-osmosesysteem Aquaphor&nbsp;RO-202S&nbsp;PRO','met cartridges PRO 1, PRO 2, PRO 100 en PRO M, adapter en aansluitmateriaal'),CRA=('Onderbouwfilter Aquaphor&nbsp;Crystal&nbsp;A','met cartridges K5, K2 en K7, vervangingsindicator en aansluitmateriaal'),CRH=('Onderbouwfilter Aquaphor&nbsp;Crystal&nbsp;H','met cartridges K3, KH en K7, vervangingsindicator en aansluitmateriaal'),
 M800=('Omgekeerde-osmosefilter Midea&nbsp;800&nbsp;GPD','zonder tank, met adapter, vervangingsindicator en montagemateriaal'),M400=('Omgekeerde-osmosefilter Midea&nbsp;400&nbsp;GPD','zonder tank, met adapter, vervangingsindicator en montagemateriaal'),M800S=('Omgekeerde-osmosefilter Midea&nbsp;800&nbsp;GPD&nbsp;Smart','zonder tank, met wifi, adapter en montagemateriaal'),M600=('Omgekeerde-osmosefilter Midea&nbsp;600&nbsp;GPD','zonder tank, met wifi, adapter, cartridges en montagemateriaal'),DAFI=('Waterfilter DAFI Flow&nbsp;Comfort','met led-indicator (incl. 2 AAA-batterijen), Timestrip en filteraansluiting'),
 pod='Past <span class=b>onder de gootsteen</span>',podp='Compacte montage in het keukenkastje',red='<span class=b>Vermindert</span> ongewenste stoffen',redst='De vermindering hangt af van de waterkwaliteit en de staat van de filters.',kam='Kalk',cl='Chloor',pb='Lood',
 R={'MOR101':('dankzij omgekeerde-osmosemembraan en actieve-koolblok',['Zware metalen','Organische stoffen','Zand en roest']),'CK':('dankzij ontharding, actieve kool en ultrafiltratie',['IJzer','Zand en roest']),'3M401':('dankzij actieve kool en fijne filtratie',['Zand en roest','Vuildeeltjes']),'CRA':('dankzij voorfilter, koolblok en fijnfilter',['Organische stoffen','Fenolen','Zand en roest']),'CRH':('dankzij de cartridges K3, KH en K7',['Organische stoffen','Fenolen','Zand en roest']),'PAC':('dankzij omgekeerde-osmosemembraan en PAC-filter',['Zware metalen','Zand en roest']),'PCB':('dankzij twee omgekeerde-osmosemembranen en PCB-filter',['Zware metalen','Zand en roest']),'DAFI':('dankzij ionenwisselaarhars en kool van kokosschalen',['Koper en lood','Zand en deeltjes'])},
 jed='Filtereenheid',swh='mm (b × h × d)',shw='mm (b × d × h)',hsw='mm (d × b × h)',sw='mm (b × h)',nad='Watertank',hl='Diepte',si='Breedte',ca='ca.',wag='Gewicht',wa='Gewicht',ck='5 filterfasen in een compacte behuizing',ob='Filterbehuizing',kon=('Constructie','Gesloten','alle cartridges binnenin'),m3='Slank formaat voor het gootsteenkastje',gl='Met kop',vol=('Vrije ruimte onder het filter','ca. 80 mm','voor cartridgewissel'),kar='Cartridge',
 bz=('Constructie','Zonder tank'),sre='Diameter',dv='mm (Ø × h)',dp='Compact filter voor het gootsteenkastje',mon=('Montage','Onder de gootsteen','zonder loodgieter'),mp='Slechts 15 cm breed – staand of liggend te monteren',c9='ca. 9 kg',wk='Filtercartridge')
T['es']=dict(top='CONTENIDO DEL SET',h='Filtro y grifo <span class=b>en un solo set</span>',st='+ 2 tiras para medir la dureza del agua',bat='Grifo de cocina de 3 vías',bs='con latiguillos de conexión y piezas de montaje',
 RO7=('Sistema de ósmosis inversa RO7','con accesorios de conexión y montaje'),RO7SLIM=('Sistema de ósmosis inversa RO7&nbsp;SLIM','con accesorios de conexión y montaje'),tank=('Depósito de agua','almacena el agua filtrada'),
 MOR101=('Sistema de ósmosis inversa Aquaphor&nbsp;Morion&nbsp;101S','con depósito de 5 l, indicador de cambio y accesorios de montaje'),MOR102=('Sistema de ósmosis inversa Aquaphor&nbsp;Morion&nbsp;102S','con depósito de 5 l, indicador de cambio y accesorios de montaje'),
 CK=('Filtro de agua Czysta&nbsp;Kropla&nbsp;UF','5 etapas, con cartuchos, indicador Timestrip, tubo y accesorios de montaje'),**{'3M401':('Filtro de agua 3M AP2-C401-SG','con cabezal, cartucho, tubos y pieza en T con válvula')},
 RO202S=('Sistema de ósmosis inversa Aquaphor&nbsp;RO-202S&nbsp;PRO','con cartuchos PRO 1, PRO 2, PRO 100 y PRO M, adaptador y accesorios de conexión'),CRA=('Filtro bajo fregadero Aquaphor&nbsp;Crystal&nbsp;A','con cartuchos K5, K2 y K7, indicador de cambio y accesorios de conexión'),CRH=('Filtro bajo fregadero Aquaphor&nbsp;Crystal&nbsp;H','con cartuchos K3, KH y K7, indicador de cambio y accesorios de conexión'),
 M800=('Filtro de ósmosis inversa Midea&nbsp;800&nbsp;GPD','sin depósito, con adaptador, indicador de cambio y piezas de montaje'),M400=('Filtro de ósmosis inversa Midea&nbsp;400&nbsp;GPD','sin depósito, con adaptador, indicador de cambio y piezas de montaje'),M800S=('Filtro de ósmosis inversa Midea&nbsp;800&nbsp;GPD&nbsp;Smart','sin depósito, con wifi, adaptador y piezas de montaje'),M600=('Filtro de ósmosis inversa Midea&nbsp;600&nbsp;GPD','sin depósito, con wifi, adaptador, cartuchos y piezas de montaje'),DAFI=('Filtro de agua DAFI Flow&nbsp;Comfort','con indicador LED (incl. 2 pilas AAA), Timestrip y conexión para filtro'),
 pod='Cabe <span class=b>bajo el fregadero</span>',podp='Montaje compacto en el mueble de cocina',red='<span class=b>Reduce</span> las sustancias no deseadas',redst='La reducción depende de la calidad del agua y del estado de los filtros.',kam='Cal',cl='Cloro',pb='Plomo',
 R={'MOR101':('con membrana de ósmosis inversa y bloque de carbón activo',['Metales pesados','Sustancias orgánicas','Arena y óxido']),'CK':('con ablandamiento, carbón activo y ultrafiltración',['Hierro','Arena y óxido']),'3M401':('con carbón activo y filtración fina',['Arena y óxido','Impurezas']),'CRA':('con prefiltro, bloque de carbón y filtro fino',['Sustancias orgánicas','Fenoles','Arena y óxido']),'CRH':('con los cartuchos K3, KH y K7',['Sustancias orgánicas','Fenoles','Arena y óxido']),'PAC':('con membrana de ósmosis inversa y filtro PAC',['Metales pesados','Arena y óxido']),'PCB':('con dos membranas de ósmosis inversa y filtro PCB',['Metales pesados','Arena y óxido']),'DAFI':('con resina de intercambio iónico y carbón de coco',['Cobre y plomo','Arena y partículas'])},
 jed='Unidad de filtrado',swh='mm (an. × al. × f.)',shw='mm (an. × f. × al.)',hsw='mm (f. × an. × al.)',sw='mm (an. × al.)',nad='Depósito de agua',hl='Fondo',si='Ancho',ca='aprox.',wag='Peso',wa='Peso',ck='5 etapas de filtración en una carcasa compacta',ob='Carcasa del filtro',kon=('Construcción','Cerrada','todos los cartuchos en el interior'),m3='Formato estrecho para el mueble bajo fregadero',gl='Con cabezal',vol=('Espacio libre bajo el filtro','aprox. 80 mm','para cambiar el cartucho'),kar='Cartucho',
 bz=('Construcción','Sin depósito'),sre='Diámetro',dv='mm (Ø × al.)',dp='Filtro compacto para el mueble bajo fregadero',mon=('Montaje','Bajo el fregadero','sin fontanero'),mp='Solo 15 cm de ancho: montaje vertical u horizontal',c9='aprox. 9 kg',wk='Cartucho filtrante')
naglowek,karta,pas,boks,tlo,zestaw,masse0,red0,clean,ci,b,CSS=(ns[k] for k in('naglowek','karta','pas','boks','tlo','zestaw','masse','red','clean','ci','b','CSS'))
NEW=('RO202S','CRA','CRH','M800','M800S','M400','M600','DAFI')
def masse(l,m,f):
    if m not in NEW:return masse0(l,m,f)
    t=T[l];pod=t['mp'] if m=='M600' else t['dp'] if m=='DAFI' else t['podp'];fs=80 if l!='nl' else 78
    x=pas(f,100,130,1800,215)+f'<h1 class=a style="top:145px;width:2000px;text-align:center;font-size:{fs}px">{t["pod"]}</h1><div class="a g" style="top:260px;width:2000px;text-align:center;font-size:40px">{pod}</div>'+pas(f,1262,385,660,1510)
    nap=lambda cx,cy,s,w=300:pas(f,cx-w//2,cy-27,w,54,f'<div class=g style="width:{w}px;text-align:center;font-size:32px;line-height:54px">{s}</div>')
    hl=f'{t["hl"]} '
    if m=='RO202S':x+=boks(400,t['jed'],'411 × 195 × 486',t['shw'])+boks(1160,t['wa'],'12 kg')+nap(705,1621,hl+'195 mm',420)
    if m in('CRA','CRH'):x+=boks(400,t['jed'],'280 × 105 × 375' if m=='CRA' else '260 × 90 × 350',t['shw']).replace('height:720px','height:1480px')+nap(705,1621,hl+('105 mm' if m=='CRA' else '90 mm'),420)
    if m in('M800','M400'):x+=boks(400,t['jed'],'125 × 375 × 370',t['shw'])+boks(1160,*t['bz'])+nap(241,1647,t['hl'],200)+nap(630,1706,t['si'],200)
    if m=='M800S':x+=boks(400,t['jed'],'105 × 444 × 414',t['shw'])+boks(1160,*t['bz'])+nap(420,1606,t['hl'],220)+nap(931,1676,t['si'],220)
    if m=='M600':x+=boks(400,t['jed'],'150 × 420 × 400',t['shw'])+boks(1160,*t['bz'],t['c9'])+nap(425,1667,t['hl'],210)+nap(965,1767,t['si'],210)
    if m=='DAFI':x+=boks(400,t['wk'],'110 × 275',t['dv'])+boks(1160,*t['mon']).replace('font-size:54px','font-size:50px')+nap(611,1822,t['sre'],220)
    return x
def red(l,m):
    t=T[l]
    k={'M800':'PAC','M400':'PAC','M800S':'PCB','M600':'PCB'}.get(m,m)
    x=red0(l,k)
    if m in('CRA','CRH'):x=x.replace(ci(1050,'Cl',t['cl']),ci(1050,'Pb',t['pb'])).replace(ci(470,'CaCO<sub style="font-size:48px;line-height:0">3</sub>',t['kam']),ci(470,'Cl',t['cl']))
    return x
LG={'cs':('CS','cz'),'sk':('SK','sk'),'fr':('FR','fr'),'nl':('NL','nl'),'es':('ES','es')}
R=json.load(open('/tmp/rynki3.json'));d=R['de']
G={}
for m in('RO7','RO7SLIM','MOR101','MOR102','CK','3M401')+NEW:
    for x in sh(f'zadania/zestawy_{m}_PL_galeria.txt').decode().splitlines():
        if '|' in x:G[x[:13]]=(m,re.findall(r'/main/(\S+)',x))
SLUG={};KOL=ns['KOL']={l:{} for l in LG}
for l,(L,_) in LG.items():
    for f in('zestawy_CK/RC_CK','zestawy_3M401/RC_3M401','zestawy_M400/RC_M400','zestawy_M800/RC_M800','zestawy_DAFI/RC_M600_DAFI'):
        v=list(openpyxl.load_workbook(io.BytesIO(sh(f'zrodla/{f}_{L}.xlsx'))).active.values);i=v[0].index('rich_content')
        for r in v[1:]:
            a=json.loads(r[i])['blocks'][1]['data'];s=re.search(r'Bateria_(.+?)_%s_RC'%l,a['url'])[1];mo=ns['MODEL'](s);al=a['alt'].split(':')[0]
            j=al.lower().index(mo.lower());KOL[l][s]=mo+al[j+len(mo):]
            e=str(r[0])
            if e in G:SLUG[re.search(r'Bateria_(\d+)',' '.join(G[e][1]))[1]]=s
FBR=lambda m:'RO7_Galeria_02' if m in('RO7','RO7SLIM') else 'Filtr_%s_{}_galeria_Reduziert'%('MOR101' if m in('MOR102','RO202S') else m)
FBM=lambda m:'Filtr_%s_{}_galeria_Masse'%m+('_Zestaw' if m in('RO7','RO7SLIM') else '')
EE={l:[e for e in G if e in R[k] and e in d and R[k][e][12]==0 and R[k][e][4]!='ONHOLD' and (G[e][0]=='CRA' and f'{l}/Zestaw_{e}_{l}_galeria_01_v2.jpg' or f'{l}/Zestaw_{e}_{l}_galeria_01.jpg') not in F] for l,(_,k) in LG.items()}
if __name__=='__main__':
    import collections as C
    for l in EE:print(l,len(EE[l]),C.Counter(G[e][0] for e in EE[l]))
    bs={re.search(r'Bateria_(\d+)',' '.join(G[e][1]))[1] for l in EE for e in EE[l]};print('brak slug',[x for x in bs if x not in SLUG]);
    if PROBA:EE={l:[next(e for e in EE[l] if G[e][0]==m) for m in dict.fromkeys(G[e][0] for e in EE[l])] for l in EE}
    need=sorted({G[e][1][0] for l in EE for e in EE[l]}|{FBM(m).format('pl')+'.jpg' for m in{v[0] for v in G.values()}}|{'Filtr_MOR101_pl_galeria_Reduziert.jpg'});need=[x if '/' in x else 'pl/'+x for x in need]
    subprocess.run(['git','checkout','origin/main','--']+need,cwd=RP,check=True)
    clean(RP+'pl/Filtr_MOR101_pl_galeria_Reduziert.jpg','/tmp/red.jpg',[(230,130,1770,330),(160,450,1840,1110),(500,1860,1500,1940)])
    OUT='/home/claude/podglad/braki/proba/' if PROBA else RP;new=[]
    with sync_playwright() as pw:
        g=pw.chromium.launch(executable_path='/usr/bin/google-chrome').new_page(viewport={'width':2000,'height':2000})
        def shot(f,x,p):
            if p in F or p in new:return
            os.makedirs(os.path.dirname(OUT+p),exist_ok=True)
            g.set_content(f'<!DOCTYPE html><meta charset=utf8><style>{CSS}</style><body><img class=a src="{b(f)}" style="left:0;top:0;width:2000px">{x}');g.evaluate('document.fonts.ready');g.wait_for_timeout(60);g.screenshot(path=OUT+p,type='jpeg',quality=92);new.append(p)
            q=g.evaluate("""(()=>{let r=[];const T=n=>{const R=document.createRange();R.selectNodeContents(n);return R.getBoundingClientRect()};for(const c of document.querySelectorAll('.c')){const B=c.getBoundingClientRect();for(const d of c.querySelectorAll('div')){if(d.children.length&&[...d.children].some(e=>e.tagName=='DIV'))continue;const z=T(d);if(d.innerText&&(z.right>B.right-8||z.bottom>B.bottom-10||z.top<B.top+8||z.left<B.left))r.push(d.innerText.slice(0,60))}}for(const d of document.querySelectorAll('h1,.a.g')){const z=T(d);if(d.innerText&&(z.right>1930||z.left<70))r.push('H '+d.innerText.slice(0,60))}for(const d of document.querySelectorAll('div')){if(d.style.display=='flex'&&d.scrollWidth>2000)r.push('szer')}return r})()""")
            if q:print('SPRAWDZ',p,q)
        for l in EE:
            M=dict.fromkeys(G[e][0] for e in EE[l])
            for m in M:
                r=FBR(m);r_=(r.format(l) if '{}' in r else r);
                if m not in('RO7','RO7SLIM'):shot('/tmp/red.jpg',red(l,'MOR101' if m in('MOR102','RO202S') else m),f'{l}/{r_}.jpg')
                elif f'{l}/{r_}.jpg' not in F:print('BRAK',l,r_)
                f=RP+'pl/'+FBM(m).format('pl')+'.jpg';shot(f,masse(l,m,f),f'{l}/{FBM(m).format(l)}.jpg')
            for e in EE[l]:
                m,p=G[e];f=RP+p[0];s=SLUG[re.search(r'Bateria_(\d+)',' '.join(p))[1]]
                shot(f,zestaw(l,m,s,f),f'{l}/Zestaw_{e}_{l}_galeria_01{"_v2" if m=="CRA" else ""}.jpg')
    open('/home/claude/podglad/braki/new.txt','w').write('\n'.join(new)+'\n');print(len(new))
    if PROBA:
        from PIL import Image
        for l in EE:
            q=[x for x in new if x.startswith(l+'/')];S=Image.new('RGB',(9*420,-(-len(q)//9)*420),'white')
            for i,x in enumerate(sorted(q,key=lambda z:('Zestaw_' not in z.split('/')[1][:7],z))):S.paste(Image.open(OUT+x).resize((416,416),Image.LANCZOS),(i%9*420,i//9*420))
            S.save(f'/tmp/v/pr_{l}.jpg',quality=88)
