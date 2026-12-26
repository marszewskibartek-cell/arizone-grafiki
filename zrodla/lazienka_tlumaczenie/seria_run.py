import sys,json,os,importlib,cv2,numpy as np
from multiprocessing import Pool
import przeklad as P,par
L=sys.argv[1];T=importlib.import_module('tl_pl' if L=='PL' else 'tl_x')
if L!='PL':T.ustaw(L.lower())
O=json.load(open('ocr.json'));import glob
ZLE=['Bateria2_TOTTO_Chrom_','Bateria2_CASCADE_Edelstahl-Optik_','BEVEL_hoch_Weiss-Gold_','SWAN_niedrig_Schwarz_matt_','SWAN_hoch_Gold_glaenzend_','WATERFALL_hoch_Chrom_']
for q in glob.glob('/home/claude/ag/de/Bad_*galeria_03.jpg')+glob.glob('/home/claude/ag/de/Bateria2_*galeria_03.jpg'):O.setdefault('de/'+q.split('/')[-1],[])
O={p:v for p,v in O.items() if '_galeria_01' not in p and not('_galeria_02' in p and any(z in p for z in ZLE)) and (L in('PL','CS','SK','IT') or '_RC_' in p)};os.makedirs('out/'+L.lower(),exist_ok=True)
F=[p for p in O if not sys.argv[2:] or any(a in p for a in sys.argv[2:])]
def g(p):
    I,b,u=P.plansza('/home/claude/ag/'+p,(par.f(p)[1] if p in par.D else []),T.tl,T.popraw);I.save('out/%s/%s'%(L.lower(),p.split('/')[1].replace('_de_','_%s_'%L.lower())),quality=91,subsampling=0,optimize=False);return p,b,u
if __name__=='__main__':
    with Pool(2) as q:R=list(q.imap_unordered(g,F,4))
    print(len(R));import re
    for p,b,u in sorted(R):
        b=[x for x in b if not re.fullmatch(r'\d+ ?cm|[O0 ]+o*|ve|m|ANT|der Armatur|Bidet-Armatur|.{1,3}',x,re.I)]
        if b or u:print(p[3:-4],b,u)
