# RC: 11 baterii (VENOM 2, PARMA, SLENDER) + pojedyncze zestawy bez RC na PL, CZ, SK, IT, FR, NL, ES
import sys,json,re,io,openpyxl,collections as C
sys.path.insert(0,'/tmp');sys.path.insert(0,'/home/claude/podglad/braki')
import bat,plansze as P,listy
RAW=listy.RAW;R=P.R;d=R['de'];F=set(open('/tmp/pliki.txt').read().split('\n'));KU=json.load(open('ku.json'))
A={'cs':('4 stupně filtrace ve 3 krocích','7 stupňů filtrace ve 3 krocích','technické údaje','snadná údržba, výměna po 6–12 měsících','l/den','Aquaphor Crystal A'),
'sk':('4 stupne filtrácie v 3 krokoch','7 stupňov filtrácie v 3 krokoch','technické údaje','jednoduchá údržba, výmena po 6–12 mesiacoch','l/deň',''),
'it':('4 stadi di filtrazione in 3 fasi','7 stadi di filtrazione in 3 fasi','dati tecnici','manutenzione semplice, cambio ogni 6–12 mesi','l/giorno',''),
'fr':('4 étapes de filtration en 3 temps','7 étapes de filtration en 3 temps','données techniques','entretien simple, changement tous les 6–12 mois','l/jour',''),
'pl':('4 stopnie filtracji w 3 krokach','7 stopni filtracji w 3 krokach','dane techniczne','prosta konserwacja','l/dobę','')}
img=lambda p,a:{"type":"image","data":{"url":RAW+p,"mobileUrl":RAW+p,"alt":a},"separator":False}
for l,m,L in(('pl','pl','PL'),('cs','cz','CS'),('sk','sk','SK'),('it','it','IT'),('fr','fr','FR'),('nl','nl','NL'),('es','es','ES')):
    fx={}   # slug flexible -> ean w arkuszu
    for e,x in bat.B[l].items():
        s=re.search(r'Bateria_(.+?)_%s_RC'%l,x)[1];fx[s]=x
    BL={}
    for f in('zestawy_CK/RC_CK','zestawy_3M401/RC_3M401','zestawy_M400/RC_M400','zestawy_M800/RC_M800'):
        try:v=list(openpyxl.load_workbook(io.BytesIO(P.sh(f'zrodla/{f}_{L}.xlsx'))).active.values)
        except Exception:continue
        i=v[0].index('rich_content')
        for r in v[1:]:
            j=json.loads(r[i])['blocks'];s=re.search(r'Bateria_(.+?)_%s_RC'%l,j[1]['data']['url'])[1];BL.setdefault(s,(j[1],j[3]))
            if f.endswith('RC_CK') and str(r[0])=='5908027503069':CKr=j
    W=[]
    for e in KU:
        w=R[m].get(e)
        if not w or w[2]=='NOWY' or w[4]=='ONHOLD':continue
        s=re.match(r'de/Bateria_(.+?)_de_RC',d[e][15])[1]
        if s in fx:x=fx[s]
        else:
            mo,k=('VENOM_2',s[8:]) if s.startswith('VENOM_2') else ('PARMA',s[6:]);x=fx['FLEXIBLE_'+k].replace('FLEXIBLE',mo) if l else 0
            x=re.sub('(?<=[ "])'+mo.replace('_','_')+'(?=[ :])',mo.replace('_',' '),x)
        b=[q for q in json.loads(x.replace('{ADRES}/',RAW))['blocks'] if q['type']=='image' and q['data'].get('url','').split('/main/')[-1] in F]
        W.append((e,str(d[e][1] or ''),b,'26.12: '+s,w[2]))
    for e in P.G:
        w=R[m].get(e);mo=P.G[e][0]
        if not w or w[2] not in('BRAK DANYCH','BRAK') or w[4]=='ONHOLD' or l in('nl','es') or mo not in('RO7SLIM','MOR101','MOR102','CK'):continue
        s=P.SLUG[re.search(r'Bateria_(\d+)',' '.join(P.G[e][1]))[1]];a=A[l]
        if mo=='CK':b=CKr
        else:
            f={'RO7SLIM':'RO7SLIM','MOR101':'Morion101S','MOR102':'Morion102S'}[mo];n={'RO7SLIM':'RO7 SLIM','MOR101':'Aquaphor Morion 101S','MOR102':'Aquaphor Morion 102S'}[mo]
            tech='2,8–6,0 bar, 2–45 °C' if mo=='RO7SLIM' else f'1,9–6,3 bar, 5–38 °C, {190 if mo=="MOR101" else 375} {a[4]}'
            b=[img(f'{l}/{f}_RC_02.jpg',f'{n}: {a[1] if mo=="RO7SLIM" else a[0]}'),BL[s][0],img(f'{l}/{f}_RC_07_Zestaw.jpg',f'{n}, {a[2]}: {tech}'),BL[s][1],img(f'{l}/{f}_RC_08.jpg',f'{n}: {a[3]}')]
        W.append((e,str(d[e][1] or ''),b,'26.12: '+mo,w[2]))
    for w in W:
        assert len(w[2])>=5,(w[0],len(w[2]))
        for q in w[2]:assert q['data']['url'].split('/main/')[1] in F and 0<len(q['data']['alt'])<=100 and '_2_' not in q['data']['alt'] and 'VENOM_' not in q['data']['alt'],q
    wb=openpyxl.Workbook();ws=wb.active;ws.title='tresci';ws.append(['ean','sku','rich_content','wersja'])
    for w in W:ws.append((w[0],w[1],json.dumps({"version":"1.0","blocks":w[2]},ensure_ascii=False),w[3]));ws.cell(ws.max_row,1).number_format='@'
    n={'CS':'CZ'}.get(L,L);wb.save(f'rc/RC_reszta_{n}.xlsx');print(n,len(W),' '.join(w[0] for w in W));print('   ',[q['data']['alt'] for q in W[0][2]][:6],len(W[5][2]),[q['data']['alt'] for q in W[-1][2]][:5])
