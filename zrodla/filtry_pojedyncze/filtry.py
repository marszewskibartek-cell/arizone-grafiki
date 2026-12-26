# 5 pojedynczych filtrów: poprawka oznaczeń wymiarów (z niemieckich) + treści RC i galerie CZ, SK, PL, IT, FR. Nic nie wysyła.
import json,re,glob,csv,base64,openpyxl,subprocess
from playwright.sync_api import sync_playwright
RP='/home/claude/ag/';RAW='https://raw.githubusercontent.com/marszewskibartek-cell/arizone-grafiki/main/'
F=set(open('/tmp/files.txt').read().split('\n'))
E={'RO7':'5907246681657','Morion101S':'5907246685884','Morion102S':'5907246687147','Midea600':'8435356365756','CzystaKroplaUF':'5907246686171'}
U={'cs':('mm (š × v × h)','mm (v × š)','cca'),'sk':('mm (š × v × h)','mm (v × š)','cca'),'pl':('mm (szer. × wys. × gł.)','mm (wys. × szer.)','ok.'),'it':('mm (L × A × P)','mm (A × L)','ca.')}
b=lambda f:'data:image/jpeg;base64,'+base64.b64encode(open(f,'rb').read()).decode();new=[]
def nap(y,s,big=0,bg='#fff'):return f'<div style="position:absolute;left:1300px;top:{y-36}px;width:590px;height:72px;background:{bg};color:{"#0b1f3a" if big else "#046afa"};text-align:center;line-height:72px;white-space:nowrap;font-weight:{700 if big else 500};font-size:{50 if big else 38}px">{s}</div>'
with sync_playwright() as pw:
    g=pw.chromium.launch(executable_path='/usr/bin/google-chrome').new_page(viewport={'width':2000,'height':2000})
    for l,(swh,wb,ca) in U.items():
        for m in('RO7','Midea600'):
            f=RP+f'{l}/{m}_Galeria_03.jpg';x=nap(703,swh)
            if m=='RO7':x+=nap(602,f'390 × {ca} 650 × 140',1)+nap(1722,wb)+f'<div style="position:absolute;left:1040px;top:890px;width:78px;height:345px;background:#fff"><div style="position:absolute;left:-111px;top:115px;width:300px;height:70px;line-height:70px;text-align:center;transform:rotate(-90deg);color:#046afa;font-weight:700;font-size:38px">{ca} 650 mm</div></div>'
            else:x+=nap(1112,f'{ca} 9 kg',1)
            g.set_content(f'<!DOCTYPE html><meta charset=utf8><body style="margin:0;font-family:Montserrat"><img src="{b(f)}" style="position:absolute;left:0;top:0;width:2000px">{x}');g.evaluate('document.fonts.ready');g.wait_for_timeout(80)
            p=f'{l}/{m}_Galeria_03_v2.jpg';assert p not in F;g.screenshot(path=RP+p,type='jpeg',quality=93);new.append(p)
A={
'cs':dict(hero='čistá voda na každý den',st='{n} filtrace – jak to funguje',osm='Reverzní osmóza: membrána propustí téměř jen vodu',uhli='aktivní uhlí snižuje chlor a organické látky',min='mineralizace – minerály pro plnou chuť',tlak='integrovaný reduktor tlaku',nad='integrovaná 5l nádrž',tech='technické údaje',udr='snadná údržba a intervaly výměny',pcb='předfiltr PCB – dvě filtrační vrstvy v jedné kartuši',wifi='stav filtrů v aplikaci přes Wi-Fi',cer='vestavěné čerpadlo a flexibilní montáž',uf='ultrafiltrace bez odpadní vody',red='méně chloru, vodního kamene a železa',mon='kompaktní montáž pod dřez',n={7:'7 stupňů',4:'4 stupně',3:'3 stupně',5:'5 stupňů'}),
'sk':dict(hero='čistá voda na každý deň',st='{n} filtrácie – ako to funguje',osm='Reverzná osmóza: membrána prepustí takmer len vodu',uhli='aktívne uhlie znižuje chlór a organické látky',min='mineralizácia – minerály pre plnú chuť',tlak='integrovaný reduktor tlaku',nad='integrovaná 5 l nádrž',tech='technické údaje',udr='jednoduchá údržba a intervaly výmeny',pcb='predfilter PCB – dve filtračné vrstvy v jednej kartuši',wifi='stav filtrov v aplikácii cez Wi-Fi',cer='vstavané čerpadlo a flexibilná montáž',uf='ultrafiltrácia bez odpadovej vody',red='menej chlóru, vodného kameňa a železa',mon='kompaktná montáž pod drez',n={7:'7 stupňov',4:'4 stupne',3:'3 stupne',5:'5 stupňov'}),
'pl':dict(hero='czysta woda na co dzień',st='{n} filtracji – jak to działa',osm='Odwrócona osmoza: membrana przepuszcza prawie samą wodę',uhli='węgiel aktywny redukuje chlor i substancje organiczne',min='mineralizacja – minerały dla pełnego smaku',tlak='wbudowany reduktor ciśnienia',nad='wbudowany zbiornik 5 l',tech='dane techniczne',udr='prosta obsługa i terminy wymiany',pcb='filtr wstępny PCB – dwie warstwy w jednym wkładzie',wifi='stan filtrów w aplikacji przez Wi-Fi',cer='wbudowana pompa i elastyczny montaż',uf='ultrafiltracja bez ścieków',red='mniej chloru, kamienia i żelaza',mon='kompaktowy montaż pod zlewem',n={7:'7 stopni',4:'4 stopnie',3:'3 stopnie',5:'5 stopni'}),
'it':dict(hero='acqua pura ogni giorno',st='{n} di filtrazione – come funziona',osm="Osmosi inversa: la membrana lascia passare quasi solo l'acqua",uhli='il carbone attivo riduce cloro e sostanze organiche',min='mineralizzazione – minerali per un gusto pieno',tlak='riduttore di pressione integrato',nad='serbatoio integrato da 5 l',tech='dati tecnici',udr='manutenzione semplice e intervalli di cambio',pcb='prefiltro PCB – due strati in una cartuccia',wifi="stato dei filtri nell'app via Wi-Fi",cer='pompa integrata e installazione flessibile',uf='ultrafiltrazione senza acqua di scarto',red='meno cloro, calcare e ferro',mon='installazione compatta sotto il lavello',n={7:'7 stadi',4:'4 stadi',3:'3 stadi',5:'5 stadi'}),
'fr':dict(hero="de l'eau pure au quotidien",st='{n} de filtration – comment ça marche',osm="Osmose inverse : la membrane ne laisse passer presque que l'eau",uhli='le charbon actif réduit le chlore et les substances organiques',min='minéralisation – des minéraux pour le goût',tlak='réducteur de pression intégré',nad='réservoir intégré de 5 l',tech='données techniques',udr='entretien facile et intervalles de remplacement',pcb='préfiltre PCB – deux couches dans une cartouche',wifi="état des filtres dans l'application via Wi-Fi",cer='pompe intégrée et installation flexible',uf='ultrafiltration sans eau rejetée',red='moins de chlore, de calcaire et de fer',mon='installation compacte sous évier',n={7:'7 étapes',4:'4 étapes',3:'3 étapes',5:'5 étapes'})}
MOR=['hero',4,'osm','uhli','min','nad','tech','udr']
KO={'RO7':['hero',7,'osm','uhli','min','tlak','tech','udr'],'Morion101S':MOR,'Morion102S':MOR,'Midea600':['hero',3,'osm','pcb','wifi','cer','tech','udr'],'CzystaKroplaUF':['hero',5,'uf','uhli','red','mon','tech','udr']}
NZ={'RO7':'RO7','Morion101S':'Aquaphor Morion 101S','Morion102S':'Aquaphor Morion 102S','Midea600':'Midea 600 GPD','CzystaKroplaUF':'Czysta Kropla UF'}
K={'cs':'CZ','sk':'SK','pl':'PL','it':'IT','fr':'FR'}
FN=F|set(new)
for l in K:
    wb=openpyxl.Workbook();ws=wb.active;ws.title='tresci';ws.append(['ean','sku','rich_content'])
    if l=='fr':
        for r in csv.DictReader(open(glob.glob('/tmp/claude-tool-results/*/mcp-Google_Drive-blob-1798275386112*.csv')[0],encoding='utf-8-sig')):ws.append([r['ean'],r['sku'],r['rich_content']])
        for f in('CK','3M401'):
            v=list(openpyxl.load_workbook(RP+f'zrodla/zestawy_{f}/RC_{f}_FR.xlsx').active.values);h=v[0]
            for r in v[1:]:ws.append([str(r[h.index('ean')]),str(r[h.index('sku')] or ''),r[h.index('rich_content')]])
    for m,e in E.items():
        bl=[]
        for i,k in enumerate(KO[m],1):
            p=f'{l}/{m}_RC_0{i}.jpg';assert p in FN,p
            t=A[l]['st'].format(n=A[l]['n'][k]) if isinstance(k,int) else A[l][k]
            alt=f'{NZ[m]} – {t}' if k!='osm' else t
            assert len(alt)<=100,alt
            bl.append({'type':'image','data':{'url':RAW+p,'mobileUrl':RAW+p,'alt':alt},'separator':False})
        ws.append([e,'',json.dumps({'version':'1.0','blocks':bl},ensure_ascii=False)])
    for c in ws['A']:c.number_format='@'
    for r in list(ws.values)[1:]:
        for u in re.findall(r'"url": "([^"]+)"',r[2]):
            q=u.replace('{ADRES}/',RAW).replace(RAW,'');assert q in FN and q.startswith(l+'/'),(l,r[0],u)
    wb.save(f'/home/claude/w/rc/RC_{K[l]}.xlsx');print(l,ws.max_row-1)
    if l!='fr':
        out=[]
        for m,e in E.items():
            g_=sorted(x for x in F if re.fullmatch(f'{l}/{m}_Galeria_0\\d.jpg',x));g_=[x.replace('_03.jpg','_03_v2.jpg') if m in('RO7','Midea600') else x for x in g_]
            assert all(x in FN for x in g_);out.append(f'{e} | '+' '.join(RAW+x for x in g_))
        t=f'zadania/filtry_{K[l]}_galeria.txt';open(RP+t,'w').write('\n'.join(out)+'\n');new.append(t)
open('/home/claude/w/new_f.txt','w').write('\n'.join(new)+'\n')
