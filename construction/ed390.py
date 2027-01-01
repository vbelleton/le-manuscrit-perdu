# une seule musique à la fois (demande de Victor, 01/01/2027) : quand un instrument, un concert ou la fanfare joue,
# la musique du lieu se tait, et rien ne peut la relancer par-dessus ; le gardien la fait revenir ensuite.
def r(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:100])
    s=s.replace(a,b)
r("joue(){if(this.on||muet||this.pause_||this.silence_||ailleurs)return;",
  "libre_(){return!instru.on&&!instru.lit_&&performance.now()>=(this.reserve_||0)},\n // laisse la place à un autre air pendant ms\n cede_(ms){this.reserve_=performance.now()+ms;this.arrete()},\n joue(){if(this.on||muet||this.pause_||this.silence_||ailleurs||!this.libre_())return;")
# arrêtée, elle ne remonte pas : des notes déjà préparées s'entendraient encore
r("sourdine(x){if(voix.on||lecteur.on())x=2;","sourdine(x){if(!this.on){this.x=undefined;return}if(voix.on||lecteur.on())x=2;")
r("if(instru.on||instru.lit_)return;if($('pan').hidden&&!fermant)","if(!musique.libre_()){if(musique.on)musique.arrete();return}if($('pan').hidden&&!fermant)")
# la fanfare de fin remplace la musique au lieu de jouer par-dessus
i=s.index("if(musique.v&&ac){const g=musique.v.gain,t=ac.currentTime;g.cancelScheduledValues(t);");j=s.index("2600)}",i)+6
assert j-i<300
s=s[:i]+"instru.silence();musique.cede_(4200);"+s[j:]
# l'air d'un instrument : seul, et coupé net si la fenêtre se ferme avant la fin
r("air(I){if(!this.sortie())return;let t=ac.currentTime+.15;","air(I){this.silence();if(!this.sortie())return;this.air_=1;musique.cede_(I.air.reduce((s,q)=>s+q[1]*.46,1)*1000);let t=ac.currentTime+.15;")
r("silence(){clearInterval(this.on);this.on=0},",
  "silence(){clearInterval(this.on);this.on=0;if(this.air_){this.air_=0;musique.reserve_=0}const g=this.g;this.g=this.o=null;if(g){g.gain.cancelScheduledValues(0);g.gain.setTargetAtTime(0,g.context.currentTime,.05);setTimeout(()=>g.disconnect(),400)}},")
r("continuer(c,()=>{suivra();suite()})});setTimeout(()=>this.air(I),350)}","continuer(c,()=>{this.silence();suivra();suite()})});setTimeout(()=>{if(!$('pan').hidden)this.air(I)},350)}")
