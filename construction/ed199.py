# ticket #120 : pouvoir courir plus vite, ajustement prudent
# avant : course normale 250, avec le Souffle REGL.vitesse (330 par défaut)
# après : course normale 275 (+10 %), avec le Souffle 360 (+9 % environ)
# inchangés : garde 120, avancée baissée 150, glissade 400, hauteur de saut
r("vm=this.garde?120:this.bas?this.glisse>t?400:150:souffle.on?REGL.vitesse:250;",
  "vm=this.garde?120:this.bas?this.glisse>t?400:150:souffle.on?360:275;")
