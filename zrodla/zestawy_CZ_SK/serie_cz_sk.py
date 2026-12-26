# Galerie zestawów na CZ i SK: podmiana tekstów na gotowych planszach PL (układ i zdjęcia bez zmian). Nic nie wysyła.
import json,re,os,glob,subprocess,base64,sys,cv2,numpy as np,openpyxl
from playwright.sync_api import sync_playwright
RP='/home/claude/ag/';RAW='https://raw.githubusercontent.com/marszewskibartek-cell/arizone-grafiki/main/'
PROBA='proba' in sys.argv
F=set(open('/tmp/files.txt').read().split('\n'))
B=json.load(open('/home/claude/w/braki.json'));KR={'cs':'Czechy','sk':'Słowacja'}
G={}
for m in('RO7','RO7SLIM','MOR101','MOR102','CK','3M401'):
    for l in open(RP+f'zadania/zestawy_{m}_PL_galeria.txt'):
        if '|' in l:G[l[:13]]=(m,re.findall(r'/main/(\S+)',l))
def co(*p):subprocess.run(['git','checkout','-q','HEAD','--',*p],cwd=RP,check=True)
S1={}  # EAN zestawu -> (slug baterii)
KOL={'cs':{},'sk':{}};SLUG={}
for l,L in(('cs','CS'),('sk','SK')):
    for m,f in(('CK','CK'),('3M401','3M401')):
        v=list(openpyxl.load_workbook(RP+f'zrodla/zestawy_{f}/RC_{f}_{L}.xlsx').active.values);i=v[0].index('rich_content')
        for r in v[1:]:
            d=json.loads(r[i])['blocks'][1]['data'];s=re.search(r'Bateria_(.+?)_%s_RC'%l,d['url'])[1]
            mm=re.sub(r'^.*?(?:baterie|batéria) ','',d['alt']).split(':')[0];KOL[l][s]=mm
            e=str(r[0])
            if e in G and G[e][0]==m:SLUG[re.search(r'Bateria_(\d+)',' '.join(G[e][1]))[1]]=s
MODEL=lambda s:next(m for m in('SOLID_SPRING','VENOM_2','RETRO_2','FLEXIBLE','VENOM','HighFlex','SLENDER','MAGNETO','LINKO','NORDIC','PARMA','Vera','Goma','Pizaro') if s.startswith(m)).replace('_',' ')
T={'cs':dict(top='OBSAH SADY',h='Filtr a baterie <span class=b>v jedné sadě</span>',st='+ 2 proužky na měření tvrdosti vody',bat='3cestná kuchyňská baterie',bs='s připojovacími hadičkami a montážními díly',
 RO7=('Systém reverzní osmózy RO7','s připojovacím a montážním příslušenstvím'),RO7SLIM=('Systém reverzní osmózy RO7&nbsp;SLIM','s připojovacím a montážním příslušenstvím'),tank=('Nádrž na vodu','uchovává filtrovanou vodu'),
 MOR101=('Systém reverzní osmózy Aquaphor&nbsp;Morion&nbsp;101S','s nádrží 5 l, ukazatelem výměny a montážním příslušenstvím'),MOR102=('Systém reverzní osmózy Aquaphor&nbsp;Morion&nbsp;102S','s nádrží 5 l, ukazatelem výměny a montážním příslušenstvím'),
 CK=('Vodní filtr Czysta&nbsp;Kropla&nbsp;UF','5stupňový, s kartušemi, ukazatelem Timestrip, hadičkou a montážním příslušenstvím'),**{'3M401':('Vodní filtr 3M AP2-C401-SG','s hlavicí, kartuší, hadičkami a T-kusem s ventilem')},
 pod='Vejde se <span class=b>pod dřez</span>',podp='Úsporná montáž do kuchyňské skříňky',red='<span class=b>Snižuje</span> nežádoucí látky',redst='Míra snížení závisí na kvalitě vody a stavu filtrů.',
 kam='Vodní kámen',cl='Chlor',R={'MOR101':('díky membráně reverzní osmózy a bloku aktivního uhlí',['Těžké kovy','Organické látky','Písek a rez']),'CK':('díky změkčení, aktivnímu uhlí a ultrafiltraci',['Železo','Písek a rez']),'3M401':('díky aktivnímu uhlí a jemné filtraci',['Písek a rez','Nečistoty'])},
 jed='Filtrační jednotka',swh='mm (š × v × h)',shw='mm (š × h × v)',hsw='mm (h × š × v)',sw='mm (š × v)',nad='Nádrž na vodu',hl='Hloubka',si='Šířka',ca='cca',wag='Hmotnost',ck='5 stupňů filtrace v kompaktním krytu',ob='Kryt filtru',kon=('Konstrukce','Uzavřená','všechny kartuše uvnitř'),m3='Štíhlá konstrukce do skříňky pod dřezem',gl='S hlavicí',vol=('Volný prostor pod filtrem','cca 80 mm','na výměnu kartuše'),kar='Kartuše'),
'sk':dict(top='OBSAH SADY',h='Filter a batéria <span class=b>v jednej sade</span>',st='+ 2 prúžky na meranie tvrdosti vody',bat='3-cestná kuchynská batéria',bs='s pripojovacími hadičkami a montážnymi dielmi',
 RO7=('Systém reverznej osmózy RO7','s pripojovacím a montážnym príslušenstvom'),RO7SLIM=('Systém reverznej osmózy RO7&nbsp;SLIM','s pripojovacím a montážnym príslušenstvom'),tank=('Nádrž na vodu','uchováva filtrovanú vodu'),
 MOR101=('Systém reverznej osmózy Aquaphor&nbsp;Morion&nbsp;101S','s nádržou 5 l, ukazovateľom výmeny a montážnym príslušenstvom'),MOR102=('Systém reverznej osmózy Aquaphor&nbsp;Morion&nbsp;102S','s nádržou 5 l, ukazovateľom výmeny a montážnym príslušenstvom'),
 CK=('Vodný filter Czysta&nbsp;Kropla&nbsp;UF','5-stupňový, s kartušami, ukazovateľom Timestrip, hadičkou a montážnym príslušenstvom'),**{'3M401':('Vodný filter 3M AP2-C401-SG','s hlavicou, kartušou, hadičkami a T-kusom s ventilom')},
 pod='Zmestí sa <span class=b>pod drez</span>',podp='Úsporná montáž do kuchynskej skrinky',red='<span class=b>Znižuje</span> nežiaduce látky',redst='Miera zníženia závisí od kvality vody a stavu filtrov.',
 kam='Vodný kameň',cl='Chlór',R={'MOR101':('vďaka membráne reverznej osmózy a bloku aktívneho uhlia',['Ťažké kovy','Organické látky','Piesok a hrdza']),'CK':('vďaka zmäkčeniu, aktívnemu uhliu a ultrafiltrácii',['Železo','Piesok a hrdza']),'3M401':('vďaka aktívnemu uhliu a jemnej filtrácii',['Piesok a hrdza','Nečistoty'])},
 jed='Filtračná jednotka',swh='mm (š × v × h)',shw='mm (š × h × v)',hsw='mm (h × š × v)',sw='mm (š × v)',nad='Nádrž na vodu',hl='Hĺbka',si='Šírka',ca='cca',wag='Hmotnosť',ck='5 stupňov filtrácie v kompaktnom kryte',ob='Kryt filtra',kon=('Konštrukcia','Uzavretá','všetky kartuše vnútri'),m3='Štíhla konštrukcia do skrinky pod drezom',gl='S hlavicou',vol=('Voľný priestor pod filtrom','cca 80 mm','na výmenu kartuše'),kar='Kartuša')}
CSS='''*{box-sizing:border-box;margin:0}body{font-family:Montserrat;color:#0b1f3a;position:relative;overflow:hidden;width:2000px;height:2000px}.a{position:absolute}.c{background:#fff;border-radius:36px}.b{color:#046afa}.g{color:#5b6b80}.n{background:#046afa;color:#fff;border-radius:50%;display:flex;align-items:center;justify-content:center;font-weight:700}.f{display:flex;flex-direction:column;align-items:center;justify-content:center;text-align:center}h1{font-weight:700}'''
b=lambda f:'data:image/jpeg;base64,'+base64.b64encode(open(f,'rb').read()).decode()
def tlo(f,y,x):
    z=cv2.imread(f);return '#%02x%02x%02x'%tuple(int(v) for v in z[y,x][::-1])
def pas(f,l,t,w,h,x='',s=''):return f'<div class="a" style="left:{l}px;top:{t}px;width:{w}px;height:{h}px;background:{tlo(f,t+3,l+3)};{s}">{x}</div>'
def karta(l,w,h,n,t,s,fs=38):return f'<div class="a c" style="left:{l}px;top:1490px;width:{w}px;height:{h}px"><div class="a n" style="left:28px;top:{(h-64)//2}px;width:64px;height:64px;font-size:32px">{n}</div><div class=a style="left:112px;top:0;width:{w-140}px;height:{h}px;display:flex;flex-direction:column;justify-content:center"><div style="font-weight:700;font-size:{fs}px;line-height:1.2">{t}</div><div class=g style="font-size:30px;line-height:1.25;margin-top:8px;font-weight:500">{s}</div></div></div>'
def naglowek(f,t):
    return pas(f,150,75,1700,215)+f'<div class="a b" style="top:86px;width:2000px;text-align:center;font-weight:700;font-size:34px;letter-spacing:.16em">{t["top"]}</div><h1 class=a style="top:146px;width:2000px;text-align:center;font-size:88px">{t["h"]}</h1>'
def zestaw(l,m,slug,f):
    t=T[l];kol=KOL[l][slug][len(MODEL(slug)):].strip();bn=f'{t["bat"]} {MODEL(slug).replace(" ","&nbsp;")}';bs=f'{kol}, {t["bs"]}'
    x=naglowek(f,t)+f'<div class=a style="left:60px;top:1470px;width:1880px;height:430px;background:{tlo(f,1990,20)}"></div>'
    if m in('RO7','RO7SLIM'):x+=karta(80,597,268,1,*t[m],36)+karta(701,598,268,2,*t['tank'])+karta(1323,597,268,3,bn,bs,36)
    else:x+=karta(80,908,250,1,*t[m])+karta(1012,908,250,2,bn,bs)
    return x+f'<div class="a g" style="top:1810px;width:2000px;text-align:center;font-size:34px;font-weight:500">{t["st"]}</div>'
def boks(y,n,v,u=''):
    return f'<div class="a c f" style="left:1290px;top:{y}px;width:610px;height:720px"><div class=g style="font-size:40px">{n}</div><div style="font-weight:700;font-size:54px;margin:26px 0;white-space:nowrap">{v}</div><div class=b style="font-size:40px;font-weight:500">{u}</div></div>'
def masse(l,m,f):
    t=T[l];pod=t['podp'] if m not in('CK','3M401') else t['ck'] if m=='CK' else t['m3']
    x=pas(f,100,130,1800,215)+f'<h1 class=a style="top:145px;width:2000px;text-align:center;font-size:80px">{t["pod"]}</h1><div class="a g" style="top:260px;width:2000px;text-align:center;font-size:40px">{pod}</div>'+pas(f,1262,385,660,1510)
    nap=lambda cx,cy,s,w=360:pas(f,cx-w//2,cy-28,w,56,f'<div class=g style="width:{w}px;text-align:center;font-size:32px;line-height:56px">{s}</div>')
    if m=='RO7':x+=boks(400,t['jed'],f'390 × {t["ca"]} 650 × 140',t['swh']).replace('font-size:54px','font-size:50px')+boks(1160,t['nad'],'Ø 275 × 380','mm')+nap(647,1745,f'{t["hl"]} 140 mm')+pas(f,1044,900,74,300,f'<div class=b style="position:absolute;left:-108px;top:115px;width:290px;text-align:center;font-weight:700;font-size:36px;line-height:70px;transform:rotate(-90deg)">{t["ca"]} 650 mm</div>')
    if m=='RO7SLIM':x+=boks(400,t['jed'],'330 × 420 × 110',t['swh'])+boks(1160,t['nad'],'Ø 275 × 380','mm')+nap(532,1605,f'{t["hl"]} 110 mm')
    if m[:3]=='MOR':x+=boks(400,t['jed'],'371 × 190 × 420',t['hsw'])+boks(1160,t['wag'],'6,2 kg')+nap(708,1619,f'{t["si"]} 190 mm')
    if m=='CK':x+=boks(400,t['ob'],'420 × 200 × 400',t['shw'])+boks(1160,*t['kon'])+nap(533,1727,t['si'],240)+nap(1075,1680,t['hl'],220)
    if m=='3M401':x+=boks(400,t['gl'],'102 × 265',t['sw'])+boks(1160,*t['vol'])+nap(608,1790,t['kar'],240)
    return x
def clean(src,out,boxes):
    a=cv2.imread(src);sm=cv2.resize(a,None,fx=.125,fy=.125,interpolation=cv2.INTER_AREA);k=np.zeros(sm.shape[:2],np.uint8)
    for x0,y0,x1,y1 in boxes:k[y0//8:-(-y1//8),x0//8:-(-x1//8)]=255
    f=cv2.GaussianBlur(cv2.inpaint(sm,k,9,cv2.INPAINT_TELEA),(0,0),6);F_=cv2.resize(f,(2000,2000),interpolation=cv2.INTER_CUBIC).astype(np.float32)
    M=cv2.GaussianBlur(cv2.resize(k,(2000,2000),interpolation=cv2.INTER_LINEAR),(0,0),8).astype(np.float32)[...,None]/255;M=np.clip(M*1.6,0,1);cv2.imwrite(out,(a*(1-M)+F_*M).astype(np.uint8),[1,96])
ci=lambda x,t,l:f'<div class="a f" style="left:{x}px;top:470px;width:480px"><div class="f b" style="width:360px;height:360px;border:12px solid #046afa;border-radius:50%;font-weight:700;font-size:{84 if len(t)>3 else 150}px;background:rgba(255,255,255,.55)"><span>{t}</span></div><div style="font-weight:700;font-size:60px;margin-top:34px;white-space:nowrap">{l}</div></div>'
def red(l,m):
    t=T[l];s,p=t['R'][m];fs=62 if len(p)==2 else 48
    return f'<h1 class=a style="top:150px;width:2000px;text-align:center;font-size:88px">{t["red"]}</h1><div class="a g" style="top:285px;width:2000px;text-align:center;font-size:44px">{s}</div>'+ci(470,'CaCO<sub style="font-size:48px;line-height:0">3</sub>',t['kam'])+ci(1050,'Cl',t['cl'])+f'<div class=a style="left:0;top:1040px;width:2000px;display:flex;justify-content:center;gap:40px">'+''.join(f'<div class=f style="padding:0 64px;height:{160 if len(p)==2 else 130}px;border-radius:80px;background:#046afa;color:#fff;font-weight:700;font-size:{fs}px;white-space:nowrap">{q}</div>' for q in p)+f'</div><div class=a style="top:1872px;width:2000px;text-align:center;font-size:36px">{t["redst"]}</div>'
FB={'RO7':('RO7_Galeria_02','Filtr_RO7_{}_galeria_Masse_Zestaw'),'RO7SLIM':('RO7_Galeria_02','Filtr_RO7SLIM_{}_galeria_Masse_Zestaw'),'MOR101':('Filtr_MOR101_{}_galeria_Reduziert','Filtr_MOR101_{}_galeria_Masse'),'MOR102':('Filtr_MOR101_{}_galeria_Reduziert','Filtr_MOR102_{}_galeria_Masse'),'CK':('Filtr_CK_{}_galeria_Reduziert','Filtr_CK_{}_galeria_Masse'),'3M401':('Filtr_3M401_{}_galeria_Reduziert','Filtr_3M401_{}_galeria_Masse')}
EE={l:sorted(e for e,x in B[KR[l]].items() if x[3]=='Brak nowych zdjęć' and e in G) for l in KR}
if PROBA:
    EE={l:[([e for e in EE[l] if G[e][0]==m and i(e)]+[e for e in EE[l] if G[e][0]==m])[0] for m,i in(('RO7',lambda e:'33552' in ' '.join(G[e][1]) or True),('RO7SLIM',lambda e:'5907246683552' in ' '.join(G[e][1])),('MOR101',lambda e:'5907246683514' in ' '.join(G[e][1])),('MOR102',lambda e:True),('CK',lambda e:True),('3M401',lambda e:'682791' in ' '.join(G[e][1])))] for l in KR}
co(*sorted({G[e][1][0] for l in KR for e in EE[l]}|{f'pl/{y.format("pl")}.jpg' for v in FB.values() for y in v}|{'cs/RO7_Galeria_02.jpg','sk/RO7_Galeria_02.jpg'}))
clean(RP+'pl/Filtr_MOR101_pl_galeria_Reduziert.jpg','/tmp/red.jpg',[(230,130,1770,330),(160,450,1840,1110),(500,1860,1500,1940)])
new=[]
with sync_playwright() as pw:
    g=pw.chromium.launch(executable_path='/usr/bin/google-chrome').new_page(viewport={'width':2000,'height':2000})
    def shot(f,x,p):
        assert p not in F,p
        g.set_content(f'<!DOCTYPE html><meta charset=utf8><style>{CSS}</style><body><img class=a src="{b(f)}" style="left:0;top:0;width:2000px">{x}');g.evaluate('document.fonts.ready');g.wait_for_timeout(60);g.screenshot(path=RP+p,type='jpeg',quality=92);new.append(p)
        q=g.evaluate("""(()=>{let r=[];const T=n=>{const R=document.createRange();R.selectNodeContents(n);return R.getBoundingClientRect()};for(const c of document.querySelectorAll('.c')){const B=c.getBoundingClientRect();for(const d of c.querySelectorAll('div')){if(d.children.length&&[...d.children].some(e=>e.tagName=='DIV'))continue;const z=T(d);if(d.innerText&&(z.right>B.right-8||z.bottom>B.bottom-10||z.top<B.top+8||z.left<B.left))r.push(d.innerText.slice(0,60))}}for(const d of document.querySelectorAll('h1')){const z=T(d);if(z.right>1900||z.left<100)r.push(d.innerText)}return r})()""")
        if q:print('SPRAWDZ',p,q)
    for l in KR:
        for m in('MOR101','CK','3M401'):shot('/tmp/red.jpg',red(l,m),f'{l}/Filtr_{m}_{l}_galeria_Reduziert.jpg')
        for m in FB:
            f=RP+f'pl/{FB[m][1].format("pl")}.jpg';shot(f,masse(l,m,f),f'{l}/{FB[m][1].format(l)}.jpg')
        out=[]
        for e in EE[l]:
            m,p=G[e];f=RP+p[0];n=f'{l}/Zestaw_{e}_{l}_galeria_01.jpg';bat=re.search(r'Bateria_(\d+)',' '.join(p))[1]
            shot(f,zestaw(l,m,SLUG[bat],f),n);out.append(f'{e} | '+' '.join(RAW+q for q in[n]+[f'{l}/{y.format(l)}.jpg' for y in FB[m]]+p[3:]))
        if not PROBA:
            t=f'zadania/zestawy_{"CZ" if l=="cs" else "SK"}_galeria.txt';open(RP+t,'w').write('\n'.join(out)+'\n');new.append(t);print(l,len(out))
open('/home/claude/w/new_czsk.txt','w').write('\n'.join(new)+'\n');print(len(new),'brak slugow',[x for x in {re.search(r'Bateria_(\d+)',' '.join(G[e][1]))[1] for e in EE['cs']} if x not in SLUG])
