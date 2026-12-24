import re,json,glob,subprocess,base64,openpyxl
from playwright.sync_api import sync_playwright
exec(open('lista.py').read().split("u={O[e]")[0].replace("(('36cd53e6','CRH'),('0deb1ee3','MOR102'))","(('0deb1ee3','MOR102'),('36cd53e6','CRH'))").replace("print(","(lambda *a:0)("))
byean={v[0]:v for v in don.values()}
for e,s in (('5908027505940','5908027505384'),('5908027505957','5908027505391'),('5908027505964','5908027505407')):
    v=byean[s];O[e]=dict(sku=rows[e]['sku'],don=v[0],dt=v[1],rc=v[2],gal=v[3],m=v[4])
assert len(O)==53
cur={str(x[0]):str(x) for x in M['rc'].values if x and str(x[0]) in O}
RP='/home/claude/repo/arizone-grafiki/';RAW='https://raw.githubusercontent.com/marszewskibartek-cell/arizone-grafiki/main/de/'
files={l.strip() for l in open(RP+'../lista.txt')}
new={'Filtr_M800_de_RC_02_Zestaw.jpg','Filtr_M800_de_RC_07_Zestaw.jpg','Filtr_M800_de_RC_08_Zestaw.jpg','Filtr_M800_de_galeria_Masse.jpg','Filtr_M800_de_galeria_Reduziert.jpg'}
F=[('Filtr_M800_de_RC_02_Zestaw.jpg','Midea 800 GPD: 3 Filterstufen – PP-Schaum, Aktivkohle und Membran, ohne Tank'),('Filtr_M800_de_RC_07_Zestaw.jpg','Midea 800 GPD Technik: 1–6,9 bar, 4–38 °C, 126 l/h, 100–240 V'),('Filtr_M800_de_RC_08_Zestaw.jpg','Midea 800 GPD Wartung: PAC-Filter 6–12 Monate, Membran 12–24 Monate')]
out=[];gal=[];zle=[]
for e in sorted(O):
    o=O[e];j=json.loads(o['rc']);B=j['blocks'];assert len(B)==5
    for i,(f,a) in zip((0,2,4),F): B[i]['data'].update(url=RAW+f,mobileUrl=RAW+f,alt=a);assert len(a)<=100
    taps=[B[i]['data']['url'].split('/')[-1] for i in (1,3)]
    for t in taps:
        if 'de/'+t not in files: zle.append((e,'brak pliku',t))
        if t not in cur.get(e,''): zle.append((e,'inna bateria niż w obecnym RC',t,sorted(set(re.findall(r'Bateria_[^/"]+?_RC_01',cur.get(e,'')))),o['dt'][-40:]))
    ke=re.findall(r'(Bateria_\d+_de_galeria_\w+\.jpg)',o['gal']);assert len(ke)==2 and all('de/'+k in files for k in ke)
    gal.append(f"{e} | "+' '.join(RAW+n for n in [f'Zestaw_{e}_de_galeria_01.jpg','Filtr_M800_de_galeria_Reduziert.jpg','Filtr_M800_de_galeria_Masse.jpg']+ke))
    out.append([e,o['sku'],'zestaw',5,json.dumps(j,ensure_ascii=False)])
open('zestawy_M800_DE_galeria.txt','w').write('\n'.join(gal)+'\n');json.dump(out,open('rc_M800_DE.json','w'),ensure_ascii=False)
print(len(out),'niezgodne:',len(zle));[print(z) for z in zle]

# --- plansze zestawów
D=sorted({o['don'] for o in O.values()});subprocess.run(['git','checkout','HEAD','--']+[f'de/Zestaw_{d}_de_galeria_01.jpg' for d in D],cwd=RP,check=True,capture_output=True)
t=open('build.py').read().split("J['Zestaw_5908027503229_de_galeria_01']=")[1].split("# wymiary")[0]
src=open('build.py').read();CSS=src.split("CSS='''")[1].split("'''")[0]
P=lambda w,h,bg,x:f'<!DOCTYPE html><meta charset=utf8><body><style>{CSS}body{{width:{w}px;height:{h}px;background:{bg}}}</style>{x}'
R=RP+'de/';b=lambda f:'data:image/%s;base64,'%('png' if f.endswith('png') else 'jpeg')+base64.b64encode(open(f,'rb').read()).decode()
pan='#e2ebf4';cut=b('m800_cut.png');import os;os.makedirs('out',exist_ok=True)
with sync_playwright() as pw:
    g=pw.chromium.launch(executable_path='/usr/bin/google-chrome').new_page(viewport={'width':2000,'height':2000})
    for e,o in O.items():
        g.set_content(eval(t.replace('5907246687222',o['don']).strip()));g.evaluate('document.fonts.ready');g.wait_for_timeout(150);g.screenshot(path=f'out/Zestaw_{e}_de_galeria_01.jpg',type='jpeg',quality=92)
import shutil
for a in ('Filtr_M800_de_galeria_Masse','Filtr_M800_de_galeria_Reduziert','Filtr_M800_de_RC_07_Zestaw','Filtr_M800_de_RC_08_Zestaw'):shutil.copy(a+'.jpg','out')
shutil.copy('Midea_RC_02.jpg','out/Filtr_M800_de_RC_02_Zestaw.jpg')
from PIL import Image,ImageDraw
L=sorted(O);c=9;S=Image.new('RGB',(c*300,6*318),'white')
for i,e in enumerate(L):
    S.paste(Image.open(f'out/Zestaw_{e}_de_galeria_01.jpg').resize((294,294),Image.LANCZOS),(i%c*300,i//c*318+18));ImageDraw.Draw(S).text((i%c*300+4,i//c*318+3),f'{e}  {O[e]["sku"]}',fill='black')
S.save('Midea_800GPD_53_zestawy_DE.jpg',quality=90)
