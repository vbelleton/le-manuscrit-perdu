# ticket 78 : les messages descendaient en bas de l'écran, non lus et gênants.
# Cause : dans place_dit() (ed164), la priorité des opérateurs faisait que
#   (o.type==='Text'&&o.alpha>.1&&o.text.length>1||o.type==='Container')
# comptait tout Container visible comme un obstacle en haut de l'écran, même
# sans aucun texte dedans : presque chaque phrase finissait en bas, parfois en
# cours de lecture (le contrôle toutes les 150 ms), et rétrécie en paysage
# tactile (règles #dit.bas d'ed164).
# Correctif : ne tester que les vrais textes du décor (type Text, visibles,
# assez opaques, plus d'un caractère, ancrés au monde). Un verset du décor
# déjà en haut fait toujours descendre la phrase, comme voulu par ed164 ;
# les conteneurs (parchemins, personnages, décors) ne la font plus descendre.
r("for(const o of p.children.list)if((o.type==='Text'&&o.alpha>.1&&o.text.length>1||o.type==='Container')&&o.visible&&o.scrollFactorX===1)",
  "for(const o of p.children.list)if(o.type==='Text'&&o.alpha>.1&&o.text.length>1&&o.visible&&o.scrollFactorX===1)")
