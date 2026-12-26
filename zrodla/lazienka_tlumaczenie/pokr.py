import json,par,sys,collections,importlib
from multiprocessing import Pool
T=importlib.import_module(sys.argv[1]);O=json.load(open('ocr.json'))
def g(p):return p,[' '.join(l[0] for l in q) for q in par.f(p)[1]]
if __name__=='__main__':
    import re
    with Pool(2) as q:R=dict(q.imap_unordered(g,O,8))
    json.dump(R,open('par.json','w'),ensure_ascii=False);c=collections.Counter();w={}
    for p,v in R.items():
        for t in v:
            if re.search('[A-Za-zÄÖÜäöü]{2}',t) and T.tl(t) is None:c[t]+=1;w[t]=p
    for t,n in c.most_common():print(n,repr(t),w[t][3:])
