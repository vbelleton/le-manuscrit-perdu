# demande de fusion 14 : le combat final, juste après les mensonges du Temple. L'adversaire redit un verset
# appris dans un autre lieu en changeant un seul mot ; le joueur frappe le vrai mot, puis le verset juste est lu.
r(" finale(){this.fini_=1;",''' // attend que la dernière parole soit finie avant la suite
 apres(f){const e=()=>{if(window.partie!==this||!this.h?.body)return;ligne.vu||ligne.q.length||voix.on||voix.q.length||this.busy?this.time.delayedCall(200,e):f()};this.time.delayedCall(300,e)}
 bossUltime(){if(this.bossU||tenebres.reste(this).length)return;const B=this.bossU={manche:0,vie:3,fini:0,x:7420,k:0,f:[],e:[]};
  for(let i=0;i<26;i++)B.f.push(this.add.image(B.x,900,'fumee').setDepth(4).setAlpha(0));for(let i=0;i<3;i++)B.e.push(this.add.image(B.x,700,'regard').setDepth(5).setAlpha(0));
  this.time.delayedCall(2500,()=>{B.la=1;son(58,1.6,'sawtooth',.09,.7);this.cameras.main.shake(500,.004)});
  this.apres(()=>{dit('Je connais les paroles, moi aussi. Je vais juste en changer un mot.',4200,'menteur');this.mancheBoss()})}
 // une silhouette de fumée : large en bas, une tête penchée vers le héros, un regard par mensonge restant
 majBoss(t,dt){const B=this.bossU,c=this.cameras.main;if(!B)return;c.followOffset.x+=((B.la&&!B.fini?-Math.min(170,c.worldView.width*.17):0)-c.followOffset.x)*Math.min(1,dt/500);if(B.mort)return;B.k=Math.max(0,Math.min(1,B.k+(B.fini?-dt/1600:B.la?dt/1500:0)));if(B.fini&&!B.k){B.mort=1;for(const o of[...B.f,...B.e])o.destroy();return}
  B.dx=(B.dx||0)+((B.choc>t?46:0)-(B.dx||0))*Math.min(1,dt/160);const X=B.x+B.dx,p=Math.sin(t*.0011)*10;
  B.f.forEach((f,i)=>{const z=i/25,l=z>.72?34:92*(1-z)+26,a=t*.0008*(i%2?1:-1)+i*2.4;f.setPosition(X+Math.cos(a)*l*(2-B.k)-(z>.72?26:z*16),650-z*290+Math.sin(a*1.3)*10+p*z).setScale((z>.72?.8:1.15-z*.4)*(2-B.k)).setRotation(a).setAlpha(B.k*.86)});
  B.e.forEach((e,i)=>e.setPosition(X-34-[0,-34,30][i],402+[0,74,118][i]+p).setScale([1.5,.8,.7][i]).setAlpha(i<B.vie?B.k*(Math.sin(t*.0011+i*2)>.985?.1:.95):0))}
 mancheBoss(){const M=[{f:'marchand',vrai:'berger',autre:'roi',v:V.berger},{f:'soldats',vrai:'anges',autre:'prêtres',v:V.anges},{f:'nuages',vrai:'montagnes',autre:'étoiles',v:V.yeux}][this.bossU.manche];
  if(!M)return this.victoireBoss();
  if(this.bossG)for(const b of this.bossG.b){b.disableBody(true,true);b.t_?.destroy();for(const o of b.ch)o.destroy()}
  dit(M.v.t.replaceAll('\\n',' ').replace(M.vrai,M.f),4600,'menteur');if(!this.bossU.manche)this.apres(()=>{dit('Un mot a changé. Frappe le vrai mot.',3400);voix.lit(['Un mot a changé. Frappe le vrai mot.'])});
  this.apres(()=>{const avant=new Set(this.children.list),X=[6965,7095,7225];this.bossG=this.blocs(menteur.melange([M.vrai,M.f,M.autre]).map((m,i)=>[m,X[i],520]),[M.vrai],()=>0,()=>this.bossTouche(M),()=>this.bossRate());
   for(const o of this.children.list)if(!avant.has(o)&&o.type==='Text'){const b=this.bossG.b.find(b=>Math.abs(b.x-o.x)<2);if(b)b.t_=o}for(const b of this.bossG.b)this.eclat(b.x,b.y,0xc0afe6,10)})}
 bossTouche(M){const B=this.bossU;B.vie--;B.manche++;B.choc=performance.now()+700;this.eclat(B.x-30,430,0xffe2a6,34);son(196,1.2,'sawtooth',.09,2);this.cameras.main.shake(220,.006);
  dit('« Il est écrit ! »',1700,'heros');this.apres(()=>{dit('« '+M.v.t.replaceAll('\\n',' ')+' » ('+M.v.ref+')',5200);voix.lit([M.v]);this.apres(()=>this.mancheBoss())})}
 bossRate(){dit('Même toi, tu ne sais plus.',2600,'menteur');this.blesse(7400)}
 victoireBoss(){const B=this.bossU;if(B.fini)return;dit('Non… Pas cette Parole !',2600,'menteur');B.fini=1;jeuPts.plus(300);S.gros();
  this.cameras.main.flash(800,255,250,230);for(let i=0;i<5;i++)this.time.delayedCall(i*320,()=>this.eclat(B.x,630-i*55,0xfff3b8,34));bravo('Tu as répondu par la Parole !')}
 finale(){this.fini_=1;''')
r("if(h.x>6700&&!this.fini_)h.x=Math.min(h.x,6740);",
  "if(h.x>6700&&!this.fini_)h.x=Math.min(h.x,6740);if(this.fini_&&h.x>6900)this.bossUltime();if(this.bossU){if(!this.bossU.fini&&h.x>7290){h.x=7290;b.velocity.x=Math.min(0,b.velocity.x)}this.majBoss(performance.now(),dt)}")
# en Facile, les premiers mots sont déjà en place : leurs instruments se joindront au premier vrai coup, pas dès l'entrée
r("const joue=k=>{this.orch.push(k);instru.concert(this.orch)};","const joue=k=>{this.orch.push(k);if(!this.facile_)instru.concert(this.orch)};")
