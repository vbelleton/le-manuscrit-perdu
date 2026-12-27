# demande du 27/12, 21 h 57 : plus de pierres sous les mots, de vrais parchemins. Tous sont roulés au départ ;
# on se tient au milieu du groupe, tous les sceaux cèdent et tout se déroule en même temps, puis on frappe le mot
i=s.index(" blocs(l,ordre,ok,fin,faux){");j=s.index("\n allume(l){",i)
s=s[:i]+r""" dessine_parche(){if(this.textures.exists('parche'))return;const B='#3a1a22',bord=(c,l=4)=>{c.strokeStyle=B;c.lineWidth=l;c.lineJoin='round';c.stroke()},papier=(c,y0,y1)=>{const q=c.createLinearGradient(0,y0,0,y1);q.addColorStop(0,'#fff0c8');q.addColorStop(.4,'#efd49c');q.addColorStop(.75,'#d2a566');q.addColorStop(1,'#94643a');return q},
   bois=(c,x,y,l,h)=>{const q=c.createLinearGradient(0,y,0,y+h);q.addColorStop(0,'#b5764a');q.addColorStop(1,'#5a3020');c.fillStyle=q;c.beginPath();c.roundRect(x,y,l,h,h*.4);c.fill();bord(c)};
   toile(this,'parche',104,46,()=>0); // la surface que l'on frappe, invisible : le parchemin la recouvre
   toile(this,'feuille',224,108,c=>{const g=[],d=[];for(let y=0;y<=108;y+=6){g.push([5+3*Math.sin(y*.21)+2*Math.sin(y*.57),y]);d.push([219+3*Math.sin(y*.17+2)+2*Math.sin(y*.49),y])}c.beginPath();for(const[x,y]of g)c.lineTo(x,y);for(const[x,y]of d.reverse())c.lineTo(x,y);c.closePath();c.save();c.clip();
    let q=c.createLinearGradient(0,0,0,108);q.addColorStop(0,'#c99e62');q.addColorStop(.18,'#f3dfae');q.addColorStop(.5,'#fbeecb');q.addColorStop(.84,'#efd8a2');q.addColorStop(1,'#bd8f55');c.fillStyle=q;c.fillRect(0,0,224,108);
    for(const[x,a]of[[0,'#a8763e88'],[224,'#a8763e88']]){q=c.createLinearGradient(x,0,x?196:28,0);q.addColorStop(0,a);q.addColorStop(1,'#a8763e00');c.fillStyle=q;c.fillRect(x?196:0,0,28,108)}
    for(const[x,y,r]of[[44,30,20],[178,74,24],[120,92,16],[196,22,12]]){q=c.createRadialGradient(x,y,1,x,y,r);q.addColorStop(0,'#b9854a40');q.addColorStop(1,'#b9854a00');c.fillStyle=q;c.fillRect(x-r,y-r,r*2,r*2)}
    c.strokeStyle='#a8763e44';c.lineWidth=1.6;for(let k=0;k<26;k++){const x=(k*53)%214,y=(k*37)%104;c.beginPath();c.moveTo(x,y);c.quadraticCurveTo(x+9,y+(k%3)-1,x+14+k%9,y+1);c.stroke()}c.restore();bord(c)});
   toile(this,'baton',248,34,c=>{bois(c,3,10,24,14);bois(c,221,10,24,14);c.fillStyle=papier(c,3,31);c.beginPath();c.roundRect(16,3,216,28,12);c.fill();bord(c);c.strokeStyle='#8a5a3077';c.lineWidth=2.4;c.beginPath();c.moveTo(28,21);c.quadraticCurveTo(124,25,220,20);c.stroke();c.strokeStyle='#fffbe6aa';c.beginPath();c.moveTo(30,10);c.lineTo(212,9);c.stroke()});
   toile(this,'roule',248,76,c=>{bois(c,3,27,26,22);bois(c,219,27,26,22);c.fillStyle=papier(c,4,72);c.beginPath();c.roundRect(16,4,216,68,26);c.fill();bord(c,4.4);c.lineWidth=2.6;c.strokeStyle='#8a5a3088';for(const[y,d]of[[22,2],[54,4],[62,2]]){c.beginPath();c.moveTo(30,y);c.quadraticCurveTo(124,y+d,218,y-1);c.stroke()}c.strokeStyle='#5f3a22';c.lineWidth=3;c.beginPath();c.moveTo(20,44);for(let x=28;x<=228;x+=8)c.lineTo(x,44+1.6*Math.sin(x*.4)+Math.sin(x*.13));c.stroke();c.strokeStyle='#fffbe6bb';c.lineWidth=3;c.beginPath();c.moveTo(40,13);c.lineTo(206,12);c.stroke()});
   toile(this,'ruban',26,88,c=>{const q=c.createLinearGradient(0,0,0,88);q.addColorStop(0,'#f0665a');q.addColorStop(.6,'#c4303a');q.addColorStop(1,'#7c1428');c.fillStyle=q;c.beginPath();c.roundRect(4,3,18,82,4);c.fill();bord(c,3.6)});
   for(let n=0;n<5;n++)toile(this,'sceau'+n,68,68,c=>{c.save();if(n>2){c.beginPath();const o=n===3?0:68;c.moveTo(o,0);for(const[x,y]of[[36,0],[30,16],[39,30],[31,46],[37,68]])c.lineTo(x,y);c.lineTo(o,68);c.clip()}
    const q=c.createRadialGradient(26,22,4,34,34,34);q.addColorStop(0,'#ff7a63');q.addColorStop(.5,'#c62f36');q.addColorStop(1,'#7c1428');c.fillStyle=q;c.beginPath();for(let i=0;i<=40;i++){const a=i/40*6.2832,r=28+2.6*Math.sin(a*5+1)+1.6*Math.sin(a*8);c.lineTo(34+Math.cos(a)*r,34+Math.sin(a)*r)}c.closePath();c.fill();bord(c,3.4);c.strokeStyle='#7c1428';c.lineWidth=3;c.beginPath();c.arc(34,34,18,0,7);c.stroke();
    c.strokeStyle='#ffd9a6';c.lineWidth=3.4;c.lineCap='round';c.beginPath();c.moveTo(25,42);c.lineTo(25,30);c.quadraticCurveTo(34,22,43,30);c.lineTo(43,42);c.moveTo(34,26);c.lineTo(34,42);c.stroke();
    if(n===1||n===2){c.strokeStyle='#2a0a16';c.lineWidth=n*1.6+1;c.lineJoin='round';c.beginPath();c.moveTo(36,4);for(const[x,y]of n===1?[[30,16],[39,30]]:[[30,16],[39,30],[31,46],[37,64]])c.lineTo(x,y);c.stroke()}c.restore()})}
 // un parchemin : b.dep = 0 roulé, 1 déroulé ; b.co porte tout le dessin
 parchemin(x,y,m,ouvert){this.dessine_parche();const b=this.physics.add.staticImage(x,y,'parche').setDepth(6),I=(k,X,Y)=>this.add.image(X,Y,k).setScale(.5),t=this.add.text(0,-1,m,{...POLICE,fontSize:'21px',color:'#3a2032'}).setOrigin(.5);if(t.width>92)t.setFontSize(21*92/t.width);
  Object.assign(b,{m,p:0,dep:0,te:t,ve:I('feuille',0,0).setOrigin(.5,0),ha:I('baton',0,0),ba:I('baton',0,0),ro:I('roule',0,0),rb:I('ruban',0,0),sc:I('sceau0',0,2)});b.co=this.add.container(x,y,[b.ve,t,b.ha,b.ba,b.ro,b.rb,b.sc]).setDepth(21.9);b.ch=[b.co];
  b.pose=d=>{b.dep=d;const e=Math.min(1,d*3),n=d>0;b.ro.setVisible(d<.33).setScale(.5,.5*(1-.5*e));b.ha.setVisible(n).setY(-27*d);b.ba.setVisible(n).setY(23*d);b.ve.setVisible(n).setY(-27*d).setScale(.5,Math.max(.001,50*d/108));t.setVisible(d>.45).setAlpha(Math.min(1,Math.max(0,(d-.5)*2.4)))};
  b.teinte=c=>{for(const o of[b.ve,b.ha,b.ba,b.ro])c?o.setTint(c):o.clearTint()};
  b.bouge=()=>{this.tweens.killTweensOf(b.co);b.co.setPosition(x,y);this.tweens.add({targets:b.co,y:'-=7',duration:90,ease:'Sine.out',yoyo:true,onComplete:()=>b.co.setPosition(x,y)})};
  b.tremble=()=>{this.tweens.killTweensOf(b.co);b.co.setPosition(x-3,y);this.tweens.add({targets:b.co,x:x+3,duration:45,yoyo:true,repeat:3,onComplete:()=>b.co.setPosition(x,y)})};
  b.vers=(d,l,e)=>{b.tw?.remove();const o={d:b.dep};b.tw=this.tweens.add({targets:o,d,duration:l,ease:e,onUpdate:()=>b.active&&b.pose(o.d),onComplete:()=>b.active&&b.pose(d)})};
  b.setTint=c=>{b.teinte(c);return b};b.clearTint=()=>b.setTint(0);
  if(ouvert){b.rb.setVisible(false);b.sc.setVisible(false)}b.pose(ouvert?1:0);return b}
 blocs(l,ordre,ok,fin,faux){const h=this.h,g={n:0,p:0,ouvert:0,attend:0,cote:0},fini=()=>g.n>=ordre.length;
  const indice=()=>{g.mq?.destroy();if(difficulte.k==='difficile')return;const e=g.mq=this.add.text(g.x,g.y+62,'Reste au milieu',{...POLICE,fontSize:'16px',color:'#ffe2a6',stroke:'#2a2047',strokeThickness:5}).setOrigin(.5).setDepth(24);this.time.delayedCall(2600,()=>e.destroy())};
  g.b=l.map(([m,x,y=850])=>{const b=this.parchemin(x,y,m);b.g=g;
   this.physics.add.collider(h,b,()=>{const t=this.time.now;if(!(h.body.touching.up&&b.body.touching.down)||b.attend>t||fini())return;b.attend=t+500;
    if(!g.ouvert){ // encore roulé : rien n'est validé
     for(const[f,q]of[[196,0],[165,.08]])son(f,.13,'triangle',.11,.8,q);b.tremble();let d=0;try{d=+localStorage.chaines||0;localStorage.chaines=d+1}catch{}indice();if(!d)dit('Ces parchemins sont scellés. Place-toi au milieu et reste un instant : la cire va céder.',5200);return}
    b.bouge();if(b.fait||g.attend>t)return;g.mq?.destroy();
    if(m===ordre[g.n]){g.n++;b.fait=1;b.teinte(0x9ff2cf);this.eclat(x,y-20,0xffe2a6,12);son(440+g.n*90,.4);this.gain(x,y-46,25);ok(g.n);if(fini()){for(const q of g.b)if(!q.fait)enroule(q);S.gros();jeuPts.plus(100);this.epreuve(g.err,x,y-60);this.soigne();fin()}}
    else{S.non();g.err=1;jeuPts.err++;b.teinte(0xffa08a);b.tremble();g.attend=b.attend=t+900;this.time.delayedCall(700,()=>{if(b.fait||!b.active)return;b.teinte();if(difficulte.k==='difficile'&&!fini())scelle()});faux?.()}});return b});
  g.x=g.b.reduce((a,b)=>a+b.x,0)/g.b.length;g.y=g.b[0].y;g.l=Math.max(64,(Math.max(...g.b.map(b=>b.x))-Math.min(...g.b.map(b=>b.x)))/(g.b.length-1||1)*.56);
  // les sceaux se fendent en deux, les rubans tombent et tout se déroule ensemble
  const deroule=()=>{g.ouvert=1;g.p=0;g.attend=this.time.now+520;g.mq?.destroy();froisse(.7);for(const[f,q]of[[990,0],[1480,.06],[740,.12]])son(f,.2,'triangle',.07,.7,q);for(const b of g.b){const{x,y}=b;b.co.setPosition(x,y);b.sc.setVisible(false);
    for(const a of[-1,1]){const e=this.add.image(x,y+2,a<0?'sceau3':'sceau4').setDepth(23.1).setScale(.5);this.tweens.add({targets:e,x:x+a*30,angle:a*70,duration:520});this.tweens.add({targets:e,y:y+110,alpha:0,duration:520,ease:'Quad.in',onComplete:()=>e.destroy()})}
    this.tweens.add({targets:b.rb,y:70,angle:34,alpha:0,duration:420,ease:'Quad.in',onComplete:()=>b.rb.setVisible(false)});b.vers(1,560,'Back.out');this.eclat(x,y,0xffe2a6,8)}},
   enroule=b=>{b.vers(0,420,'Cubic.inOut');this.tweens.add({targets:b.co,alpha:.55,duration:420})},
   // en difficile, une erreur referme tout
   scelle=()=>{g.ouvert=0;g.p=0;froisse(.4);for(const b of g.b){b.vers(0,320,'Cubic.in');this.tweens.killTweensOf([b.rb,b.sc]);b.sc.setTexture('sceau0').setVisible(true).setAlpha(0).setScale(.5);b.rb.setVisible(true).setAngle(0).setY(0).setAlpha(0);this.tweens.add({targets:[b.sc,b.rb],alpha:1,delay:260,duration:200})}},
   maj=(_,dt)=>{if(fini()||!g.b[0].active)return this.events.off('update',maj);if(this.busy||!h.body||g.ouvert)return;
    const pose=(h.body.blocked.down||h.body.touching.down)&&h.y>g.y+40&&h.y-g.y<240,d=Math.abs(h.x-g.x),la=pose&&d<g.l,av=g.p;
    if(pose&&!la&&g.b.some(b=>Math.abs(h.x-b.x)<52)&&Math.abs(h.body.velocity.x)<20){g.cote+=dt;if(g.cote>1400){g.cote=-6000;indice()}}
    g.p=la?Math.min(1,g.p+dt/(difficulte.k==='difficile'?1600:difficulte.k==='facile'?450:900)):Math.max(0,g.p-dt/500);if(g.p===av)return;
    for(const b of g.b){b.sc.setTexture(g.p>.68?'sceau2':g.p>.32?'sceau1':'sceau0').setScale(.5+.07*g.p);b.co.x=b.x+(la?Math.sin(this.time.now*.05+b.x)*1.6*g.p:0)}
    if(la&&Math.floor(g.p*8)>Math.floor(av*8))son(300+g.p*368,.07,'triangle',.05,1.1);if(g.p>=1)deroule()};
  if(difficulte.k==='facile'&&ordre.length>1){g.n=ordre.length-1;this.facile_=1;for(const m of ordre.slice(0,-1)){const b=g.b.find(q=>q.m===m&&!q.fait);if(b){b.fait=1;b.teinte(0x9ff2cf)}}for(let i=1;i<=g.n;i++)ok(i);this.facile_=0}
  this.events.on('update',maj);this.events.once('shutdown',()=>this.events.off('update',maj));return g}"""+s[j:]
r("o.texture?.key==='mot'","o.texture?.key==='parche'")
r("Et si tu restais un instant dessous ?","Et si tu restais un instant au milieu ?")
# les trois mots qui répondent aux cors, à Jéricho : parchemins déjà ouverts
r("const b=this.physics.add.staticImage(x,850,'mot').setDepth(6),t=this.add.text(x,853,m,{...POLICE,fontSize:'20px'}).setOrigin(.5).setDepth(22);Object.assign(b,{n,i,t});","const b=this.parchemin(x,850,m,1);Object.assign(b,{n,i,t:b.te,ch:0});")
r("this.tweens.add({targets:[b,t],y:'-=7',duration:90,ease:'Sine.out',yoyo:true});this.frappe(b)","b.bouge();this.frappe(b)")
