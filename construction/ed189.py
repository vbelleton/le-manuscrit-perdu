# demande 103 (ticket 101) : « bravo » s'affiche et se dit quand le héros est au sol.
# Le verset de l'épreuve part au même moment : il attend, sinon il prendrait la place du « bravo ».
r("epreuve(rate,x,y){jeuPts.ep++;if(rate)return bravo();jeuPts.pc++;jeuPts.plus(100);bravo('Du premier coup !');",
  "fete_(t){if(!this.atterrit_||this.auSol_())return bravo(t);voix.tient=performance.now()+3000;setTimeout(()=>voix.tourne(),3050);this.atterrit_(()=>{voix.tient=0;const q=voix.q;voix.q=[];bravo(t);voix.q.push(...q);voix.tourne()})}\n epreuve(rate,x,y){jeuPts.ep++;if(rate)return this.fete_();jeuPts.pc++;jeuPts.plus(100);this.fete_('Du premier coup !');")
r("async tourne(){if(this.on||document.hidden)return;","async tourne(){if(this.on||document.hidden||this.tient>performance.now())return;")
