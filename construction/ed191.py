# demande 107 (ticket 106) : un verset ou une prière lancés vont jusqu'au bout.
# Un bouton touché par le joueur (écouter un autre verset, menu, recommencer) garde le droit de couper.
r(" attend(){if(this.e)this.q.unshift(this.e);",
  " utile_(e=this.e){return!!e&&!!(e.x?.ref||e.prio)},\n // coupe tout, sauf ce qui est utile : la phrase utile en cours finit, celles qui attendent restent\n laisse_(){this.q=this.q.filter(e=>this.utile_(e));if(this.utile_())return;const q=this.q;this.coupe();this.q=q;this.tourne()},\n attend(){if(this.e)this.q.unshift(this.e);")
r("if(vite)this.coupe();if(","if(vite){if($('pan').hidden&&$('intro').hidden)this.laisse_();else this.coupe()}if(")
r("const file=!suivi&&!vite&&!prio&&$('pan').hidden","const file=!suivi&&!vite&&!prio&&!l.some(x=>x?.ref)&&$('pan').hidden")
r("a.push({t,x,suivi,qui,leger,vite,exp:","a.push({t,x,suivi,qui,leger,vite,prio,exp:")
r("if(voix.pan){voix.pan=0;voix.coupe()}","if(voix.pan){voix.pan=0;voix.laisse_()}")
# la prière en langues attend la fin du verset ; deux prières ne s'empilent pas
r("this.n++;voix.attend();voix.fin=-1e9;voix.lit([k],{prio:1,qui:q});",
  "this.n++;if(!voix.utile_())voix.attend();voix.fin=-1e9;if(![voix.e,...voix.q].some(e=>/^priere/.test(e?.qui)))voix.lit([k],{prio:1,qui:q});")
# Goliath parle après le verset, au lieu de le couper
r("voix.coupe();ligne.vide();dit('« Suis-je un chien","voix.laisse_();ligne.vide();dit('« Suis-je un chien")
r("if(ligne.vu?.qui==='geant'){voix.coupe();ligne.vide()}","if(ligne.vu?.qui==='geant'){voix.laisse_();ligne.vide()}")
