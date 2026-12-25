# 2.3.0 : la multiplication des pains, ouverte par le psaume 78
_P5=json.load(open('/mnt/project-files/jeu-psaumes/psaumes-lsg1910.json'))['psaumes']
_n=lambda t:re.sub('[^a-zà-ÿœ]','',t.lower().replace('’',"'"))
for _c,_v,_t in((78,19,'Dieu pourrait-il Dresser une table dans le désert ?'),(145,15,'Les yeux de tous espèrent en toi, Et tu leur donnes la nourriture en son temps.'),(145,16,'Tu ouvres ta main, Et tu rassasies à souhait tout ce qui a vie.'),(78,24,'Il fit pleuvoir sur eux la manne pour nourriture, Il leur donna le blé du ciel.'),(107,9,'Car il a satisfait l’âme altérée, Il a comblé de biens l’âme affamée.')):
    assert _n(_t) in _n(_P5[str(_c)][str(_v)]),(_c,_v,_P5[str(_c)][str(_v)])
r("const ECRITS={","""Object.assign(V,{table:{ref:'Psaume 78.19',t:"Dieu pourrait-il\\nDresser une table dans le désert\\u00a0?"},ouvres:{ref:'Psaume 145.16',t:"Tu ouvres ta main,\\nEt tu rassasies à souhait tout ce qui a vie."},manne:{ref:'Psaume 78.24',t:"Il fit pleuvoir sur eux la manne pour nourriture,\\nIl leur donna le blé du ciel."},affame_:{ref:'Psaume 107.9',t:"Car il a satisfait l’âme altérée,\\nIl a comblé de biens l’âme affamée."}});
const ECRITS={
 pains:{v:'table',x:330,sol:1000,police:"'Frank Ruhl Libre','Times New Roman',serif",poids:'700',droite:2,mots:[['היוכל אל','Dieu pourrait-il'],['לערך','dresser'],['שלחן','une table'],['במדבר','dans le désert ?']],choix:['grec','hébreu','latin'],bon:'hébreu',indice:'Elle se lit de droite à gauche. C’est la langue de presque tous les psaumes.',info:'De l’hébreu ! Dans ce psaume, le peuple affamé demande si Dieu peut le nourrir au milieu de nulle part.'},""")
r("/* ------------------------------------------------------------------ démarrage */",rd('niv5.js')+"/* ------------------------------------------------------------------ démarrage */")
r(" LIEUX3.temple=s=>{",rd('niv53.js')+" LIEUX3.temple=s=>{")
r(" // le Temple : parvis d'or, ville et mont des Oliviers au soir",rd('peint5.js')+" // le Temple : parvis d'or, ville et mont des Oliviers au soir")
r("Bethesda,Fosse,Vallee,Jericho,Temple]","Bethesda,Pains,Fosse,Vallee,Jericho,Temple]")
r("'ciel','bethesda','fosse','vallee','jericho','temple']","'ciel','bethesda','pains','fosse','vallee','jericho','temple']")
r("bethesda:'Béthesda',fosse:'Le palais bleu',vallee:'La vallée',jericho:'Jéricho',temple:'Le Temple'};\n","bethesda:'Béthesda',pains:'La colline',fosse:'Le palais bleu',vallee:'La vallée',jericho:'Jéricho',temple:'Le Temple'};\n")
r("['bethesda','Béthesda']","['bethesda','Béthesda'],['pains','La colline']")
r("bethesda:'source',fosse","bethesda:'source',pains:'festin',fosse")
r(" source:{bpm:106,",""" festin:{bpm:122,acc:[[41,57,60,65],[36,55,60,64],[46,58,62,65],[36,58,60,64]],air:[[77,0,81,79,77,0,72,0],[76,79,0,84,0,82,81,79],[82,0,81,82,86,0,84,82],[81,79,0,76,72,0,0,0],[77,79,81,0,84,0,81,79],[79,0,84,0,88,86,84,0],[86,0,84,82,81,0,82,79],[81,0,76,79,77,0,0,0]],
  joue(o,m,p,t,a,d){const c=this.acc[m%4],fort=m%16>3;if([0,6,10].includes(p))o.tambour(t,(p?.18:.36)*a.tam);if([4,12].includes(p)&&fort)o.claque(t,.12*a.tam);if([2,3,6,10,11,14].includes(p)&&fort)o.cymb(t,.028*a.tam,.05);if([0,6,8,14].includes(p))o.note(c[0]+(p===6||p===14?7:0),t,.19,d*2.6,{type:'triangle',cut:800});if([2,4,7,10,12,15].includes(p))c.slice(1).forEach((n,i)=>o.note(n+12,t+i*.012,.034,.22,{type:'triangle',cut:3200}));
   const n=this.air[m%8][p/2];if(p%2===0&&n&&fort){o.note(n,t,.07*a.air,d*1.9,{type:'sine',cut:6000,att:.02,ech:1});if(m%16>9)o.note(n-12,t,.05*a.air,d*1.7,{type:'triangle',cut:2600,att:.02})}}},
 source:{bpm:106,""")
r(" 4:{suite:'fosse'"," 4:{suite:'pains'")
r(" 8:{v:[V.linteaux"," 9:{suite:'fosse',v:[V.table,V.ouvres,V.manne],fin:'Un enfant a donné tout ce qu’il avait. C’était peu. Entre ses mains à lui, ce fut assez pour tous.'},\n 8:{v:[V.linteaux")
r("ETB,ETF,ETV,ETH,ETT]","ETB,ETF,ETV,ETH,ETT,ETP]")
# ce lieu ne contient pas de morceau du manuscrit : on passe directement au bilan
r(" fragment(N=1,de={x:5350,y:890}){this.fini=1;"," fragment(N=1,de={x:5350,y:890}){this.fini=1;if(N===9){S.gros();this.stop();return this.bilan(9)}")
r("const dit_n=N+(N>1?' morceaux':' morceau')+' sur 9'","const NF=N===9?4:N,dit_n=NF+(NF>1?' morceaux':' morceau')+' sur 9'")
r("dessineFragments(this,cv,N);const hm","dessineFragments(this,cv,NF);const hm")
r("Dix lieux traversés","Onze lieux traversés")
r('"temple":[[7130,670,6970]]}','"temple":[[7130,670,6970]],"pains":[[8250,1000,8150]]}')
r("temple:'face_'};","temple:'face_',pains:'affame_'};")
r("jericho:{f:[['bandpass',460","pains:{f:[['bandpass',620,.6,.06,.1],['lowpass',420,.5,.05,.12]],e:[['oiseau',3,8],['cigale',9,18]]},jericho:{f:[['bandpass',460")
r(" vallee:[['Pâturage'"," pains:[['Manne','La nourriture que Dieu envoyait chaque matin au peuple, dans le désert.','manne'],['Rassasier','Donner à manger jusqu’à ce que l’on n’ait plus faim.','rassasies?|rassasier'],['Altérée','Ici : qui a très soif.','altérée']],\n vallee:[['Pâturage'")
r("const FICHES={","const FICHES={\n'Manne':['Après la sortie d’Égypte, le peuple a marché longtemps dans le désert. Chaque matin, il ramassait au sol une nourriture fine et blanche, au goût de miel. On ne pouvait pas la garder pour le lendemain : elle se gâtait.','En hébreu, « mân hou ? » veut dire : qu’est-ce que c’est ? C’est la question que le peuple a posée en la voyant.','Jésus en parle dans l’Évangile de Jean, juste après avoir partagé les pains (Jean 6.31).',['Psaume']],\n'Rassasier':['Quand on est rassasié, on a mangé assez, et on n’a plus faim. Dans les psaumes, Dieu rassasie le corps, mais aussi le cœur.','De la même famille que « satiété » : le fait d’avoir assez.','Le psaume 107 dit que Dieu comble de biens « l’âme affamée ».',['Psaume']],")
r("Marc 10.51, à Jéricho'],","Marc 10.51, à Jéricho'],")
i=s.index("'Luc 24.44']];");s=s[:i]+"'Luc 24.44'],['Cinq pains, et tout le monde a mangé.','ΕΓΩ ΕΙΜΙ Ο ΑΡΤΟΣ ΤΗΣ ΖΩΗΣ','Je suis le pain de vie.','Jean 6.35']];"+s[i+len("'Luc 24.44']];"):]
r("'Demeurez en moi, et je demeurerai en vous.','Jean 15.4','c']]];","'Demeurez en moi, et je demeurerai en vous.','Jean 15.4','c']],\n [['J’ai encore faim, au fond de moi.','Celui qui vient à moi n’aura jamais faim, et celui qui croit en moi n’aura jamais soif.','Jean 6.35','l'],['Je n’avais presque rien à donner.','Donnez, et il vous sera donné.','Luc 6.38','c'],['Et ceux qui ont faim aujourd’hui ?','J’ai eu faim, et vous m’avez donné à manger.','Matthieu 25.35','e']]];")
r("[1060,268],[1092,430]]","[1060,268],[1092,430],[690,330]]")
r("[[.06,.86],[.94,.86]]]];","[[.06,.86],[.94,.86]]],[[[.08,.5],[.2,.9],[.8,.9],[.92,.5],[.08,.5]],[[.2,.5],[.3,.26],[.48,.5],[.6,.2],[.78,.5]]]];")
# dans le film, le pain vient après Béthesda, et la parole sur les psaumes reste la dernière
r("for(let n=1;n<=N;n++){const r=REVES[n],b={d:'reve',f:+Math.min(1,.3+n*.7/N).toFixed(2),vus:Array.from({length:n},(_,i)=>i+1)};","const OR=[1,2,3,4,9,5,6,7,8];for(let k=1;k<=N;k++){const n=OR[k-1],r=REVES[n],b={d:'reve',f:+Math.min(1,.3+k*.7/N).toFixed(2),vus:OR.slice(0,k)};")
r("autant que les cantiques des degrés : les psaumes 120 à 134.\"\n]","autant que les cantiques des degrés : les psaumes 120 à 134.\",\n \"Au bord du lac de Galilée, à Tabgha, une mosaïque vieille de mille cinq cents ans montre deux poissons autour d’un panier de pains. On n’y compte que quatre pains : à toi d’imaginer où est le cinquième.\"\n]")
r(" 10:['jerusalem',"," 11:['jesus','Au bord du lac de Galilée, une très vieille mosaïque montre un panier de pains entre deux poissons. Elle rappelle le jour où Jésus a nourri une foule entière.'],\n 10:['jerusalem',")
# la scène filmée
r(" if(nom==='route'){",""" if(nom==='pains'){o.sansSac=1;fond('#2f7fb8','#9fd8d0','#ffd98a','#ffc070');halo(300,300,480,'#fff3c0',.9);c.fillStyle='#fff6d0';c.beginPath();c.arc(300,300,54,0,7);c.fill();nuee(c,980,130,300,'#f0a890','#fff0d0');nuee(c,120,120,200,'#e89a90','#ffe6c8');crete(c,400,34,'#8a8fb0',1,0);
   c.fillStyle='#4fa8bc';c.fillRect(0,440,W,120);for(let i=0;i<60;i++){c.fillStyle='#ffffff55';c.fillRect(r()*W,446+r()*100,20+r()*60,2.5)}for(const[x,y]of[[520,470],[760,500],[1130,462]]){c.fillStyle='#7a4a34';c.beginPath();c.moveTo(x-34,y);c.quadraticCurveTo(x,y+22,x+34,y);c.fill();c.fillStyle='#fff4dc';c.beginPath();c.moveTo(x,y-3);c.lineTo(x,y-56);c.quadraticCurveTo(x+36,y-26,x+28,y-4);c.fill()}
   crete(c,560,26,'#4f8f44',1.2,2);for(let i=0;i<70;i++){const x=r()*W,y=590+r()*46,k=['#c8604a','#4f8a8a','#e0a040','#7a5f9a','#f0d8a0'][(r()*5)|0];c.fillStyle=k;c.beginPath();c.ellipse(x,y,11,13,0,0,7);c.fill();c.fillStyle=['#8a5535','#d9a078','#b87a4e'][(r()*3)|0];c.beginPath();c.arc(x,y-17,7,0,7);c.fill()}crete(c,640,16,'#6fb04a',1.4,3);for(let i=0;i<260;i++){const x=r()*W,y=650+r()*70;c.strokeStyle=['#8fcf52','#4f9a3a','#cdea6a'][(r()*3)|0];c.lineWidth=2.5;c.beginPath();c.moveTo(x,y+12);c.quadraticCurveTo(x+3,y,x+8,y-9);c.stroke()}
   perso('jesus',FAMILLE.jesus,860,694,450,-.6,{b1:.7,b2:.6,c1:.7,c2:.6});perso('enfant',ENFANT,610,700,320,.7,{b1:.9,b2:.8,c1:.7,c2:.7});perso('toi',TENUE,360,702,380,.75);
   devant=couche(X=>{X.fillStyle='#9a6230';X.beginPath();X.moveTo(640,610);X.lineTo(734,610);X.lineTo(720,662);X.lineTo(654,662);X.fill();X.strokeStyle='#e0b066';X.lineWidth=5;for(const y of[616,632,648]){X.beginPath();X.moveTo(644,y);X.lineTo(730,y);X.stroke()}for(const[x,y]of[[660,604],[688,600],[714,605],[674,590],[702,590]]){X.fillStyle='#e09a48';X.beginPath();X.ellipse(x,y,18,11,0,0,7);X.fill();X.strokeStyle='#f8dca0';X.lineWidth=2.5;X.beginPath();X.moveTo(x-6,y-5);X.lineTo(x-2,y+2);X.moveTo(x+2,y-6);X.lineTo(x+6,y+1);X.stroke()}})}
 if(nom==='route'){""")
