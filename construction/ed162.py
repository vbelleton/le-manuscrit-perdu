# étoiles manquantes : on propose d'aller les chercher dès la fin du niveau,
# avant le fragment et le bilan. Audit de tous les chemins de sortie :
# - Jérusalem (passe) et désert (passage) : confirmation déjà avant de quitter (ed151).
# - Grotte (fragment après le boss) et tous les mondes au rouleau (mer niveau 4, montagne,
#   Béthesda, fosse, vallée, Jéricho, Temple, pains) : la question n'arrivait qu'après le
#   bilan, au bouton « Continuer », quand le niveau était déjà terminé. On la met donc
#   à l'entrée de fragment(), point de passage unique de toutes ces fins de niveau.
r("confirme_(suite,reste){if(!this.manqueN_())return suite();",
  "confirme_(suite,reste){if(!this.manqueN_()||this.etoilesOK)return suite();")
r("fragment(N=1,de={x:5350,y:890}){this.fini=1;",
  "fragment(N=1,de={x:5350,y:890}){this.fini=1;this.stop();this.confirme_(()=>{this.etoilesOK=1;this.fragment2_(N,de)},()=>{this.fini=0;if(this.scene.key==='grotte')this.sortieGrotte=1;this.h.body.reset((this.but||5350)-240,this.h.y-4);this.va();dit('Reviens ici quand tu auras fini de chercher.',4200)})}\n"
  " fragment2_(N=1,de={x:5350,y:890}){this.fini=1;")
# grotte : après un « je cherche encore », revenir près du rouleau relance la fin
r("if(!BOSS&&!this.fini&&h.x>5265&&h.x<5435&&b.blocked.down)this.fragment();",
  "if((!BOSS||this.sortieGrotte)&&!this.fini&&h.x>5265&&h.x<5435&&b.blocked.down)this.fragment();")
