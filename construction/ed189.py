# ticket 101 : « bravo » se dit quand le héros est arrivé au sol, pas en l'air.
# La félicitation d'épreuve (affichage + voix, gel du jeu) attend l'atterrissage
# via la file atterrit_() du ticket 27 ; points et étoiles restent immédiats.
r("epreuve(rate,x,y){jeuPts.ep++;if(rate)return bravo();jeuPts.pc++;jeuPts.plus(100);bravo('Du premier coup !');",
  "epreuve(rate,x,y){jeuPts.ep++;const fete=t=>this.atterrit_?this.atterrit_(()=>bravo(t)):bravo(t);if(rate)return fete();jeuPts.pc++;jeuPts.plus(100);fete('Du premier coup !');")
