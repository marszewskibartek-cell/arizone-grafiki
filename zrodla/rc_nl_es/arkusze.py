import openpyxl,json,sys,os,io,re,collections as C
sys.argv=['x'];import rc_nl_es as Q
P=Q.P;R=P.R;d=R['de'];RAW='https://raw.githubusercontent.com/marszewskibartek-cell/arizone-grafiki/main/'
Fn=P.F|set(open('new_rc.txt').read().split('\n'))
for l,L in(('nl','NL'),('es','ES')):
    BAT={};SKU={}
    for f in('zestawy_CK/RC_CK','zestawy_3M401/RC_3M401','zestawy_M400/RC_M400','zestawy_M800/RC_M800','zestawy_DAFI/RC_M600_DAFI'):
        v=list(openpyxl.load_workbook(io.BytesIO(Q.sh(f'zrodla/{f}_{L}.xlsx'))).active.values);i=v[0].index('rich_content')
        for r in v[1:]:
            j=json.loads(r[i]);s=re.search(r'Bateria_(.+?)_%s_RC'%l,j['blocks'][1]['data']['url'])[1];BAT.setdefault(s,(j,j['blocks'][1],j['blocks'][3]))
    W=[];bez=[]
    for e,(m,p) in P.G.items():
        if m not in Q.MM or e not in R[l] or R[l][e][4]=='ONHOLD' or R[l][e][2]=='NOWY':continue
        s=P.SLUG[re.search(r'Bateria_(\d+)',' '.join(p))[1]]
        if s not in BAT:bez.append((e,s));continue
        j=json.loads(json.dumps(BAT[s][0]));M=Q.MM[m];rr=['r2','r4' if 'r4' in Q.T[l][M] else 'r7','r8']
        for k,r in zip((0,2,4),rr):
            x=j['blocks'][k]['data'];u=RAW+f'{l}/{M}_{Q.PL[r]}.jpg'
            for z in('url','mobileUrl'):
                if z in x:x[z]=u
            x['alt']=Q.alt(l,M,r)
        for b in j['blocks']:
            assert b['data']['url'].split('/main/')[1] in Fn and 0<len(b['data']['alt'])<=100,(e,b)
        W.append((e,str(d[e][1]),json.dumps(j,ensure_ascii=False),'26.12: '+m,R[l][e][2]))
    wb=openpyxl.Workbook();ws=wb.active;ws.title='tresci';ws.append(['ean','sku','rich_content','wersja'])
    for w in W:ws.append(w[:4]);ws.cell(ws.max_row,1).number_format='@'
    wb.save(f'RC_zestawy_{L}.xlsx');open(f'{L}_ean.json','w').write(json.dumps([w[0] for w in W if w[4]=='BRAK DANYCH']))
    open(f'{L}_all.json','w').write(json.dumps([w[0] for w in W]))
    print(L,len(W),C.Counter((w[3],w[4]) for w in W),'bez baterii',bez,os.path.getsize(f'RC_zestawy_{L}.xlsx'));print([b['data']['alt'] for b in json.loads(W[60][2])['blocks']]);print(W[60][2][:500])
