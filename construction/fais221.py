import subprocess,re
M=[('jerusalem','old-road','Old Road',97.6271201814059,8.13560090702948,.62),('pains','zanzibar','Zanzibar',128,9.142857142857142,.41),
('tuto','enchanted-journey','Enchanted Journey',86.5,16,0),('desert','tabuk','Tabuk',76.77544217687075,7.677551020408163,0),('grotte','frost-waltz','Frost Waltz',86,16,0),('mer','stormfront','Stormfront',87.98532879818595,7.998662131519274,0),
('ciel','skye-cuillin','Skye Cuillin',112.10043083900227,7.006281179138322,0),('bethesda','ripples','Ripples',114,16,0),('fosse','babylon','Babylon',101.55798185941043,9.232539682539683,0),
('vallee','sheep','Sheep May Safely Graze (J.-S. Bach)',93.25,16,0),('jericho','undaunted','Undaunted',90.94736961451247,10.105260770975057,0),('temple','thaxted','Thaxted (G. Holst)',75.5,16,0)]
o=[]
for k,f,n,d,t,g in M:
  if not g:
    v=float(re.search(r'mean_volume: (\S+)',subprocess.run(['ffmpeg','-i',f'musique/{f}.mp3','-af','volumedetect','-f','null','-'],capture_output=True,text=True).stderr)[1]);g=round(10**((-24-v)/20),2)
  o.append(f"{k}:{{f:'{f}',nom:'{n}',d:{d},dt:{t},g:{g}}}")
print(',\n '.join(o))
V=',\n '.join(o)
open('ed221.py','w').write('''# retour du 29/12 : une vraie musique dans chaque lieu (demande 175), toutes de Kevin MacLeod, CC BY 4.0. Boucles faites par boucles.py.
import re as re_
n_=len(re_.findall(r"const VRAIES=\\\\{.*?\\\\}\\\\};",s,re_.S));assert n_==1,n_
s=re_.sub(r"const VRAIES=\\\\{.*?\\\\}\\\\};",lambda m:"""const VRAIES={'''.replace('\\\\\\\\','\\\\').replace('\\\\','\\')+V+'''};""",s,count=1,flags=re_.S)
r("c.append('Vraies musiques : « Old Road » et « Zanzibar », de ');","c.append('Vraies musiques : '+Object.values(VRAIES).map(q=>'« '+q.nom+' »').join(', ')+', jouées par ');")
''')
