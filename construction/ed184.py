# ticket 92 : en fin de niveau, ne proposer de retourner chercher une étoile
# que si le retour est réellement possible (retour de l’équipe : proposer le
# retour n'est pas logique s'il y a un obstacle qui empêche de retourner
# en arrière).
#
# Avant : confirme_() (ed151/ed162) proposait toujours « Non, je cherche
# encore », même après une chute, une mer refermée ou une montée impossible
# à refaire en sens inverse.
#
# Ici, retourEtoile_() cherche un chemin de retour sur les sols connus de
# la scène (this.sols : [x, haut, largeur], plateformes comprises, plus les
# barques/nuées mobiles quand la scène en a) : de sol en sol, montée au
# plus celle d'un saut (132 px, 275 avec le double saut ; saut -640 et
# double -700 sous gravité 1500, donc un peu en dessous du maximum) et
# trou au plus la portée d'un saut (215 px, 340 en double, un peu plus en
# tombant). Une étoile manquante est « retrouvable » si un sol atteint la
# met à portée de ramassage. Une porte encore fermée entre le héros et
# l'étoile, ou l'eau déjà refermée derrière (this.referme, la mer), bloque.
#
# C'est volontairement prudent : ce qui n'est pas dans les sols (colonne
# d'air ou d'eau, élan de la sphère) n'est pas modélisé, donc en cas de
# doute on ne promet pas un retour. Le panneau dit alors que le retour
# n'est plus ouvert d'ici et que l'étoile se cherchera en rejouant le
# niveau, avec le seul bouton « Oui, je continue ».
r("class Base extends Phaser.Scene{", """const retourEtoile_=({sols=[],etoiles=[],hero,double:db=0,portes=[],referme=0,mobiles=[]}={})=>{
 const manque=(etoiles||[]).filter(e=>e&&!e.pris);if(!manque.length||!hero||!(sols||[]).length)return false;
 const montee=db?275:132,portee=db?340:215;
 const noeuds=sols.filter(s=>s&&s[2]>0&&s[1]>-200).map(([x,y,w])=>({a:x,b:x+w,y}));
 for(const m of mobiles||[])if(m&&m.x0!=null)noeuds.push({a:m.x0-(m.l||150)/2,b:m.x0+(m.l||150)/2,y:m.y0});
 const passe=(u,v)=>{const trou=Math.max(0,Math.max(u.a,v.a)-Math.min(u.b,v.b));return u.y-v.y<=montee&&trou<=portee+Math.min(140,Math.max(0,v.y-u.y)/4)};
 const vu=new Set(),file=[{a:hero.x-15,b:hero.x+15,y:hero.pieds??hero.y+38}];
 while(file.length){const u=file.shift();
  for(const e of manque){
   if(referme&&e.x<=referme)continue;
   if((portes||[]).some(p=>p&&!p.o&&Math.min(hero.x,e.x)<p.x&&p.x<Math.max(hero.x,e.x)&&Math.abs(p.y+180-(hero.y+38))<300))continue;
   if(e.x>=u.a-175&&e.x<=u.b+175&&e.y<=u.y+12&&e.y>=u.y-montee-86)return true}
  for(const v of noeuds)if(!vu.has(v)&&passe(u,v)){vu.add(v);file.push(v)}}
 return false};
class Base extends Phaser.Scene{""")
r(" confirme_(suite,reste){if(!this.manqueN_()||this.etoilesOK)return suite();panneau(c=>{tete(c,'Tu pars déjà ?');c.append(el('p',this.manqueT_()+' Es-tu '+(elle_()?'sûre':'sûr')+' de vouloir '+(this.scene.key==='temple'?'terminer le voyage':'passer au niveau suivant')+' ?'));const d=el('div',null,'choix'),o=el('button','Oui, je continue','go'),n=el('button','Non, je cherche encore');o.id='partir';n.id='rester';o.onclick=()=>fermer(suite);n.onclick=()=>fermer(reste);d.append(o,n);c.append(d)})}",
  " confirme_(suite,reste){const n_=this.manqueN_();if(!n_||this.etoilesOK)return suite();"
  "const retour=retourEtoile_({sols:this.sols,etoiles:this.et,hero:{x:this.h.x,y:this.h.y,pieds:this.h.body?.bottom},double:this.p?.double,portes:[this.d1,this.d2,this.d3,this.d4,this.po,this.mur].filter(p=>p&&typeof p.x==='number'),referme:this.referme||0,mobiles:[...(this.barques||[]),...(this.nues||[])]});"
  "panneau(c=>{tete(c,retour?'Tu pars déjà ?':n_>1?'Des étoiles restent derrière':'Une étoile reste derrière');"
  "c.append(el('p',this.manqueT_()+(retour?' Es-tu '+(elle_()?'sûre':'sûr')+' de vouloir '+(this.scene.key==='temple'?'terminer le voyage':'passer au niveau suivant')+' ?':' On ne peut plus revenir en arrière d’ici : tu pourras '+(n_>1?'les':'la')+' chercher en rejouant ce niveau.')));"
  "const d=el('div',null,'choix'),o=el('button','Oui, je continue','go');o.id='partir';o.onclick=()=>fermer(suite);d.append(o);"
  "if(retour){const n=el('button','Non, je cherche encore');n.id='rester';n.onclick=()=>fermer(reste);d.append(n)}c.append(d)})}")
