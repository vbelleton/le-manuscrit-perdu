# ticket 202 : la musique se tait pendant l'explication des démons, puis reprend
def r(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:100])
    s=s.replace(a,b)
r("joue(){if(this.on||muet||this.pause_||ailleurs)return;","joue(){if(this.on||muet||this.pause_||this.silence_||ailleurs)return;")
r("reveille();if(musique.pause_&&musique.on","reveille();if(musique.silence_){if($('intro').hidden&&!window.partie?.busy)musique.silence_=0;else{if(musique.on)musique.arrete();return}}if(musique.pause_&&musique.on")
r("if(!A3)return;s.stop();$('introp').textContent='Passer';cinema(COMBAT.map(e=>({...e,t:e.q==='heros'?genre_(e.t):e.t})),()=>s.va())",
  "if(!A3)return;s.stop();musique.silence_=1;musique.arrete();$('introp').textContent='Passer';cinema(COMBAT.map(e=>({...e,t:e.q==='heros'?genre_(e.t):e.t})),()=>{musique.silence_=0;s.va();musique.joue()})")
