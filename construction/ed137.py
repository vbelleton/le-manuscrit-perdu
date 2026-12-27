import re
# tickets du 27/12, 22 h 25 : ce qui se passe dans les lieux
def rs(motif,neuf,n):
    global s
    s,k=re.subn(motif,neuf,s);assert k==n,(motif[:60],k,n)
# 33 et 26 : en rejouant un lieu, tout ce qui ne vaut que pour une partie repart de zéro. Les anciennes ténèbres
# restaient là, invisibles, et la réponse donnée dans la salle des langues comptait encore
r(" touches(){$('parle').hidden=true;"," touches(){$('parle').hidden=true;Object.assign(this,{tnb:null,debut:0,sait:0,tl:0,J_:0,att:{},attend_:[],bas:0,glisse:0,serre_:0,nt:0,hautT:undefined});")
# 28 : le jet d'eau porte assez haut pour atteindre l'étoile cachée
r("Phaser.Math.Clamp((272-h.y)*5,-430,60)","Phaser.Math.Clamp((236-h.y)*5,-430,60)")
# 27 : une fenêtre attend que les pieds touchent le sol
r(" bouge(t,dt){const h=this.h,b=h.body,k=this.k;",""" auSol_(){const b=this.h.body;return b.blocked.down||b.touching.down}
 atterrit_(f){if(this.auSol_())return f();this.attend_.push(f)}
 bouge(t,dt){const h=this.h,b=h.body,k=this.k;if(this.attend_.length&&this.auSol_()&&b.velocity.y>=0){const f=this.attend_.shift();this.events.once('postupdate',()=>this.busy?this.attend_.unshift(f):f())}
  this.accroupi_(t);""")
rs(r"this\.stop\(\);(\s*)jarre\((savoir\.fait_\(\w\)),(\{[^}]*\}),\(\)=>this\.va\(\)\)",r"this.atterrit_(()=>{this.stop();\1jarre(\2,\3,()=>this.va())})",3)
r("sc.stop();this.trouve(i,()=>sc.va())","sc.atterrit_(()=>{sc.stop();this.trouve(i,()=>sc.va())})")
r("g.destroy();this.stop();f()});s.hal=g","g.destroy();this.atterrit_(()=>{this.stop();f()})});s.hal=g")
r("this.time.delayedCall(1700,()=>{this.stop();tresor.revele(bon[1],()=>this.va())})","this.time.delayedCall(1700,()=>this.atterrit_(()=>{this.stop();tresor.revele(bon[1],()=>this.va())}))")
r("if(A<330&&Math.abs(o.y0-h.y)<260&&","if(A<330&&s.auSol_()&&Math.abs(o.y0-h.y)<260&&")
r("s.cameras.main.shake(90,.004);if(menteur.vaut(o))return","s.cameras.main.shake(90,.004);if(menteur.vaut(o)&&s.auSol_())return")
# 32 : se baisser (flèche du bas, S, croix vers le bas), avancer baissé, lancer baissé ; en pleine course, une glissade
# renverse les petits ennemis
r("l:K.X,l2:K.J,b:K.C,b2:K.K},false);","l:K.X,l2:K.J,b:K.C,b2:K.K,z:K.DOWN,z2:K.S},false);")
r(" auSol_(){",""" // rien au-dessus de la tête ? sinon on reste baissé
 place_(){const b=this.h.body,W=this.physics.world,y=b.bottom-68;for(const o of[...W.staticBodies,...W.bodies])if(o!==b&&o.enable&&o.checkCollision.down&&(o.immovable||o.physicsType===1)&&o.right>b.left+2&&o.left<b.right-2&&o.bottom>y&&o.bottom<=b.top+6&&o.top<b.top&&!o.gameObject?.mort&&o.gameObject?.type!=='Sprite'&&this.dur_(o))return 0;return 1}
 dur_(o){const g=o.gameObject;return this.murs?.contains?.(g)||this.pass?.contains?.(g)&&o.checkCollision.down||g?.texture?.key==='parche'}
 accroupi_(t){const h=this.h,b=h.body,k=this.k,sol=this.auSol_(),v=(k.z.isDown||k.z2.isDown||T.z)&&!(this.ko>t),B=this.bas?(v&&(sol||t-this.sol<160))||!this.place_():v&&sol;
  if(!!B!==!!this.bas){this.bas=B?1:0;h.body.setSize(26,B?44:68).setOffset(23,B?28:4);if(B&&Math.abs(b.velocity.x)>190&&t>(this.reg_||0)){this.glisse=t+430;this.reg_=t+900;b.velocity.x=Math.sign(b.velocity.x)*400;son(210,.3,'sawtooth',.05,.5);this.eclat(h.x,h.y+36,0xf0dcae,10)}if(!B)this.glisse=0}
  if(this.bas&&this.glisse>t&&sol&&Math.random()<.4)this.eclat(h.x-this.vise*16,h.y+38,0xf0dcae,1)}
 rebond_(){this.h.body.setVelocityY(this.glisse>this.time.now?0:this.k.s.isDown||T.s?-560:-400)}
 auSol_(){""")
r("h.body.setVelocityY(this.k.s.isDown||T.s?-560:-400)","this.rebond_()",4)
r("if(h.body.velocity.y>40&&h.body.bottom<o.body.top+26){","if(this.glisse>this.time.now||h.body.velocity.y>40&&h.body.bottom<o.body.top+26){",4)
r("vm=this.garde?120:souffle.on?REGL.vitesse:250;","vm=this.garde?120:this.bas?this.glisse>t?400:150:souffle.on?REGL.vitesse:250;")
r("a=(auSol?2200:1500)*dt/1000;b.velocity.x+=","a=(this.glisse>t?300:auSol?2200:1500)*dt/1000;b.velocity.x+=")
r("const vise=sol?(pl<.985?","const vise=sc.bas?1:sol?(pl<.985?")
r("h.x+this.vise*22,h.y+2,'halo'","h.x+this.vise*22,h.y+(this.bas?16:2),'halo'")
r("h.x+s*18,h.y-14,'galet'","h.x+s*18,h.y-(this.bas?-8:14),'galet'")
# 29 : le bloc poussé écrase les serpents ; à l'arrêt, il leur barre la route
r("  this.plaque=this.add.image(3990,786,'plaque')","""  this.ecrase_=()=>{const c=this.caisse,b=c.body;for(const o of this.ombres){if(!o.aspic||o.mort||!o.active||!o.body.enable||Math.abs(o.x-c.x)>58||Math.abs(o.y-c.y)>56)continue;
    if(Math.abs(b.velocity.x)>14||b.velocity.y>60){o.mort=1;o.body.enable=false;this.ombres=this.ombres.filter(q=>q!==o);son(120,.25,'square',.09,.5);son(70,.3,'sine',.12,.6);this.eclat(o.x,o.y,0xc9a13b,18);this.gain(o.x,o.y-30,50);jeuPts.chasse++;this.lache(o.x,o.y-14);this.cameras.main.shake(80,.003);this.tweens.add({targets:o,scaleY:.05,y:o.y+16,alpha:0,duration:360,onComplete:()=>o.destroy()})}
    else{o.s=Math.sign(o.x-c.x)||1;o.x=c.x+o.s*59}}};
  this.plaque=this.add.image(3990,786,'plaque')""")
r("  const c=this.caisse;if(!this.porte3.o&&c.x>3972&&c.y<800){","  const c=this.caisse;this.ecrase_();if(!this.porte3.o&&c.x>3972&&c.y<800){")
# 23 : menuiserie de Jérusalem. Les caisses ont un cadre entier au lieu d'une barre de travers ;
# les estrades ont une poutre, des poteaux qui la portent et deux liens d'angle
i=s.index("f(boite,x+(i+.5)*l/a,y+h/2,27,l/a-14,12,6,'#4f372f'");j=s.index(";veine_=0}}",i)
s=s[:i]+"""(()=>{const X=x+(i+.5)*l/a,L=l/a-2,e=11,c=['#5a3d30','#9a7050'];f(boite,X,y+e/2+1,28,L,e,9,...c,{arr:2.4});f(boite,X,y+h-e/2-1,28,L,e,9,...c,{arr:2.4});for(const k of[-1,1])f(boite,X+k*(L/2-e/2),y+h/2,28.5,e,h-e*2+3,9,...c,{arr:2.4});for(let Y=y+e+22;Y<y+h-e-8;Y+=24)f(boite,X,Y,25,L-e*2,2.4,3,'#3c2822','#4f372c',{arr:.8})})()"""+s[j:]
i=s.index("    for(const a of[14,l-14]){om_(x+a,1000,-44,17,8);");j=s.index("}}});",i)
s=s[:i]+"""    f(boite,x+l/2,y+22,-28,l-10,15,16,'#5f4133','#9b7252',{arr:3});
    for(const a of[17,l-17]){const c=['#573a2e','#94694b'],k=a<l/2?1:-1,h=1000-y-15;om_(x+a,1000,-28,20,9);f(boite,x+a,y+15+h/2,-30,15,h,15,...c,{arr:3});f(boite,x+a,994,-30,25,12,25,'#4b332a','#80593f',{arr:3});f(boite,x+a+k*17,y+45,-29,8,48,9,...c,{arr:2.4,r:[0,0,k*.78]})"""+s[j:]
# le coffrage de la fosse reste sous le niveau de la rue
r("f(boite,ZJ(1560),1330,-90,170,700,10,'#2b1c1a','#6b4a30');","f(boite,ZJ(1560),1362,-90,170,700,10,'#1c1214','#4a3226');")
# 30 : un temps pour répondre, une fois les parchemins ouverts. Facile : aucun ; les voix et les fenêtres l'arrêtent
r("const deroule=()=>{g.ouvert=1;g.p=0;","const deroule=()=>{g.ouvert=1;g.p=0;g.t=g.T;")
r("  const indice=()=>{","""  g.T=difficulte.k==='facile'?0:difficulte.k==='difficile'?15000:30000;
  const temps=dt=>{if(!g.T)return;if(!g.j){g.j=[this.add.rectangle(g.x,g.y+47,164,11,0x2a1a22,.85),this.add.rectangle(g.x-79,g.y+47,158,6,0xffd34d).setOrigin(0,.5)];g.j.forEach((o,i)=>o.setDepth(21.7+i*.1))}
   const vu=g.ouvert&&!fini();g.j.forEach(o=>o.setVisible(!!vu));if(!vu)return;const s0=Math.ceil(g.t/1000);if(!voix.on)g.t-=dt;const k=Math.max(0,g.t/g.T),s1=Math.ceil(g.t/1000);g.j[1].setScale(k,1).setFillStyle(k<.2?0xff6b4a:k<.5?0xffa53d:0xffd34d);
   const pres=Math.abs(h.x-g.x)<620;if(s1!==s0&&s1<6&&s1>0&&pres)son(880,.05,'square',.03,1);if(g.t<=0){scelle();if(pres){son(300,.4,'triangle',.09,.5);indice('Trop tard ! Reviens au milieu')}}};
  const indice=(m='Reste au milieu')=>{""")
r("this.add.text(g.x,g.y+62,'Reste au milieu',","this.add.text(g.x,g.y+62,m,")
r("indice=(m='Reste au milieu')=>{g.mq?.destroy();if(difficulte.k==='difficile')return;","indice=(m='Reste au milieu')=>{g.mq?.destroy();if(difficulte.k==='difficile'&&m[0]==='R')return;")
r("maj=(_,dt)=>{if(fini()||!g.b[0].active)return this.events.off('update',maj);if(this.busy||!h.body||g.ouvert)return;","maj=(_,dt)=>{if(fini()||!g.b[0].active){g.j?.forEach(o=>o.destroy());g.j=0;g.T=0;return this.events.off('update',maj)}if(this.busy||!h.body)return;temps(dt);if(g.ouvert)return;")
r("this.gain(x,y-46,25);ok(g.n);","g.t=g.T;this.gain(x,y-46,25);ok(g.n);")
