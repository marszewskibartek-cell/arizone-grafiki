# Listy zdjęć dla ofert, które nie mają na rynku własnych nowych zdjęć (gotowe plansze w języku kraju). mini= miniatura z DE.
import json,re,subprocess,sys,collections as C
F=set(open('/tmp/pliki.txt').read().split('\n'));R=json.load(open('/tmp/rynki3.json'));d=R['de'];RAW='https://raw.githubusercontent.com/marszewskibartek-cell/arizone-grafiki/main/'
sh=lambda p:subprocess.run(['git','show','origin/main:'+p],capture_output=True,text=True).stdout
MOD=['RO202S','CRA','CRH','M800','M800S','M400','M600','DAFI','CK','3M401','RO7','RO7SLIM','MOR101','MOR102']
def mini(e):
    x=d[e][17];return RAW+x if x.startswith('de/') else 'https://upload.cdn.baselinker.com/products/'+x if x.startswith('3028590/') else None
if __name__=='__main__':
    for m,L in(('pl','PL'),('it','IT')):
        O={};Mo={}
        for k in MOD:
            for l in sh(f'zadania/zestawy_{k}_{L}_galeria.txt').splitlines():
                e=l[:13]
                if e in R[m] and R[m][e][12]==0 and R[m][e][2]!='BRAK DANYCH' and R[m][e][4]!='ONHOLD' and e in d:
                    u=re.findall(r'https://\S+',l);O[e]=u;Mo[e]=k
                    zle=[x for x in u if x.split('/main/')[1] not in F];assert not zle,zle
                    assert all(x.split('/main/')[1][:2]==m or re.search('_(Kueche|Masse).jpg',x) for x in u),u
        nm=[e for e in O if not mini(e)];print(m,len(O),C.Counter(Mo.values()),'bez miniatury',nm[:4],[d[e][17] for e in nm[:4]],'z polem starym',sum(R[m][e][13]>0 for e in O))
        json.dump({e:[Mo[e],O[e],None if R[m][e][13]>0 else mini(e)] for e in O if e not in nm},open(f'/home/claude/podglad/braki/{m}.json','w'))
