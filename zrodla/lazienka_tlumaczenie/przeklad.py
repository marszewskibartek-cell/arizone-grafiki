import json,re,sys,cv2,numpy as np,importlib
from PIL import Image,ImageDraw,ImageFont
FP='/usr/share/fonts/truetype/google-fonts/ofl/montserrat/Montserrat[wght].ttf';C={}
def font(s,w):
    k=(round(s*2)/2,w)
    if k not in C:
        f=ImageFont.truetype(FP,k[0]);f.set_variation_by_axes([w]);C[k]=f
    return C[k]
KOLOR={'D2':(34,48,76),'D':(10,26,51),'G':(84,92,104),'N':(0,102,255),'W':(255,255,255)}
def szer(t,f,tr=0):return f.getlength(t)+tr*max(0,len(t)-1)
def rys(d,x,y,t,f,c,tr):
    if not tr:d.text((x,y),t,font=f,fill=c,anchor='ls');return
    for ch in t:d.text((x,y),ch,font=f,fill=c,anchor='ls');x+=f.getlength(ch)+tr
def zawin(t,f,tr,mx):
    L=[];w=''
    for s in t.split(' '):
        n=(w+' '+s).strip()
        if w and szer(n,f,tr)>mx:L.append(w);w=s
        else:w=n
    L.append(w)
    # bez wiszących jednoliterowych spójników
    for i in range(len(L)-1):
        a=L[i].split(' ')
        if len(a)>1 and len(a[-1])==1 and a[-1].isalpha():L[i]=' '.join(a[:-1]);L[i+1]=a[-1]+' '+L[i+1]
    return L

def rozmiar(l,popraw,ptak):
    """rozmiar i odstęp liter z jednej linii oryginału"""
    t=re.sub('^v ','',l[0]);t2=t.replace('®','Ø');w=500 if l[5]=='G' else 700
    if t2.upper()==t2 and len(re.sub('[^A-ZÄÖÜ]','',t2))>=3 and l[5]=='N' and l[4]-l[2]<42:
        s=(l[4]-l[2] if not re.search('[ÄÖÜQ,/]',t2) else 22)/.70;s=min(max(s,28),32)
        return s,min(max((l[3]-l[1]-font(s,w).getlength(t2))/max(1,len(t2)-1),2),6),w
    return (l[3]-l[1]+2)/font(100,w).getlength(t2)*100,0,w
DOD=[]
MASSE={'Bad_Waschtisch_Wand_GERT_Chrom','Bad_Waschtisch_Wand_GERT_Gold_glaenzend','Bad_Waschtisch_Wand_GERT_Schwarz_matt','Bad_Waschtisch_WATERFALL_niedrig_Gold_gebuerstet'}
def czysc(im,X0,Y0,X1,Y1):
    X0=max(0,X0);c=im[Y0:Y1,X0:X1];tlo=cv2.medianBlur(c,min(2*(min(c.shape[:2])//2)-1,71));d=np.abs(c.astype(int)-tlo.astype(int)).sum(2)
    prog=max(26,min(90,4.5*float(np.percentile(d,55))));r0=(d>max(60,prog)).astype('uint8');bl=cv2.dilate(r0,np.ones((9,9)))
    m=cv2.dilate(((d>prog)&(bl>0)).astype('uint8'),np.ones((5,5)));im[Y0:Y1,X0:X1]=cv2.inpaint(c,m,7,cv2.INPAINT_TELEA)
def plansza(p,P,tl,popraw):
    im=cv2.imread(p);H,W=im.shape[:2];brak=[];Z=[]
    J=[];P=list(P)
    for q in P:
        T=' '.join(l[0] for l in q)
        if J and tl(' '.join(l[0] for l in J[-1])) is None and abs(J[-1][0][1]-q[0][1])<14 and q[0][2]-J[-1][-1][2]<70 and tl(' '.join(l[0] for l in J[-1]+q)):J[-1]=J[-1]+q
        else:J.append(q)
    for q in J:
        t=' '.join(l[0] for l in q)
        if not re.search(r'[A-Za-zÄÖÜäöü]{2}',t):continue
        n=tl(t)
        if n is None:brak.append(t);continue
        l=q[0];bg=l[6];ptak=t.startswith('v ')
        if ptak:
            pas=im[l[2]-3:l[4]+4,l[1]-12:l[3]+14].astype(int);xs=np.where(((pas[...,0]>200)&(pas[...,2]<120)).any(0))[0]
            k=(xs.max()+l[1]-12 if len(xs) else l[1]+20)+4
            dk=np.where((np.abs(im[l[2]-3:l[4]+4,k:l[3]+14].astype(int)-bg).sum(2)>90).any(0))[0];l[1]=k+int(dk.min())
        s,tr,w=rozmiar(l,popraw,ptak)
        opad=bool(re.search('[gjpqyQ,;]',l[0]))
        l[1]-=round(font(s,w).getbbox(popraw(l[0])[0],anchor='ls')[0]);n=re.sub(r'(\d) (mm|cm|Oberfl|rodz)',lambda m:m[1]+'\u00a0'+m[2],n).replace('Ø ','Ø\u00a0')
        Z.append(dict(t=t,n=n,k=l[5],x0=l[1],x1=max(a[3] for a in q),y0=l[2],y1=q[-1][4],bg=bg,s=s,tr=tr,w=w,ln=len(q),baz=l[4]-(0.2*s if opad else 0),q=q,krok=(q[-1][2]-l[2])/(len(q)-1) if len(q)>1 else s*1.27))
    KL=nazwa(p)
    if '_RC_01' in p and (h:=NAG.get(seria(p))):
        Z=[z for z in Z if z['y0']>438];own=NAGW.get(p.split('/')[-1],{})
        brak=[b for b in brak if not any(b in ' '.join(x[0] for x in q) and q[0][2]<438 for q in P)]
        g=lambda r:own.get(r) or h.get(r)
        e,t,k,o=g('e'),g('t'),g('k'),g('o')
        for a in [e,t,k]+(o or []):
            if a:czysc(im,a[1]-14,a[2]-13,(1190 if 'HighSquare' in p else min(1260,max(1190,a[3]+85))) if a is t else (1190 if 'HighSquare' in p else 1240) if a is e else (a[3]+45) if a is not k else 920,a[4]+(15 if a is e else 26))
        de=t[0];s1=(t[3]-t[1]+2)/font(100,700).getlength(popraw(de))*100;n=tl(de);x=100
        while font(s1,700).getlength(n)>1100:s1-=.5
        DOD.clear();yt=t[4]-(.2*s1*0 if not re.search('[gjpqy]',de) else .2*s1);bt=t[2]+.72*s1 if not re.search('[ÄÖÜ]',de) else yt
        DOD.append((n.upper(),e[2]+22 if e else t[2]-28,30,700,'N',4.6));DOD.append((n,bt,s1,700,'D',0))
        kn=nazwa(p);ky=(k[2]+.74*s1) if k else bt+s1*1.2;DOD.append((tl(kn),ky,s1,700,'N',0))
        if o:
            od=' '.join(a[0] for a in o);on=tl(od)
            if on is None:brak.append(od)
            else:
                L=zawin(on,font(34,500),0,1090)
                ciem='D2' if im[300:430,40:90].mean()<225 else 'G'
                for j,a in enumerate(L):DOD.append((a,o[0][2]+25+j*42,34,500,ciem,0))
        for i,(a,y,ss,w,kk,tr) in enumerate(DOD):
            while szer(a,font(ss,w),tr)>1110:ss-=.5;tr*=.97
            DOD[i]=(a,y,ss,w,kk,tr)
    else:DOD.clear()
    EY=TN=None
    if mr:=re.search(r'_RC_0([2-5])\.',p):
        nr=mr[1];_t=TIT.get((seria(p),nr),'');od={'3':'QUALITÄT IM DETAIL','4':'MONTAGE'}.get(nr) or (MALE.get(seria(p),'IM DETAIL') if nr=='2' else None)
        if 'Eine Form' in _t:od=None
        elif 'Robust' in _t:od='QUALITÄT IM DETAIL'
        elif 'Einfach' in _t:od='MONTAGE'
        elif nr!='2':od=MALE.get(seria(p),'IM DETAIL')
        if ('Eine Form' in _t or nr=='5') and seria(p) in NAG:
            m=NAG[seria(p)]['t'][0]
            from tl_pl import TYP
            for a in sorted(TYP,key=len,reverse=True):
                if m.startswith(a+' '):m=m[len(a)+1:];break
            od='SERIE '+re.sub('^hoch SLIM TUBE 3','SLIM TUBE 3',m)
        if od:
            EY=tl(od);EY=EY.upper();Z=[z for z in Z if z['y0']>92]
            for z in list(Z):
                if z['y0']<170 and z['q'][0][2]<=92:Z.remove(z)
            bg=im[20,20].tolist();cv2.rectangle(im,(80,44),(1500,90),bg,-1)
            tt5=TIT.get((seria(p),nr))
            if tt5 and tl(tt5):
                Z=[z for z in Z if z['y0']>175];cv2.rectangle(im,(80,92),(1900,176),bg,-1);TN=tl(tt5)
    if '_galeria_02' in p or '_galeria_03' in p:
        Z=[z for z in Z if z['y0']>235];bg=im[60,60].tolist();cv2.rectangle(im,(200,96),(1800,218),bg,-1)
    if '_galeria_01' in p:
        tt=(tl(NAG[seria(p)]['t'][0]) if seria(p) in NAG else None) or next((z['n'] for z in Z if z['y0']<300 and z['s']>50),None) ;Z=[z for z in Z if z['y0']>300];bg=im[60,60].tolist();cv2.rectangle(im,(60,96),(1940,292),bg,-1)
    for z in Z:
        for a in z['q']:
            X0,Y0,X1,Y1=a[1]-6,max(0,a[2]-13),a[3]+12,a[4]+15
            if not a[7] and z['bg'][0]-min(z['bg'])<30 and np.percentile(np.abs(im[Y0:Y1,X0:X1][[0,-1]].astype(int)-z['bg']),97)<=7:
                K=a[3]+9
                while K<a[3]+44 and K<W-2 and np.abs(im[Y0+2:Y1-2,K:K+2].astype(int)-z['bg']).max(2).mean()<200 and np.abs(im[[Y0,Y1-1],K].astype(int)-z['bg']).max()<=9:K+=1
                cv2.rectangle(im,(a[1]-4,Y0+2),(K,Y1-2),z['bg'],-1)
            else:
                if 0:pass
                c=im[Y0:Y1,X0:X1];tlo=cv2.medianBlur(c,min(2*(min(c.shape[:2])//2)-1,71));d=np.abs(c.astype(int)-tlo.astype(int)).sum(2)
                m=cv2.dilate((d>26).astype('uint8'),np.ones((7,7)));im[Y0:Y1,X0:X1]=cv2.inpaint(c,m,7,cv2.INPAINT_TELEA)
    for z in Z:
        r=im[max(0,z['y0']-2):z['y1']+2].astype(int);ok=(np.abs(r-z['bg']).max(2)<=14).all(0)
        x=z['x0'];l=z['x0']-4
        while x<W and ok[x]:x+=1
        while l>0 and ok[l]:l-=1
        z['L'],z['R']=l+1,x-1
        if '_RC_01' in p:
            kar=next(((a,b) for a,b in((100,440),(460,800),(820,1160)) if a<=z['x0']<b),None) if z['y0']>440 else None
            z['L'],z['R']=(kar if kar else (40,1230))
            if kar:z['Bk']=736
        col=im[z['y1']+2:,z['x0']:z['x0']+6].astype(int);bad=np.where((np.abs(col-z['bg']).max(2)>9).any(1))[0];z['B']=z['y1']+2+(int(bad[0]) if len(bad) else len(col))
        if 'Bk' in z:z['B']=z['Bk']
    b,g,r=[im[...,i].astype(int) for i in range(3)];m=((b>225)&(r<40)&(g<140)).astype('uint8')
    _,_,st,_=cv2.connectedComponentsWithStats(cv2.morphologyEx(m,3,np.ones((5,5))));pil=[[int(v) for v in q] for q in st[1:] if 200<q[2]<270 and 38<q[3]<52 and q[4]>6500] if '_RC_' in p else []
    for x,y,w,h,_ in pil:cv2.rectangle(im,(x+18,y+4),(x+w-18,y+h-5),(255,102,0),-1)
    I=Image.fromarray(im[...,::-1].copy());D=ImageDraw.Draw(I)
    for x,y,w,h,_ in pil:
        t=tl('Diese Ausführung');s=20
        while szer(t,font(s,700))>w-34:s-=.5
        D.text((x+w/2,y+h/2),t,font=font(s,700),fill=(255,255,255),anchor='mm')
    Z.sort(key=lambda z:(z['L'] if '_RC_01' in p else round(z['q'][0][1]/14),z['y0']));uw=[];pop=None
    for i,z in enumerate(Z):
        f=font(z['s'],z['w']);sr=(z['x0']+z['x1'])/2;centr=H>1200 and abs(sr-W/2)<14 and z['s']>28 and z['ln']==1 and not z['t'].startswith('v ')
        mx=(z['R']-z['L']-80) if centr else z['R']-z['x0']-max(18,min(44,z['x0']-z['L']))
        if '_RC_01' in p and z['x0']<120:mx=min(mx,1090)
        s=z['s'];tr=z['tr'];L=zawin(z['n'],f,tr,mx)
        # przesunięcie, gdy poprzedni akapit w tej samej karcie urósł
        dy=0
        if pop and abs(pop['x0']-z['x0'])<=16 and (max(abs(a-b) for a,b in zip(z['bg'],pop['bg']))<=10 or 'Bk' in z) and 0<z['y0']-pop['y1']<75:dy=pop['ddol']
        while (len(L)>1 and (z['baz']+dy+(len(L)-1)*z['krok']>z['B']-14 or (len(L)>z['ln'] and z['w']==700 and s>z['s']*.86)) or max(szer(a,f,tr) for a in L)>mx) and s>z['s']*.72:
            s-=.5;f=font(s,z['w']);tr=z['tr']*s/z['s'];L=zawin(z['n'],f,tr,mx)
        z['ddol']=dy+(len(L)-z['ln'])*z['krok'] if len(L)>z['ln'] else dy
        if s<z['s']*.8 or max(szer(a,f,tr) for a in L)>mx+1:uw.append((z['n'],round(s/z['s'],2)))
        for j,a in enumerate(L):
            y=z['baz']+dy+j*z['krok'];x=z['x0'] if not centr else W/2-szer(a,f,tr)/2
            mm=re.search(r'(.*?)((?:ATOMIC|[A-Z][A-Z]{2,}.*))$',a) if centr and z['s']>50 and z['k']=='D' and '_galeria_01' in p else None
            if mm and mm[1]:
                rys(D,x,y,mm[1],f,KOLOR['D'],0);D.text((x+f.getlength(mm[1]),y),mm[2],font=f,fill=KOLOR['N'],anchor='ls')
            else:rys(D,x,y,a,f,KOLOR[z['k']],tr)
        pop=z
    if TN:
        q=59
        while font(q,700).getlength(TN)>1790:q-=1
        D.text((100-font(q,700).getbbox(TN[0],anchor='ls')[0],147),TN,font=font(q,700),fill=KOLOR['D'],anchor='ls')
    if EY:rys(D,100,79,EY,font(30,700),KOLOR['N'],4.6)
    for a,y,ss,w,kk,tr in DOD:
        f=font(ss,w);rys(D,100-f.getbbox(a[0],anchor='ls')[0],y,a,f,KOLOR[kk],tr)
    if '_galeria_02' in p or '_galeria_03' in p:D.text((W/2,189),tl('Maße' if '_galeria_03' in p or baza(p) in MASSE else 'Lieferumfang'),font=font(82,700),fill=KOLOR['N'],anchor='ms')
    if '_galeria_01' in p:
        t=tl(KL).upper();f=font(34,700);rys(D,W/2-szer(t,f,6)/2,144,t,f,KOLOR['N'],6)
        if not tt:brak.append('TYTUŁ')
        else:
            mm=re.search(r'^(.*? )((?:HighSquare|GERT|Thermostat|Retro|[A-Z]{3,}|RETRO).*)$',tt);a,b=(mm[1],mm[2]) if mm else (tt,'');s=88
            while font(s,700).getlength(a+b)>1800:s-=1
            f=font(s,700);x=W/2-f.getlength(a+b)/2;D.text((x,243),a,font=f,fill=KOLOR['D'],anchor='ls');D.text((x+f.getlength(a),243),b,font=f,fill=KOLOR['N'],anchor='ls')
    return I,brak,uw
KP=[('Gold_Schwarz','Gold-Schwarz'),('Gold_Weiss','Gold-Weiß'),('Weiss_Gold','Weiß-Gold'),('Schwarz_Gold','Schwarz-Gold'),('Gold_glaenzend','Gold glänzend'),('Gold_gebuerstet','Gold gebürstet'),('Schwarz_matt','Schwarz matt'),('Schwarz_antik','Schwarz antik'),('Edelstahl_Optik','Edelstahl-Optik'),('Chrom','Chrom'),('Messing','Messing'),('Graphit','Graphit'),('Weiss','Weiß'),('Schwarz','Schwarz')]
def baza(p):return p.split('/')[-1].split('_de_')[0].replace('-','_')
def nazwa(p):
    b=baza(p)
    return next((n for k,n in KP if b.endswith('_'+k)),'')
def seria(p):
    b=baza(p)
    return next((b[:-len(k)-1] for k,n in KP if b.endswith('_'+k)),b)
import collections
def tytuly(R):
    c=collections.defaultdict(collections.Counter)
    for p,v in R.items():
        if '_galeria_01' in p:
            for t in v:
                if re.search('armatur|Armatur|system|Freistehende',t) and t.upper()!=t:c[seria(p)][t]+=1
    return {k:v.most_common(1)[0][0] for k,v in c.items()}
def naglowki():
    O=json.load(open('/home/claude/w/ocr.json'));W={};c=collections.defaultdict(lambda:collections.defaultdict(list));DE={n for _,n in KP}
    for p,v in O.items():
        if '_RC_01' not in p:continue
        r={};v=sorted([l for l in v if l[1]<200 and l[4]<440 and len(l[0])>3],key=lambda l:l[2])
        for l in v:
            t=l[0]
            if t.upper()==t and l[4]-l[2]<40 and 'e' not in r:r['e']=l
            elif re.search('armatur|system|Freistehende|Armatur',t) and l[4]-l[2]>36 and 't' not in r:r['t']=l
            elif t in DE or l[4]-l[2]>40 and 't' in r and 'k' not in r:r['k']=l
            elif l[2]>270 and l[4]-l[2]<46:r.setdefault('o',[]).append(l)
        W[p.split('/')[-1]]=r
        for k,l in r.items():c[seria(p)][k].append(l)
    G={}
    for s,d in c.items():
        G[s]={k:max(v,key=lambda x:sum((x[0] if k!='o' else [a[0] for a in x])==(y[0] if k!='o' else [a[0] for a in y]) for y in v)) for k,v in d.items()}
        if 't' not in G[s]:del G[s]
    # własne odczyty zostają tylko, gdy zgodne z większością serii (chroni przed błędami OCR)
    for p,r in W.items():
        for k in list(r):
            g=G.get(seria(p),{}).get(k)
            if k!='k' and g and (r[k][0]!=g[0] if k!='o' else [a[0] for a in r[k]]!=[a[0] for a in g]):del r[k]
    return G,W
NAG,NAGW=naglowki()
def male():
    c=collections.defaultdict(collections.Counter);O=json.load(open('/home/claude/w/ocr.json'))
    for p,v in O.items():
        if '_RC_02' in p:
            for l in v:
                if l[2]<75 and l[1]<130 and l[0].upper()==l[0] and len(l[0])>5:c[seria(p)][l[0]]+=1
    return {k:v.most_common(1)[0][0] for k,v in c.items()}
MALE=male()
def tyt25():
    c=collections.defaultdict(collections.Counter);O=json.load(open('/home/claude/w/ocr.json'))
    for p,v in O.items():
        m=re.search(r'_RC_0([2-5])\.',p)
        if m:
            for l in v:
                if 88<l[2]<125 and l[1]<130 and len(l[0])>6:c[(seria(p),m[1])][l[0]]+=1
    T={k:v.most_common(1)[0][0] for k,v in c.items()}
    n={s:sum(1 for p in O if seria(p)==s and '_RC_05' in p) for s in NAG}
    T[('Bad_Wanne_Wand_WATERFALL_5','5')]='Eine Form, vier Oberflächen';return T
TIT=tyt25()
_e=lambda t:[t,102,98,1165,120]
def _doloz(s,t,x1,y0,k=None,o=None,e=None):
    d=NAG.setdefault(s,{});d['t']=[t,103,y0,x1,y0+34]
    if k:d['k']=k
    if o:d['o']=o
    if e:d['e']=_e(e)
    for f in NAGW:
        if f.startswith(s+'_') and seria(f)==s:NAGW[f]={}
_wa=[['Freistehende Armatur für die Badewanne, mit Handbrause.',104,334,1122,365]]
_doloz('Bad_Wanne_frei_RETRO_CERAMIC_2','Freistehende Wannenarmatur RETRO CERAMIC 2',1112,146,['Schwarz antik',101,192,390,226],_wa,'F')
_doloz('Bad_Wanne_frei_RETRO_CERAMIC','Freistehende Wannenarmatur RETRO CERAMIC',1160,149,['Messing',103,196,282,239],_wa,'F')
_doloz('Bad_Wanne_frei_SWAN_CERAMIC','Freistehende Wannenarmatur SWAN CERAMIC',1194,150,['Gold glänzend',102,201,432,243],_wa,'F')
_doloz('Bad_Waschtisch_RETRO_CLASSIC','Waschtischarmatur mit Kreuzgriffen RETRO CLASSIC',1103,146,['Messing',103,188,367,224],[['Armatur mit zwei Griffen für Warm- und Kaltwasser.',100,334,994,360]],'W')
_doloz('Bad_Waschtisch_Wand_VICTORIAN','Unterputz-Waschtischarmatur VICTORIAN',1161,148,['Schwarz antik',103,205,445,249],[['Armatur für die Wandmontage über dem Waschbecken.',103,334,1100,365]],'U')
_doloz('Bad_Dusche_RETRO_mit_Ablage','Duschsystem RETRO mit Ablage',1188,155,['Messing',104,229,375,282],[['Duschsystem für die Aufputzmontage mit Kopf- und',103,334,1016,365],['Handbrause.',103,382,317,409]],'D')
TYT=tytuly(json.load(open('/home/claude/w/par.json')))
for _s,_d in NAG.items():TYT.setdefault(_s,_d['t'][0])
if __name__=='__main__':
    import par;from tl_pl import tl,popraw
    O=json.load(open('ocr.json'));os=__import__('os');os.makedirs('proba',exist_ok=True)
    for p in sorted(O):
        if any(a in p for a in sys.argv[1:]):
            I,b,u=plansza('/home/claude/ag/'+p,par.f(p)[1],tl,popraw);I.save('proba/'+p.split('/')[1].replace('_de_','_pl_'),quality=92,subsampling=0)
            print(p.split('/')[1],'BRAK',b,'UWAGI',u)
