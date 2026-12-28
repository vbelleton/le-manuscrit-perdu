# demande de Jonathan (28/12) : passage de la mer plus exigeant, avec un chrono
# qui démarre à l'entrée du passage et s'arrête à la sortie.
# - l'eau se referme plus vite derrière le héros (175 au lieu de 135, 310 au lieu de 250 quand on a pris de l'avance)
# - chrono affiché en haut de l'écran dès l'entrée dans le passage ouvert (x > MX[0]),
#   arrêté à la sortie (x > MX[1]) avec le temps final affiché quelques secondes
r("alarme_(){",
  "chrono_(t,h){if(!this.chr_)this.chr_=this.add.text(0,54,'',{...POLICE,fontSize:'30px',fontStyle:'900',color:'#fff4dc',stroke:'#123a4a',strokeThickness:7,align:'center'}).setOrigin(.5,0).setDepth(30).setScrollFactor(0);"
  "const f=v=>{const s=v/1000;return Math.floor(s/60)+':'+String(Math.floor(s%60)).padStart(2,'0')+'.'+Math.floor(s%1*10)};"
  "if(this.ouvert&&this.mur3>.5&&h.x>MX[0]&&h.x<MX[1]&&!this.chrT&&!this.chrFini)this.chrT=t;"
  "if(this.chrT&&h.x>=MX[1]){this.chrFini=t-this.chrT;this.chrT=0;this.chr_.setText('⏱ Passage traversé en '+f(this.chrFini)).setVisible(true);this.time.delayedCall(6000,()=>this.chr_?.setVisible(false))}"
  "else if(this.chrT){if(h.x<MX[0]-60){this.chrT=0;this.chr_.setVisible(false)}else this.chr_.setText('⏱ '+f(t-this.chrT)).setVisible(true)}}\n alarme_(){")
r("const sec=this.ouvert&&this.mur3>.5&&h.x>MX[0]-10&&h.x<MX[1];",
  "const sec=this.ouvert&&this.mur3>.5&&h.x>MX[0]-10&&h.x<MX[1];this.chrono_(t,h);")
r("(d>430?250:135)","(d>430?310:175)")
