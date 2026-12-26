# Listy zdjęć: baterie kuchenne, łazienkowe, filtry na FR/NL/ES + baterie VENOM 2, SLENDER, PARMA na wszystkich rynkach
import json,sys,collections as C,re,os
sys.path.insert(0,'/home/claude/podglad/braki');os.chdir('/home/claude/podglad/braki')
import plansze as P,listy
RP=P.RP;RAW=listy.RAW;R=P.R;d=R['de'];sh=lambda p:P.sh(p).decode()
F=set(open('/tmp/pliki.txt').read().split('\n'))|{f'{l}/{x}' for l in('fr','nl','es') for x in os.listdir(RP+l)}
IT={}
for f in('lazienka_{}_galeria_v2','baterie_kuchenne_{}_galeria','filtry_{}_galeria'):
    for L in('IT','PL'):
        for x in sh(f'zadania/{f.format(L)}.txt').splitlines():
            if '|' in x and x[:13] not in IT:IT[x[:13]]=(L.lower(),re.findall(r'https://\S+',x))
KU=[e for e in d if e not in P.G and re.match(r'de/Bateria_(VENOM_2|SLENDER|PARMA)_.*_RC_01',d[e][15] or '')]
json.dump(KU,open('ku.json','w'))
for l,m,L in(('pl','pl','PL'),('cs','cz','CZ'),('sk','sk','SK'),('it','it','IT'),('fr','fr','FR'),('nl','nl','NL'),('es','es','ES')):
    W={};zle=[]
    for e,w in R[m].items():
        if e in P.G or (w[12] or 0)>0 or w[4]=='ONHOLD':continue
        if e in KU:u=[(RAW+x if x.startswith('de/') else 'https://upload.cdn.baselinker.com/products/'+x) for x in d[e][16].split()];s='de'
        elif e in IT and l in('fr','nl','es'):s,u=IT[e]
        else:continue
        v=[]
        for x in u:
            if x.startswith(RAW) and not x.startswith(RAW+'foto/'):
                x=RAW+re.sub(f'^{s}/',l+'/',x[len(RAW):]).replace(f'_{s}_',f'_{l}_')
                if x[len(RAW):] not in F:zle.append((e,x[len(RAW):]));break
            v.append(x)
        else:
            mi=None if (w[13] or 0)>0 else listy.mini(e) if e in d else None
            if (w[13] or 0)==0 and not mi:zle.append((e,'mini'));continue
            W[e]=(v,mi,w[2]=='BRAK DANYCH')
    print(L,len(W),'bez RC/karty',sum(x[2] for x in W.values()),'pominięte',zle[:12])
    if W:
        t=[e+' | '+(f'mini={x[1]} ' if x[1] else '')+' '.join(x[0]) for e,x in W.items()]
        for i in range(0,len(t),90):open(RP+f'zadania/braki_zdjec/{L}_baterie_{i//90+1}.txt','w').write('\n'.join(t[i:i+90])+'\n')
