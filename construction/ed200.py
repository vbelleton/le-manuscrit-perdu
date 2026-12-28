# ticket 130 : « Croix haut » pour parler affichée trop tôt, et mal à côté de la lampe.
# Trop tôt : au départ de Jérusalem, héros en x=150, camarade n°2 en x=236 (86 px),
# groupe pas encore parti (va_=0) : le rayon de 105 affichait l'invite dès l'apparition.
# À la lampe (x=4800, camarades arrêtés en 4760 et 4848) : les égalités exactes
# (!e.va_ et velocity.y===0) faisaient disparaître/clignoter l'invite pendant
# l'arrivée en ralentissant ou un petit retombé du héros.
# Correctif : rayon 70 px, camarade presque arrêté, héros presque au sol.
# Le rayon des groupes assis de la colline (150) et la priorité des voix ne changent pas.
r("let c=null,m=105;if(!s.busy&&!ligne.vu&&!ligne.q.length&&!voix.on&&h.body.velocity.y===0){for(const e of s.classe||[]){const d=Math.abs(e.x-h.x);if(BAVARDS[e.n]&&!e.va_&&!e.vol&&e.visible&&d<m&&Math.abs(e.pied-h.y)<90){m=d;c=e}}",
  "let c=null,m=70;if(!s.busy&&!ligne.vu&&!ligne.q.length&&!voix.on&&Math.abs(h.body.velocity.y)<40){for(const e of s.classe||[]){const d=Math.abs(e.x-h.x);if(BAVARDS[e.n]&&(e.va_||0)<.05&&!e.vol&&e.visible&&d<m&&Math.abs(e.pied-h.y)<90){m=d;c=e}}")
