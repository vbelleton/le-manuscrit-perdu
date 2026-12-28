# ticket 104 : les gueules lance-flèches de la grotte sont solides.
# Elles étaient de simples images sans corps : le héros passait au travers.
r("this.fleches=A.add.group();this.add.image(4515,700,'gueule').setDepth(8);this.add.image(4515,560,'gueule').setDepth(8);",
  "this.fleches=A.add.group();for(const gy of[700,560]){const g=A.add.staticImage(4515,gy,'gueule').setDepth(8).refreshBody();A.add.collider(h,g)}")
