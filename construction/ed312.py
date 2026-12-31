# ticket 214 : quand un coup fait baisser la sphère sous la lumière nécessaire aux démons,
# le joueur doit le comprendre tout de suite, sans rien changer à ce que la sphère fait déjà contre les animaux.
r("moins(x){if(this.on)return;this.v=Math.max(0,this.v-x);$('esprit').classList.remove('plein')},",
  "moins(x){if(this.on)return;const a=this.v;this.v=Math.max(0,this.v-x);$('esprit').classList.remove('plein');const o=window.partie&&tenebres.pres(window.partie,460);if(o){const c=tenebres.cout(o),t=performance.now();if((c>1||a>=c-.001&&this.v<c-.001)&&t>(this.manque||0)){this.manque=t+8000;dit('Le coup a baissé ta sphère : lis le rouleau près des démons pour la remplir et les chasser.',5200)}}},")
