# zdjęcia NL/ES dla zestawów, które dostały RC dopiero teraz + zestawy odzyskane po RC na CZ/SK/IT/FR/PL
import json,re,sys
import plansze as P,listy
F=set(open('/tmp/pliki.txt').read().split('\n'));R=P.R;RAW=listy.RAW
for l,m,L in(('nl','nl','NL'),('es','es','ES'),('cs','cz','CZ'),('sk','sk','SK'),('it','it','IT'),('fr','fr','FR'),('pl','pl','PL')):
    t=[];zle=[]
    for e,(mo,p) in P.G.items():
        w=R[m].get(e)
        if not w or w[2]!='BRAK DANYCH' or w[4]=='ONHOLD':continue
        q=[]
        for x in p:
            if 'Zestaw_' in x[:10] and l not in('pl','it'):x=f'{l}/Zestaw_{e}_{l}_galeria_01{"_v2" if mo=="CRA" else ""}.jpg'
            elif x.startswith('pl/'):x=re.sub('^pl/',l+'/',x).replace('_pl_',f'_{l}_')
            q.append(x)
        b=[x for x in q if x not in F];mi=listy.mini(e)
        if b or not mi:zle.append((e,mo,b[:1]));continue
        t.append(e+f' | mini={mi} '+' '.join(RAW+x for x in q))
    print(L,len(t),zle[:4])
    for i in range(0,len(t),90):open(P.RP+f'zadania/braki_zdjec/{L}_poRC_{i//90+1}.txt','w').write('\n'.join(t[i:i+90])+'\n')
