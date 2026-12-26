import json,re,glob,csv,subprocess,collections,hashlib,sys
from openpyxl import load_workbook,Workbook
csv.field_size_limit(10**9)
B=json.load(open('braki.json'))
M={'CS':'Czechy','SK':'Słowacja','IT':'Włochy','FR':'Francja','NL':'Holandia','ES':'Hiszpania'}
repo=set(subprocess.run(['git','-C','/home/claude/ag','ls-tree','-r','--name-only','origin/main'],capture_output=True,text=True).stdout.split('\n'))
D=collections.defaultdict(dict)
for f in glob.glob('/home/claude/ag/zrodla/zestawy_*/RC_*.xlsx'):
    if '/RC_3M_' in f: continue   # zastąpione przez 3M401
    L=f[-7:-5]
    for r in list(load_workbook(f,read_only=True).worksheets[0].iter_rows(values_only=True))[1:]:
        if r[0]:D[L].setdefault(str(r[0]),(r[1],r[2],f.split('/')[-1][3:-8]))
for f in glob.glob('/tmp/claude-tool-results/*/mcp-Google_Drive-blob-17982783*.csv'):
    R=list(csv.reader(open(f,encoding='utf-8')));h=R[0];i=h.index('rich_content')
    L=re.search(r'main/(\w\w)/',R[1][i]).group(1).upper()
    n='CRA' if 'CRA' in R[1][i] else 'CRH' if 'CRH' in R[1][i] else 'RO202S'
    for r in R[1:]:
        if r[0]:D[L].setdefault(r[0].strip().zfill(13),(r[1],r[i],n))
for L,rynek in M.items():
    b=B[rynek];W=[];bad=[]
    for e,x in b.items():
        if not x[8].startswith('Najpierw') or e not in D[L]:continue
        sku,rc,n=D[L][e];j=json.loads(rc);U=[k['data']['url'] for k in j['blocks']]
        ok=len(U)==5 and all(u.split('/main/')[1] in repo and u.split('/main/')[1].startswith(L.lower()+'/') for u in U) and all(k['data'].get('alt') for k in j['blocks'])
        (W if ok else bad).append((e,sku,rc,n,x[6],x[7]))
    wb=Workbook();ws=wb.active;ws.title='tresci';ws.append(['ean','sku','rich_content','wersja'])
    for w in W:
        ws.append([w[0],w[1],w[2],'26.12: '+w[3]]);ws.cell(ws.max_row,1).number_format='@'
    p=f'/home/claude/w/bezkarty/RC_bez_karty_{L}.xlsx';wb.save(p)
    open(f'bezkarty/{L}.txt','w').write(' '.join(w[0] for w in W))
    print(L,len(W),'złe',len(bad),bad[:1] and bad[0][:2],dict(collections.Counter(w[3] for w in W)),'widoczne',dict(collections.Counter(w[4] for w in W)),dict(collections.Counter(w[5] for w in W)),hashlib.sha256(open(p,'rb').read()).hexdigest())
