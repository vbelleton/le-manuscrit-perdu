# ticket #126 : Continuer dans l'intro sautait trop de choses, quiz sauté
# Cause : quand la voix parlait, Continuer demandait un second appui (ed148) ;
# combiné à l'avancement automatique (veille), le second appui pouvait arriver
# après le changement de réplique et sauter la suivante, voire tomber sur une
# réponse du quiz. En plus, un quiz commencé puis quitté comptait comme fait
# dès la première réponse (savoir.fait), donc il ne revenait plus.
# Correctif : un appui = une étape, verrou 900 ms après chaque étape,
# Continuer inactif pendant une question, minuteur d'avancement automatique
# annulé à chaque avancement manuel, réponses du quiz verrouillées 900 ms,
# et quiz considéré fait seulement quand les 6 questions ont une réponse.
r("let sur_=-1,tout_=0;const passe_=()=>{if(performance.now()-t1<700)return;if(voix.on&&sur_!==n){sur_=n;const k=n;$('introv').textContent='Encore un appui pour passer';setTimeout(()=>{if(sur_===k)sur_=-1;$('introv').textContent='Continuer →'},2600);return}$('introv').textContent='Continuer →';avance()}",
  "let tout_=0;const passe_=()=>{if(li?.c||performance.now()-t1<900)return;$('introv').textContent='Continuer →';avance()}")
r("let attend=0;const avance=()=>{if(fini||attend||li?.c&&!li.fait)return;",
  "let attend=0;const avance=()=>{if(fini||attend||li?.c&&!li.fait)return;clearTimeout(w);")
r("if(q.fait||performance.now()-t0<450)return",
  "if(q.fait||performance.now()-t0<900)return")
r("fait:()=>!!S.avant",
  "fait:()=>!!S.avant&&Object.keys(S.avant).length>=6")
