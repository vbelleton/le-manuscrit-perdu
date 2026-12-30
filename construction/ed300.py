# 2.35.1 : retours du 30/12 (demandes 191, 193, 194, 196)
# 196 : une félicitation restée en attente ne sort plus après « Non, je cherche encore »
r("n.onclick=()=>{this.cherche_=la_;","n.onclick=()=>{if(this.attend_){this.attend_.length=0;voix.tient=0}this.cherche_=la_;")
# 193 : la bulle entoure tout le héros, tête comprise ; une flèche ou une boule à hauteur de tête touche vraiment
r("this.bulle.setVisible(this.garde).setPosition(h.x,h.y+4);","this.bulle.setVisible(this.garde).setPosition(h.x,h.y-9).setScale(1.2);\n   for(const G of[this.fleches,this.orbes])if(G&&!this.busy)for(const f of[...G.getChildren()])if(f.active&&!this.bas&&Math.abs(f.x-h.x)<30&&f.y<=h.y-30&&f.y>h.y-58){const X=f.x;f.destroy();this.pare()||this.blesse(X)}")
# 191 : une inscription commencée se transforme jusqu'au bout, même si le héros s'arrête
r("if(f>E.p)E.p=f;","if(f>.12)E.p=1;else if(f>E.p)E.p=f;")
r("if(h.x>ZJ(3290))this.dechiffre(Math.min(1,(h.x-ZJ(3290))/290));","if(h.x>ZJ(3290)||this.vuMur>0)this.dechiffre(Math.min(1,Math.max(0,this.vuMur)+Math.min(dt,50)/1700));")
# 194 : la classe marche devant les étals et les poteaux des auvents, plus au travers
r("file:{2:-46,0:-20,3:-46,1:-20,4:-24}[i]","file:{2:-32,0:-16,3:-32,1:-16,4:-20}[i]")
r("E.etal(x,1000,-62),E.auvent(x,846,-84,","E.etal(x,1000,-78),E.auvent(x,846,-100,")
r("E.etal(ZJ(585),1000,-62);E.auvent(ZJ(585),846,-84,","E.etal(ZJ(585),1000,-78);E.auvent(ZJ(585),846,-100,")
# 116 : « est » sans majuscule au milieu de la phrase (Psaume 118.22)
r("qui bâtissaient\\nEst devenue","qui bâtissaient\\nest devenue")
