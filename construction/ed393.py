# (ancien ed333 de la PR 288, numéro déjà pris)
# Difficultés : Facile vraiment facile partout, Normal inchangé (référence),
# Difficile vraiment difficile partout — pas seulement les mots.
# Un choix manuel Animaux / Nombre d'animaux reste respecté : la difficulté
# ne fixe que les valeurs par défaut quand aucun choix manuel n'est enregistré.
# Lance du géant : 1 cœur comme tout le reste, bouclier efficace (avant : 2 cœurs,
# le premier partait même bouclier levé).
def r(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:100])
    s=s.replace(a,b)
# le réglage ne concerne plus seulement les mots
r("d.append(el('span','Difficulté des mots'))",
  "d.append(el('span','Difficulté'))")
# animaux : Facile = Calmes + Peu, Difficile = Vifs, par défaut seulement
r("get f(){return this.force||(difficulte.k==='facile'?'calme':'normal')},get n(){return this.nombre||'normal'}",
  "get f(){return this.force||(difficulte.k==='facile'?'calme':difficulte.k==='difficile'?'vif':'normal')},get n(){return this.nombre||(difficulte.k==='facile'?'peu':'normal')}")
# désert : rebords plus étroits en Difficile (Facile 70/60, Normal 50/45, Difficile 40/36)
r("(difficulte.k==='facile'?DF:[[3190,690],[3380,660],[3570,640],[4009,650,.9],[4207,650,.9]])",
  "(difficulte.k==='facile'?DF:difficulte.k==='difficile'?[[3200,690,.8],[3393,660,.8],[3586,640,.8],[4019,650,.72],[4217,650,.72]]:[[3190,690],[3380,660],[3570,640],[4009,650,.9],[4207,650,.9]])")
# mer : eau plus rapide en Difficile (Facile 135/250, Normal 175/310, Difficile 205/360)
r("difficulte.k==='facile'?d>430?250:135:d>430?310:175",
  "difficulte.k==='facile'?d>430?250:135:difficulte.k==='difficile'?d>430?360:205:d>430?310:175")
# grotte : aspics et ombres plus lents en Facile, plus rapides en Difficile
r("o.body.setVelocityX(o.body.enable?o.s*(o.aspic?62:75):0)",
  "o.body.setVelocityX(o.body.enable?o.s*(o.aspic?62:75)*(difficulte.k==='facile'?.75:difficulte.k==='difficile'?1.25:1):0)")
# grotte : flèches moins fréquentes et plus lentes en Facile, l'inverse en Difficile
r("this.time.addEvent({delay:1500,loop:true,callback:()=>{if(this.busy||h.x<4040",
  "this.time.addEvent({delay:difficulte.k==='facile'?2100:difficulte.k==='difficile'?1150:1500,loop:true,callback:()=>{if(this.busy||h.x<4040")
r("f.body.setAllowGravity(false).setVelocityX(-330)",
  "f.body.setAllowGravity(false).setVelocityX(difficulte.k==='facile'?-260:difficulte.k==='difficile'?-400:-330)")
# Temple : pièces moins fréquentes et plus lentes en Facile, l'inverse en Difficile
r("o.av=2900;const p=this.pieces.create(o.x-50,980,'piece').setDepth(9);p.body.setCircle(17,3,3);p.body.setVelocityX(-150);",
  "o.av=difficulte.k==='facile'?3800:difficulte.k==='difficile'?2200:2900;const p=this.pieces.create(o.x-50,980,'piece').setDepth(9);p.body.setCircle(17,3,3);p.body.setVelocityX(difficulte.k==='facile'?-115:difficulte.k==='difficile'?-185:-150);")
# vallée : lance du géant, vitesse selon la difficulté
r("l.body.setSize(70,10);l.body.setVelocityX(-470);",
  "l.body.setSize(70,10);l.body.setVelocityX(difficulte.k==='facile'?-390:difficulte.k==='difficile'?-540:-470);")
# vallée : la lance enlève 1 cœur comme tout le reste (blesse gère bouclier et invincibilité)
r("if(!souffle.on&&this.time.now>=this.invu&&this.coeur>1){this.coeur--;this.eclat(this.h.x,this.h.y,0xff6b4a,20)}this.blesse(x)",
  "this.eclat(this.h.x,this.h.y,0xff6b4a,20);this.blesse(x)")
# réglages : les boutons « Animaux » et « Nombre d'animaux » suivent la difficulté choisie
# tant que le joueur n'a rien choisi lui-même (avant, ils restaient sur l'ancienne valeur)
r("document.querySelectorAll('[data-diff]').forEach(x=>x.setAttribute('aria-pressed',x.dataset.diff===k));b.blur()",
  "document.querySelectorAll('[data-diff]').forEach(x=>x.setAttribute('aria-pressed',x.dataset.diff===k));for(const[c,v]of[['force',betes.f],['nombre',betes.n]])document.querySelectorAll('[data-'+c+']').forEach(x=>x.setAttribute('aria-pressed',x.dataset[c]===v));b.blur()")
# bouclier levé au-delà de x = 4070 hors de la grotte : this.decouvre n'existe que dans la grotte,
# l'erreur arrêtait tout le niveau tant que le bouclier restait levé (vu face au géant)
r("if(this.garde&&h.x>4070)this.decouvre('bouclier')","if(this.garde&&h.x>4070)this.decouvre?.('bouclier')")
