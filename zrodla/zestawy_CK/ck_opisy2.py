import re,json,collections
src=open('ck_opisy.py').read();exec(src[:src.index("M='")])
c=collections.Counter()
for e,o in O.items():
    for s in re.findall(r'<li>[^<]*UF-Membran[^<]*</li>',o):
        if re.match(r'<li>\s*(1|eine)',s,re.I):c[s]+=1
print(c)
T='<li>Wechselintervall: 4 Filterkartuschen ca. 6 Monate, UF-Membran ca. 12 Monate</li>'
R=[('<li>2 x Wasserteststreifen</li>','<li>1 x Timestrip-Wechselanzeige</li><li>2 x Wasserteststreifen</li>')]
R+=[(s,s[:-5].rstrip(')')+(', ' if s[:-5].endswith(')') else ' (')+'Wechsel etwa alle 12 Monate)</li>') for s in c]
R+=[('<li>Montagezubehör</li></ul><h3>Hinweise</h3><ul>','<li>Montagezubehör</li><li>Timestrip-Wechselanzeige</li></ul><h3>Hinweise</h3><ul><li>Wechseln Sie die 4 Filterkartuschen etwa alle 6 Monate und die UF-Membran etwa alle 12 Monate.</li>')]
seen=set()
for o in O.values():
    for s in re.findall(r'<li>([^<]{0,59})</li>',o):
        if re.search(r'(6|sechs) Monat',s) and s not in seen:seen.add(s);R.append(('<li>'+s+'</li>',T))
R+=[('Ein kompletter Kartuschensatz','Ein Kartuschensatz'),('Der komplette Kartuschensatz','Der Kartuschensatz'),('tauschen Sie den kompletten Satz aus','tauschen Sie die 4 Filterkartuschen aus'),('tauschen Sie alle Kartuschen aus','tauschen Sie die 4 Filterkartuschen aus')]
z=0
for e,o in O.items():
    n=o
    for a,b in R:n=n.replace(a,b)
    ok=n.count('Timestrip')==1 and n.count('12 Monate')>=1 and n.count('Wechselintervall: 4')<=1 and not re.search('komplett\w* (Kart|Satz)|alle Kartuschen aus',n) and len(n)<5000
    if not ok:z+=1;print('ZLE',e,n.count('Timestrip'),n.count('12 Monate'))
t='\n'.join(f'{a} => {b}' for a,b in R);print(len(O),len(R),'zle',z,len(t));print(t)
