# ticket 87 : ne pas afficher le texte des phrases dites par les personnages.
# Dans la file ligne, une phrase parlée a un locuteur (qui != null) : parole() des
# camarades de Jérusalem (ticket 1, ed134) l'affichait en bulle au-dessus du
# personnage, dit(texte, durée, qui) dans le bandeau #dit, dans les deux cas en plus
# de la voix. Ici, quand qui est présent, on n'affiche plus le texte (ni bulle, ni
# #dit) ; la voix part comme avant, et la file attend toujours sa fin (fini), donc
# jamais deux voix/textes en même temps et jamais de voix coupée. Les phrases sans
# locuteur (consignes, indications, parole muette) restent affichées : elles n'ont
# pas de voix, le texte est leur seul canal. Parchemins, devinettes et versets du
# décor ne passent pas par cette branche et ne changent pas.
r("if(e.montre)e.montre();else{","if(e.qui!=null){$('dit').classList.add('off')}else if(e.montre)e.montre();else{")
