# ticket 48 (suite, remplace la demande 72) : une courte vibration quand on gagne
# Le réglage « Vibrations : Oui/Non » et les motifs existent déjà (ed144, localStorage.vibre) :
# on greffe dessus, sans second réglage, sans observation des compteurs, sans double vibration
# (vibre.va garde déjà 350 ms entre deux vibrations, sauf l'alarme).
# Gain : une étoile vraiment nouvelle (tresor.plus, qui refuse les doublons avant de compter)
# ou un pain regagné (soigne, seulement si le cœur remonte pour de vrai). Motif doux : 20 ms.
r("pouvoir:[30,60,90]}","pouvoir:[30,60,90],gain:[20]}")
r("const doux=k==='juste'||k==='sceau';","const doux=k==='juste'||k==='sceau'||k==='gain';")
r("this.n++;jeuPts.gagne();try{localStorage.etoiles=this.n}catch{}",
  "this.n++;jeuPts.gagne();vibre.va('gain');try{localStorage.etoiles=this.n}catch{}")
r(" soigne(){if(this.coeur<3){this.coeur++;coeurs(this.coeur)}}",
  " soigne(){if(this.coeur<3){this.coeur++;coeurs(this.coeur);vibre.va('gain')}}")
