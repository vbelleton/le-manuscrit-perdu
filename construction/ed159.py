# demande du 28/12, 01 h 13, modification majeure de Jonathan : TOUS les parchemins
# doivent comporter un sceau, les petits comme les grands.
# Avant (ed139) : un seul sceau visible, sur le grand parchemin de la question ;
# les sceaux et rubans des petits parchemins de mots étaient masqués.
# Maintenant : chaque petit parchemin garde son sceau rouge centré et son ruban,
# le grand aussi ; à l'ouverture tous les sceaux se fendent et les rubans tombent
# ensemble, à la refermeture (éloignement, temps écoulé, difficile) tous les
# sceaux sont restaurés, et la fissure de la cire progresse sur tous.
# Cas particulier inchangé : les trois parchemins « grave / moyen / aigu »
# (pierres qui sonnent) sont créés déjà déroulés, sceau déjà brisé donc absent.
r("  for(const b of g.b)if(g.q||b!==mil){b.sc.setVisible(false);b.rb.setVisible(false)}\n",
  "  // tous les parchemins portent un sceau, les petits comme le grand : on ne masque rien\n")
r("""g.loin=0;const{x,y,z,sc,rb,co}=g.s;co.setPosition(x,y);sc.setVisible(false);for(const a of[-1,1]){const e=this.add.image(x,y+2,a<0?'sceau3':'sceau4').setDepth(23.1).setScale(z);this.tweens.add({targets:e,x:x+a*34,angle:a*70,duration:560});this.tweens.add({targets:e,y:y+120,alpha:0,duration:560,ease:'Quad.in',onComplete:()=>e.destroy()})}
    this.tweens.add({targets:rb,y:70,angle:34,alpha:0,duration:420,ease:'Quad.in',onComplete:()=>rb.setVisible(false)});this.eclat(x,y,0xffe2a6,18);""",
  """g.loin=0;for(const{x,y,z,sc,rb,co}of[...(g.q?[g.s]:[]),...g.b.map(b=>({x:b.x,y:b.y,z:.5,sc:b.sc,rb:b.rb,co:b.co}))]){co.setPosition(x,y);sc.setVisible(false);for(const a of[-1,1]){const e=this.add.image(x,y+2,a<0?'sceau3':'sceau4').setDepth(23.1).setScale(z);this.tweens.add({targets:e,x:x+a*34,angle:a*70,duration:560});this.tweens.add({targets:e,y:y+120,alpha:0,duration:560,ease:'Quad.in',onComplete:()=>e.destroy()})}
    this.tweens.add({targets:rb,y:70,angle:34,alpha:0,duration:420,ease:'Quad.in',onComplete:()=>rb.setVisible(false)});this.eclat(x,y,0xffe2a6,10)}""")
r("const{sc,rb,z}=g.s;this.tweens.killTweensOf([rb,sc]);sc.setTexture('sceau0').setVisible(true).setAlpha(0).setScale(z);rb.setVisible(true).setAngle(0).setY(0).setAlpha(0);this.tweens.add({targets:[sc,rb],alpha:1,delay:260,duration:200})",
  "for(const{x,y,z,sc,rb,co}of[...(g.q?[g.s]:[]),...g.b.map(b=>({x:b.x,y:b.y,z:.5,sc:b.sc,rb:b.rb,co:b.co}))]){co.setPosition(x,y);this.tweens.killTweensOf([rb,sc]);sc.setTexture('sceau0').setVisible(true).setAlpha(0).setScale(z);rb.setVisible(true).setAngle(0).setY(0).setAlpha(0);this.tweens.add({targets:[sc,rb],alpha:1,delay:260,duration:200})}")
r("{const q=g.s;q.sc.setTexture(g.p>.68?'sceau2':g.p>.32?'sceau1':'sceau0').setScale(q.z*(1+.14*g.p));q.co.x=q.x+(la?Math.sin(this.time.now*.05)*1.8*g.p:0)}",
  "for(const q of[...(g.q?[g.s]:[]),...g.b.map(b=>({x:b.x,z:.5,sc:b.sc,co:b.co}))]){q.sc.setTexture(g.p>.68?'sceau2':g.p>.32?'sceau1':'sceau0').setScale(q.z*(1+.14*g.p));q.co.x=q.x+(la?Math.sin(this.time.now*.05+q.x)*1.8*g.p:0)}")
r("dit('Un sceau ferme la question. Place-toi au milieu et reste un instant : la cire va céder.'",
  "dit('Ces parchemins sont scellés. Place-toi au milieu et reste un instant : la cire va céder.'")
