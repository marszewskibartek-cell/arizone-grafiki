# Próbka DE: 3M AP2-C401-SG (5907246680070, Z-1064), HighFlex Gold gebürstet. Dane: aukcja Allegro Ari 16503230321, etykieta wkładu, opisy DE. Bez kranika.
s=open('build_ck.py').read();s=s[s.index('import re'):s.index("J[f'Zestaw_{E_}")]
exec(s);J={};E_='5907246680070'
src=open('build_ck.py').read();exec(src[src.index('col=lambda'):src.index("J['Filtr_CK_de_RC_02_Zestaw']")])
J[f'Zestaw_{E_}_de_galeria_01_v3']=zest(f'<img class=a src="{b("m3/wklad401.png")}" style="height:960px;left:205px;top:420px;{sh}"><img class=a src="{b("m3/glowica.png")}" style="height:480px;left:640px;top:440px;{sh}"><img class=a src="{b("m3/przylacze.png")}" style="width:600px;left:545px;top:1030px;{sh}">','3M Wasserfilter AP2-C401-SG','mit Filterkopf, Kartusche, Schläuchen und T-Stück mit Ventil')
w,h,x=red('durch Aktivkohle und Feinfiltration','Sand und Rost',620,'Schwebstoffe',600);J['Filtr_3M401_de_galeria_Reduziert']=(w,h,x.replace('>Kalk<','>Kalkansatz<'))
X,Y=520,520;h_=1080;w_=round(h_*254/1385)
J['Filtr_3M401_de_galeria_Masse']=masse('Schmale Bauform für den Unterschrank',f'<img class=a src="{b("m3/wklad401.png")}" style="left:{X}px;top:{Y}px;height:{h_}px;{sh}">',
 ln((X+w_+110,Y),(X+w_+110,Y+h_))+ln((X,Y+h_+75),(X+w_,Y+h_+75)),lb(765,1035,'241 mm','',1)+lb(460,1715,'45 mm','Kartusche'),
 ('Mit Filterkopf','102 × 265','mm (Breite × Höhe)'),('Freiraum nach unten','ca. 80 mm','für den Kartuschenwechsel'))
J['Filtr_3M401_de_RC_02_Zestaw']=P(2000,820,f"url({b('bg2.jpg')})",hd("SO FUNKTIONIERT'S",'Eine Kartusche, drei Aufgaben')
 +col(100,*W,'Feinfiltration',it(110,1,'Filterfeinheit 1 µm','hält Sand, Rost und Schwebstoffe zurück')+it(265,'✓','Mehrstufig','in einer einzigen Kartusche'),'Klares Wasser')
 +col(710,'#0b1f3a','#fff','#7fb0ff','Aktivkohle',it(110,2,'Aktivkohleblock','reduziert Chlor im Trinkwasser',1)+it(265,'✓','Geruch und Geschmack','werden verbessert',1),'Guter Geschmack')
 +col(1320,*W,'Kalkschutz',it(110,3,'Kalkhemmer','verringert Kalkablagerungen')+it(265,'✓','Ohne Strom, ohne Tank','arbeitet mit Leitungsdruck'),'Kein Abwasser'))
J['Filtr_3M401_de_RC_07_Zestaw']=tech([('1,7–8,6 bar','Betriebsdruck'),('4,4–37,8 °C','Wassertemperatur (Kaltwasser)'),('bis 1,9 l/min','Durchfluss, je nach Wasserdruck'),('1/4 Zoll','Schnellkupplung für die Schläuche')])
J['Filtr_3M401_de_RC_08_Zestaw']=P(2000,820,f"url({b('bg8.jpg')})",rc8(dict(w=['WARTUNG','Schneller Wechsel','Kartusche drehen, abnehmen, neue einsetzen','6 Monate*','oder nach 4.000 Litern','1/4 Drehung','Wechsel ohne Werkzeug','* je nachdem, was zuerst eintritt. Abhängig von Wasserqualität und Verbrauch.'])))
t=src[src.index("D=lambda n:"):].replace("'ck/'+n","'m3/'+n").replace('Filtr_CK_','Filtr_3M401_').replace('galeria_01_v2','galeria_01_v3').replace('ck/Czysta_Kropla_','m3/3M401_')
exec(t)
