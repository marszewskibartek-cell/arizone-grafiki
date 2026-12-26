"""buduje: zdjecia w repo, listy galerii, arkusze RC (łazienka + baterie 2-drożne)"""
import json,os,cv2,glob,shutil,hashlib,sys,numpy as np,importlib,re
from PIL import Image
from openpyxl import Workbook
from przeklad import KP as _k;KP=dict(_k)
AG='/home/claude/ag/';RAW='https://raw.githubusercontent.com/marszewskibartek-cell/arizone-grafiki/main/'
M={'pl':'Polska','cs':'Czechy','sk':'Słowacja','it':'Włochy','fr':'Francja','nl':'Holandia','es':'Hiszpania'}
m=json.load(open('mapa.json'));B=json.load(open('braki.json'));EX=[x[0] for x in json.load(open('ex.json'))];PAR=json.load(open('par.json'))
WYRZUC={EX[i] for i in [0,6,12,18,24,198,209,215,515,521,527,539,545,323,329,335,347,409,461,473,479,497,503,509,621,639,645,663,669,728,729,735,741,747,753,759,765,771,777,73,320,411,600,609,618,410,550,624,764]}
ZAM={'Bad_Dusche_RETRO_CERAMIC_Schwarz':3,'Bad_Waschtisch_Retro_hoch_Messing':0,'Bad_Bidet_CLASSIC_Chrom':4,'Bad_Bidet_CLASSIC_Edelstahl-Optik':1,'Bad_Bidet_CLASSIC_Schwarz_matt':1}
def otw(p):
    im=Image.open(p).convert('RGBA');b=Image.new('RGBA',im.size,'white');b.alpha_composite(im);return np.array(b.convert('RGB'))
def odc(a):
    # kadr bez białych pasów
    g=a.min(2)<245;r=np.where(g.any(1))[0];c=np.where(g.any(0))[0]
    if len(r) and len(c):a=a[r[0]:r[-1]+1,c[0]:c[-1]+1]
    return cv2.resize(a,(24,24),interpolation=cv2.INTER_AREA).astype(float)
def rozn(a,b):return np.abs(a-b).mean()
H={u:odc(otw('ex/'+u.split('/')[-1])) for u in EX}
os.makedirs(AG+'foto',exist_ok=True);G={};info=[]
for e,(n,g) in m.items():
    F=[]
    for u in g:
        if 'baselinker' not in u or u in WYRZUC:continue
        if any(rozn(H[u],H[v])<6 for v in F):continue
        F.append(u)
    if n in ZAM:src=glob.glob('baza/%s__%d.*'%(n,ZAM[n]))[0]
    else:src='czyste/%s_zdjecie.jpg'%n
    h=odc(otw(src));d=[(rozn(h,H[u]),u) for u in F];bl=min(d)
    if bl[0]<9:F.remove(bl[1]);cz=bl[1]
    else:
        cz=RAW+'foto/%s_zdjecie.jpg'%n;a=otw(src);cv2.imwrite(AG+'foto/%s_zdjecie.jpg'%n,a[:,:,::-1],[1,94])
    G[e]=(cz,F);info.append((n,round(bl[0],1),len(F)))
print('z Base',sum(not v[0].startswith(RAW) for v in G.values()),'z repo',sum(v[0].startswith(RAW) for v in G.values()),sorted(x[2] for x in info)[:8])
import tl_pl,tl_x
import przeklad as PR
def nazwa(n):
    q=f'de/{n}_de_RC_01.jpg';return PR.NAG[PR.seria(q)]['t'][0] if PR.seria(q) in PR.NAG else PR.TYT[PR.seria(q)]
print(sorted({nazwa(v[0]) for v in m.values()}))
W={}
for l,r in M.items():
    T=tl_pl if l=='pl' else tl_x
    if l!='pl':tl_x.ustaw(l)
    os.makedirs(AG+l,exist_ok=True)
    for p in glob.glob(f'out/{l}/*.jpg'):
        q=AG+l+'/'+os.path.basename(p)
        shutil.copy(p,q)
    gal=[];wb=Workbook();ws=wb.active;ws.title='tresci';ws.append(['ean','sku','rich_content','wersja']);ean=[];bk=[]
    for e,x in B[r].items():
        if e not in m:continue
        n=m[e][0];U=sorted(glob.glob(f'out/{l}/{n}_{l}_RC_*.jpg'));t=PAR[f'de/{n}_de_RC_01.jpg']
        kol=next((KP[k] for k in sorted(KP,key=len,reverse=True) if n.replace('-','_').endswith('_'+k)));tt=nazwa(n);prod=T.tl(tt)+', '+T.tl(kol).lower();bl=[]
        for p in U:
            f=os.path.basename(p);z=PAR['de/'+f.replace(f'_{l}_','_de_')]
            if '_RC_01' in f:alt=prod
            else:
                h=PR.TIT.get((PR.seria(p.replace(f'_{l}_','_de_')),f[-5])) or next(q for q in z if q.upper()!=q and T.tl(q));h=h if T.tl(h) else next(q for q in z if q.upper()!=q and T.tl(q));alt=T.tl(h).rstrip('.')+' – '+prod
                if len(alt)>100:alt=T.tl(h).rstrip('.')+' – '+T.tl(tt)
            assert 5<len(alt)<=100,(alt,len(alt))
            u=RAW+l+'/'+f;bl.append({'type':'image','data':{'url':u,'mobileUrl':u,'alt':alt},'separator':False})
        assert 3<=len(bl)<=5,(n,len(bl))
        ws.append([e,x[0] or '',json.dumps({'version':'1.0','blocks':bl},ensure_ascii=False),'26.12: baterie łazienkowe i 2-drożne']);ws.cell(ws.max_row,1).number_format='@';ean.append(e)
        if x[3]=='Brak karty produktu':bk.append(e)
        if x[5]=='stare':
            cz,F=G[e];pl=[RAW+f'{l}/{n}_{l}_galeria_0{i}.jpg' for i in(2,3) if os.path.exists(f'out/{l}/{n}_{l}_galeria_0{i}.jpg')]
            gal.append(e+' | '+' '.join(([cz]+pl+F)[:14]))
    os.makedirs('laz',exist_ok=True);p=f'/home/claude/w/laz/RC_LAZ_{l.upper()}.xlsx';wb.save(p)
    open(f'laz/{l}_ean.txt','w').write(' '.join(ean));open(f'laz/{l}_brak.txt','w').write(' '.join(bk))
    if gal:open(AG+f'zadania/lazienka_{l.upper()}_galeria.txt','w').write('\n'.join(gal)+'\n')
    print(l,'RC',len(ean),'bez karty',len(bk),'galerie',len(gal),hashlib.sha256(open(p,'rb').read()).hexdigest(),'|',alt)
json.dump(G,open('galerie.json','w'))
