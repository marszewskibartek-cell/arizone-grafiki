# Dzieli listy braków zdjęć na pliki zadań: proba (po 1 na model) + serie po 100. Użycie: serie.py pl it cs ...
import json,sys,os,re
sys.path.insert(0,'.')
RAW='https://raw.githubusercontent.com/marszewskibartek-cell/arizone-grafiki/main/';RP='/home/claude/repo/arizone-grafiki/'
KRAJ=dict(cs='cz');ORD=['RO202S','CRA','CRH','M800','M800S','M400','M600','CK','3M401','RO7','RO7SLIM','MOR101','MOR102','DAFI']
F=set(open('/tmp/pliki.txt').read().split('\n'))|set(open('new.txt').read().split('\n') if os.path.exists('new.txt') else [])
R=json.load(open('/tmp/rynki3.json'))
import listy
for l in sys.argv[1:]:
    m=KRAJ.get(l,l)
    if l in('pl','it'):J=json.load(open(l+'.json'))
    else:
        import plansze;J={}
        for e in plansze.EE[l]+[x for x in plansze.G if x in R[m] and x in R['de'] and R[m][x][12]==0 and R[m][x][4]!='ONHOLD' and x not in plansze.EE[l]]:
            if R[m][e][2]=='BRAK DANYCH':continue
            mo,p=plansze.G[e];u=[f'{l}/Zestaw_{e}_{l}_galeria_01{"_v2" if mo=="CRA" else ""}.jpg' if 'Zestaw_' in x[:10] else x if x.startswith('de/') else re.sub('^pl/',l+'/',x).replace('_pl_',f'_{l}_') for x in p]
            zle=[x for x in u if x not in F];assert not zle,(e,mo,zle)
            mi=None if R[m][e][13]>0 else listy.mini(e)
            if R[m][e][13]==0 and not mi:print('bez miniatury',l,e);continue
            J[e]=[mo,[RAW+x for x in u],mi]
    es=sorted((e for e in J if not(l in('pl','it') and e=='5907246687864')),key=lambda e:(ORD.index(J[e][0]),e))
    pr=list({J[e][0]:e for e in es}.values());rest=[e for e in es if e not in pr]
    W=lambda e:e+' | '+(f'mini={J[e][2]} ' if J[e][2] else '')+' '.join(J[e][1])
    ser=[('proba',pr)]+[(str(i//100+1),rest[i:i+100]) for i in range(0,len(rest),100)]
    os.makedirs(RP+'zadania/braki_zdjec',exist_ok=True)
    for n,v in ser:open(RP+f'zadania/braki_zdjec/{m.upper()}_{n}.txt','w').write('\n'.join(map(W,v))+'\n')
    print(m,len(es),[(n,len(v)) for n,v in ser],pr)
