import re,os,shutil,subprocess
from PIL import Image
from playwright.sync_api import sync_playwright
G='/home/claude/repo/arizone-grafiki/';K='/home/claude/podglad/kranik/'
# PL: „ca.” -> „ok.” przy wymiarze wysokości
p=K+'Filtr_RO7_pl_galeria_Masse_Zestaw.jpg'
with sync_playwright() as pw:
    g=pw.chromium.launch(executable_path='/usr/bin/google-chrome').new_page(viewport={'width':270,'height':46});g.set_content('<body style="margin:0;background:#fff;color:#046afa;font:700 36px/46px Montserrat;text-align:center">ok. 650 mm');g.wait_for_timeout(300);g.screenshot(path='/tmp/ok.png')
im=Image.open(p).convert('RGB');im.paste(Image.open('/tmp/ok.png').convert('RGB').rotate(90,expand=True),(1044,936));im.save(p,quality=92)
new=[]
for f in os.listdir(K):
    l=re.search(r'_(de|pl|it)_galeria',f)[1];shutil.copy(K+f,G+l+'/'+f);new.append(l+'/'+f)
for m in ['RO7','RO7SLIM','MOR101','MOR102']:
    for L in ['DE','PL','IT']:
        l=L.lower();t=f'{G}zadania/zestawy_{m}_{L}_galeria.txt';s=open(t).read()
        if m.startswith('RO7'):
            s,n=re.subn(rf'{l}/(Filtr_{m}_{l}_galeria_Masse|RO7_Galeria_03)\.jpg',f'{l}/Filtr_{m}_{l}_galeria_Masse_Zestaw.jpg',s)
        else: s,n=re.subn(r'(Zestaw_\d+_%s_galeria_01)\.jpg'%l,r'\1_v2.jpg',s)
        print(m,L,n);open(t,'w').write(s);new.append(f'zadania/zestawy_{m}_{L}_galeria.txt')
# DE (także AT): plansze zestawów pod nową nazwą, bo Kaufland trzyma starą wersję spod starego adresu
E2=[]
for m in ['RO7','RO7SLIM','CRA','RO202S','CRH']:
    t=f'{G}zadania/zestawy_{m}_DE_galeria.txt';s=open(t).read();E2+=re.findall(r'(Zestaw_\d+_de_galeria_01)\.jpg',s)
    open(t,'w').write(re.sub(r'(Zestaw_\d+_de_galeria_01)\.jpg',r'\1_v2.jpg',s));new.append(f'zadania/zestawy_{m}_DE_galeria.txt')
E2=sorted(set(E2));open('/tmp/kopie.txt','w').write('\n'.join(E2));open('/tmp/nowe.txt','w').write('\n'.join(sorted(set(new))));print('kopie',len(E2),'nowe',len(set(new)))
