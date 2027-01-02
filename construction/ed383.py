# ticket 305 : ouvrir les paramètres en haut, pas en bas.
# Le bouton « ← Retour » est le dernier élément du menu : lui donner le focus
# faisait défiler l'écran jusqu'en bas dès l'ouverture. On remet le défilement
# en haut et on place le focus sur le premier bouton, sans faire défiler.
def r(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:100])
    s=s.replace(a,b)
r("const va=x=>{$('titre').classList.toggle('regl',x);(x?v:o).focus()};",
  "const va=x=>{const T=$('titre');T.classList.toggle('regl',x);if(x)T.scrollTop=0;(x?(l.querySelector('button')||v):o).focus({preventScroll:true});if(x)requestAnimationFrame(()=>T.scrollTop=0)};")
