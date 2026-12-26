"""tłumacz dla dowolnego języka: L ustawiane przez ustaw(l)"""
import re,json,tl_pl as P
from jezyki import *
popraw=P.popraw;K=json.load(open('/home/claude/w/klucze.json'));S={}
def ustaw(l):
    S.clear();S['l']=l;v=TX[l].split('|');assert len(v)==len(K),(l,len(v),len(K))
    for i,x in enumerate(v):
        if x=='=':v[i]=v[i-1]
    S['F']=dict(zip(K,v));S['T']=dict(zip(P.TYP,TY[l].split('|')));S['K']=dict(zip(P.KOL,KO[l].split('|')));S['S']=dict(zip(P.SUF,SU[l].split('|')));S['W']=WZ[l].split('|')
    assert len(TY[l].split('|'))==len(P.TYP) and len(KO[l].split('|'))==len(P.KOL) and len(S['W'])==12 and len(SU[l].split('|'))==5
    S['F'].update({'der Armatur':S['F']['Lieferumfang'],'Bidet-Armatur':S['T']['Bidet-Armatur'],'Waschtischarmatur':S['T']['Waschtischarmatur']})
def model(m):
    for a,b in S['S'].items():
        if m.lower().endswith(' '+a.lower()):return m[:-len(a)-1]+' '+b
    return m
def tl(t):
    t=re.sub('(?i)armatur hoch SLIM TUBE 3',lambda m:m[0][:7]+' SLIM TUBE 3 '+m[0][8:12],popraw(t));F,T,KK,W=S['F'],S['T'],S['K'],S['W']
    if t in F:return F[t]
    if t in KK:return KK[t]
    for d in(F,KK):
        for a,b in d.items():
            if a.upper()==t or a.upper().replace('ß','SS')==t:return b.upper()
            if t.endswith('.') and a==t[:-1] or a==t+'.':return (b[0].upper()+b[1:]).rstrip('.')+('.' if t.endswith('.') else '')
            if a[:1].upper()+a[1:]==t.rstrip('.'):return b[0].upper()+b[1:].rstrip('.')+('.' if t.endswith('.') else '')
    if m:=re.fullmatch(r'Ausführung in (.+?)(\.?)',t):return W[0].format(KK[m[1]].lower())+m[2]
    if m:=re.fullmatch(r'Eine Form, (\w+) Oberflächen',t):return W[1+['zwei','drei','vier','fünf','sechs'].index(m[1])]
    if m:=re.fullmatch(r'(.+) aus der Nähe',t):return W[6].format(model(m[1]))
    if m:=re.fullmatch(r'SERIE (.+)',t):return W[7]+' '+model(m[1]).upper()
    for r,i in(('Anschluss',8),('Bohrung',9),('Schläuche',10),('Schlauch',11)):
        if m:=re.fullmatch(r+' ?(.*)',t):return (W[i]+' '+m[1]).strip()
    for a in sorted(T,key=len,reverse=True):
        if t.startswith(a+' '):return T[a]+' '+model(t[len(a)+1:])
        if t.startswith(a.upper()+' '):return (T[a]+' '+model(t[len(a)+1:])).upper()
