# ticket 281 : le premier clic de souris qui termine une grande félicitation (avec sa voix et sa musique) ne saute plus dans le vide.
# Le gestionnaire de saut était enregistré avant celui qui arrête la félicitation : il armait le saut, puis celui-ci vidait les commandes.
# En écoutant la fin de la félicitation en phase de capture, elle rend d'abord la main au jeu, puis le clic arme le saut comme un clic ordinaire.
def r(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:100])
    s=s.replace(a,b)
r("addEventListener('pointerdown',passe);bravo.passe=passe",
  "addEventListener('pointerdown',passe,true);bravo.passe=passe")
