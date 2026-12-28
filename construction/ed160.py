# Mer refermée sans trou (demande de Jonathan, capture du 28/12) :
# le front de refermeture remontait l'eau de devant avec une transition
# étalée sur 70 px (smoothstep(r-60., r+10., p.x)), ce qui laissait
# une bande partiellement creusée derrière le front alors que la mer
# était censée s'être refermée. Transition resserrée : l'eau est
# complètement revenue derrière le front. Sol et collisions inchangés,
# le héros n'est pas piégé.
r("if(r>1.)k*=smoothstep(r-60.,r+10.,p.x);",
  "if(r>1.)k*=smoothstep(r-12.,r+4.,p.x);")
