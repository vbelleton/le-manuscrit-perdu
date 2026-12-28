# demande 102 (ticket 100) : le rouleau scellé ne se rouvre pas en boucle.
# Une fois refermé, il faut s'en éloigner puis revenir pour le revoir.
r("if(Math.abs(h.x-o.bx)<46&&Math.abs(h.y-o.b.y)<80&&!s.busy&&!(o.encore>performance.now()))this.lit(s,o)",
  "if(Math.abs(h.x-o.bx)>110)o.loin=1;if(Math.abs(h.x-o.bx)<46&&Math.abs(h.y-o.b.y)<80&&!s.busy&&o.loin!==0&&!(o.encore>performance.now()))this.lit(s,o)")
r("if(s.busy||!s.auSol_())return;s.stop();o.encore=performance.now()+1e9;",
  "if(s.busy||!s.auSol_())return;o.loin=0;s.stop();o.encore=performance.now()+1e9;")
