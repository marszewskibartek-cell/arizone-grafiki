# Seria zestawów Midea 800GPD Smart (54): plansze DE/PL/IT, banery i treści RC na 9 rynków
import json,re,os,subprocess,base64,glob,shutil,openpyxl
from PIL import Image,ImageDraw
from playwright.sync_api import sync_playwright
RP='/home/claude/repo/arizone-grafiki/';RAW='https://raw.githubusercontent.com/marszewskibartek-cell/arizone-grafiki/main/'
F=set(open('/tmp/l.txt').read().split('\n'));L=json.load(open('m800s/lista.json'));O=L['O'];E8=sorted(json.load(open('m800.json')))
D='/tmp/claude-tool-results/906e0207-50a1-5d2f-a399-01b32e2c2f6d/'
# --- mapa baterii: DE plik -> plik w innych językach (z zestawów M800)
m8={r[0]:json.loads(r[4]) for r in json.load(open('rc_M800_DE.json'))}
pl8={str(r[0]):json.loads(r[2]) for r in list(openpyxl.load_workbook('RC_M800_PL.xlsx').active.values)[1:]}
st=lambda u:re.search(r'(Bateria_.+?)_\w\w_RC_0',u)[1]
MAP={st(m8[e]['blocks'][1]['data']['url']):st(pl8[e]['blocks'][1]['data']['url']) for e in pl8};MAP['Bateria_FLEXIBLE_Graphit']='Bateria_FLEXIBLE_Graphit'
gal8={x[:13]:x for x in open('zestawy_M800_DE_galeria.txt')}
# --- Pizaro: dane z zestawów M800
for e,s,p in (('5908027505919','5908027505384','5908027505940'),('5908027505926','5908027505391','5908027505957'),('5908027505933','5908027505407','5908027505964')):
    sku=next(x[1] for x in L['miss'] if x[0]==e);O[e]=dict(sku=sku,don=s,dt='Pizaro',rc=json.dumps(m8[p]),gal=gal8[p],m='MOR102')
assert len(O)==54
cur={}
for f in glob.glob(D+'*cf94509c.xlsx')[:1]:
    for x in openpyxl.load_workbook(f,read_only=True)['rc'].values:
        if x and str(x[0]) in O:cur[str(x[0])]=str(x)
FS=[('Filtr_M800S_de_RC_02.jpg','Midea 800 GPD Smart: 3 Filterstufen – PP-Schaum, Aktivkohle und zwei Membranen, ohne Tank'),('Filtr_M800S_de_RC_07_Zestaw.jpg','Midea 800 GPD Smart Technik: 1–4 bar, 4–38 °C, 120 l/h, 100–240 V'),('Filtr_M800S_de_RC_08_Zestaw.jpg','Midea 800 GPD Smart Wartung: PCB-Filter 6–12 Monate, Membranen 12–24 Monate')]
rows=[];gal=[];ke={};tap={};bad=[]
for e in sorted(O):
    o=O[e];j=json.loads(o['rc']);B=j['blocks'];assert len(B)==5
    for i,(f,a) in zip((0,2,4),FS):B[i]['data'].update(url=RAW+'de/'+f,mobileUrl=RAW+'de/'+f,alt=a);assert len(a)<=100,a
    for i in(1,3):
        f=B[i]['data']['url'].split('/')[-1]
        if 'de/'+f not in F:bad.append((e,'brak',f))
        if f not in cur.get(e,''):bad.append((e,'inna bateria?',f,sorted(set(re.findall(r'Bateria_[^/"]+?_RC_01',cur.get(e,'')))),o['dt'][-40:]))
    tap[e]=st(B[1]['data']['url']);ke[e]=re.findall(r'(Bateria_\d+_de_galeria_\w+\.jpg)',o['gal']);assert len(ke[e])==2 and all('de/'+k in F for k in ke[e])
    gal.append(f'{e} | '+' '.join(RAW+'de/'+n for n in [f'Zestaw_{e}_de_galeria_01_v2.jpg','Filtr_M800S_de_galeria_Reduziert.jpg','Filtr_M800S_de_galeria_Masse.jpg']+ke[e]))
    rows.append([e,o['sku'],'zestaw',5,json.dumps(j,ensure_ascii=False)])
print('baterie do sprawdzenia:',*bad,sep='\n ')
json.dump(rows,open('m800s/rc_M800S_DE.json','w'),ensure_ascii=False);open(RP+'zadania/zestawy_M800S_DE_galeria.txt','w').write('\n'.join(gal)+'\n')
T0=openpyxl.load_workbook('RC_M800_DE.xlsx');s0=T0.active;hd0=[c.value for c in s0[1]];print(s0.title,hd0,[str(c.value)[:40] for c in s0[2]])
s0.delete_rows(2,999)
for r in rows:s0.append([r[0],r[1],'Midea 800GPD Smart + '+str(O[r[0]]['dt']).split('+')[-1].strip(),'zestaw','5',r[4],'24.12: zestaw Midea 800GPD Smart, bez kranika'])
for c in s0['A'][1:]:c.number_format='@'
T0.save('m800s/RC_M800S_DE.xlsx')
json.dump(dict(tap=tap,ke=ke,don={e:O[e]['don'] for e in O},sku={e:O[e]['sku'] for e in O},MAP=MAP),open('m800s/meta.json','w'))
print(len(rows),'braki tlumaczenia baterii:',{t for t in tap.values() if t not in MAP})
