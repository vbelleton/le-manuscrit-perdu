# ticket 205 : le clic valide le mot tout de suite. À faible fps, la marche
# automatique peut sauter à côté. La zone suit le parchemin affiché.
# Consignes souris seulement ; la voix garde la phrase enregistrée.
def r(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:100])
    s=s.replace(a,b)
r("g.b=l.map(([m,x,y=850])=>{const b=this.parchemin(x,y,m);b.g=g;",
  """g.frappe_=b=>{const t=this.time.now,m=b.m,x=b.x,y=b.y;if(!g.ouvert||b.fait||g.attend>t||fini())return 0;b.bouge();g.mq?.destroy();
    if(m===ordre[g.n]){vibre.va('juste');g.n++;b.fait=1;this.eclat(x,y-20,0xffe2a6,12);S.oui();souffle.mot_(!g.err);g.t=g.T;this.gain(x,y-46,25);ok(g.n);if(fini()){for(const q of g.b)if(!q.fait)enroule(q);S.gros();jeuPts.plus(100);this.epreuve(g.err,x,y-60);this.soigne();fin()}}
    else{S.non();g.err=1;jeuPts.err++;b.teinte(0xffa08a);b.tremble();g.attend=b.attend=t+900;this.time.delayedCall(700,()=>{if(b.fait||!b.active)return;b.teinte()});faux?.()}
    return 1};
  g.b=l.map(([m,x,y=850])=>{const b=this.parchemin(x,y,m);b.g=g;""")
r("""    b.bouge();if(b.fait||g.attend>t)return;g.mq?.destroy();
    if(m===ordre[g.n]){vibre.va('juste');g.n++;b.fait=1;this.eclat(x,y-20,0xffe2a6,12);S.oui();souffle.mot_(!g.err);g.t=g.T;this.gain(x,y-46,25);ok(g.n);if(fini()){for(const q of g.b)if(!q.fait)enroule(q);S.gros();jeuPts.plus(100);this.epreuve(g.err,x,y-60);this.soigne();fin()}}
    else{S.non();g.err=1;jeuPts.err++;b.teinte(0xffa08a);b.tremble();g.attend=b.attend=t+900;this.time.delayedCall(700,()=>{if(b.fait||!b.active)return;b.teinte()});faux?.()}});return b});""",
  "    g.frappe_(b)});return b});")
r("""touche_(px,py){if(this.busy||this.ko>this.time.now)return 0;const C=this.game.canvas,R=C.getBoundingClientRect(),q=this.cameras.main.getWorldPoint((px-R.left)*C.width/R.width,(py-R.top)*C.height/R.height),h=this.h;
  for(const g of this.groupes_||[]){if(!g.b||g.fini_())continue;for(const b of g.b){if(!b.active||b.fait||Math.abs(q.x-b.x)>78||Math.abs(q.y-b.y)>58)continue;const bas=h.body.bottom-b.y;if(bas<50||bas>250||Math.abs(h.x-b.x)>620)continue;
   this.vers_={x:g.ouvert?b.x:g.x,b:g.ouvert?b:0,g,t:this.time.now};son(660,.08,'triangle',.08,1.2);b.tremble();return 1}}
  return 0}""",
  """touche_(px,py){if(this.busy||this.ko>this.time.now)return 0;const C=this.game.canvas,R=C.getBoundingClientRect(),q=this.cameras.main.getWorldPoint((px-R.left)*C.width/R.width,(py-R.top)*C.height/R.height);
  for(const g of this.groupes_||[]){if(!g.b||g.fini_())continue;for(const b of g.b){if(!b.active||b.fait)continue;const r=b.co.getBounds();if(q.x<r.x-10||q.x>r.right+10||q.y<r.y-10||q.y>r.bottom+10)continue;
   if(g.ouvert){g.frappe_(b);return 1}
   this.vers_={x:g.x,b:0,g,t:this.time.now};son(660,.08,'triangle',.08,1.2);b.tremble();return 1}}
  return 0}""")
r("parole(i,t,quand,dure,muette){this.time.delayedCall(quand,()=>ligne.ajoute({t,ms:dure,qui:muette?null:i,de:()=>this.classe.find(e=>e.n===VOIX_[i]),montre:()=>{this.qui=this.classe.find(e=>e.n===VOIX_[i]);this.texte.setText(insec(t)).setVisible(true)}",
  "parole(i,t,quand,dure,muette,vu){this.time.delayedCall(quand,()=>ligne.ajoute({t,ms:dure,qui:muette?null:i,de:()=>this.classe.find(e=>e.n===VOIX_[i]),montre:()=>{this.qui=this.classe.find(e=>e.n===VOIX_[i]);this.texte.setText(insec(vu||t)).setVisible(true)}")
r("this.parole(4,'Ma banderole a perdu un mot… Il est dans un de ces parchemins. Cogne-le par-dessous !',0,7000)",
  "this.parole(4,'Ma banderole a perdu un mot… Il est dans un de ces parchemins. Cogne-le par-dessous !',0,7000,0,matchMedia('(pointer:fine)').matches&&!manette.active()?'Ma banderole a perdu un mot. Clique le bon mot, ou saute dessous.':0)")
r("dit('Dans quelle langue était-ce écrit ?',4500);",
  "dit(matchMedia('(pointer:fine)').matches&&!manette.active()?'Clique la bonne langue, ou saute dessous.':'Dans quelle langue était-ce écrit ?',4500);")
r("dit('La lampe reste éteinte… Les trois parchemins attendent une réponse.',4500)",
  "dit(matchMedia('(pointer:fine)').matches&&!manette.active()?'La lampe reste éteinte. Clique le bon mot, ou saute dessous.':'La lampe reste éteinte… Les trois parchemins attendent une réponse.',4500)")
r("this.parole(4,'Presque ! Par où entre-t-on dans une ville ?',0,3500)",
  "this.parole(4,'Presque ! Par où entre-t-on dans une ville ?',0,3500,0,matchMedia('(pointer:fine)').matches&&!manette.active()?'Presque ! Clique le bon mot, ou saute dessous.':0)")
r("'Ces parchemins attendent les mots du verset, par-dessous et dans l’ordre.'",
  "matchMedia('(pointer:fine)').matches&&!manette.active()?'Clique les mots dans l’ordre, ou saute dessous.':'Ces parchemins attendent les mots du verset, par-dessous et dans l’ordre.'")
