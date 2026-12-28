# prières en langues : treize morceaux d'une à deux secondes, mélangés, jamais deux fois le même de suite
r(" va(s,longue){const q='priere'+(elle_()?'f':'g'),L=longue?['long']:[1,2,3].map(i=>this.langue(s)+i);const P=L.filter(k=>CLIPS[q+'|'+k]);if(!P.length)return 0;const k=P[this.n++%P.length];",
""" tour:[],va(s,longue){const q='priere'+(elle_()?'f':'g');if(!this.tour.length){const L=menteur.melange(Object.keys(CLIPS).filter(k=>k.startsWith(q+'|part')).map(k=>k.split('|')[1]));if(L.length>1&&L[0]===this.der)L.push(L.shift());this.tour=L}const k=this.der=this.tour.shift();if(!k)return 0;this.n++;""")
r("else dit(k==='hebreu2'?","else dit(this.n%2===0?")
r("[]});return 1}};" if 0 else "const priere={n:0,langue(s){return{'hébreu':'hebreu','araméen':'arameen','grec':'grec','latin':'latin'}[s.en?.bon]||'hebreu'},","const priere={n:0,der:'',")
# le bouton « Touches » prend la largeur des autres rangées ; sans clavier (écran tactile), il ne sert à rien
r("#btouches{min-height:48px}","#btouches{min-height:48px;width:100%;flex-basis:100%;grid-column:1/-1}@media(pointer:coarse){#btouches{display:none!important}}")
