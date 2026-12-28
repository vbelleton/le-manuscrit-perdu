# tickets 38 et 44 (regroupés avec le 5, dont le périmètre reste à confirmer par Jonathan) :
# l'essentiel était déjà dans ed140 (38 : rouleau fermé opaque, mot juste sans teinte verte)
# et ed144 (44 : une erreur ne referme plus rien, dès qu'un mot juste est trouvé tout reste
# ouvert). Il restait un cas : en facile, les mots pré-validés (g.n0) se réenroulaient et se
# rescellaient quand on s'éloignait ou que le temps s'écoulait avant le dernier mot, alors
# qu'ils sont déjà validés et ouverts. Ici, scelle() et deroule() épargnent tout parchemin
# déjà validé ET ouvert (fait && dep>.5) : il ne se réenroule pas, son sceau ne revient pas,
# il ne se rebrise pas au retour, et la question déjà ouverte reste ouverte tant qu'un mot
# est validé. En facile au premier passage, les mots pré-validés sont encore roulés
# (dep=0) : ils se déroulent et leurs sceaux se brisent comme les autres.
# 38, en plus : le conteneur d'un rouleau fermé (ou qui se referme) est remis opaque.
assert "b.teinte(0x9ff2cf)" not in s  # 38 : le bon rouleau n'est plus vert (ed140)
assert "enroule=b=>b.vers(0,420,'Cubic.inOut')" in s  # 38 : pas de transparence à la refermeture
# 44 : scelle() ne réenroule ni un mot validé ouvert, ni la question ouverte qui l'accompagne
r("for(const b of g.b)b.vers(0,320,'Cubic.in');g.q?.vers(0,340,'Cubic.in');",
  "for(const b of g.b)if(!(b.fait&&b.dep>.5))b.vers(0,320,'Cubic.in');if(!(g.q&&g.q.t.scaleY>.5&&g.b.some(b=>b.fait)))g.q?.vers(0,340,'Cubic.in');")
# 44 + 38 : les sceaux ne reviennent que sur les parchemins refermés, remis opaques
r("[...(g.q?[g.s]:[]),...g.b.map(b=>({x:b.x,y:b.y,z:.5,sc:b.sc,rb:b.rb,co:b.co}))]){co.setPosition(x,y);this.tweens.killTweensOf([rb,sc]);",
  "[...(g.q&&!(g.q.t.scaleY>.5&&g.b.some(b=>b.fait))?[g.s]:[]),...g.b.filter(b=>!(b.fait&&b.dep>.5)).map(b=>({x:b.x,y:b.y,z:.5,sc:b.sc,rb:b.rb,co:b.co}))]){co.setPosition(x,y);co.setAlpha(1);this.tweens.killTweensOf([rb,sc]);")
# 44 : au retour, on ne rebrise pas les sceaux des parchemins restés ouverts
r("g.loin=0;for(const{x,y,z,sc,rb,co}of[...(g.q?[g.s]:[]),...g.b.map(b=>({x:b.x,y:b.y,z:.5,sc:b.sc,rb:b.rb,co:b.co}))]){co.setPosition(x,y);sc.setVisible(false);",
  "g.loin=0;for(const{x,y,z,sc,rb,co}of[...(g.q&&g.q.t.scaleY<.5?[g.s]:[]),...g.b.filter(b=>!(b.fait&&b.dep>.5)).map(b=>({x:b.x,y:b.y,z:.5,sc:b.sc,rb:b.rb,co:b.co}))]){co.setPosition(x,y);co.setAlpha(1);sc.setVisible(false);")
# 44 : pendant l'attente au milieu, la fissure et le tremblement épargnent les parchemins ouverts
r("for(const q of[...(g.q?[g.s]:[]),...g.b.map(b=>({x:b.x,z:.5,sc:b.sc,co:b.co}))]){q.sc.setTexture",
  "for(const q of[...(g.q&&g.q.t.scaleY<.5?[g.s]:[]),...g.b.filter(b=>!(b.fait&&b.dep>.5)).map(b=>({x:b.x,z:.5,sc:b.sc,co:b.co}))]){q.sc.setTexture")
