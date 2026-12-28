# ticket 80, retour de Victor : « les réponses aux devinettes doivent être placées
# de manière aléatoire dans l'introduction du jeu ».
# Les deux devinettes de Jérusalem (niveau 1) avaient toujours la bonne réponse
# au même endroit : « portes » au milieu, « hébreu » à droite. À chaque lancement
# du niveau, les trois mots sont maintenant répartis au hasard sur les trois
# emplacements existants (mêmes x, même y : ni superposition, ni lisibilité
# changée, et le centre du groupe où l'on se tient pour dérouler ne bouge pas).
# menteur.melange (ed126) fait déjà ce tirage pour le duel, le boss et le
# rouleau scellé ; la bonne réponse reste celle de l'ordre passé à blocs().
r("[['rues',ZJ(1960)],['portes',ZJ(2090)],['murs',ZJ(2220)]]",
  "menteur.melange(['rues','portes','murs']).map((m,i)=>[m,ZJ(1960+i*130)])")
r("[['latin',ZJ(3520),880],['grec',ZJ(3660),880],['hébreu',ZJ(3800),880]]",
  "menteur.melange(['latin','grec','hébreu']).map((m,i)=>[m,ZJ(3520+i*140),880])")
