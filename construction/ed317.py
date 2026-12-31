# ticket 228, premier niveau : à la mer, le panneau est déjà entier dans l'écran
# alors que la traduction ne finit qu'après avoir encore avancé. On la termine plus tôt.
r("if(!E.lu){const f=Phaser.Math.Clamp((h.x-(E.x-250))/300,0,1);",
  "if(!E.lu){const mer_=this.scene.key==='mer',f=Phaser.Math.Clamp((h.x-(E.x-(mer_?300:250)))/(mer_?170:300),0,1);")
