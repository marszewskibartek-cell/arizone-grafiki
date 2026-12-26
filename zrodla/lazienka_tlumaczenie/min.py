import json,glob,collections,urllib.request,io,numpy as np
import warnings
from PIL import Image
d=json.load(open(glob.glob('/tmp/claude-tool-results/*/toolu_017zx1Vi6AhyWtug9KuWuYej*')[0]))['data']['resultData']['runData']
print(d['Podsumowanie'][0]['data']['main'][0][0]['json']['licz'],d['Podsumowanie'][0]['data']['main'][0][0]['json']['inne'][:4])
W=[i['json']['wiersz'] for r in d['Decyzja'] for i in r['data']['main'][0]]
print(collections.Counter(w['miniatura'].split('/')[2] for w in W),W[0]['miniatura'],W[0]['szczegoly'])
G=json.load(open('galerie.json'));print('mini w galerii',sum(w['miniatura'] in [G[w['ean']][0]]+G[w['ean']][1] for w in W))
json.dump({w['ean']:w['miniatura'] for w in W},open('mini.json','w'))
def g(u):
    try:return Image.open(io.BytesIO(urllib.request.urlopen(urllib.request.Request(u,headers={'User-Agent':'Mozilla/5.0'}),timeout=30).read()))
    except Exception as e:return str(e)
print(g(W[0]['miniatura']))
