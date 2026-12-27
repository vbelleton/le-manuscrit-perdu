# latence en haute qualité : mêmes images, moins de travail par image (demande de fusion 16)
# 1) plafond de pixels : en haute définition, un grand écran pouvait dépasser 8 millions de pixels à dessiner
#    (ratio 2,5 sans tenir compte de la taille). On garde la finesse, on plafonne la surface totale.
r("ratio(){const d=devicePixelRatio||1;return{haute:Math.max(1.5,Math.min(d,2.5)),moyenne:1,basse:.6}[this.k]||Math.min(d,1.75)}",
  "ratio(){const d=devicePixelRatio||1,r={haute:Math.max(1.5,Math.min(d,2.5)),moyenne:1,basse:.6}[this.k]||Math.min(d,1.75),px=(innerWidth||1280)*(innerHeight||720);return Math.max(.6,Math.min(r,Math.sqrt(4500000/px)))}")
# 2) lie() balayait tous les objets de la scène à chaque image : on ne le refait que si la liste a changé
#    (un objet nouveau est donc lié dès l'image suivante), ou toutes les 400 ms par sécurité.
r("if(cur!==s)batit(s);lie(s);",
  "if(cur!==s){batit(s);s._pr=s._lieN=0;if(!s._lieA){s._lieA=1;s.events.on('addedtoscene',()=>s._lieN=0)}}if(s.children.list.length!==s._lieN||t-(s._lieT||0)>400){s._lieN=s.children.list.length;s._lieT=t;lie(s)}")
# 3) les objets liés loin hors champ n'ont pas besoin d'être mis à jour à chaque image
r("m.g.visible=o.visible&&o.alpha>.05;",
  "m.g.visible=o.visible&&o.alpha>.05&&!(typeof o.x==='number'&&Math.abs(o.x-cx)>W*.75+400+(o.displayWidth||0));")
# 4) les trois lampes les plus proches étaient filtrées et triées à chaque image (allocations) :
#    on ne recalcule que si le héros a bougé de 120 px ou après 300 ms.
r("const pr=lampes.filter(l=>l.fixe||l.on).sort((a,b)=>Math.abs(a.x-s.h.x)-Math.abs(b.x-s.h.x));",
  "if(!s._pr||Math.abs(s.h.x-s._prX)>120||t-s._prT>300){s._pr=lampes.filter(l=>l.fixe||l.on).sort((a,b)=>Math.abs(a.x-s.h.x)-Math.abs(b.x-s.h.x));s._prX=s.h.x;s._prT=t}const pr=s._pr;")
# 5) garde-fou haute qualité : si la latence dure vraiment (images > 30 ms en continu),
#    on descend le ratio par paliers plutôt que de garder un jeu qui rame ; les ombres restent.
r("if(lent>90&&ratio>1&&defk==='auto'){ratio=1;lent=0;larg=0}",
  "if(lent>90&&ratio>1&&defk==='auto'){ratio=1;lent=0;larg=0}else if(lent>180&&ratio>1.75){ratio=Math.max(1.75,ratio-.5);lent=0;larg=0}")
