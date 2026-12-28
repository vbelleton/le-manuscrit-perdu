# ticket 123 : la voix du héros enchaîne mieux avec celle qui lit le verset (voix : tts/lignes42.json)
r("voix.lit(['Il est écrit !'],{vite:1,qui:'heros'})","voix.lit(['Non, je m’en souviens !'],{vite:1,qui:'heros'})")
r("dit('« Il est écrit ! »',1700,'heros')","dit('Non, je m’en souviens !',1700,'heros')")
# ticket 122 : pendant le dernier combat, la phrase du menteur reste écrite, et l'attente est expliquée
r("const B=this.bossU={manche:0,vie:3,fini:0,x:7420,k:0,f:[],e:[]};","const B=this.bossU={manche:0,vie:3,fini:0,x:7420,k:0,f:[],e:[]};B.t=this.add.text(7060,434,'',{...MOTS,fontSize:'18px',wordWrap:{width:640}}).setOrigin(.5).setDepth(22);")
r("dit(M.v.t.replaceAll('\\n',' ').replace(M.vrai,M.f),4600,'menteur');if(!this.bossU.manche)this.apres(()=>{dit('Un mot a changé. Frappe le vrai mot.',3400);voix.lit(['Un mot a changé. Frappe le vrai mot.'])});",
  "const F_=M.v.t.replaceAll('\\n',' ').replace(M.vrai,M.f),T_=this.bossU.t;T_.setText('« '+F_+' »\\n'+(this.bossU.manche+1)+' sur 3. Écoute : un mot a changé…');dit(F_,4600,'menteur');if(!this.bossU.manche)this.apres(()=>voix.lit(['Un mot a changé. Frappe le vrai mot.']));")
r("this.apres(()=>{const avant=new Set(this.children.list),X=[6965,7095,7225];","this.apres(()=>{T_.setText('« '+F_+' »\\n'+(this.bossU.manche+1)+' sur 3. Frappe le vrai mot !');const avant=new Set(this.children.list),X=[6965,7095,7225];")
r("bossTouche(M){const B=this.bossU;B.vie--;B.manche++;","bossTouche(M){const B=this.bossU;B.vie--;B.manche++;B.t.setText('');")
r("victoireBoss(){const B=this.bossU;if(B.fini)return;","victoireBoss(){const B=this.bossU;if(B.fini)return;B.t.setText('');")
# ticket 115 : Goliath tombe plus loin des parchemins, sur le dos, les bras le long du corps ;
# l'étoile qu'il couvrait est au-dessus de lui
r("if(g.x>7480)this.tweens.add({targets:g,x:7480,duration:860})","if(g.x>7400)this.tweens.add({targets:g,x:7400,duration:860})")
r("[7600,950],[7800,950],[8200,950]","[7560,850],[7770,950],[8200,950]")
r("tb=o.e===2?Math.min(1,Math.max(0,(t-o.tb)/900)):0;const f0=tb*tb;","tb=o.e===2?Math.min(1,Math.max(0,(t-o.tb)/900)):0;const f0=tb*tb;if(f0){const q=1-f0;m.pose({j1:.1*q,p1:.1*q,j2:-.1*q,p2:.1*q,b1:.3*q,b2:.2*q,c1:.8*q,c2:.3*q,q:-1.2*q});m.g.rotation.y=-.75-.55*f0}")
# ticket 121 : les rouleaux de la grotte sortent de jarres ouvertes, comme à Qumrân ;
# le rouleau scellé est posé sur un lutrin de pierre
r("this.roul={};const pose=(id,x,y,f)=>{const s=this.add.image(x,y,'rouleau').setDepth(6),","this.roul={};const pose=(id,x,y,f)=>{const J_=this.add.image(x,y+26,'jarre').setDepth(5),s=this.add.image(x,y-16,'rouleau').setDepth(6),")
r("this.tweens.add({targets:s,y:y-10,duration:900,yoyo:true,repeat:-1,ease:'Sine.inOut'});A.add.existing(s,true);","this.tweens.add({targets:s,y:y-26,duration:900,yoyo:true,repeat:-1,ease:'Sine.inOut'});A.add.existing(s,true);this.time.delayedCall(60,()=>{if(s.pris)J_.setTint(0x776699)});")
r("if(s.pris||this.busy)return;s.pris=1;s.setVisible(false);","if(s.pris||this.busy)return;s.pris=1;J_.setTint(0x776699);s.setVisible(false);")
r("  for(const[x,y,bx]of TENEBRES[s.scene.key]||[]){","""  if(!s.textures.exists('lutrin'))toile(s,'lutrin',180,120,c=>{c.scale(2,2);const g=c.createLinearGradient(20,0,72,0);g.addColorStop(0,'#c9b48e');g.addColorStop(.5,'#a08a68');g.addColorStop(1,'#5f4d3c');c.fillStyle=g;c.strokeStyle='#3a2418';c.lineWidth=2;c.lineJoin='round';for(const P of[[[36,14],[54,14],[57,52],[33,52]],[[24,51],[66,51],[70,59],[20,59]],[[12,2],[78,2],[70,15],[20,15]]]){c.beginPath();P.forEach(([x,y],i)=>i?c.lineTo(x,y):c.moveTo(x,y));c.closePath();c.fill();c.stroke()}c.strokeStyle='#fff3d066';c.beginPath();c.moveTo(15,5);c.lineTo(75,5);c.moveTo(39,18);c.lineTo(37,48);c.stroke()});
  for(const[x,y,bx]of TENEBRES[s.scene.key]||[]){""")
r("if(bx){o.bh=s.add.image(bx,y-62,'halo')","if(bx){s.add.image(bx,y,'lutrin').setOrigin(.5,1).setScale(.5).setDepth(5);o.bh=s.add.image(bx,y-62,'halo')")
