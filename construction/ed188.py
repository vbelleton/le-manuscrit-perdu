# ticket 100 : le rouleau scellé devant les démons ne se rouvre pas en boucle.
# Après « Plus tard », il fallait seulement attendre 2,5 s sur place pour le revoir.
# Maintenant : verrou pendant l'ouverture, et réouverture seulement après être
# sorti de la zone du rouleau puis revenu.
r("if(Math.abs(h.x-o.bx)<46&&Math.abs(h.y-o.b.y)<80&&!s.busy&&!(o.encore>performance.now()))this.lit(s,o)",
  "if(Math.abs(h.x-o.bx)>110)o.loin=1;if(Math.abs(h.x-o.bx)<46&&Math.abs(h.y-o.b.y)<80&&!s.busy&&!o.ouvert&&o.loin!==0&&!(o.encore>performance.now()))this.lit(s,o)")
r("if(s.busy||!s.auSol_())return;s.stop();o.encore=performance.now()+1e9;",
  "if(s.busy||o.ouvert||!s.auSol_())return;o.ouvert=1;o.loin=0;s.stop();o.encore=performance.now()+1e9;")
r("n.onclick=()=>fermer(()=>{s.va();this.eclaire(s,o)})",
  "n.onclick=()=>fermer(()=>{o.ouvert=0;s.va();this.eclaire(s,o)})")
r("fermer(()=>{o.encore=performance.now()+2500;s.va()})",
  "fermer(()=>{o.ouvert=0;o.loin=0;o.encore=performance.now()+2500;s.va()})")
