import sys,pytesseract,cv2,re,glob,collections
from multiprocessing import Pool
Z=re.compile(r'(?i)\b(armatur\w*|\w*armatur|und|für|mit|der|aus|Handbrause|Strahl\w*|Brause\w*|Auslauf|glänzend|gebürstet|matt|antik|Lieferumfang|Oberfl\w*|Ausführung|schwenkbar|Bohrung|Schlauch\w*|Schläuche|Anschluss\w*|Detail|Nähe|Schwarz|Weiß|Duschsystem|Befestig\w*|Keramikk\w*|Messing|Griff\w*|QUALITÄT|Serie|Dichtungen|Wand\w*|Freisteh\w*)\b')
def f(p):
    t=pytesseract.image_to_string(cv2.imread(p),lang='deu',config='--psm 11');return p,sorted({m.group(0) for m in Z.finditer(t)})
if __name__=='__main__':
    P=[p for p in sorted(glob.glob('out/%s/*'%sys.argv[1])) if not re.search('galeria_03',p)]
    with Pool(2) as q:R=[r for r in q.imap(f,P,4) if r[1]]
    print(len(P),'z resztkami',len(R))
    for p,w in R:print(p.split('/')[-1][:-4],w)
