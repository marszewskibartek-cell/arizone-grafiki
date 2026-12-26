# RC NL i ES dla zestawów RO-202S, Kryształ A/H, Morion 101S/102S, RO7 SLIM. Treść = tłumaczenie gotowych banerów FR/DE. Nic nie wysyła.
import cv2,numpy as np,base64,json,io,re,sys,os,openpyxl
sys.path.insert(0,'/home/claude/podglad/braki');os.chdir('/home/claude/podglad/braki');import plansze as P
os.chdir('rc');RP=P.RP;sh=P.sh
from playwright.sync_api import sync_playwright
bs=sh('zrodla/zestawy_M800/build.py').decode();js=sh('zrodla/zestawy_M800/jezyki.py').decode();CSS=bs.split("CSS='''")[1].split("'''")[0]
ns={'cv2':cv2,'np':np};exec(bs[bs.index('def clean('):bs.index("clean('Midea_Red")],ns);clean=ns['clean'];exec(js[js.index('hd=lambda'):js.index('def rc7(')],ns);hd,it=ns['hd'],ns['it'];b=P.b
HD=lambda t,h:hd(t,h).replace('top:46px','top:62px').replace('top:90px','top:104px')
clean(RP+'fr/RO202S_RC_02.jpg','bg2.jpg',[(90,40,1500,170),(90,200,1910,790)]);clean(RP+'fr/RO202S_RC_08.jpg','bg8.jpg',[(90,180,880,470),(80,560,890,760),(890,180,1960,640)])
clean(RP+'fr/CrystalA_RC_04.jpg','bg4.jpg',[(90,40,1240,170),(90,240,1570,640)])
def rc2(x):
    col=lambda l,bg,fg,hc,h,i:f'<div class="a c" style="left:{l}px;top:210px;width:580px;height:570px;background:{bg};color:{fg}"><div class=a style="left:40px;top:30px;font-weight:700;font-size:{37 if len(h)<24 else 31}px;white-space:nowrap;color:{hc}">{h}</div>{i}</div>'
    c=lambda q,n0,dk=0:''.join(it(100+150*i,n,t,s,dk) for i,(n,t,s) in enumerate(q))
    return hd(x[0],x[1])+col(100,'#fff','#0b1f3a','#046afa',x[2],c(x[3],0))+col(710,'#0b1f3a','#fff','#7fb0ff',x[4],c(x[5],0,1)+f'<div class=a style="left:40px;bottom:46px;right:30px;font-weight:700;font-size:40px;line-height:1.2">{x[6]}</div>')+col(1320,'#fff','#0b1f3a','#046afa',x[7],c(x[8],0))
def rc7(x):
    k,h,r1,r2=x;o=HD(k,h)
    for y,r in((230,r1),(510,r2)):
        w=(1780-20*(len(r)-1))/len(r)
        for i,(a,t) in enumerate(r):o+=f'<div class="a c" style="left:{100+i*(w+20):.0f}px;top:{y}px;width:{w:.0f}px;height:250px;padding:38px 34px"><div class=b style="font-weight:700;font-size:{46 if len(a)<15 else 38}px;line-height:1.15;white-space:nowrap">{a}</div><div style="font-size:{29}px;line-height:1.3;margin-top:18px;font-weight:500">{t}</div></div>'
    return o
def rc8(w):return f'<div class="a b" style="left:100px;top:195px;font-weight:700;font-size:30px;letter-spacing:.2em">{w[0]}</div><h1 class=a style="left:100px;top:250px;font-size:56px;white-space:nowrap">{w[1]}</h1><div class="a g" style="left:100px;top:340px;width:770px;font-size:35px;line-height:1.3">{w[2]}</div><div class="a g" style="left:100px;top:600px;width:760px;font-size:27px;line-height:1.35">{w[7]}</div>'+''.join(f'<div class="a c f" style="left:{l}px;top:190px;width:490px;height:440px;padding:0 30px"><div class=b style="font-weight:700;font-size:{50 if len(a)<15 else 43}px;white-space:nowrap">{a}</div><div style="font-size:34px;line-height:1.3;margin-top:34px;font-weight:500">{t}</div></div>' for l,a,t in((900,w[3],w[4]),(1410,w[5],w[6])))
def rc4(x):return HD(x[0],x[1])+f'<div class="a c" style="left:100px;top:250px;width:820px;height:380px;padding:60px"><div class=b style="font-weight:700;font-size:{82 if len(x[2])<14 else 66}px;line-height:1.15;white-space:nowrap">{x[2]}</div><div style="font-size:38px;margin-top:22px;font-weight:500">{x[3]}</div></div><div class="a c" style="left:960px;top:250px;width:600px;height:380px;padding:58px 48px"><div class=b style="font-weight:700;font-size:54px">{x[4]}</div><div style="font-size:33px;line-height:1.28;margin-top:26px;font-weight:500">{x[5]}</div></div>'
V='✓';T={}
def nl_mor(m,l):return dict(
 r2=['ZO WERKT HET','4 filterfasen in 3 stappen','Voorfiltratie',[(1,'Voorfilter K5 · 5 µm','Zand, roest, zwevende deeltjes'),(2,'Koolblok K2','Chloor, organische stoffen, zware metalen'),(V,'Auto\u2011Lock','Cartridges met één hand vervangen')],'Omgekeerde osmose',[(3,f'Membraan {m}','houdt opgeloste stoffen tegen – ze gaan naar de afvoer')],'Het hart van het systeem','Nabehandeling en tank',[(4,'Mineralisatie K7M','voegt calcium en magnesium toe'),(V,'Ingebouwde tank van 5 l','voorraad gefilterd water'),(V,'Vervangingsindicator','geeft aan wanneer te vervangen')]],
 r7=['WERKING EN TECHNIEK','Technische gegevens in één oogopslag',[('1,9–6,3 bar','Werkdruk'),('5–38 °C','Watertemperatuur'),(l+' l/dag','Filtercapaciteit')],[('1 : 5','Verhouding zuiver water / afvalwater (concentraat)'),('0,0005 µm',f'Filterfijnheid van het membraan {m}')]],
 r8=['ONDERHOUD','Eenvoudig onderhoud','Cartridges met één hand vervangen – Auto\u2011Lock','6–12 maanden*','K5 en K2: 6 maanden<br>K7M: 12 maanden','18 maanden*',f'Membraan {m}','* opgave fabrikant, afhankelijk van waterkwaliteit en verbruik'])
def es_mor(m,l):return dict(
 r2=['CÓMO FUNCIONA','4 etapas de filtración en 3 pasos','Prefiltración',[(1,'Prefiltro K5 · 5 µm','Arena, óxido, partículas'),(2,'Bloque de carbón K2','Cloro, materia orgánica, metales pesados'),(V,'Auto\u2011Lock','Cartuchos que se cambian con una mano')],'Ósmosis inversa',[(3,f'Membrana {m}','retiene las sustancias disueltas, que van al desagüe')],'El corazón del equipo','Postratamiento y depósito',[(4,'Mineralización K7M','aporta calcio y magnesio'),(V,'Depósito integrado de 5 l','reserva de agua filtrada'),(V,'Indicador de cambio','avisa cuándo cambiar')]],
 r7=['FUNCIONAMIENTO Y TÉCNICA','Datos técnicos de un vistazo',[('1,9–6,3 bar','Presión de trabajo'),('5–38 °C','Temperatura del agua'),(l+' l/día','Capacidad de filtración')],[('1 : 5','Relación agua pura / agua de rechazo (concentrado)'),('0,0005 µm',f'Finura de filtración de la membrana {m}')]],
 r8=['MANTENIMIENTO','Mantenimiento sencillo','Cartuchos que se cambian con una mano – Auto\u2011Lock','6–12 meses*','K5 y K2: 6 meses<br>K7M: 12 meses','18 meses*',f'Membrana {m}','* dato del fabricante, según la calidad del agua y el consumo'])
T['nl']={'Morion101S':nl_mor('RO-50S','190'),'Morion102S':nl_mor('RO-100S','375'),
'RO202S':dict(r2=['ZO WERKT HET','4 filterfasen in 3 stappen','Voorfiltratie',[(1,'Voorfilter PRO 1 · 2-in-1','Roest, chloor, zware metalen'),(2,'Koolblok PRO 2','Chloor en organische chloorverbindingen'),(V,'Ingebouwde pomp','volle capaciteit, ook bij lage druk')],'Omgekeerde osmose',[(3,'Membraan PRO 100','houdt opgeloste stoffen tegen – ze gaan naar de afvoer')],'Het hart van het systeem','Nabehandeling en tank',[(4,'Mineralisatie PRO M','verrijkt het water met magnesium'),(V,'Ingebouwde tank van 5 l','voorraad gefilterd water'),(V,'Digitaal display','TDS-waarde en filterstatus')]],
 r7=['WERKING EN TECHNIEK','Technische gegevens in één oogopslag',[('1,9–6,3 bar','Werkdruk'),('5–38 °C','Watertemperatuur'),('15,2 l/u','Filtercapaciteit')],[('0,0005 µm','Filterfijnheid van het membraan PRO 100'),('24 V','Voeding, ingang 100–240 V')]],
 r8=['ONDERHOUD','Eenvoudig onderhoud','Resterende levensduur van elke cartridge op het display','tot 6 maanden*','PRO 1, PRO 2 en PRO M','18–24 maanden*','Membraan PRO 100','* opgave fabrikant, afhankelijk van waterkwaliteit en verbruik']),
'CrystalA':dict(r2=['ZO WERKT HET','3 filterfasen voor helder water','Voorfiltratie',[(1,'Voorfilter K5 · 5 µm','Zand, roest, slib'),(2,'Koolblok K2','Chloor, organische stoffen, zware metalen'),(V,'Click & Turn','Cartridges vervangen zonder gereedschap')],'Fijnfilter',[(3,'Fijnfilter K7','houdt resterende deeltjes tot 0,8 µm tegen')],'Fijnste fase: 0,8&nbsp;µm','Uitrusting',[(V,'Zonder stroom','geen afvalwater – sorptiefilter'),(V,'2 liter per minuut','gefilterd water zonder wachten'),(V,'Via de kraan','gefilterd water uit de aparte uitloop van de 3-wegkraan')]],
 r4=['ACTIEVE KOOL · FASE 2','Koolblok K2 met Aqualen-vezel','tot 3 µm','filterfijnheid van het koolblok K2','Aqualen-vezel','De ionenwisselende vezel bindt zware metalen, de kool chloor en organische stoffen.'],
 r8=['ONDERHOUD','Eenvoudig onderhoud','Cartridges vervangen zonder gereedschap – Click & Turn','3–6 maanden*','Voorfilter K5, afhankelijk van de troebelheid','6.000 l*','Capaciteit van de cartridges','* opgave fabrikant, afhankelijk van waterkwaliteit en verbruik']),
'CrystalH':dict(r2=['ZO WERKT HET','3 filterfasen met waterontharding','Voorfilter en ontharding',[(1,'Voorfilter K3 · 5 µm','Deeltjes, roest, chloor'),(2,'Ontharding KH','verlaagt de waterhardheid'),(V,'K3 en K7: 1× per jaar','aanbevolen vervanging van de koolblokken')],'Fijnfilter',[(3,'Fijnfilter K7','houdt resterende deeltjes tot 0,8 µm tegen')],'Fijnste fase: 0,8&nbsp;µm','Uitrusting',[(V,'Zonder stroom','geen afvalwater – sorptiefilter'),(V,'2 liter per minuut','gefilterd water zonder wachten'),(V,'Via de kraan','gefilterd water uit de aparte uitloop van de 3-wegkraan')]],
 r4=['ONTHARDING · FASE 2','Onthardingscartridge KH','Minder kalk','dankzij ionenwisselaarhars','Regenereerbaar','De KH-cartridge kan meerdere keren met zout worden geregenereerd – zie handleiding.'],
 r8=['ONDERHOUD','Eenvoudig onderhoud','Cartridges vervangen zonder gereedschap – Click & Turn','ca. 3 maanden*','KH regenereren – bij middelhard water','6.000 l*','Capaciteit van de cartridges','* richtwaarde van de fabrikant, afhankelijk van hardheid en verbruik']),
'RO7SLIM':dict(r2=['ZO WERKT HET','7 filterfasen in 3 stappen','Voorfiltratie',[(1,'Sedimentfilter 5 µm','Zand, roest, zwevende deeltjes'),(2,'Sedimentfilter 1 µm','fijnere deeltjes'),(3,'Actiefkoolblok','Chloor, geur, smaak')],'Omgekeerde osmose',[(4,'Membraan 75 GPD','houdt opgeloste stoffen tegen – ze gaan naar de afvoer')],'Het hart van het systeem','Nabehandeling',[(5,'Actiefkool-nafilter','frisse smaak'),(6,'Mineralisatiefilter','voegt mineralen toe'),(7,'Biokeramisch filter','laatste nabehandeling')]],
 r7=['WERKING EN TECHNIEK','Stabiele werking, eenvoudige aansluiting',[('2,8–6,0 bar','Werkdruk'),('2–45 °C','Watertemperatuur'),('3/8"','Wateraansluiting'),('PE 1/4"','Slangen')],[('tot ca. 270 l','gefilterd water per dag'),('Snelkoppelingen','voor eenvoudige montage'),('PP','Materiaal van behuizing en kop')]],
 r8=['ONDERHOUD','Eenvoudig onderhoud','Vervangingsintervallen van de filters','6–12 maanden*','Cartridges vervangen','3–4 jaar*','Membraan vervangen','* richtwaarde, afhankelijk van waterkwaliteit en verbruik'])}
T['es']={'Morion101S':es_mor('RO-50S','190'),'Morion102S':es_mor('RO-100S','375'),
'RO202S':dict(r2=['CÓMO FUNCIONA','4 etapas de filtración en 3 pasos','Prefiltración',[(1,'Prefiltro PRO 1 · 2 en 1','Óxido, cloro, metales pesados'),(2,'Bloque de carbón PRO 2','Cloro y compuestos organoclorados'),(V,'Bomba integrada','pleno rendimiento incluso con baja presión')],'Ósmosis inversa',[(3,'Membrana PRO 100','retiene las sustancias disueltas, que van al desagüe')],'El corazón del equipo','Postratamiento y depósito',[(4,'Mineralización PRO M','enriquece el agua con magnesio'),(V,'Depósito integrado de 5 l','reserva de agua filtrada'),(V,'Pantalla digital','valor TDS y estado de los filtros')]],
 r7=['FUNCIONAMIENTO Y TÉCNICA','Datos técnicos de un vistazo',[('1,9–6,3 bar','Presión de trabajo'),('5–38 °C','Temperatura del agua'),('15,2 l/h','Caudal de filtración')],[('0,0005 µm','Finura de filtración de la membrana PRO 100'),('24 V','Alimentación, entrada 100–240 V')]],
 r8=['MANTENIMIENTO','Mantenimiento sencillo','Vida útil restante de cada cartucho en la pantalla','hasta 6 meses*','PRO 1, PRO 2 y PRO M','18–24 meses*','Membrana PRO 100','* dato del fabricante, según la calidad del agua y el consumo']),
'CrystalA':dict(r2=['CÓMO FUNCIONA','3 etapas de filtración para un agua clara','Prefiltración',[(1,'Prefiltro K5 · 5 µm','Arena, óxido, lodos'),(2,'Bloque de carbón K2','Cloro, materia orgánica, metales pesados'),(V,'Click & Turn','Cambio de cartuchos sin herramientas')],'Filtro fino',[(3,'Filtro fino K7','retiene partículas residuales de hasta 0,8 µm')],'Etapa más fina: 0,8&nbsp;µm','Equipamiento',[(V,'Sin electricidad','sin agua de rechazo, filtro por sorción'),(V,'2 litros por minuto','agua filtrada sin esperas'),(V,'Por el grifo','agua filtrada por la salida propia del grifo de 3 vías')]],
 r4=['CARBÓN ACTIVO · ETAPA 2','Bloque de carbón K2 con fibra Aqualen','hasta 3 µm','finura de filtración del bloque K2','Fibra Aqualen','La fibra de intercambio iónico fija los metales pesados; el carbón, el cloro y la materia orgánica.'],
 r8=['MANTENIMIENTO','Mantenimiento sencillo','Cambio de cartuchos sin herramientas – Click & Turn','3–6 meses*','Prefiltro K5, según la turbidez','6.000 l*','Capacidad de los cartuchos','* dato del fabricante, según la calidad del agua y el consumo']),
'CrystalH':dict(r2=['CÓMO FUNCIONA','3 etapas de filtración con ablandamiento','Prefiltro y ablandamiento',[(1,'Prefiltro K3 · 5 µm','Partículas, óxido, cloro'),(2,'Ablandamiento KH','reduce la dureza del agua'),(V,'K3 y K7: 1 vez al año','cambio recomendado de los bloques de carbón')],'Filtro fino',[(3,'Filtro fino K7','retiene partículas residuales de hasta 0,8 µm')],'Etapa más fina: 0,8&nbsp;µm','Equipamiento',[(V,'Sin electricidad','sin agua de rechazo, filtro por sorción'),(V,'2 litros por minuto','agua filtrada sin esperas'),(V,'Por el grifo','agua filtrada por la salida propia del grifo de 3 vías')]],
 r4=['ABLANDAMIENTO · ETAPA 2','Cartucho ablandador KH','Menos cal','con resina de intercambio iónico','Regenerable','El cartucho KH se puede regenerar varias veces con sal: consulte las instrucciones.'],
 r8=['MANTENIMIENTO','Mantenimiento sencillo','Cambio de cartuchos sin herramientas – Click & Turn','aprox. 3 meses*','Regenerar KH con agua de dureza media','6.000 l*','Capacidad de los cartuchos','* valor orientativo del fabricante, según la dureza y el consumo']),
'RO7SLIM':dict(r2=['CÓMO FUNCIONA','7 etapas de filtración en 3 pasos','Prefiltración',[(1,'Sedimentos 5&nbsp;µm','Arena, óxido, partículas'),(2,'Sedimentos 1&nbsp;µm','partículas más finas'),(3,'Bloque de carbón activo','Cloro, olor, sabor')],'Ósmosis inversa',[(4,'Membrana 75 GPD','retiene las sustancias disueltas, que van al desagüe')],'El corazón del equipo','Postratamiento',[(5,'Posfiltro de carbón activo','sabor fresco'),(6,'Filtro mineralizador','aporta minerales'),(7,'Filtro biocerámico','último postratamiento')]],
 r7=['FUNCIONAMIENTO Y TÉCNICA','Funcionamiento estable, conexión sencilla',[('2,8–6,0 bar','Presión de trabajo'),('2–45 °C','Temperatura del agua'),('3/8"','Conexión de agua'),('PE 1/4"','Tubos')],[('hasta aprox. 270 l','de agua filtrada al día'),('Conectores rápidos','para un montaje sencillo'),('PP','Material de la carcasa y del cabezal')]],
 r8=['MANTENIMIENTO','Mantenimiento sencillo','Intervalos de cambio de los filtros','6–12 meses*','Cambiar los cartuchos','3–4 años*','Cambiar la membrana','* valor orientativo, según la calidad del agua y el consumo'])}
MM={'RO202S':'RO202S','CRA':'CrystalA','CRH':'CrystalH','MOR101':'Morion101S','MOR102':'Morion102S','RO7SLIM':'RO7SLIM'}
NZ={'RO202S':'Aquaphor RO-202S PRO','CrystalA':'Aquaphor Crystal A','CrystalH':'Aquaphor Crystal H','Morion101S':'Aquaphor Morion 101S','Morion102S':'Aquaphor Morion 102S','RO7SLIM':'RO7 SLIM'}
PL={'r2':'RC_02_Zestaw','r4':'RC_04','r7':'RC_07_Zestaw','r8':'RC_08'}
cz=lambda s:re.sub('<br>',', ',s).replace('&nbsp;',' ').replace('*','')
def alt(l,m,r):
    x=T[l][m][r];n=NZ[m]
    if r=='r2':a=f'{n}: {x[1]}'
    if r=='r4':a=f'{n}: {x[1]}'
    if r=='r7':a=f'{n}: '+', '.join(v for v,_ in x[2]+x[3][:1])
    if r=='r8':a=f'{n}: {x[1]}, {x[3]}'
    return cz(a)[:100]
if __name__=='__main__':
    Z=[]
    with sync_playwright() as pw:
        g=pw.chromium.launch(executable_path='/usr/bin/google-chrome').new_page(viewport={'width':2000,'height':820})
        for l in T:
            for m,x in T[l].items():
                for r in x:
                    bg={'r2':f"url({b('bg2.jpg')})",'r4':f"url({b('bg4.jpg')})",'r7':'#eef3f9','r8':f"url({b('bg8.jpg')})"}[r]
                    p=f'{l}/{m}_{PL[r]}.jpg';assert p not in P.F,p
                    g.set_content(f'<!DOCTYPE html><meta charset=utf8><style>{CSS}body{{width:2000px;height:820px;background:{bg};background-size:100% 100%}}</style><body>'+globals()['rc'+r[1]](x[r]));g.evaluate('document.fonts.ready');g.wait_for_timeout(80);g.screenshot(path=RP+p,type='jpeg',quality=92);Z.append(p)
                    q=g.evaluate("""(()=>{let r=[];const T=n=>{const R=document.createRange();R.selectNodeContents(n);return R.getBoundingClientRect()};for(const c of document.querySelectorAll('.c')){const B=c.getBoundingClientRect();let L=[];for(const d of c.querySelectorAll('div')){if([...d.children].some(e=>e.tagName=='DIV'))continue;if(!d.innerText)continue;const z=T(d);if(!d.classList.contains('n'))L.push(z);if(z.right>B.right-8||z.bottom>B.bottom-12)r.push(d.innerText)}L.sort((a,b)=>a.top-b.top);for(let i=1;i<L.length;i++)if(L[i].top<L[i-1].bottom-9)r.push('zachodzi '+i)}return r})()""")
                    if q:print('SPRAWDZ',p,q)
    open('new_rc.txt','w').write('\n'.join(Z)+'\n')
    from PIL import Image
    for l in T:
        q=[p for p in Z if p.startswith(l)];S=Image.new('RGB',(3*860,6*360),'white')
        for i,p in enumerate(q):S.paste(Image.open(RP+p).resize((850,349),Image.LANCZOS),(i%3*860,i//3*360))
        S.save(f'/tmp/v/rc_{l}.jpg',quality=88)
