# ticket 251 : un verset ou une énigme proche reste entier dans l'écran, aussi sur ordinateur.
# Le cadre glisse juste de ce qu'il faut ; il suit encore le héros quand tout tient déjà.
r(" vise(s){if(!this.petit(s)||!$('titre').hidden)return null;const h=s.h,w=s.scale.width,E=s.en;",
""" // la place qu'il faut autour de x : si l'écran est plus large, le cadre suit le héros dans la marge qui reste
 cadre(s,x,l,z0){const w=s.scale.width,z=Math.min(z0,w/l),m=Math.max(0,(w/z-l)/2);return{x:Phaser.Math.Clamp(s.h.x,x-m,x+m),z}},
 // un texte écrit dans le décor, au-dessus du héros
 texte(s){const h=s.h;if(!((s.nx=(s.nx||0)+1)%8)||s.txv===undefined){let q=null,D=1e9;for(const o of s.children.list)if(o.type==='Text'&&o.visible&&o.alpha>.3&&o.scrollFactorX===1&&o.text.length>14&&o.scaleY>.5){const X=o.x+(.5-o.originX)*o.displayWidth,d=Math.abs(X-h.x);if(o.displayWidth>150&&d<o.displayWidth/2+70&&d<D&&o.y<h.y+30&&o.y>h.y-430){D=d;q=[X,o.displayWidth]}}s.txv=q}return s.txv},
 vise(s){if(!$('titre').hidden)return null;const h=s.h,w=s.scale.width,E=s.en;
  if(!this.petit(s)){for(const g of s.enigmes_||[]){if(!g.b[0].active)continue;const n=g.n>=g.ordre.length;if(n&&!g.finie_)g.finie_=s.time.now;if(n&&(g.muette_||s.time.now-g.finie_>2500))continue;if(this.zone(h,g)){const X=g.b.map(b=>b.x),t=g.q?.t,l=t?.active?t.width/2+46:0,c=t?.active?t.x+(.5-t.originX)*t.width:g.x,a=Math.min(...X,c-l+68)-68,b=Math.max(...X,c+l-68)+68;return this.cadre(s,(a+b)/2,b-a,s.zb)}}
   const q=this.texte(s);return q&&this.cadre(s,q[0],q[1]+56,s.zb)}""")
r("&&Math.abs(o.x-h.x)<L+(this.hautT<1e9?40:-60)","&&Math.abs(o.x-(vise?vise.x:h.x))<L+(this.hautT<1e9?40:-60)")
# tickets 255 et 267 : les petites annonces quittent les compteurs, « Parler » et « Libérer » passent sous le héros sur ordinateur,
# et la phrase ne s'étire plus en grand rectangle quand l'une de ces touches s'affiche
r("</style>","""#hud #gagne#gagne,#hud #plusesprit#plusesprit{position:fixed;top:calc(var(--haut,0px) + 64px);bottom:auto;left:auto!important;right:14px;transform:none!important;font-size:16px}
#hud #plusesprit#plusesprit{left:14px!important;right:auto}
#hud #gagne.vu,#hud #plusesprit.vu{animation:avis_ 3s ease-out}
@keyframes avis_{0%{opacity:0}10%,82%{opacity:1}100%{opacity:0}}
@media(max-width:830px){#hud #gagne#gagne,#hud #plusesprit#plusesprit{top:calc(var(--haut,0px) + 128px);font-size:14px;padding:5px 11px}}
@media(pointer:coarse) and (orientation:portrait){#hud #gagne#gagne,#hud #plusesprit#plusesprit{top:calc(var(--haut,0px) + 240px)}}
@media(pointer:coarse){body:has(:is(#libere,#parle):not([hidden])) #dit#dit{bottom:auto}}
@media(not (pointer:coarse)){body #parle#parle,body #libere#libere{top:auto;bottom:84px}
body:has(:is(#libere,#parle):not([hidden])) #dit#dit:not(.bas){top:calc(var(--haut,0px) + 66px);bottom:auto}
body:has(#chrono:not([hidden])):has(:is(#libere,#parle):not([hidden])) #dit#dit:not(.bas){top:calc(var(--haut,0px) + 102px)}
.combat #dit#dit:not(.bas){top:160px;bottom:auto}
body:has(:is(#libere,#parle):not([hidden])) #dit#dit.bas{top:auto;bottom:14px}}
@media(not (pointer:coarse)) and (max-height:600px){body #parle#parle,body #libere#libere{bottom:12px;font-size:17px;padding:6px 16px 6px 8px}
body:has(:is(#libere,#parle):not([hidden])) #dit#dit.bas{top:calc(var(--haut,0px) + 66px);bottom:auto}}
@media(pointer:coarse) and (max-height:460px){body #parle#parle{top:58px;font-size:17px}}
</style>""")
# grotte : le verset de la pierre d'angle ne cache plus la tête du héros debout sur la passerelle
r("this.add.text(3930,541,V.angle.t","this.add.text(3930,512,V.angle.t")
