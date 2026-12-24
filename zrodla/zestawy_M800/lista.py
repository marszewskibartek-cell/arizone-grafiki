import openpyxl,glob,re,json,collections
D='/tmp/claude-tool-results/906e0207-50a1-5d2f-a399-01b32e2c2f6d/';Z='/home/claude/repo/arizone-grafiki/zadania/'
load=lambda t:next(openpyxl.load_workbook(f,read_only=True) for f in glob.glob(D+'*'+t+'.xlsx'))
suf=lambda s:re.sub(r'^Z?[-.]?CK[.-]\d+(?:\.\d+)?[-_]','',str(s)).replace('.','-').lstrip('0-')
M=load('cf94509c');print([(s.title,s.max_row) for s in M])
rows={}
for s in M:
    r=list(s.values);h=[str(x) for x in r[0]]
    if 'ean' in h and 'sku' in h:
        for x in r[1:]:
            d=dict(zip(h,x))
            if d.get('ean') and re.search(r'CK\.0*36[-_]',str(d['sku'])): rows[str(d['ean'])]=d
print(len(rows))
don={}
for t,m in (('36cd53e6','CRH'),('0deb1ee3','MOR102')):
    G={l.split(' | ')[0]:l.strip() for l in open(Z+f'zestawy_{m}_DE_galeria.txt') if '|' in l}
    for x in load(t).worksheets[0].values:
        if x and str(x[0]) in G: don.setdefault(suf(x[1]),(str(x[0]),x[2],x[5],G[str(x[0])],m))
print(len(don));miss=[];O={}
for e,d in rows.items():
    k=suf(d['sku'])
    if k in don: O[e]=dict(sku=d['sku'],tytul=d.get('tytul'),don=don[k][0],dt=don[k][1],rc=don[k][2],gal=don[k][3],m=don[k][4])
    else: miss.append((e,d['sku'],d.get('tytul')))
print(len(O),'brak dawcy:',miss)
for e,o in O.items():print(e,o['sku'],'|',str(o['tytul'])[:110],'|',o['dt'].split('+')[-1][:70])
json.dump(O,open('/home/claude/podglad/m800.json','w'),ensure_ascii=False)
u={O[e]['don'] for e in O}
for k,v in don.items():
    if v[0] not in u: print('DAWCA?',k,v[0],v[1])
for m in ['RO7','RO7SLIM','MOR101','MOR102','CRA','RO202S','CRH']:
    for l in open(Z+f'zestawy_{m}_DE_galeria.txt'):
        if re.search('59080275020(17|24|31)',l): print(m,l[:13],re.findall(r'Bateria_(\d+)_de_galeria_K',l))
s=[x for x in M['rc'].values if x and str(x[0])=='5908027505940' or '5908027505940' in map(str,x or [])];print([str(v)[:1500] for v in s[0]] if s else 0)
