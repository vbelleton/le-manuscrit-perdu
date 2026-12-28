# ticket 106 : un verset lancé ne s'arrête pas.
# Protégés : les versets (objets avec ref) et les lectures prio.
# 1) une phrase « vite » attend la fin au lieu de couper un protégé en cours
r("lit(l,{suivi,vite,leger,prio,qui,nu=1}={}){if(!vite)for(const x of l)if(x?.ref)psautier.gagne(x.ref);if(muet||!this.vol)return;if(vite)this.coupe();",
  "lit(l,{suivi,vite,leger,prio,qui,nu=1}={}){if(!vite)for(const x of l)if(x?.ref)psautier.gagne(x.ref);if(muet||!this.vol)return;if(vite&&!(this.e&&(this.e.x?.ref||this.e.prio)))this.coupe();")
# 2) un protégé en file n'expire pas et n'est pas refusé parce qu'une phrase attend
r("const file=!suivi&&!vite&&!prio&&$('pan').hidden&&$('intro').hidden;",
  "const file=!suivi&&!vite&&!prio&&!l.some(x=>x?.ref)&&$('pan').hidden&&$('intro').hidden;")
r("a.push({t,x,suivi,qui,leger,exp:file&&this.on?performance.now()+5000:leger?performance.now()+6000:Infinity})",
  "a.push({t,x,suivi,qui,leger,prio,exp:(x?.ref||prio)?Infinity:file&&this.on?performance.now()+5000:leger?performance.now()+6000:Infinity})")
# 3) fermer un panneau ne coupe pas un protégé en cours ou en file
r("if(voix.pan){voix.pan=0;voix.coupe()}",
  "if(voix.pan){voix.pan=0;if(!(voix.e&&(voix.e.x?.ref||voix.e.prio))&&!voix.q.some(e=>e.x?.ref||e.prio))voix.coupe()}")
