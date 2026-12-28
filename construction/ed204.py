# ticket 147 : les questions du bus reviennent à chaque nouvelle partie (l'introduction les contient toujours, voir ed202)
# ticket 149 : pendant le jeu, la voix suit le personnage que l'on voit ; dans les scènes, celle du joueur
r("const elle_=()=","const voixelle_=()=>!$('intro').hidden?elle_():partie?.role?false:['elle','ruth','anne'].includes(tresor.qui);\nconst elle_=()=")
r("b=qui==='heros'&&elle_()&&CLIPS","b=qui==='heros'&&voixelle_()&&CLIPS")
r("if(elle_())b.textContent='Je suis prête'","if(voixelle_())b.textContent='Je suis prête'")
r("const q='priere'+(elle_()?'f':'g')","const q='priere'+(voixelle_()?'f':'g')")
# ticket 111 : dans un niveau déjà fini, la flèche mène aux étoiles jamais ramassées
r(" va(){if(this.debut)"," manquees_(){let f=0;const k=this.scene.key;try{f=JSON.parse(localStorage.notes5||'{}')[k==='jerusalem'||k==='desert'?'grotte':k]}catch{}const L=f?(this.et||[]).filter((e,i)=>!e.pris&&!tresor.uniques.has(k+i)):[];if(!L.length||L.length===this.et.length)return;this.cherche_=L;cap.suit(this);dit(L.length>1?'Il te manque '+L.length+' étoiles ici. Suis la flèche.':'Il te manque une étoile ici. Suis la flèche.',4800,undefined,1)}\n va(){if(!this.debut&&this.scene.key!=='tuto')this.time.delayedCall(3500,()=>this.manquees_());if(this.debut)")
# ticket 148 : dans le puits du palais bleu, les étoiles se prennent aussi en sautant depuis le fond
r("[2800,620],[2800,740],[2800,860]","[2800,700],[2800,785],[2800,870]")
# la leçon de Jérusalem ne redit pas ce que le rêve a appris : il reste à parler à un camarade
r("commandes_.apprend=()=>{try{localStorage.removeItem('lecon')}catch{}n=0;","commandes_.apprend=court=>{try{localStorage.removeItem('lecon')}catch{}n=court?E.length-1:0;")
r("const commencer=()=>{window.__rejoue=0;commandes_.apprend();","const commencer=()=>{window.__rejoue=0;commandes_.apprend(1);")
