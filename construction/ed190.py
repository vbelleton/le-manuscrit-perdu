# demande 105 (ticket 104) : les gueules lance-flèches de la grotte sont solides.
# Celle du bas est remontée : à son ancienne place, il ne restait que 58 pixels dessous pour un héros de 68,
# et la seule sortie du couloir aurait été fermée. Les flèches basses sortent de la gueule puis descendent.
r("this.fleches=A.add.group();this.add.image(4515,700,'gueule').setDepth(8);this.add.image(4515,560,'gueule').setDepth(8);",
  "this.fleches=A.add.group();for(const y of[666,560])A.add.collider(h,A.add.staticImage(4515,y,'gueule').setDepth(8));")
r("const f=this.add.image(4480,this.fl?752:700,'fleche').setDepth(9);this.fleches.add(f);",
  "const f=this.add.image(4480,this.fl?684:690,'fleche').setDepth(9);this.fleches.add(f);this.tweens.add({targets:f,y:this.fl?752:700,duration:260,ease:'Sine.out'});")
