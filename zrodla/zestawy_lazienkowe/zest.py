import subprocess,glob,os,shutil,json,sys,cv2
from concurrent.futures import ThreadPoolExecutor as X
L=['pl','cs','sk','it','fr','nl','es']
TYT=dict(pl='Zawartość <b>zestawu</b>',cs='Obsah <b>balení</b>',sk='Obsah <b>balenia</b>',it='Contenuto <b>del set</b>',fr='Contenu <b>de l’ensemble</b>',nl='Inhoud <b>van de set</b>',es='Contenido <b>del set</b>')
T=dict(
wanna=dict(pl=('Wolnostojąca bateria wannowa','ze słuchawką i wężem'),cs=('Volně stojící vanová baterie','s ruční sprchou a hadicí'),sk=('Voľne stojaca vaňová batéria','s ručnou sprchou a hadicou'),it=('Rubinetto vasca a colonna','con doccetta e flessibile'),fr=('Robinet baignoire autoportant','avec douchette et flexible'),nl=('Vrijstaande badkraan','met handdouche en slang'),es=('Grifo de bañera de pie','con ducha de mano y flexo')),
high=dict(pl=('Bateria umywalkowa wysoka','z wylewką kaskadową'),cs=('Vysoká umyvadlová baterie','s kaskádovým výtokem'),sk=('Vysoká umývadlová batéria','s kaskádovým výtokom'),it=('Rubinetto lavabo alto','con bocca a cascata'),fr=('Robinet lavabo haut','avec bec cascade'),nl=('Hoge wastafelkraan','met watervaluitloop'),es=('Grifo de lavabo alto','con caño en cascada')),
low=dict(pl=('Bateria umywalkowa niska','z wylewką kaskadową'),cs=('Nízká umyvadlová baterie','s kaskádovým výtokem'),sk=('Nízka umývadlová batéria','s kaskádovým výtokom'),it=('Rubinetto lavabo basso','con bocca a cascata'),fr=('Robinet lavabo bas','avec bec cascade'),nl=('Lage wastafelkraan','met watervaluitloop'),es=('Grifo de lavabo bajo','con caño en cascada')),
bidet=dict(pl=('Bateria bidetowa','ze słuchawką i wężem'),cs=('Bidetová baterie','se sprškou a hadicí'),sk=('Bidetová batéria','so sprškou a hadicou'),it=('Rubinetto bidet','con doccetta e flessibile'),fr=('Robinet bidet','avec douchette et flexible'),nl=('Bidetkraan','met handdouche en slang'),es=('Grifo de bidé','con ducha de mano y flexo')),
prysznic=dict(pl=('Podtynkowy zestaw prysznicowy','deszczownica, termostat, słuchawka, box'),cs=('Podomítkový sprchový set','hlavová sprcha, termostat, ruční sprcha, box'),sk=('Podomietkový sprchový set','hlavová sprcha, termostat, ručná sprcha, box'),it=('Set doccia da incasso','soffione, termostato, doccetta, box'),fr=('Ensemble de douche encastré','douche de tête, thermostat, douchette, box'),nl=('Inbouwdoucheset','hoofddouche, thermostaat, handdouche, box'),es=('Conjunto de ducha empotrado','rociador, termostato, ducha de mano, box')),
korek=dict(pl=('Korek klik-klak','do umywalki'),cs=('Výpusť klik-klak','do umyvadla'),sk=('Výpust klik-klak','do umývadla'),it=('Piletta click-clack','per lavabo'),fr=('Bonde clic-clac','pour lavabo'),nl=('Klik-klak afvoerplug','voor wastafel'),es=('Válvula clic-clac','para lavabo')))
Z={'5907246688694':('wanna','bidet','low','black'),'5907246688700':('wanna','bidet','high','black'),'5907246688786':('prysznic','high','black'),'5907246688793':('prysznic','low','black'),'5907246688830':('wanna','low','black'),'5907246688847':('wanna','high','black'),'5907246688854':('wanna','high','chrom'),'5907246688861':('wanna','low','chrom'),'5907246688960':('wanna','low','gold')}
CSS='''*{box-sizing:border-box;margin:0}body{background:#edf2f9;font-family:Montserrat;color:#0a1a33;position:relative;overflow:hidden}h1{font-weight:700}h1 b{color:#06f;font-weight:700}.k{background:#fff;border-radius:28px;text-align:center;display:flex;flex-direction:column;align-items:center;justify-content:space-between;padding:46px 34px 42px}.f{display:flex;align-items:center;justify-content:center}.f img{object-fit:contain;width:100%;height:100%}.t{font-weight:700;font-size:44px;line-height:1.18}.s{color:#545c68;font-weight:500;font-size:36px;line-height:1.3;margin-top:10px}'''
def kar(n,kol,l,w,h):
    a,b=T[n][l];tx=230
    return f'<div class=k style="width:{w}px;height:{h}px"><div class=f style="width:{w-90}px;height:{h-88-tx}px"><img src=el/{n}_{kol}.png></div><div><div class=t>{a}</div><div class=s>{b}</div></div></div>'
def strona(e,l):
    *C,kol=Z[e];C=list(C)+['korek'];h=f'<h1 style="position:absolute;top:80px;width:100%;text-align:center;font-size:84px">{TYT[l]}</h1><div style="position:absolute;left:80px;top:250px;display:flex;gap:40px">'
    if C[0]=='prysznic':
        h=h.replace('display:flex;gap','display:grid;grid-template-columns:900px 900px;gap')+kar(C[0],kol,l,1840,850).replace('class=k style="','class=k style="grid-column:1/3;',1)+kar(C[1],kol,l,900,780)+kar(C[2],kol,l,900,780)
    elif len(C)==3:h+=kar(C[0],kol,l,780,1670)+'<div style="display:flex;flex-direction:column;gap:40px">'+kar(C[1],kol,l,1020,815)+kar(C[2],kol,l,1020,815)+'</div>'
    else:h+=kar(C[0],kol,l,620,1670)+'<div style="display:grid;grid-template-columns:570px 570px;gap:40px">'+kar(C[1],kol,l,570,970)+kar(C[2],kol,l,570,970)+kar(C[3],kol,l,1180,660).replace('class=k style="','class=k style="grid-column:1/3;',1)+'</div>'
    return h+'</div>'
B=dict(pl=('Bateria umywalkowa WATERFALL niska','Złoty połysk','Do umywalki wpuszczanej lub nablatowej.',('Wylewka kaskadowa','szeroki, spokojny strumień'),('Z mosiądzu','solidny materiał'),('Głowica ceramiczna','lekka praca')),
cs=('Umyvadlová baterie WATERFALL nízká','Zlatá lesklá','Pro zapuštěné i deskové umyvadlo.',('Kaskádový výtok','široký, klidný proud'),('Z mosazi','pevný materiál'),('Keramická kartuše','lehký chod')),
sk=('Umývadlová batéria WATERFALL nízka','Zlatá lesklá','Pre zapustené aj položené umývadlo.',('Kaskádový výtok','široký, pokojný prúd'),('Z mosadze','pevný materiál'),('Keramická kartuša','ľahký chod')),
it=('Rubinetto lavabo WATERFALL basso','Oro lucido','Per lavabo da incasso o da appoggio.',('Bocca a cascata','getto ampio e calmo'),('In ottone','materiale solido'),('Cartuccia ceramica','movimento fluido')),
fr=('Robinet lavabo WATERFALL bas','Or brillant','Pour vasque encastrée ou à poser.',('Bec cascade','jet large et calme'),('En laiton','matériau solide'),('Cartouche céramique','mouvement souple')),
nl=('Wastafelkraan WATERFALL laag','Glanzend goud','Voor inbouw- en opzetwastafels.',('Watervaluitloop','brede, rustige straal'),('Van messing','stevig materiaal'),('Keramisch binnenwerk','soepele bediening')),
es=('Grifo de lavabo WATERFALL bajo','Oro brillante','Para lavabo encastrado o sobre encimera.',('Caño en cascada','chorro ancho y tranquilo'),('De latón','material sólido'),('Cartucho cerámico','movimiento suave')))
def baner(l):
    t,k,o,*c=B[l]
    return f'''<img src=gold.jpg style="position:absolute;right:0;top:0;width:800px;height:820px;object-fit:cover;object-position:50% 58%"><div style="position:absolute;left:100px;top:94px;width:1090px"><h1 style="font-size:52px;line-height:1.16;margin-top:20px">{t}<br><b>{k}</b></h1><p style="font-size:34px;font-weight:500;color:#545c68;margin-top:34px">{o}</p></div><div style="position:absolute;left:100px;top:460px;display:flex;gap:20px">{''.join(f'<div style="background:#fff;border-radius:28px;width:340px;height:240px;padding:46px 30px"><div style="font-weight:700;font-size:29px;line-height:1.2">{a}</div><div style="font-weight:500;font-size:27px;line-height:1.3;color:#545c68;margin-top:12px">{b}</div></div>' for a,b in c)}</div>'''
ch=next(x for x in [shutil.which('google-chrome'),shutil.which('chromium'),shutil.which('chrome')]+glob.glob('/opt/**/chrome',recursive=True)+glob.glob('/root/.cache/**/chrome',recursive=True) if x)
def rob(j):
    n,h,H=j;open(n+'.html','w').write(f'<meta charset=utf-8><style>{CSS}body{{width:2000px;height:{H}px}}</style><body>{h}')
    subprocess.run([ch,'--headless=new','--no-sandbox','--disable-gpu','--disable-background-networking','--hide-scrollbars',f'--user-data-dir=/tmp/chr_{n}',f'--window-size=2000,{H}',f'--screenshot=out/{n}.png','file://'+os.path.abspath(n+'.html')],capture_output=True);os.remove(n+'.html');shutil.rmtree('/tmp/chr_'+n,ignore_errors=True)
    a=cv2.imread(f'out/{n}.png');cv2.imwrite(f'out/{n}.jpg',a,[1,91]);os.remove(f'out/{n}.png')
if __name__=='__main__':
    J=[(f'BadSet_{e}_{l}_galeria_02',strona(e,l),2000) for l in L for e in Z]+[(f'BadSet_5907246688960_{l}_RC_Waschtisch',baner(l),820) for l in L]
    if len(sys.argv)>1:J=[j for j in J if sys.argv[1] in j[0]]
    list(X(2).map(rob,J));print(len(J))
