# demandes de Jonathan (28/12, captures à l'appui) : dans la grotte, le sceau est sur un petit
# parchemin au lieu du grand, et les grands parchemins des questions successives se chevauchent.
# Cause du sceau : le verset « Ta parole est une …… » est créé vide, les blocs sont posés, et
# seulement ensuite ecrire() remplit le texte. question() (ed139) ne trouve donc aucun parchemin
# de question et pose le sceau unique sur le petit parchemin le plus proche du milieu.
# On écrit le verset avant de poser les blocs, comme partout ailleurs dans le jeu.
r("this.blocs([['lumière',2110],['sentier',2235],['lampe',2360],['pieds',2485]]",
  "this.ecrire();this.blocs([['lumière',2110],['sentier',2235],['lampe',2360],['pieds',2485]]")
# Chevauchement : le parchemin du verset (centré en 2297, texte de 22 px) touche celui de
# « Il rend mes pieds semblables… » (centré en 2700). On réduit légèrement le verset et on
# écarte les deux parchemins suivants vers la droite, au-dessus de leurs dalles.
r("this.ecrit=this.add.text(2297,772,'',{...POLICE,fontSize:'22px'",
  "this.ecrit=this.add.text(2297,772,'',{...POLICE,fontSize:'20px'")
r("const ver1=this.add.text(2700,765,", "const ver1=this.add.text(2765,765,")
r("const ver2=this.add.text(3150,745,", "const ver2=this.add.text(3185,745,")
