import sys,json,os,importlib,cv2,numpy as np
from multiprocessing import Pool
import przeklad as P,par
L=sys.argv[1];T=importlib.import_module('tl_'+L.lower());O=json.load(open('ocr.json'));os.makedirs('out/'+L.lower(),exist_ok=True)
F=[p for p in O if not sys.argv[2:] or any(a in p for a in sys.argv[2:])]
def g(p):
    I,b,u=P.plansza('/home/claude/ag/'+p,par.f(p)[1],T.tl,T.popraw);I.save('out/%s/%s'%(L.lower(),p.split('/')[1].replace('_de_','_%s_'%L.lower())),quality=91,subsampling=0,optimize=False);return p,b,u
if __name__=='__main__':
    with Pool(2) as q:R=list(q.imap_unordered(g,F,4))
    print(len(R));import re
    for p,b,u in sorted(R):
        b=[x for x in b if not re.fullmatch(r'\d+ ?cm|[O0 ]+o*|ve|m|ANT|der Armatur|Bidet-Armatur|.{1,3}',x,re.I)]
        if b or u:print(p[3:-4],b,u)
