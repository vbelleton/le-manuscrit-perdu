# idée de Jonathan : boss ultime après la porte finale du Temple.
# L'adversaire déforme des versets appris dans les niveaux précédents (un mot changé) ;
# le joueur cogne le bloc du vrai mot, comme Jésus au désert répondant « Il est écrit ».
# Aucune voix nouvelle : texte et sons existants seulement (cohérence des 18 voix).
r(" finale(){this.fini_=1;",''' bossUltime(){if(this.bossU)return;this.bossU={manche:0,vie:3,fini:0};
  if(!this.textures.exists('adversaire'))toile(this,'adversaire',96,140,c=>{c.fillStyle='#1a0c30';c.beginPath();c.moveTo(48,4);c.quadraticCurveTo(92,34,84,140);c.lineTo(12,140);c.quadraticCurveTo(4,34,48,4);c.fill();c.fillStyle='#2c1850';c.beginPath();c.ellipse(48,44,24,30,0,0,7);c.fill();c.fillStyle='#c79bff';c.beginPath();c.ellipse(39,44,5,3,0,0,7);c.ellipse(57,44,5,3,0,0,7);c.fill();c.strokeStyle='#7a3bff';c.lineWidth=3;c.beginPath();c.moveTo(20,110);c.quadraticCurveTo(48,96,76,110);c.stroke()});
  this.adv=this.add.image(7490,572,'adversaire').setDepth(8);this.tweens.add({targets:this.adv,y:556,duration:1100,yoyo:true,repeat:-1,ease:'Sine.inOut'});
  this.advVie=this.add.text(7490,462,'♥♥♥',{...POLICE,fontSize:'32px',color:'#ff8f7a'}).setOrigin(.5).setDepth(22);
  son(58,1.6,'sawtooth',.09,.7);dit('Une ombre garde le rouleau. « Je connais les paroles… je vais juste en changer un mot. » Souviens-toi de ce que tu as appris, et cogne le vrai mot !',8000);
  this.time.delayedCall(1600,()=>this.mancheBoss())}
 mancheBoss(){const M=[
   {faux:'L’Éternel est mon marchand : je ne manquerai de rien.',vrai:'berger',leurres:['marchand','roi'],ref:'Psaume 23.1',bon:'L’Éternel est mon berger : je ne manquerai de rien.'},
   {faux:'Il ordonnera à ses soldats de te garder dans toutes tes voies.',vrai:'anges',leurres:['soldats','marchands'],ref:'Psaume 91.11',bon:'Il ordonnera à ses anges de te garder dans toutes tes voies.'},
   {faux:'Je lève mes yeux vers les nuages… D’où me viendra le secours ?',vrai:'montagnes',leurres:['nuages','étoiles'],ref:'Psaume 121.1',bon:'Je lève mes yeux vers les montagnes… D’où me viendra le secours ?'}][this.bossU.manche];
  if(!M)return this.victoireBoss();
  if(this.bossG)for(const b of this.bossG.b){b.disableBody(true,true);for(const o of b.ch)o.setVisible(false);for(const o of this.children.list)if(o.type==='Text'&&Math.abs(o.x-b.x)<2&&Math.abs(o.y-(b.y+3))<2)o.setVisible(false)}
  dit('L’adversaire déforme la Parole : « '+M.faux+' » À toi : cogne le vrai mot !',7500);
  const mots=menteur.melange([M.vrai,...M.leurres]);
  this.bossG=this.blocs(mots.map((m,i)=>[m,7020+i*130,520]),[M.vrai],()=>0,()=>this.bossTouche(M),()=>this.bossRate(M))}
 bossTouche(M){this.bossU.vie--;this.bossU.manche++;this.advVie.setText('♥'.repeat(Math.max(0,this.bossU.vie))+'♡'.repeat(3-Math.max(0,this.bossU.vie)));
  this.eclat(this.adv.x,this.adv.y-30,0xffe2a6,30);son(196,1.2,'sawtooth',.09,2);this.cameras.main.shake(220,.006);
  this.tweens.add({targets:this.adv,x:'+=34',duration:260,ease:'Quad.out',yoyo:true});
  dit('Il est écrit : « '+M.bon+' » ('+M.ref+')',6500);
  this.time.delayedCall(2000,()=>this.bossU.vie>0?this.mancheBoss():this.victoireBoss())}
 bossRate(M){dit('« Ha ! Tu vois, même toi tu ne sais plus. » Non : souviens-toi, le vrai mot n’est pas celui de l’adversaire.',6000);this.blesse(7490)}
 victoireBoss(){if(this.bossU.fini)return;this.bossU.fini=1;jeuPts.plus(300);S.gros();
  this.cameras.main.flash(800,255,250,230);for(let i=0;i<5;i++)this.time.delayedCall(i*320,()=>this.eclat(this.adv.x,this.adv.y-60+i*26,0xfff3b8,34));
  this.tweens.add({targets:[this.adv,this.advVie],alpha:0,scale:1.6,duration:1600,onComplete:()=>{this.adv.setVisible(false);this.advVie.setVisible(false)}});
  dit('« Non… Pas cette Parole ! » L’adversaire recule dans l’ombre. Ce que tu as appris t’a gardé : le rouleau est à toi.',8000);bravo('Tu as répondu par la Parole !')}
 finale(){this.fini_=1;''')
r("if(h.x>6700&&!this.fini_)h.x=Math.min(h.x,6740);",
  "if(h.x>6700&&!this.fini_)h.x=Math.min(h.x,6740);if(this.fini_&&h.x>6900)this.bossUltime();if(this.bossU&&!this.bossU.fini)h.x=Math.min(h.x,7400);")
