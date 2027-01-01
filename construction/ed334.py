# ticket 263 : dans l'énigme à mots de Béthesda, les mots se réenroulaient au bout du temps sans que le joueur sache pourquoi.
# La barre de temps existait déjà ; on annonce désormais clairement, à l'ouverture des parchemins, que les mots s'effacent à la fin du temps affiché.
# Le message reste cinq secondes et ne s'affiche que lorsque le minuteur est actif (pas en facile). Les autres messages d'aide gardent leur durée.
def r(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:100])
    s=s.replace(a,b)
r("const indice=(m='Reste au milieu')=>{g.mq?.destroy();if(difficulte.k==='difficile'&&m[0]==='R')return;",
  "const indice=(m='Reste au milieu',dure=2600)=>{g.mq?.destroy();if(difficulte.k==='difficile'&&m[0]==='R')return;")
r("this.time.delayedCall(2600,()=>e.destroy())",
  "this.time.delayedCall(dure,()=>e.destroy())")
r("g.mq?.destroy();froisse(.7);",
  "g.mq?.destroy();if(g.T)indice('Les mots s’effacent à la fin du temps affiché.',5200);froisse(.7);")
