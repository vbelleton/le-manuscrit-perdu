# ticket 306 : plein écran Chrome sur téléphone, « il ne se passe rien ».
# Deux causes possibles corrigées ensemble :
# 1. la demande n'était essayée qu'avec l'option navigationUI:'hide' ; si Chrome
#    la refuse, on réessaie aussitôt la demande simple, sans option ;
# 2. en pause, partie.busy est vrai et le panneau d'explication de secours
#    repartait sans rien afficher. Depuis la pause, l'explication s'affiche donc ;
#    pendant une scène ou un verset, rien ne change (sinon le jeu repartirait
#    au milieu de la scène en refermant l'explication). Avec les
#    étapes Android/Chrome plutôt que les étapes iPhone.
def r(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:100])
    s=s.replace(a,b)
r("""  const f=E.requestFullscreen||E.webkitRequestFullscreen;if(f&&!this.iphone)try{await f.call(E,{navigationUI:'hide'});await new Promise(r=>setTimeout(r,160));if(this.on()){try{await screen.orientation?.lock?.('landscape')}catch{}return}}catch{}""",
  """  const f=E.requestFullscreen||E.webkitRequestFullscreen;if(f&&!this.iphone&&document.fullscreenEnabled!==false){for(const opt of[{navigationUI:'hide'},undefined]){try{await f.call(E,opt)}catch{}await new Promise(r=>setTimeout(r,160));if(this.on()){try{await screen.orientation?.lock?.('landscape')}catch{}return}}}""")
r("explique(){if(!$('pan').hidden)return fermer(()=>this.explique());const jeu_=$('titre').hidden&&!!window.partie?.h;if(jeu_){if(partie.busy)return;partie.stop()}",
  "explique(pause){if(!$('pan').hidden){const p=pauseOuverte_();if(!p&&$('titre').hidden)return;return fermer(()=>this.explique(p))}const jeu_=$('titre').hidden&&!!window.partie?.h;if(jeu_){if(partie.busy&&!pause)return;partie.stop()}")
r("""   if(this.iphone||!ad){P('Appuie sur Partager, le carré avec une flèche vers le haut.');P('Choisis « Sur l’écran d’accueil », puis « Ajouter ».');P('Ouvre le jeu avec sa nouvelle icône : il prend tout l’écran.')}""",
  """   if(this.iphone){P('Appuie sur Partager, le carré avec une flèche vers le haut.');P('Choisis « Sur l’écran d’accueil », puis « Ajouter ».');P('Ouvre le jeu avec sa nouvelle icône : il prend tout l’écran.')}else if(!ad){P('Dans Chrome, appuie sur le menu ⋮ en haut à droite.');P('Choisis « Ajouter à l’écran d’accueil » ou « Installer l’application ».');P('Ouvre le jeu avec sa nouvelle icône : il prend tout l’écran.')}""")
