# retour du 29/12 : une vraie musique dans chaque lieu (demande 175), toutes de Kevin MacLeod, CC BY 4.0. Boucles faites par boucles.py.
import re as re_
n_=len(re_.findall(r"const VRAIES=\{.*?\}\};",s,re_.S));assert n_==1,n_
s=re_.sub(r"const VRAIES=\{.*?\}\};",lambda m:"""const VRAIES={jerusalem:{f:'old-road',nom:'Old Road',d:97.6271201814059,dt:8.13560090702948,g:0.62},
 pains:{f:'zanzibar',nom:'Zanzibar',d:128,dt:9.142857142857142,g:0.41},
 tuto:{f:'enchanted-journey',nom:'Enchanted Journey',d:86.5,dt:16,g:0.78},
 desert:{f:'tabuk',nom:'Tabuk',d:76.77544217687075,dt:7.677551020408163,g:0.52},
 grotte:{f:'frost-waltz',nom:'Frost Waltz',d:86,dt:16,g:0.47},
 mer:{f:'stormfront',nom:'Stormfront',d:87.98532879818595,dt:7.998662131519274,g:0.49},
 ciel:{f:'skye-cuillin',nom:'Skye Cuillin',d:112.10043083900227,dt:7.006281179138322,g:0.37},
 bethesda:{f:'ripples',nom:'Ripples',d:114,dt:16,g:0.75},
 fosse:{f:'babylon',nom:'Babylon',d:101.55798185941043,dt:9.232539682539683,g:0.99},
 vallee:{f:'sheep',nom:'Sheep May Safely Graze (J.-S. Bach)',d:93.25,dt:16,g:0.77},
 jericho:{f:'undaunted',nom:'Undaunted',d:90.94736961451247,dt:10.105260770975057,g:0.65},
 temple:{f:'thaxted',nom:'Thaxted (G. Holst)',d:75.5,dt:16,g:0.51}};""",s,count=1,flags=re_.S)
r("c.append('Vraies musiques : « Old Road » et « Zanzibar », de ');","c.append('Vraies musiques : '+Object.values(VRAIES).map(q=>'« '+q.nom+' »').join(', ')+', jouées par ');")
