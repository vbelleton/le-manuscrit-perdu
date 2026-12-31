# ticket 214 : quand un coup fait baisser la sphère sous la lumière nécessaire aux démons,
# le joueur doit le comprendre tout de suite, et la touche de la sphère doit expliquer quoi faire.
r("moins(x){if(this.on)return;this.v=Math.max(0,this.v-x);$('esprit').classList.remove('plein')},",
  "moins(x){if(this.on)return;const a=this.v;this.v=Math.max(0,this.v-x);$('esprit').classList.remove('plein');const o=window.partie&&tenebres.pres(window.partie,460);if(o){const c=tenebres.cout(o),t=performance.now();if((c>1||a>=c-.001&&this.v<c-.001)&&t>(this.manque||0)){this.manque=t+8000;dit('Le coup a baissé ta sphère : lis le rouleau près des démons pour la remplir et les chasser.',5200)}}},")
r("prete(s){const M=this.menace(s);return M.nuit?this.v>=tenebres.cout(M.nuit)-.001||M.n>0&&this.v>.03:M.n>0&&this.v>.03},",
  "prete(s){const M=this.menace(s);return M.nuit?this.v>=tenebres.cout(M.nuit)-.001:M.n>0&&this.v>.03},")
r("const assez=M.nuit&&this.v>=tenebres.cout(M.nuit)-.001;if(!assez&&(M.nuit&&!M.n)){son(150,.3,'sine',.12,.6);return tenebres.guide()}",
  "const assez=M.nuit&&this.v>=tenebres.cout(M.nuit)-.001;if(M.nuit&&!assez){son(150,.3,'sine',.12,.6);return tenebres.guide()}")
