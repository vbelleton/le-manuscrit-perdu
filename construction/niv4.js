/* ------------------------------------------------------------------ Jéricho : un fleuve qui s'arrête, sept cors, une muraille */
const HS=[[-80,-400,80,1900],[0,1000,1500,500],[1500,1080,800,420],[2300,1000,1900,500],[3080,900,200,100],[4330,1000,3270,500],[5900,940,170,60],[6070,880,200,120],[6270,820,220,180],[7600,-400,80,1900]],HP=[[560,860,150],[2540,880,150],[3370,820,170],[3640,740,170],[3910,820,170],[6590,780,150]],
 HR=[[80,1000],[1040,1000],[2380,1000],[4400,1000],[4990,1000],[5830,1000]],CORS=[[2470,950],[2615,820],[3180,840],[3455,760],[3725,680],[3995,760],[4130,950]],
 ETH=[[300,950],[440,950],[600,800],[670,800],[860,950],[1620,1030],[1760,1030],[1900,1030],[2040,1030],[2180,1030],[2700,950],[2860,950],[3300,950],[3560,950],[3800,950],[4040,950],[4265,900],[4440,950],[5080,950],[5780,950],[5985,880],[6170,820],[6380,760],[6800,950],[6960,950],[7120,950],[28,950,1],[635,700,1],[2615,720,1],[3725,590,1],[5560,950,1],[6440,660,1],[7540,950,1]];
class Jericho extends Monde{
 constructor(){super('jericho')}
 create(){this.n=7;Object.assign(this,{lions:[],cors:0,sec:0,ouvert:0,tombee:0,ech:null});const q=this.pose_({L:7600,sols:HS,plats:HP,relais:HR,serp:[[700,980,1000],[3300,3580,1000],[3780,4060,1000],[6620,6880,1000],[7020,7260,1000]],etoiles:ETH,jarre:[7340,1000,9],rouleau:[7460,1000]});this.sols.push(...HP.map(p=>[...p,34]));this.trous=[[4200,4330]];
  toile(this,'lion',96,72,c=>{c.fillStyle='#d99a48';c.fillRect(12,28,64,30)});toile(this,'pan',62,72,c=>{c.fillStyle='#c98f58';c.fillRect(0,0,62,72)});
  const tx=(x,y,t)=>this.add.text(x,y,t,MOTS).setOrigin(.5).setDepth(22);this.d1=this.porte(4900,1000);
  const s1=tx(1290,690,''),e1=n=>s1.setText('La '+(n?'mer':'……')+' le vit et s’enfuit,\nLe Jourdain retourna en '+(n>1?'arrière.':'……')+'\nPsaume 114.3');e1(0);this.blocs([['arrière',1160,850],['mer',1290,850],['barque',1420,850]],['mer','arrière'],e1,()=>{voix.lit([V.fuit]);this.seche()});
  this.lion_(2660,2960,1000);this.lion_(3420,3620,1000);
  this.co=CORS.map(([x,y],i)=>{const o=this.add.image(x,y,'i_cor').setDepth(9).setScale(.62);o.i=i;this.tweens.add({targets:o,y:y-8,duration:1000+i*70,yoyo:true,repeat:-1,ease:'Sine.inOut'});return o});
  const s2=tx(4620,690,''),e2=n=>s2.setText('Vous tous, peuples, battez des '+(n?'mains':'……')+' !\nPoussez vers Dieu des '+(n>1?'cris':'……')+' de joie !\nPsaume 47.2');e2(0);this.blocs([['cris',4490,850],['épées',4620,850],['mains',4750,850]],['mains','cris'],e2,()=>{voix.lit([V.battez]);this.ouvre(this.d1)});
  this.tc=tx(5290,690,'');
  // trois pierres qui sonnent : écouter l'appel, puis le refaire
  this.echo=[['grave',5160,50],['moyen',5290,57],['aigu',5420,62]].map(([m,x,n],i)=>{const b=this.physics.add.staticImage(x,850,'mot').setDepth(6),t=this.add.text(x,853,m,{...POLICE,fontSize:'20px'}).setOrigin(.5).setDepth(22);Object.assign(b,{n,i,t});this.physics.add.collider(this.h,b,()=>{const h=this.h;if(!(h.body.touching.up&&b.body.touching.down)||b.attend>this.time.now)return;b.attend=this.time.now+380;this.tweens.add({targets:[b,t],y:'-=12',duration:80,yoyo:true});this.frappe(b)});return b});
  // la muraille
  this.mur=[];for(let r=0;r<7;r++)for(let c=0;c<2;c++){const o=this.add.image(5651+c*62,964-r*72,'pan').setDepth(5);o.r=r;o.c=c;this.mur.push(o)}this.bm=this.zone(this.murs,5620,400,124,600);
  if(q){if(q.r>=2)this.seche(1);if(q.r>=3){this.cors=7;this.co.forEach(o=>o.setVisible(false))}if(q.r>=4)this.ouvre(this.d1);if(q.r>=5)this.croule(1)}this.compte();
  window.partie=this;$('hud').hidden=false;this.va();if(!q)dit('Des palmiers partout… et, au loin, une muraille immense.',4600,'heros')}
 compte(){this.tc.setText(this.tombee?'':this.cors<7?'Cors : '+this.cors+' / 7':'Écoute l’appel des cors,\npuis refais-le.')}
 seche(vite){this.ouvert=1;if(vite){this.sec=1;return}this.cameras.main.shake(900,.005);son(70,1.8,'sawtooth',.09,.5);froisse(1);this.tweens.add({targets:this,sec:1,duration:2600,ease:'Sine.inOut'})}
 sonne(b,l=.42){b.setTint(0xffe2a6);b.t.setScale(1.15);if(instru.sortie())instru.joue('cor',b.n,ac.currentTime+.02,l,1.3);this.eclat(b.x,b.y-22,0xffe2a6,6);this.time.delayedCall(330,()=>{if(!b.ok)b.clearTint();b.t.setScale(1)})}
 appel(){const E=this.ech;E.i=0;E.joue=1;E.s.forEach((k,i)=>this.time.delayedCall(700+i*560,()=>this.sonne(this.echo[k])));this.time.delayedCall(700+E.s.length*560,()=>{E.joue=0;E.t=this.time.now})}
 frappe(b){const E=this.ech;if(this.tombee||!E||E.joue){if(!this.tombee&&!E)this.sonne(b);return}this.sonne(b);if(b.i===E.s[E.i]){if(++E.i===E.s.length){E.n++;this.gain(b.x,b.y-46,50);this.cameras.main.shake(500,.004+E.n*.003);son(55,.9,'sawtooth',.1,.6);for(const o of this.mur)this.tweens.add({targets:o,x:'+='+(o.c?5:-5),duration:60,yoyo:true,repeat:5});
    if(E.n===3){S.gros();jeuPts.plus(200);this.epreuve(E.err,5290,790);this.soigne();E.joue=1;this.time.delayedCall(700,()=>this.croule())}else{E.s=[[0,1,2,1],[2,1,2,0,2]][E.n-1];this.appel()}}}
   else{S.non();E.err=1;jeuPts.err++;this.time.delayedCall(500,()=>this.appel())}E.t=this.time.now}
 croule(vite){this.tombee=1;this.compte();this.bm.destroy();this.murs.refresh?.();for(const o of this.mur){if(vite){o.setVisible(o.r<1).setAngle(20).setY(985);continue}this.tweens.add({targets:o,y:o.r<2?985+o.c*8:1000,x:o.x+(o.r-2)*22*(o.c?1:-.6),angle:(o.c?1:-1)*(40+o.r*22),delay:(6-o.r)*70,duration:620+o.r*60,ease:'Quad.in',onComplete:()=>{this.eclat(o.x,980,0xe8c890,10);if(o.r>2)this.tweens.add({targets:o,alpha:0,duration:500,onComplete:()=>o.setVisible(false)})}})}
  if(vite)return;this.cameras.main.shake(1600,.014);for(let i=0;i<5;i++)son(48-i*3,.9,'sawtooth',.13,.6,i*.22);bravo('La muraille s’écroula.')}
 update(t,dt){const h=this.h;if(this.busy)return;this.vie(t,dt);this.fauves(dt);
  if(!this.ouvert&&h.x>1512&&h.x<2290&&h.y>985){this.eclat(h.x,1005,0xbfe8ff,20);son(180,.5,'sine',.12,.5);return this.tombe()}
  if(h.y>1330)this.tombe();
  for(const o of this.co)if(o.visible&&Math.abs(h.x-o.x)<44&&Math.abs(h.y-o.y)<52){o.setVisible(false);this.cors++;if(instru.sortie())instru.joue('cor',50+[0,2,4,5,7,9,12][this.cors-1],ac.currentTime+.02,.6,1.2);this.eclat(o.x,o.y,0xffe2a6,14);this.gain(o.x,o.y-30,40);this.compte();if(this.cors===7){S.gros();bravo('Sept cors !')}}
  if(!this.ech&&this.cors===7&&h.x>5070&&h.x<5600&&!this.tombee){this.ech={n:0,i:0,s:[0,2,1],err:0,t};this.appel()}
  if(this.ech&&!this.ech.joue&&!this.tombee&&t-this.ech.t>9000&&h.x>4950)this.appel();
  this.bloque('a',h.x>1080&&h.x<1500&&!this.ouvert,24,'Dans le verset, qui s’enfuit en premier ?',dt);this.bloque('b',h.x>4950&&h.x<5620&&this.cors<7,14,'Il manque des cors. Il en reste vers les palmiers.',dt);
  musique.lieu=h.x<620||h.x>1500&&h.x<2300||this.tombee&&h.x>6900?'calme':h.x>4950&&!this.tombee?'danger':this.tombee?'course':'ville'}
}
/* ------------------------------------------------------------------ le Temple : des portes, des marchands, quinze marches, tout un orchestre */
const MARCHES=Array.from({length:15},(_,i)=>[3800+i*60,1000-22*(i+1),60,500+22*(i+1)]),
 TS_=[[-80,-400,80,1900],[0,1000,3800,500],...MARCHES,[4700,670,780,830],[5700,670,2000,830],[7700,-400,80,1900]],TP=[[640,870,150],[850,770,150],[2060,860,140],[2470,860,140],[2960,860,140],[5510,650,140],[6300,540,140]],
 TR=[[80,1000],[1060,1000],[1780,1000],[4780,670],[5770,670],[6880,670]],
 ETT=[[300,950],[440,950],[715,810],[890,710],[960,710],[1540,950],[1900,950],[2100,800],[2160,800],[2320,950],[2510,800],[2570,800],[2760,950],[3000,800],[3060,800],[3160,950],[3980,880],[4160,815],[4340,750],[4520,680],[4900,620],[5010,620],[5440,620],[6240,620],[6370,480],[6520,620],[7000,620],[7140,620],[7280,620],[28,950,1],[925,600,1],[2130,720,1],[3030,720,1],[3640,950,1],[6370,390,1],[7660,620,1]];
class Temple extends Monde{
 constructor(){super('temple')}
 create(){this.n=8;Object.assign(this,{purge:0,marche:0,orch:[],fini_:0});const q=this.pose_({L:7700,sols:TS_,plats:TP,relais:TR,serp:[],etoiles:ETT,jarre:[7360,670,10],rouleau:[7540,670]});this.sols.push(...TP.map(p=>[...p,34]));this.trous=[[5480,5700]];
  toile(this,'piece',40,40,c=>{c.fillStyle='#ffd34d';c.beginPath();c.arc(20,20,18,0,7);c.fill()});toile(this,'table',130,56,c=>{c.fillStyle='#8a5630';c.fillRect(0,0,130,12);c.fillRect(10,12,10,44);c.fillRect(110,12,10,44)});toile(this,'pigeon',34,26,c=>{c.fillStyle='#fff';c.beginPath();c.ellipse(17,13,14,8,0,0,7);c.fill()});
  const tx=(x,y,t)=>this.add.text(x,y,t,MOTS).setOrigin(.5).setDepth(22);this.d1=this.porte(1640,1000);this.d2=this.porte(3740,1000);this.d3=this.porte(6780,670);
  const s1=tx(1310,660,''),e1=n=>s1.setText('Portes, élevez vos '+(n?'linteaux':'……')+' ;\nElevez-vous, portes '+(n>1?'éternelles':'……')+' !\nQue le roi de gloire fasse son entrée !\nPsaume 24.7');e1(0);this.blocs([['éternelles',1180,850],['dorées',1310,850],['linteaux',1440,850]],['linteaux','éternelles'],e1,()=>{voix.lit([V.linteaux]);this.ouvre(this.d1)});
  this.tables=[[2380,1000],[2880,1000],[3260,1000]].map(([x,y])=>{const o=this.add.image(x,y-28,'table').setDepth(6);o.av=0;return o});this.pieces=this.physics.add.group({allowGravity:false});
  this.physics.add.overlap(this.h,this.pieces,(h,o)=>{if(this.busy||o.mort)return;if(h.body.velocity.y>40&&h.body.bottom<o.body.top+26){o.mort=1;h.body.setVelocityY(this.k.s.isDown||T.s?-560:-400);son(1300,.25,'square',.05,.6);this.eclat(o.x,o.y,0xffd34d,16);this.gain(o.x,o.y,50);jeuPts.chasse++;this.lache(o.x,o.y-14);o.destroy()}else this.blesse(o.x)});
  this.pig=[[2330,935],[2850,935],[2905,935],[3240,935]].map(([x,y])=>this.add.image(x,y,'pigeon').setDepth(7));
  const s2=tx(3500,690,''),e2=n=>s2.setText('Car le '+(n?'zèle':'……')+' de ta '+(n>1?'maison':'……')+'\nme dévore.\nPsaume 69.10');e2(0);this.blocs([['maison',3400,850],['zèle',3510,850],['marché',3620,850]],['zèle','maison'],e2,()=>{voix.lit([V.zele]);this.renverse();this.ouvre(this.d2)});
  tx(4960,430,'Mieux vaut un jour dans tes parvis\nque mille ailleurs.\nPsaume 84.11');
  const joue=k=>{this.orch.push(k);instru.concert(this.orch)};
  const s3=tx(5210,300,''),e3=n=>{s3.setText('Louez-le au son de la '+(n?'trompette':'……')+' !\nLouez-le avec le '+(n>1?'luth':'……')+' et la '+(n>2?'harpe':'……')+' !\nPsaume 150.3');if(n)joue(['trompette','luth','harpe'][n-1])};e3(0);this.b3=this.blocs([['luth',5090,520],['trompette',5210,520],['harpe',5330,520]],['trompette','luth','harpe'],e3,()=>0);
  const s4=tx(6030,300,''),e4=n=>{s4.setText('Louez-le avec le '+(n?'tambourin':'……')+' et avec des danses !\nLouez-le avec les instruments à cordes et le '+(n>1?'chalumeau':'……')+' !\nLouez-le avec les '+(n>2?'cymbales':'……')+' sonores !\nPsaume 150.4-5');if(n)joue(['tambourin','chalumeau','cymbales'][n-1])};e4(0);this.b4=this.blocs([['chalumeau',5900,520],['cymbales',6030,520],['tambourin',6160,520]],['tambourin','chalumeau','cymbales'],e4,()=>this.finale());
  if(q){if(q.r>=2)this.ouvre(this.d1);if(q.r>=3){this.renverse(1);this.ouvre(this.d2)}if(q.r>=5){this.ouvre(this.d3);this.fini_=1}}
  this.events.once('shutdown',()=>instru.silence());window.partie=this;$('hud').hidden=false;this.va();if(!q)dit('Tout est en or et en pierre blanche… Où suis-je ?',4400,'heros')}
 finale(){this.fini_=1;this.orch.push('flute','cordes');voix.lit([V.respire]);this.ouvre(this.d3);for(let i=0;i<6;i++)this.time.delayedCall(i*260,()=>this.eclat(this.h.x-260+i*104,430-(i%2)*50,0xffe2a6,20))}
 renverse(vite){this.purge=1;for(const o of[...this.pieces.getChildren()]){if(!vite)this.eclat(o.x,o.y,0xffd34d,10);o.destroy()}this.tables.forEach((o,i)=>{if(vite)return o.setAngle(-155).setY(975);this.tweens.add({targets:o,angle:-155,y:975,duration:520,delay:i*160,ease:'Quad.in',onComplete:()=>{son(120,.3,'square',.09,.5);this.eclat(o.x,960,0xffd34d,26)}})});this.pig.forEach((o,i)=>{if(vite)return o.setVisible(false);o.vole=1;this.tweens.add({targets:o,x:o.x-260-i*70,y:380,duration:2600+i*200,onComplete:()=>o.setVisible(false)})});if(!vite){this.cameras.main.shake(400,.006);this.time.delayedCall(4200,()=>dit('« Ne faites pas de la maison de mon Père une maison de trafic. » (Jean 2.16)',6000))}}
 update(t,dt){const h=this.h,b=h.body;if(this.busy)return;this.vie(t,dt);
  // les quinze marches se montent sans sauter, et chacune a sa note
  if(h.x>3770&&h.x<4710&&b.velocity.y>=0){const i=Math.min(14,Math.floor((b.right+3-3800)/60)),y=i<0?1000:MARCHES[i][1];if(b.bottom>y+1&&b.bottom-y<27)h.y-=b.bottom-y;}
  if(h.x>3800&&h.x<4700&&(b.blocked.down||b.touching.down)){const i=Math.floor((h.x-3800)/60)+1;if(i!==this.mi){this.mi=i;if(instru.sortie())instru.joue('harpe',55+[0,2,4,5,7,9,11,12,14,16,17,19,21,23,24][i-1],ac.currentTime+.01,.5,1.3);if(i>this.marche){this.marche=i;this.eclat(h.x,b.bottom-4,0xffe2a6,5);this.gain(h.x,h.y,5);}}}else if(h.x<3800)this.mi=0;this.une('m',h.x>4690&&h.x<5000,()=>voix.lit([V.mieux]));
  if(!this.purge)for(const o of this.tables){o.av-=dt;if(o.av<0&&o.x-h.x<760&&h.x<o.x-60&&h.x>1700){o.av=2900;const p=this.pieces.create(o.x-50,980,'piece').setDepth(9);p.body.setCircle(17,3,3);p.body.setVelocityX(-150);p.fin=o.x-640;son(1500,.12,'square',.03,.8)}}
  for(const o of[...this.pieces.getChildren()]){o.angle-=dt*.4;if(o.x<Math.max(1720,o.fin)){this.eclat(o.x,o.y,0xffd34d,5);o.destroy()}}
  if(h.y>1330||h.x>5480&&h.x<5700&&h.y>980)this.tombe();
  this.bloque('a',h.x>1080&&h.x<1640&&!this.d1.o,26,'Le linteau, c’est la poutre au-dessus d’une porte.',dt);this.bloque('b',h.x>3280&&h.x<3740&&!this.purge,24,'Ce lieu n’est pas un marché. Alors, c’est quoi ?',dt);this.bloque('c',h.x>4990&&h.x<6700&&!this.fini_,34,'Les instruments entrent dans l’ordre du verset.',dt);
  if(h.x>6700&&!this.fini_)h.x=Math.min(h.x,6740);
  musique.lieu=h.x<560||h.x>3800?'calme':!this.purge&&h.x>1700?'danger':'ville'}
}
