# ticket 40 : la mer se referme : trompette d'alarme, grand point d'exclamation, musique qui presse
r("const AMBI={","""// l'urgence : un battement de cœur, et une alarme qui grimpe d'un demi-ton toutes les deux mesures
const STRESS={joue(o,m,p,t,a,d,s){const b=s.acc[0][0]+24+(m>>1)%6;if(p%8===0||p%8===3)o.tambour(t,.42);if(p%2===0)o.note(b+(p%4?1:0),t,.075,d*1.2,{type:'sawtooth',cut:2300});if(p===0&&m%2===0)for(const n of[0,6,12])o.note(b+n,t,.045,d*7,{type:'sawtooth',cut:2600,att:.02,ech:1})}};
const AMBI={""")
r("if(a.plus)this.o(ELAN,this.pas,this.t,a,s);","if(a.plus)this.o(ELAN,this.pas,this.t,a,s);if(a.stress)this.o(STRESS,this.pas,this.t,a,s);")
r("dit('Attention ! L’eau arrive derrière toi, cours !',3600,'heros');son(880,.25,'square',.08,.7);son(880,.25,'square',.08,.7,.3)}","this.alarme_()}")
r(" // la mer se referme derrière, sans jamais prendre par surprise\n",""" // la mer se referme derrière, sans jamais prendre par surprise
  if(this.al_){const n=this.referme&&h.x<MX[1]&&!this.busy;this.al_.setVisible(!!n&&(t<this.al_.fin||h.x-this.referme<330)).setPosition(h.x,h.y-118).setScale(calme.matches?1:1+.16*Math.sin(t*.014))}
""")
r(" create(){this.n=2;Object.assign(this,{calme:0,paix:0,",""" alarme_(){const cor=(f,d,q)=>{son(f,d,'sawtooth',.1,1,q);son(f*1.004,d,'sawtooth',.07,1,q);son(f/2,d,'triangle',.12,1,q)};cor(587,.13,0);cor(587,.13,.17);cor(587,.13,.34);cor(880,.62,.51);this.al_?.destroy();
  this.al_=this.add.text(0,0,'!',{...POLICE,fontSize:'104px',fontStyle:'900',color:'#ff5a36',stroke:'#fff4dc',strokeThickness:14,shadow:{offsetY:5,blur:0,color:'#2a1018',fill:true,stroke:true}}).setOrigin(.5).setDepth(25);this.al_.fin=this.time.now+3400;this.cameras.main.shake(260,.004);
  // la voix attend la fin de la trompette
  this.time.delayedCall(950,()=>dit('Attention ! L’eau arrive derrière toi, cours !',3600,'heros'))}
 create(){this.n=2;this.al_=null;Object.assign(this,{calme:0,paix:0,""")
r("musique.lieu=this.referme&&h.x<MX[1]?'course':","musique.lieu=this.referme&&h.x<MX[1]?'urgence':")
r("course:{v:1.120,tam:1.350,air:1,plus:1}};","course:{v:1.120,tam:1.350,air:1,plus:1},urgence:{v:1.24,tam:1.45,air:1,plus:1,stress:1}};")
