# ticket 5 : les mots sont des parchemins roulés, tenus par un ruban et un sceau de cire. Même geste qu'avant :
# on reste dessous, la cire se fend, le ruban tombe, le parchemin se déroule, puis on frappe
i=s.index("  if(!this.textures.exists('maillon')){");j=s.index("  const libre=b=>!b.ch.length||b.libre;",i)
s=s[:i]+"""  if(!this.textures.exists('sceau0')){const B='#3a1a22',bord=(c,l=3)=>{c.strokeStyle=B;c.lineWidth=l;c.stroke()};
   toile(this,'velin',224,100,c=>{const q=c.createLinearGradient(0,0,0,100);q.addColorStop(0,'#d9b878');q.addColorStop(.2,'#f6e6bd');q.addColorStop(.8,'#f3dfae');q.addColorStop(1,'#cfa766');c.fillStyle=q;c.beginPath();c.moveTo(6,0);for(let y=0;y<=100;y+=10)c.lineTo(6+(y*7%5),y);c.lineTo(218,100);for(let y=100;y>=0;y-=10)c.lineTo(218-(y*3%5),y);c.closePath();c.fill();c.strokeStyle='#b98f5266';c.lineWidth=2;for(const[a,b,l]of[[24,22,40],[150,76,46],[60,86,30],[172,16,28]]){c.beginPath();c.moveTo(a,b);c.quadraticCurveTo(a+l/2,b+3,a+l,b);c.stroke()}});
   toile(this,'rouleau2',240,34,c=>{const q=c.createLinearGradient(0,4,0,30);q.addColorStop(0,'#fff3cf');q.addColorStop(.45,'#ecd19a');q.addColorStop(1,'#9c6d3c');for(const x of[3,217]){c.fillStyle='#7a4a2c';c.beginPath();c.roundRect(x,8,20,18,6);c.fill();bord(c)}c.fillStyle=q;c.beginPath();c.roundRect(12,4,216,26,10);c.fill();bord(c);c.strokeStyle='#8a5a3088';c.lineWidth=2;c.beginPath();c.moveTo(24,21);c.quadraticCurveTo(120,25,216,20);c.stroke()});
   toile(this,'ruban',20,108,c=>{const q=c.createLinearGradient(0,0,20,0);q.addColorStop(0,'#e0524a');q.addColorStop(1,'#8f1f30');c.fillStyle=q;c.beginPath();c.roundRect(3,2,14,104,3);c.fill();bord(c)});
   for(let n=0;n<5;n++)toile(this,'sceau'+n,68,68,c=>{c.save();if(n>2){c.beginPath();const o=n===3?0:68;c.moveTo(o,0);for(const[x,y]of[[36,0],[30,16],[39,30],[31,46],[37,68]])c.lineTo(x,y);c.lineTo(o,68);c.clip()}
    const q=c.createRadialGradient(26,22,4,34,34,34);q.addColorStop(0,'#ff7a63');q.addColorStop(.5,'#c62f36');q.addColorStop(1,'#7c1428');c.fillStyle=q;c.beginPath();for(let i=0;i<=40;i++){const a=i/40*6.2832,r=28+2.6*Math.sin(a*5+1)+1.6*Math.sin(a*8);c.lineTo(34+Math.cos(a)*r,34+Math.sin(a)*r)}c.closePath();c.fill();bord(c,3.4);c.strokeStyle='#7c1428';c.lineWidth=3;c.beginPath();c.arc(34,34,18,0,7);c.stroke();
    c.strokeStyle='#ffd9a6';c.lineWidth=3.4;c.lineCap='round';c.beginPath();c.moveTo(25,42);c.lineTo(25,30);c.quadraticCurveTo(34,22,43,30);c.lineTo(43,42);c.moveTo(34,26);c.lineTo(34,42);c.stroke();
    if(n===1||n===2){c.strokeStyle='#2a0a16';c.lineWidth=n*1.6+1;c.lineJoin='round';c.beginPath();c.moveTo(36,4);for(const[x,y]of n===1?[[30,16],[39,30]]:[[30,16],[39,30],[31,46],[37,64]])c.lineTo(x,y);c.stroke()}c.restore()})}
"""+s[j:]
r("b.m=m;b.p=0;b.ch=[];","b.m=m;b.p=0;b.ch=[];b.te=t;b.ve=this.add.image(x,y+2,'velin').setDepth(21.9).setScale(.5,.02).setAlpha(0);const tn=t.style.color;b.lis=o=>t.setColor(o?'#3a2032':tn);")
i=s.index("   for(const dy of[-21,24])for(let i=0;i<7;i++)b.ch.push(");j=s.index("for(const o of b.ch){o.x0=o.x;o.y0=o.y}",i)
s=s[:i]+"""   for(const[k,X,Y,d,rg]of[['ruban',-50,2,22.4,1],['ruban',50,2,22.4,4],['rouleau2',0,-23,22.5,2],['rouleau2',0,27,22.5,5]])b.ch.push(Object.assign(this.add.image(x+X,y+Y,k).setDepth(d).setScale(.5),{rg,k}));b.sc=Object.assign(this.add.image(x,y+32,'sceau0').setDepth(23).setScale(.5),{rg:7,k:'s'});b.ch.push(b.sc);"""+s[j:]
r("// encore enchaîné : les maillons tintent, rien n'est validé","// encore scellé : la cire résiste, rien n'est validé")
r("for(const[f,q]of[[1760,0],[2350,.05],[1320,.11]])son(f,.14,'square',.018,.8,q);","for(const[f,q]of[[196,0],[165,.08]])son(f,.13,'triangle',.11,.8,q);")
r("Ce mot est enchaîné. Reste un instant dessous : ses chaînes vont céder.","Ce parchemin est scellé. Reste un instant dessous : la cire va céder.")
r("Des chaînes retiennent ces pierres. Et si tu restais un instant dessous ?","Ces parchemins sont scellés. Et si tu restais un instant dessous ?")
r("if(!q.fait&&!q.libre)tombe(q);","if(!q.fait)efface(q);")
i=s.index("  // les maillons cèdent, tombent et disparaissent");j=s.index("   maj=(_,dt)=>{if(g.n>=ordre.length)",i)
s=s[:i]+"""  // la cire se fend en deux, le ruban tombe, le parchemin se déroule
  const tombe=b=>{b.p=0;b.libre=1;const{x}=b,y=b.y;b.lis(1);for(const o of[...b.ch,b.ve])this.tweens.killTweensOf(o);b.sc.setAlpha(0);
    for(const a of[-1,1]){const e=this.add.image(x,y+32,a<0?'sceau3':'sceau4').setDepth(23.1).setScale(.5);this.tweens.add({targets:e,x:x+a*(26+a*4),angle:a*70,duration:520});this.tweens.add({targets:e,y:y+128,alpha:0,duration:520,ease:'Quad.in',onComplete:()=>e.destroy()})}
    for(const o of b.ch)if(o.k==='ruban'){o.setX(o.x0);this.tweens.add({targets:o,y:o.y0+90,angle:(o.rg<3?-1:1)*38,alpha:0,duration:460,ease:'Quad.in'})}else if(o.k==='rouleau2'){o.setX(o.x0);this.tweens.add({targets:o,y:o.y0+(o.rg<3?-5:6),duration:360,ease:'Back.out'})}
    this.tweens.add({targets:b.ve,scaleY:.52,alpha:1,duration:320,ease:'Cubic.out'})},
   remet=b=>{b.libre=0;b.p=0;b.lis(0);for(const o of[...b.ch,b.ve])this.tweens.killTweensOf(o);this.tweens.add({targets:b.ve,scaleY:.02,alpha:0,duration:200});for(const o of b.ch){const n=o.k==='rouleau2';if(!n)o.setPosition(o.x0,o.y0-14).setAngle(0);if(o.k==='s')o.setTexture('sceau0');this.tweens.add({targets:o,x:o.x0,y:o.y0,alpha:1,duration:220,ease:'Back.out'})}son(240,.12,'triangle',.08,.7)},
   // le verset est complet : les autres parchemins s'effacent
   efface=b=>{b.p=0;b.libre=1;b.lis(0);for(const o of[...b.ch,b.ve]){this.tweens.killTweensOf(o);this.tweens.add({targets:o,alpha:0,duration:300})}},
"""+s[j:]
i=s.index("     const k=b.p*8;for(const o of b.ch){if(k>o.rg)");j=s.index("if(Math.floor(k)>Math.floor(av*8)&&b===c)",i)
s=s[:i]+"""     const k=b.p*8;b.sc.setTexture(b.p>.68?'sceau2':b.p>.32?'sceau1':'sceau0').setScale(.5+.07*b.p);if(b===c)for(const o of b.ch)o.x=o.x0+Math.sin(this.time.now*.05+o.rg)*1.5*b.p;"""+s[j:]
# la couleur du bloc (à frapper, juste, faux) se voit aussi sur le parchemin
r("b.fait=1;b.setTint(0x9ff5e6);this.eclat(x,y-20,","b.fait=1;b.setTint(0x9ff5e6);b.ve.setTint(0xa8f2d8);this.eclat(x,y-20,")
r("b.setTint(0xff8f7a);this.tweens.add({targets:[b,t],x:'+=5',duration:45,yoyo:true,repeat:3});b.attend=this.time.now+900;","b.setTint(0xff8f7a);b.ve.setTint(0xffb09a);this.tweens.add({targets:[b,t,b.ve],x:'+=5',duration:45,yoyo:true,repeat:3});b.attend=this.time.now+900;")
r("if(b.fait)return;b.clearTint();remet(b)}","if(b.fait)return;b.clearTint();b.ve.clearTint();remet(b)}")
r("b.fait=1;b.setTint(0x9ff5e6);tombe(b)}}for(let i=1","b.fait=1;b.setTint(0x9ff5e6);b.ve.setTint(0xa8f2d8);tombe(b)}}for(let i=1")
r("this.tweens.add({targets:[b,t],y:'-=7',duration:90,ease:'Sine.out',yoyo:true,onComplete:()=>{b.y=y;t.y=y+3}});if(b.fait)return;","{b.ve.y=y+2;this.tweens.add({targets:[b,t,b.ve],y:'-=7',duration:90,ease:'Sine.out',yoyo:true,onComplete:()=>{b.y=y;t.y=y+3;b.ve.y=y+2}})}if(b.fait)return;")
r("if(t.width>98)t.setFontSize(20*98/t.width);b.m=m;","if(t.width>86)t.setFontSize(20*86/t.width);b.m=m;")
r("['ruban',-50,2,22.4,1],['ruban',50,2,22.4,4]","['ruban',-51,2,22.4,1],['ruban',51,2,22.4,4]")
