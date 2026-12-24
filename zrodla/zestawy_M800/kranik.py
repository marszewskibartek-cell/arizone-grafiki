import re,os
from PIL import Image
from playwright.sync_api import sync_playwright
R='/home/claude/repo/arizone-grafiki/';O='/home/claude/podglad/kranik/';os.makedirs(O,exist_ok=True)
CSS=open('/home/claude/podglad/build.py').read().split("CSS='''")[1].split("'''")[0]
hx=lambda c:'#%02x%02x%02x'%c
MA={'de':('de/Filtr_RO7_de_galeria_Masse.jpg','Filtereinheit','mm (B × H × T)','Vorratstank','390 × ca. 650 × 140'),'pl':('pl/RO7_Galeria_03.jpg','Moduł filtrów','mm (szer. × wys. × gł.)','Zbiornik na wodę','390 × ok. 650 × 140'),'it':('it/RO7_Galeria_03.jpg','Unità filtrante','mm (L × A × P)','Serbatoio','390 × ca. 650 × 140')}
SL={'de':'mm (B × H × T)','pl':'mm (szer. × wys. × gł.)','it':'mm (L × A × P)'}
MO={'de':('Umkehrosmose-Anlage Aquaphor','mit 5-l-Tank, Wechselanzeige und Montagezubehör'),'pl':('System odwróconej osmozy Aquaphor','ze zbiornikiem 5 l, wskaźnikiem wymiany i akcesoriami montażowymi'),'it':('Impianto a osmosi inversa Aquaphor','con serbatoio da 5 l, indicatore di sostituzione e accessori di montaggio')}
card=lambda t,n,v,u,fs=54:f'<div class="a c f" style="left:20px;top:{t}px;width:610px;height:720px"><div class=g style="font-size:40px">{n}</div><div style="font-weight:700;font-size:{fs}px;margin:26px 0;white-space:nowrap">{v}</div><div class=b style="font-size:40px;font-weight:500">{u}</div></div>'
with sync_playwright() as pw:
    br=pw.chromium.launch(executable_path='/usr/bin/google-chrome')
    def shot(w,h,bg,x,p):
        g=br.new_page(viewport={'width':w,'height':h});g.set_content(f'<!DOCTYPE html><meta charset=utf8><style>{CSS}body{{width:{w}px;height:{h}px;background:{bg}}}</style><body>{x}');g.evaluate('document.fonts.ready');g.wait_for_timeout(200);g.screenshot(path=p);g.close();return Image.open(p).convert('RGB')
    for l in MA:
        for m in ('RO7','RO7SLIM'):
            src=MA[l][0] if m=='RO7' else f'{l}/Filtr_RO7SLIM_{l}_galeria_Masse.jpg'
            im=Image.open(R+src).convert('RGB');bg=im.getpixel((1950,1000))
            v,u=(MA[l][4],MA[l][2]) if m=='RO7' else ('330 × 420 × 110',SL[l])
            c=shot(650,1500,hx(bg),card(10,MA[l][1],v,u,52)+card(770,MA[l][3],'Ø 275 × 380','mm'),'/tmp/c.png')
            im.paste(c,(1270,390));
            if m=='RO7' and l=='pl': pass
            im.save(f'{O}Filtr_{m}_{l}_galeria_Masse_Zestaw.jpg',quality=92)
    n=0
    for m,mn in (('MOR101','Morion 101S'),('MOR102','Morion 102S')):
        for l in MO:
            t,s=MO[l]
            E=re.findall(rf'{l}/Zestaw_(\d+)_{l}_galeria_01',open(f'{R}zadania/zestawy_{m}_{l.upper()}_galeria.txt').read())
            c=shot(770,200,'#ffffff',f'<div class=a style="left:2px;top:0;width:762px;height:200px;display:flex;flex-direction:column;justify-content:center"><div style="font-weight:700;font-size:38px;line-height:1.2">{t} {mn.replace(" ","&nbsp;")}</div><div class=g style="font-size:30px;line-height:1.25;margin-top:8px;font-weight:500">{s}</div></div>','/tmp/m.png')
            for e in E:
                im=Image.open(f'{R}{l}/Zestaw_{e}_{l}_galeria_01.jpg').convert('RGB');im.paste(c,(190,1515));im.save(f'{O}Zestaw_{e}_{l}_galeria_01_v2.jpg',quality=92);n+=1
    print(n)
F=[f'Filtr_{m}_{l}_galeria_Masse_Zestaw' for m in('RO7','RO7SLIM') for l in MA]+['Zestaw_5907246685839_de_galeria_01_v2','Zestaw_5907246687222_de_galeria_01_v2','Zestaw_5907246685839_pl_galeria_01_v2','Zestaw_5907246687222_it_galeria_01_v2']
S=Image.new('RGB',(4*500,1500),'white')
for i,p in enumerate(F):S.paste(Image.open(O+p+'.jpg').resize((492,492),Image.LANCZOS),(i%4*500,i//4*500))
S.save('/tmp/kf.jpg',quality=90)
