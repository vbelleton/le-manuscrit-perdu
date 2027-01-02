# ticket 259 : à la grotte et à Béthesda, la consigne « Reste au milieu »
# n'apparaissait qu'après une attente immobile près d'un mot latéral.
# Elle s'affiche désormais dès que le héros arrive près des mots, avant
# toute attente, et reste 5,2 secondes pour être lue.
# Si un autre message est déjà affiché, la consigne attend son tour :
# elle ne coupe aucun message et ne superpose jamais deux textes.
# Le tutoriel n'est pas touché (filtre sur les scènes grotte et bethesda),
# ni la façon d'ouvrir les mots, ni le compteur de temps, et aucune voix
# n'est ajoutée : c'est le même texte du décor qu'avant, au même endroit
# sous les parchemins.
def r(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:100])
    s=s.replace(a,b)
r("    if(pose&&!la&&!g.gele&&g.b.some(b=>Math.abs(h.x-b.x)<52)&&Math.abs(h.body.velocity.x)<20){g.cote+=dt;if(g.cote>1400){g.cote=-6000;indice()}}",
  "    if(pose&&!g.gele&&d<g.bord+90&&['grotte','bethesda'].includes(this.scene.key)){if(!g.annonce259&&!g.mq?.active&&!ligne.vu){g.annonce259=1;indice('Reste au milieu',5200)}}else if(d>=g.bord+220)g.annonce259=0;\n"
  "    if(pose&&!la&&!g.gele&&g.b.some(b=>Math.abs(h.x-b.x)<52)&&Math.abs(h.body.velocity.x)<20){g.cote+=dt;if(g.cote>1400){g.cote=-6000;if(!g.mq?.active)indice()}}")
