# grand rouleau de la question : propre et centré, sceau au milieu,
# sans couvrir l'inscription gravée au-dessus des blocs.
# Cause du défaut vu par Jonathan : question() prenait pour « question »
# un mot français de l'inscription (alpha 0, donc invisible, mais
# o.visible vrai, et contenant « ? »), d'où un rouleau décalé à droite
# par-dessus les gravures. On ignore les textes invisibles et on centre
# le rouleau sur le groupe de blocs (g.x), sceau et ruban au centre.
r("o.type!=='Text'||!o.visible||o.prise_",
  "o.type!=='Text'||!o.visible||o.alpha<.1||o.prise_")
r("const k=Math.max(.42,Math.min(.62,q.width/700)),x=q.x+(.5-q.originX)*q.width",
  "const k=Math.max(.42,Math.min(.55,q.width/700)),x=g.x")
