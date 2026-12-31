# Ticket 224 : attaque baissée, geste propre et lisible (bras tendu vers le sol, autre bras en appui).
r("if(t<this.geste){w.b1=1.650;w.c1=.05}","if(t<this.geste){if(sc.bas||bas_>.35){const k=Math.max(0,Math.min(1,(230-(this.geste-t))/230)),p=Math.sin(k*Math.PI);w.b1=.5+.42*p;w.c1=1.02-.92*p;w.b2=-.45;w.c2=1.18;w.tw=.18*p}else{w.b1=1.650;w.c1=.05}}")
