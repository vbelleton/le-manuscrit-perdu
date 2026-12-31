# ticket 93 : les rouleaux/parchemins se réenroulaient trop vite alors
# qu'on est déjà en dessous d'un parchemin (retour de l’équipe), et précision
# de l’équipe : si les rouleaux se réenroulent, il ne doit pas y avoir de
# sceau si le sceau a déjà été brisé (sceau brisé = définitif, cohérent
# avec le ticket 5 et ed166 : validé ouvert reste ouvert).
#
# Avant : deux réenroulements (scelle) pouvaient tomber sur le héros
# dessous : le temps écoulé (15 s en difficile, 30 s sinon) comptait même
# héros sous un parchemin en train d'essayer, et l'éloignement se
# déclenchait après 350 ms seulement hors d'une zone étroite.
#
# Ici :
# - héros dessous un parchemin (|x - parchemin| < 105, dans la bande
#   verticale du groupe) : le temps ne compte plus, pas de réenroulement ;
# - héros dans la zone du groupe (bord + 90, même bande verticale) ou
#   dessous : le compteur d'éloignement reste à zéro ; il ne réenroule
#   qu'après 2600 ms passées vraiment dehors (au lieu de 350 ms) ;
# - sceau brisé définitif : deroule() marque g.brise et b.brise pour
#   chaque parchemin ; scelle() ne remet sceau et ruban que si le sceau
#   n'a jamais été brisé, sinon le parchemin se réenroule sans sceau ;
#   au redéroulement, pas de second bris (ni éclats, ni ruban qui retombe,
#   ni vibration « sceau »), et la fissure d'attente au milieu ne
#   réaffiche pas un sceau déjà brisé.
# Les mots validés ouverts restent épargnés comme avant (ed144/ed166).
# seuils des parchemins regroupés avec leur unité dans le nom (ms, px)
r("class Base extends Phaser.Scene{", """const PARCHEMIN_SEUILS={
 DELAI_REENROULEMENT_MS:2600,
 ZONE_MARGE_HORIZONTALE_PX:90,
 ZONE_MARGE_VERTICALE_PX:340,
 DESSOUS_DEMI_LARGEUR_PX:105,
 DESSOUS_MARGE_HAUT_PX:90,
 BORD_MARGE_PX:170};
const parchemin_={
 dessous:(h,g)=>g.b.some(b=>Math.abs(h.x-b.x)<PARCHEMIN_SEUILS.DESSOUS_DEMI_LARGEUR_PX&&h.y>g.y-PARCHEMIN_SEUILS.DESSOUS_MARGE_HAUT_PX&&h.y-g.y<PARCHEMIN_SEUILS.ZONE_MARGE_VERTICALE_PX),
 zone:(h,g)=>Math.abs(h.x-g.x)<=(g.bord||0)+PARCHEMIN_SEUILS.ZONE_MARGE_HORIZONTALE_PX&&Math.abs(h.y-g.y)<=PARCHEMIN_SEUILS.ZONE_MARGE_VERTICALE_PX,
 loin:(h,g,dt)=>parchemin_.zone(h,g)||parchemin_.dessous(h,g)?0:(g.loin||0)+dt,
 sceau:brise=>!brise};
class Base extends Phaser.Scene{""")
# le temps ne compte pas héros dessous
r("if(!voix.on)g.t-=dt;", "if(!voix.on&&!parchemin_.dessous(h,g))g.t-=dt;")
# éloignement : zone élargie, dessous protégé, délai après la sortie
r("if(g.ouvert){g.loin=Math.abs(h.x-g.x)>g.bord||Math.abs(h.y-g.y)>330?(g.loin||0)+dt:0;if(g.loin>350&&g.n<=(g.n0||0))scelle();return}",
  "if(g.ouvert){g.loin=parchemin_.loin(h,g,dt);if(g.loin>PARCHEMIN_SEUILS.DELAI_REENROULEMENT_MS&&g.n<=(g.n0||0))scelle();return}")
# déroulement : pas de second bris si le sceau est déjà brisé
r("const deroule=()=>{vibre.va('sceau');", "const deroule=()=>{if(!g.brise)vibre.va('sceau');")
r("for(const{x,y,z,sc,rb,co}of[...(g.q&&g.q.t.scaleY<.5?[g.s]:[]),...g.b.filter(b=>!(b.fait&&b.dep>.5)).map(b=>({x:b.x,y:b.y,z:.5,sc:b.sc,rb:b.rb,co:b.co}))]){co.setPosition(x,y);co.setAlpha(1);sc.setVisible(false);for(const a of[-1,1])",
  "for(const{x,y,z,sc,rb,co,br}of[...(g.q&&g.q.t.scaleY<.5?[{...g.s,br:g.brise}]:[]),...g.b.filter(b=>!(b.fait&&b.dep>.5)).map(b=>({x:b.x,y:b.y,z:.5,sc:b.sc,rb:b.rb,co:b.co,br:b.brise}))]){co.setPosition(x,y);co.setAlpha(1);sc.setVisible(false);if(br){rb.setVisible(false);continue}for(const a of[-1,1])")
r("}g.q?.vers(1,620,'Back.out');for(const b of g.b)b.vers(1,560,'Back.out')}",
  "}g.brise=1;for(const b of g.b)b.brise=1;g.q?.vers(1,620,'Back.out');for(const b of g.b)b.vers(1,560,'Back.out')}")
# réenroulement : sceau et ruban seulement si le sceau n'a jamais été brisé
r("for(const{x,y,z,sc,rb,co}of[...(g.q&&!(g.q.t.scaleY>.5&&g.b.some(b=>b.fait))?[g.s]:[]),...g.b.filter(b=>!(b.fait&&b.dep>.5)).map(b=>({x:b.x,y:b.y,z:.5,sc:b.sc,rb:b.rb,co:b.co}))]){co.setPosition(x,y);co.setAlpha(1);this.tweens.killTweensOf([rb,sc]);sc.setTexture('sceau0')",
  "for(const{x,y,z,sc,rb,co,br}of[...(g.q&&!(g.q.t.scaleY>.5&&g.b.some(b=>b.fait))?[{...g.s,br:g.brise}]:[]),...g.b.filter(b=>!(b.fait&&b.dep>.5)).map(b=>({x:b.x,y:b.y,z:.5,sc:b.sc,rb:b.rb,co:b.co,br:b.brise}))]){co.setPosition(x,y);co.setAlpha(1);this.tweens.killTweensOf([rb,sc]);if(!parchemin_.sceau(br)){sc.setVisible(false);rb.setVisible(false);continue}sc.setTexture('sceau0')")
# attente au milieu : la fissure ne réaffiche pas un sceau déjà brisé
r("for(const q of[...(g.q&&g.q.t.scaleY<.5?[g.s]:[]),...g.b.filter(b=>!(b.fait&&b.dep>.5)).map(b=>({x:b.x,z:.5,sc:b.sc,co:b.co}))]){q.sc.setTexture(g.p>.68?'sceau2':g.p>.32?'sceau1':'sceau0')",
  "for(const q of[...(g.q&&g.q.t.scaleY<.5?[{...g.s,br:g.brise}]:[]),...g.b.filter(b=>!(b.fait&&b.dep>.5)).map(b=>({x:b.x,z:.5,sc:b.sc,co:b.co,br:b.brise}))]){q.sc.setVisible(parchemin_.sceau(q.br));q.sc.setTexture(g.p>.68?'sceau2':g.p>.32?'sceau1':'sceau0')")
