# tickets 20, 26 et 42 : sauvegarde, reprise et pouvoirs acquis
# Constat sur main 2.20.1 : l'essentiel était déjà là (ed135 reprise/commencer,
# ed137 sait remis à zéro en rejouant, ed144 bouclier gardé partout). Restait :
# - garde_() écrasait les pouvoirs avec p:{} (Jérusalem, désert, Monde, bilan),
#   lumière et courage n'existaient que dans manuscrit1.p, sans clé propre ;
# - rejouer un ancien niveau depuis « Niveaux » écrasait le point de reprise
#   plus avancé : menu ou rechargement, « Reprendre » revenait en arrière ;
# - Jérusalem ne rendait pas le bouclier acquis, la grotte rejouée sans
#   « charge » ne rendait pas le courage acquis.
# Ici : les pouvoirs ne se perdent plus (union sauvegarde + clés par partie),
# et rejouer ne remplace le point de reprise que si l'on rattrape ou dépasse
# la progression gardée. « Recommencer l'histoire » reste explicite et écrase.

# 42 : garde_() fusionne les pouvoirs au lieu de les écraser, et une relecture
# d'ancien niveau (__rejoue) ne remplace pas un point de reprise plus avancé
r("const garde_=o=>{const{n,et,err,chasse,ca,fa,pc,ep,mal,t0}=jeuPts,g=JSON.stringify({...o,c:Math.max(3,window.partie?.coeur||3),sph:+souffle.v.toFixed(3),n,et,err,chasse,ca,fa,pc,ep,mal,t:Date.now()-t0});copie.partie=g;try{localStorage.manuscrit1=g}catch{}};",
"""const garde_=o=>{const{n,et,err,chasse,ca,fa,pc,ep,mal,t0}=jeuPts;let anc=null;try{anc=JSON.parse(localStorage.manuscrit1||'null')}catch{}
 if(window.__rejoue&&anc?.sc){const a=numero(o.sc||''),b=numero(anc.sc);if(a<b||a===b&&(o.r||0)<(anc.r||0))return;window.__rejoue=0}
 const p={};for(const k of['lumiere','double','bouclier','courage']){let f=0;try{f=localStorage[k]}catch{}if(anc?.p?.[k]||o.p?.[k]||f)p[k]=1}
 const g=JSON.stringify({...o,p,c:Math.max(3,window.partie?.coeur||3),sph:+souffle.v.toFixed(3),n,et,err,chasse,ca,fa,pc,ep,mal,t:Date.now()-t0});copie.partie=g;try{localStorage.manuscrit1=g}catch{}};""")

# 42 : chaque pouvoir acquis a sa clé, rangée par partie comme double/bouclier
r("if(n==='double'||n==='bouclier')try{localStorage[n]=1}catch{}",
  "if(['lumiere','double','bouclier','courage'].includes(n))try{localStorage[n]=1}catch{}")
r("'don','double','bouclier','notes5','vibre'",
  "'don','double','bouclier','lumiere','courage','notes5','vibre'")

# 42 : ouvrir une ancienne sauvegarde en fichier aligne les clés de pouvoirs
# sur le fichier, au lieu de garder ceux de la partie précédente
r("this.partie=JSON.stringify(q);try{localStorage.manuscrit1=this.partie}catch{}return q}",
  "this.partie=JSON.stringify(q);try{localStorage.manuscrit1=this.partie;for(const k of['lumiere','double','bouclier','courage'])if(p[k])localStorage[k]=1;else localStorage.removeItem(k)}catch{}return q}")

# 42 : le bouclier acquis sert aussi en rejouant Jérusalem, bouton compris
r("Object.assign(this,{busy:true,p:{double:doubleAcquis()?1:0},sol:0",
  "Object.assign(this,{busy:true,p:{double:doubleAcquis()?1:0,bouclier:bouclierAcquis()},sol:0")
r("$('pouv').replaceChildren();coeurs(3);$('tb').hidden=$('tl').hidden=true;",
  "$('pouv').replaceChildren();coeurs(3);$('tb').hidden=!this.p.bouclier;$('tl').hidden=true;")

# 42 : la grotte rejouée sans reprise rend le courage déjà acquis
r("this.muette=1;this.pouvoir('lumiere');\n  if(q){",
  "this.muette=1;this.pouvoir('lumiere');try{if((localStorage.courage||JSON.parse(localStorage.manuscrit1||'null')?.p?.courage)&&!q?.p?.courage){this.pouvoir('courage');this.roul.crainte.pris=1;this.roul.crainte.setVisible(false);this.roul.crainte.hal.destroy()}}catch{}\n  if(q){")

# 26 : en rejouant Jérusalem, la salle des langues repart de zéro, explicitement
# (sait l'était déjà par ed137 ; vuMur et lu aussi, au même endroit)
r("Object.assign(this,{tnb:null,debut:0,sait:0,tl:0,",
  "Object.assign(this,{tnb:null,debut:0,sait:0,vuMur:0,lu:0,tl:0,")

# 20 : choisir un niveau déjà atteint, c'est rejouer : on garde d'abord où
# l'on en est, puis garde_() protège ce point de reprise pendant la relecture
r("b.onclick=()=>fermer(()=>{voix.coupe();ligne.vide();$('titre').hidden=true;jeuPts.raz();",
  "b.onclick=()=>fermer(()=>{try{partie.sauve?.()}catch{}try{const g=JSON.parse(localStorage.manuscrit1||'null');window.__rejoue=g?.sc&&numero(g.sc)>=numero(k)?1:0}catch{window.__rejoue=0}voix.coupe();ligne.vide();$('titre').hidden=true;jeuPts.raz();")

# 20 : commencer, reprendre ou ouvrir un fichier sont des choix explicites :
# la protection de relecture ne s'y applique pas
r("const commencer=()=>{commandes_.apprend();",
  "const commencer=()=>{window.__rejoue=0;commandes_.apprend();")
r("$('suite').onclick=()=>{if(!window.partie)return;",
  "$('suite').onclick=()=>{if(!window.partie)return;window.__rejoue=0;")
r("fermer(()=>{$('titre').hidden=true;voix.coupe();ligne.vide();musique.joue();if(q){",
  "fermer(()=>{window.__rejoue=0;$('titre').hidden=true;voix.coupe();ligne.vide();musique.joue();if(q){")

# 20 : finir le jeu en rejouant le dernier niveau n'efface pas le point de
# reprise ; le finir pour de vrai l'efface, et la copie téléchargée suit
r("try{if(!B.suite)localStorage.removeItem('manuscrit1');",
  "try{if(!B.suite&&!window.__rejoue){localStorage.removeItem('manuscrit1');copie.partie=null}")
