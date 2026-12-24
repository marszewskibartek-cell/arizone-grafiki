# Seria zestawów Midea 400GPD (53): plansze DE/PL/IT, banery 8 języków, treści RC. Baza: gotowe zestawy Midea 800 z tą samą baterią.
import json,re,os,subprocess,base64,shutil,openpyxl,cv2
import numpy as np
from PIL import Image,ImageDraw
from playwright.sync_api import sync_playwright
RP='/home/claude/repo/arizone-grafiki/';RAW='https://raw.githubusercontent.com/marszewskibartek-cell/arizone-grafiki/main/';H8='../'
Q=json.load(open('mapa.json'));mp=Q['mp'];sku=Q['sku'];E=sorted(mp)
F=set(subprocess.run(['git','ls-tree','-r','--name-only','HEAD'],cwd=RP,capture_output=True,text=True).stdout.split('\n'))
b=lambda f:'data:image/%s;base64,'%('png' if f.endswith('png') else 'jpeg')+base64.b64encode(open(f,'rb').read()).decode()
src=open(H8+'build.py').read();me=open('build_m400.py').read();CSS=src.split("CSS='''")[1].split("'''")[0];R=RP+'de/'
P=lambda w,h,bg,x:f'<!DOCTYPE html><meta charset=utf8><body><style>{CSS}body{{width:{w}px;height:{h}px;background:{bg}}}</style>{x}'
z=cv2.imread(R+'Zestaw_5907246687222_de_galeria_01.jpg');pg='#%02x%02x%02x'%tuple(int(v) for v in z[20,20][::-1]);pan='#e2ebf4';cut=b('m400_cut.png')
tz=src.split("J['Zestaw_5908027503229_de_galeria_01']=")[1].split('# wymiary')[0].strip().replace('left:389px','left:381px')
exec(me[me.index('H=1000;k='):me.index("J['Filtr_M400_de_galeria_Masse']")])
ms=ms.replace('left:805px;top:1030px','left:835px;top:1080px')
rd=src[src.index('ci=lambda'):src.index('hd=lambda')].replace("b('bg_red.jpg')","b('../bg_red.jpg')")
G=open(H8+'galerie_pl_it.py').read();T=eval(G[G.index("T={'pl'")+2:G.index('def tr(')])
def tr(s,l):
    for a,c in T.get(l,{}).items():s=s.replace(a,c.replace("dall'acqua","dall’acqua").replace("dell'acqua","dell’acqua"))
    return s.replace('800&nbsp;GPD','400&nbsp;GPD')
base=lambda l,e:f'{l}/Zestaw_{mp[e]}_{l}_galeria_01'+('_v2' if l=='de' else '')+'.jpg'
B0=[base(l,e) for l in('de','pl','it') for e in E];assert all(x in F for x in B0),[x for x in B0 if x not in F]
subprocess.run(['git','checkout','HEAD','--']+B0,cwd=RP,check=True,capture_output=True)
J0=open(H8+'jezyki.py').read();T8=eval(J0[J0.index("T={\n")+2:J0.index('hd=lambda')])
exec(J0[J0.index('hd=lambda'):J0.index("M={'fr'")].replace("'126 l/h'","'63 l/h'"))
gal8={x[:13]:re.findall(r'\S+Bateria_\d+_de_galeria_\w+\.jpg',x) for x in open(RP+'zadania/zestawy_M800_DE_galeria.txt')}
new=[]
with sync_playwright() as pw:
    g=pw.chromium.launch(executable_path='/usr/bin/google-chrome').new_page()
    def shot(h,p,w=2000,hh=2000):
        g.set_viewport_size({'width':w,'height':hh});g.set_content(h);g.evaluate('document.fonts.ready');g.wait_for_timeout(120);g.screenshot(path=RP+p,type='jpeg',quality=92);new.append(p)
        return g.evaluate("[...document.querySelectorAll('h1,.c')].filter(e=>e.scrollWidth>e.clientWidth+1||e.scrollHeight>e.clientHeight+1||e.getBoundingClientRect().right>1960).map(e=>e.innerText.slice(0,60))")
    for l,x in T8.items():
        print(l,x['o'][1],'|',x['t'][3],x['t'][4],'|',x['d'][5])
        assert '800' in x['o'][1] and '85 W' in x['d'][5]
        x['o'][1]=x['o'][1].replace('800','400');x['d'][5]=x['d'][5].replace('85 W','60 W');x['t'][3]=re.sub(r'2 l/min','63 l/h',x['t'][3]);assert '63 l/h' in x['t'][3]
        for n,h in(('02',P(2000,820,f"url({b('../bg2.jpg')})",rc2(x))),('07',P(2000,820,'#eef3f9',rc7(x))),('08',P(2000,820,f"url({b('../bg8.jpg')})",rc8(x)))):
            o=shot(h,f'{l}/Midea400_RC_{n}_Zestaw.jpg',2000,820)
            if o:print('ZA DLUGIE',l,n,o)
    for l in('de','pl','it'):
        J={};J['m']=eval(tr(ms,l));exec(tr(rd,l))
        shot(J['m'],f'{l}/Filtr_M400_{l}_galeria_Masse.jpg');shot(J['Filtr_M800_de_galeria_Reduziert'],f'{l}/Filtr_M400_{l}_galeria_Reduziert.jpg')
        t=tr(tz,l).replace("b(R+'Zestaw_5907246687222_de_galeria_01.jpg')","b(RP+DON)");assert 'DON' in t;gal=[];v='_v2' if l=='de' else ''
        for e in E:
            DON=base(l,e);n=f'{l}/Zestaw_{e}_{l}_galeria_01{v}.jpg';assert n not in F,n;shot(eval(t),n);assert len(gal8[mp[e]])==2
            gal.append(f'{e} | '+' '.join([RAW+n,RAW+f'{l}/Filtr_M400_{l}_galeria_Reduziert.jpg',RAW+f'{l}/Filtr_M400_{l}_galeria_Masse.jpg']+gal8[mp[e]]))
        open(RP+f'zadania/zestawy_M400_{l.upper()}_galeria.txt','w').write('\n'.join(gal)+'\n')
        S=Image.new('RGB',(9*300,6*318),'white')
        for i,e in enumerate(E):S.paste(Image.open(RP+f'{l}/Zestaw_{e}_{l}_galeria_01{v}.jpg').resize((294,294)),(i%9*300,i//9*318+18));ImageDraw.Draw(S).text((i%9*300+4,i//9*318+3),e+'  '+sku[e],fill='black')
        S.save(f'Midea_400GPD_53_zestawy_{l.upper()}.jpg',quality=88)
for n in('02','07','08'):shutil.copy(f'Filtr_M400_de_RC_{n}_Zestaw.jpg',R);new.append(f'de/Filtr_M400_de_RC_{n}_Zestaw.jpg')
Fn=F|set(new);zle=[]
for l in('DE','PL','CS','SK','IT','FR','NL','ES'):
    v=list(openpyxl.load_workbook(f'../RC_M800_{l}.xlsx').active.values);h=list(v[0]);A={str(r[0]):list(r) for r in v[1:]}
    wb=openpyxl.Workbook();s=wb.active;s.title=openpyxl.load_workbook(f'../RC_M800_{l}.xlsx').active.title;s.append(h);i=h.index('rich_content')
    for e in E:
        r=A[mp[e]][:];j=json.loads(r[i])
        for q,x in enumerate(j['blocks']):
            d=x['data']
            if q%2==0:
                for k in('url','mobileUrl'):d[k]=d[k].replace('Midea800','Midea400').replace('Filtr_M800','Filtr_M400')
                d['alt']=d['alt'].replace('800 GPD','400 GPD').replace('126 l/h','63 l/h')
            p=d['url'].split('/main/')[1]
            if p not in Fn or not d['alt'] or len(d['alt'])>100 or '800' in d['alt']+p or d['url']!=d['mobileUrl']:zle.append((l,e,p,d['alt']))
        r[0],r[1],r[i]=e,sku[e],json.dumps(j,ensure_ascii=False);r[-1]='24.12: zestaw Midea 400GPD, bez kranika'
        if 'tytul' in h:r[h.index('tytul')]=str(r[h.index('tytul')]).replace('800','400')
        s.append(r)
    for c in s['A']:c.number_format='@'
    wb.save(f'RC_M400_{l}.xlsx');print(l,s.title,s.max_row-1)
print('bledy RC',len(zle),*zle[:10],sep='\n');open('new.txt','w').write('\n'.join(new)+'\n');print(len(new),'nadpisane:',[p for p in new if p in F])
S=Image.new('RGB',(2130,300*8),'white')
for i,l in enumerate(['de']+list(T8)):
    for k,n in enumerate(('02','07','08')):S.paste(Image.open(RP+(f'de/Filtr_M400_de_RC_{n}_Zestaw.jpg' if l=='de' else f'{l}/Midea400_RC_{n}_Zestaw.jpg')).resize((705,289),Image.LANCZOS),(k*710,i*300))
S.save('/tmp/j.jpg',quality=90)
