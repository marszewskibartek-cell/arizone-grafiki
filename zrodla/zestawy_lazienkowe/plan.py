import json,subprocess as s,re,os,cv2,numpy as np
CDN='https://upload.cdn.baselinker.com/products/';RAW='https://raw.githubusercontent.com/marszewskibartek-cell/arizone-grafiki/main/'
g={(e,i):p for e,i,p in json.load(open('/tmp/bs/g.json'))}
FOT={'694':[2,5,6,7,10],'700':[2,5,6,7,9],'786':[0,1,3,4,7],'793':[0,1,3,4,8,9],'830':[1,3,5,8,9],'847':[2,3,5,7,9],'854':[0,1,3,6,9],'861':[5,2,4,10],'960':[2,3,6,9]}
W={'black':'Bad_Wanne_frei_WATERFALL_Schwarz_matt','chrom':'Bad_Wanne_frei_WATERFALL_Chrom','gold':'Bad_Wanne_frei_WATERFALL_Gold_glaenzend'}
K={'wanna':W,'bidet':{'black':'Bad_Bidet_CLASSIC_Schwarz_matt'},'prysznic':{'black':'Bad_Dusche_UP_Thermostat_Box_Schwarz'},'high':{'black':'Bad_Waschtisch_WATERFALL_hoch_Schwarz_matt','chrom':'Bad_Waschtisch_WATERFALL_hoch_Chrom'},'low':{'black':'Bad_Waschtisch_WATERFALL_niedrig_Schwarz_matt','chrom':'Bad_Waschtisch_WATERFALL_niedrig_Chrom','gold':'Bad_Waschtisch_WATERFALL_niedrig_Chrom'}}
from zest import Z,L
tree=set(s.run(['git','-C','/home/claude/repo/arizone-grafiki','ls-tree','-r','--name-only','origin/main'],capture_output=True,text=True).stdout.split())
P={}
for l in L:
    for e,(*C,kol) in Z.items():
        gal=[f'{l}/BadSet_{e}_{l}_galeria_02.jpg']+[CDN+g[(e,i)] for i in FOT[e[-3:]]]+[f'{l}/{K[c][kol]}_{l}_galeria_03.jpg' for c in C]
        rc=[f'{l}/{K[c][kol]}_{l}_RC_01.jpg' for c in C]
        if kol=='gold':rc=[rc[0],f'{l}/BadSet_{e}_{l}_RC_Waschtisch.jpg',f'{l}/{W["gold"]}_{l}_RC_04.jpg']
        else:rc.append(f'{l}/{K[C[-1]][kol]}_{l}_RC_04.jpg')
        br=[p for p in gal+rc if not p.startswith('http') and 'BadSet' not in p and p not in tree]
        if br:print('BRAK',l,e,br)
        assert len(set(gal+rc))==len(gal+rc);P[f'{l}|{e}']=dict(gal=gal,rc=rc)
json.dump(P,open('plan.json','w'),indent=0);print(len(P),{e[-3:]:(len(P['pl|'+e]['gal']),len(P['pl|'+e]['rc'])) for e in Z})
