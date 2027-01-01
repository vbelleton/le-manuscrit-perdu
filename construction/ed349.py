# ticket 298 (suite de la PR 234) : après un coup, le jeu n'annonce plus « Libère ta lumière ! » quand il n'y en a plus assez,
# et l'explication passe devant les autres messages en attente. Elle ne coupe que l'annonce devenue fausse.
def r(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:100])
    s=s.replace(a,b)

r("this.manque=t+8000;dit('Le coup a baissé ta sphère : lis le rouleau près des démons pour la remplir et les chasser.',5200)}",
  "this.manque=t+8000;const faux=e=>/^Les ténèbres te barrent/.test(e.t),m='Le coup a baissé ta sphère : lis le rouleau près des démons pour la remplir et les chasser.';ligne.q=ligne.q.filter(e=>!faux(e));dit(m,5200);const k=ligne.q.findIndex(e=>/^Le coup a baissé/.test(e.t));if(k>0)ligne.q.unshift(...ligne.q.splice(k,1));if(ligne.vu&&faux(ligne.vu)){clearTimeout(ligne.w);ligne.cache();ligne.suit()}}")
