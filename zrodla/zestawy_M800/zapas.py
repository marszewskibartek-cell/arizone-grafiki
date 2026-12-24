# Treści RC zestawów Midea 800GPD na rynki, gdzie oferty jeszcze nie istnieją
import openpyxl,json,re,glob
D='/tmp/claude-tool-results/906e0207-50a1-5d2f-a399-01b32e2c2f6d/'
F=set(open('/tmp/l.txt').read().split('\n'));RAW='https://raw.githubusercontent.com/marszewskibartek-cell/arizone-grafiki/main/'
FA={'cs':['Midea 800 GPD: 3 stupně filtrace – PP pěna, aktivní uhlí a membrána, bez nádrže','Midea 800 GPD, technické údaje: 1–6,9 bar, 4–38 °C, 126 l/h, 100–240 V','Midea 800 GPD, údržba: filtr PAC 6–12 měsíců, membrána 12–24 měsíců'],
'sk':['Midea 800 GPD: 3 stupne filtrácie – PP pena, aktívne uhlie a membrána, bez nádrže','Midea 800 GPD, technické údaje: 1–6,9 bar, 4–38 °C, 126 l/h, 100–240 V','Midea 800 GPD, údržba: filter PAC 6–12 mesiacov, membrána 12–24 mesiacov'],
'it':['Midea 800 GPD: 3 stadi di filtrazione – schiuma PP, carbone attivo e membrana, senza serbatoio','Midea 800 GPD, dati tecnici: 1–6,9 bar, 4–38 °C, 126 l/h, 100–240 V','Midea 800 GPD, manutenzione: filtro PAC 6–12 mesi, membrana 12–24 mesi'],
'fr':['Midea 800 GPD : 3 étapes de filtration – mousse PP, charbon actif et membrane, sans réservoir','Midea 800 GPD, données techniques : 1–6,9 bar, 4–38 °C, 126 l/h, 100–240 V','Midea 800 GPD, entretien : filtre PAC 6–12 mois, membrane 12–24 mois'],
'nl':['Midea 800 GPD: 3 filterfasen – PP-schuim, actieve kool en membraan, zonder tank','Midea 800 GPD, technische gegevens: 1–6,9 bar, 4–38 °C, 126 l/h, 100–240 V','Midea 800 GPD, onderhoud: PAC-filter 6–12 maanden, membraan 12–24 maanden'],
'es':['Midea 800 GPD: 3 etapas de filtración – espuma PP, carbón activo y membrana, sin depósito','Midea 800 GPD, datos técnicos: 1–6,9 bar, 4–38 °C, 126 l/h, 100–240 V','Midea 800 GPD, mantenimiento: filtro PAC 6–12 meses, membrana 12–24 meses']}
alt={}
for f in glob.glob(D+'mcp-Google_Drive-blob-1798105*.xlsx'):
    for s in openpyxl.load_workbook(f):
        for r in s.values:
            for c in r:
                if c and '"blocks"' in str(c):
                    for b in json.loads(c)['blocks']:
                        d=b['data'];u=d.get('url','')
                        if 'Bateria' in u and re.search(r'(?:/main/|ADRES}/)(\w\w/)',u): alt[re.split(r'/main/|ADRES}/',u)[1]]=d['alt']
def zast(p):
    m=re.search(r'Bateria_(Pizaro|Vera|LINKO|RETRO_2)_',p)
    if not m: return
    for w in ('VENOM_2','NORDIC'):
        v=alt.get(p.replace(m[1],w,1))
        if v: return v.replace(w.replace('_',' '),m[1].replace('_',' '))
print(len(alt))
pl=list(openpyxl.load_workbook('RC_M800_PL.xlsx').active.values)[1:]
bad=[]
for l,fa in FA.items():
    wb=openpyxl.Workbook();s=wb.active;s.title='tresci';s.append(['ean','sku','rich_content','wersja']);n=0
    for e,sku,c,_ in pl:
        j=json.loads(c)
        for k,b in enumerate(j['blocks']):
            d=b['data'];p=d['url'].split('/main/')[1].replace('pl/',l+'/',1).replace('_pl_RC',f'_{l}_RC')
            a=fa[k//2] if k%2==0 else alt.get(p) or zast(p)
            if p not in F: bad.append((l,e,'brak pliku',p))
            if not a: bad.append((l,e,'brak ALT',p))
            elif len(a)>100: bad.append((l,e,'ALT>100',a))
            d.update(url=RAW+p,mobileUrl=RAW+p,alt=a)
        s.append([str(e),sku,json.dumps(j,ensure_ascii=False),'Midea 800GPD, zapas 24.12']);n+=1
    for r in s.iter_rows(min_col=1,max_col=1):r[0].number_format='@'
    wb.save(f'RC_M800_{l.upper()}.xlsx');print(l,n)
u=sorted({x[2:] for x in bad});print(len(bad),*u[:40],sep='\n')
