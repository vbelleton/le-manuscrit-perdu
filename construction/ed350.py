# le boss du Temple (ticket 284, choix de Victor et Jonathan) : un faux ange de lumière (2 Corinthiens 11.14) qui se fissure à la
# première bonne réponse, puis se change à la deuxième en grand dragon rouge à sept têtes couronnées et dix cornes (Apocalypse 12.3).
# À la troisième, il est précipité (Apocalypse 12.9). Les dessins sont dans peints/boss_*.webp ; s'ils manquent, la fumée d'avant reste.
# Les questions, les voix, les blessures et la remise à zéro à l'entrée du Temple (ed337) ne changent pas.
def r(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:100])
    s=s.replace(a,b)
r("create(){this.n=8;Object.assign(this,","create(){this.n=8;for(const k of BOSS_IM)peints.charge(k);Object.assign(this,")
r("class Temple extends Monde{","""const BOSS_IM=['boss_ange','boss_ange_noir','boss_corps','boss_cou','boss_tete1','boss_tete2'],
 // par tête : attache du cou (x, y depuis le milieu du corps, au sol), taille, dessin (1 ou 2 grandes cornes), départ du cou ; la dernière est la plus grande, devant
 BOSS_TETES=[[74,-402,.21,1,35],[-2,-396,.23,2,-10],[142,-338,.22,1,85],[-88,-330,.23,1,-55],[178,-236,.2,2,105],[92,-262,.22,1,65],[-22,-206,.36,2,-20]];
class Temple extends Monde{""")
r("B.t=this.add.text(7060,434,'',{...MOTS,fontSize:'18px',wordWrap:{width:640}}).setOrigin(.5).setDepth(22);",
  "B.t=this.add.text(7095,434,'',{...MOTS,fontSize:'18px',wordWrap:{width:420}}).setOrigin(.5,1).setDepth(22);B.t.prise_=1;")
r("regarde(){const h=this.h,c=this.cameras.main,",
  "regarde(){if(this.bossU&&this.bossU.la&&!this.bossU.libre)return;const h=this.h,c=this.cameras.main,")
r("majBoss(t,dt){const B=this.bossU,c=this.cameras.main;if(!B)return;c.followOffset.x+=((B.la&&!B.fini?-Math.min(170,c.worldView.width*.17):0)-c.followOffset.x)*Math.min(1,dt/500);if(B.mort)return;",
  """bossDebout_(){return this.scale.height>this.scale.width},
 // le cadre du combat : le héros, les trois mots (x 6893 à 7297) et le boss entier, sous le bandeau ; le boss prend toute la hauteur libre
 cadreBoss(B,dt){const c=this.cameras.main,h=this.h,W=this.scale.width,H=this.scale.height;if(!B.la)return;
  if(B.libre){if(!B.rendu){B.rendu=1;this.zf=c.zoom/this.zb}c.followOffset.x*=Math.exp(-dt/350);return}
  const debout=this.bossDebout_(),hud=$('hud').getBoundingClientRect().bottom-this.game.canvas.getBoundingClientRect().top,pieds=debout?.64:.82,
   g=Math.min(6893,h.x-50),d=debout?7555:7700,libre=pieds*H-hud-8,but=Math.max(.42,Math.min(this.zb,W/(d-g),Math.max(Math.min(1,libre/300),libre/490)));
  B.X=debout?7385:7478;B.K=Math.min(debout?.84:1,libre/but/490);
  B.z=B.z?B.z+(but-B.z)*(1-Math.exp(-dt/300)):c.zoom;if(Math.abs(but-B.z)<.002)B.z=but;const z=B.z;
  c.setZoom(z);this.zf=z/this.zb;this.ciel.setDisplaySize(W/z+4,H/z+4).setPosition(W/2-W/z/2-2,H/2-H/z/2-2);
  const cx=Math.min((g+d)/2,7700-W/z/2),cy=670-(pieds-.5)*H/z;c.followOffset.set(h.x-cx,h.y-cy);
  const T_=B.t,cle=[T_.text,W,H,but.toFixed(2)].join('|');if(T_.text&&B.cle!==cle){B.cle=cle;const haut=670-490*B.K,
   x0=cx-W/but/2+14/but,y0=670-libre/but,tx=debout?cx:7095,bas=debout?haut-6:482,l=debout?Math.min(560,W/but-28/but):2*Math.min(7095-x0,B.X-185*B.K-7095);
   let f=Math.min(30,(debout?19:W<900?17:24)/but);for(;;f-=.5){T_.setFontSize(f);T_.setWordWrapWidth(l-26);if(T_.height<=bas-y0&&T_.width<=l||f*but<=13)break}
   T_.setPosition(tx,bas)}},
 // les morceaux peints ; rend faux tant que les dessins ne sont pas tous là
 monteBoss(B){if(B.G)return B.G;const P=BOSS_IM.map(k=>peints.charge(k));if(!this.renderer.gl||P.some(e=>!e.ok))return 0;BOSS_IM.forEach((k,i)=>{if(!this.textures.exists(k))this.textures.addImage(k,P[i].i)});
  const im=(k,p,x=.5,y=1)=>this.add.image(B.X||7478,670,k).setOrigin(x,y).setDepth(p).setAlpha(0);
  toile(this,'boss_nuit',256,256,c=>{const g=c.createRadialGradient(128,128,20,128,128,128);g.addColorStop(0,'rgba(20,4,16,.95)');g.addColorStop(.55,'rgba(20,4,16,.75)');g.addColorStop(1,'rgba(20,4,16,0)');c.fillStyle=g;c.fillRect(0,0,256,256)});
  const G=B.G={nuit:im('boss_nuit',3.8,.5,.5),gloire:im('halo',3.9,.5,.5).setBlendMode('ADD').setTint(0xffe2a0),corps:im('boss_corps',4.4),a:im('boss_ange',4.8),b:im('boss_ange_noir',4.81),T:[],d:0,mue:0,halo:[]};
  BOSS_TETES.forEach(([x,y,e,n,b],i)=>{const grand=i===6,p=4.1+i*.03+(grand?.4:0),R=Array.from({length:18},()=>new Phaser.Math.Vector2());
   G.T.push({x,y,e,b,n,i,grand,R,cou:this.add.rope(0,0,'boss_cou',null,R,true).setDepth(p).setAlpha(0),im:im('boss_tete'+n,p+.01,n===2?.71:.77,n===2?.79:.75),oeil:im('halo',p+.02,.5,.5).setBlendMode('ADD').setTint(0xff9a3c)})});
  // la lueur du rouleau, derrière lui, effacerait ses couleurs : elle baisse pendant le combat
  for(const o of this.children.list)if(o.texture?.key==='halo'&&o.depth>=20&&Math.abs(o.x-7540)<260)G.halo.push([o,o.alpha]);return G},
 // étape 0 : l'ange intact ; 1 : l'ange fissuré, l'ombre du dragon derrière lui ; 2 : le dragon
 peintBoss(B,t,dt){const G=B.G,K=B.K||1,X=(B.X||7478)+B.dx,k=B.k,e=B.manche,D=dt/1000,va=(v,c,s)=>v+(c-v)*(1-Math.exp(-D*s)),L=Math.min(1,k*1.4);
  G.fis=va(G.fis||0,e>0?1:0,3.2);if(e>1&&!B.fini&&!G.mue){G.mue=t;son(44,2.4,'sawtooth',.16,1.2);son(66,2,'sawtooth',.1,.9,.25);son(31,3,'sine',.2,1);this.cameras.main.shake(1300,.012)}
  const m=G.mue?Math.min(1,(t-G.mue)/1900):0;G.d=va(G.d,e>1?1:e>0?.42:0,e>1?1.5:1.1);
  const ch=B.fini?1-k:0,tombe=ch*ch*620,souffle=1+.012*Math.sin(t*.0019);
  for(const[o,a]of G.halo)if(o.active)o.setAlpha(a*(1-.85*L));
  G.nuit.setPosition(X,670-210*K).setDisplaySize(1020*K,980*K).setAlpha(L*(.12+.5*G.fis+.33*m));
  G.gloire.setPosition(X,670-250*K).setScale((2.9+.14*Math.sin(t*.0016))*K).setAlpha(L*.5*(1-G.fis));
  // l'ange flotte, ailes qui respirent ; à la mue il se tord et s'étire en fumée
  const f=Math.sin(t*.0013)*7*K-9*K,s=.5*K,tr=G.fis>.05&&!m?Math.sin(t*.045)*1.3*G.fis:0;
  for(const[o,a]of[[G.a,1],[G.b,G.fis]])o.setPosition(X-10*K+tr,670+f-(1-k)*40).setScale(s*souffle*(1-.35*m),s*(1+.01*Math.sin(t*.0019+1)+.3*m)).setRotation((B.dx||0)*.0028+m*.06*Math.sin(t*.03)).setAlpha(L*a*(1-Math.max(0,m-.25)/.75)*(o===G.a&&G.fis>.97?0:1));
  // le dragon : noir derrière l'ange, puis rouge et entier
  const v=G.d,c=Phaser.Display.Color.GetColor(...[[44,255],[18,255],[48,255]].map(([a,b])=>a+(b-a)*m)),al=L*(e>1||G.mue?Math.max(.94,m):Math.min(.94,v*2.24)),q=K*(.8+.2*Math.max(v*.9,m))*(1+.25*ch),coup=B.choc>t?1:0,mord=B.mord>t?1:0;G.coup=va(G.coup||0,coup,9);G.mord=va(G.mord||0,mord,11);
  G.corps.setPosition(X,674+tombe).setScale(.49*q*(1+.01*Math.sin(t*.0017)),.49*q*(1+.02*Math.sin(t*.0017+.6))).setTint(c).setAlpha(al);
  for(const o of G.T){const w=t*.001*(.9+o.i*.07)+o.i*1.9,lance=o.grand?G.mord:0,
    hx=X+(o.x+Math.sin(w)*13+G.coup*(34+o.i*5)-lance*95)*q,hy=670+(o.y+Math.cos(w*1.23)*10-G.coup*26+lance*40)*q+tombe*(.8+o.i*.06),bx=X+o.b*q,by=670-70*q+tombe,l=(o.grand?92:58)*q,z=l/177,r_=Math.sin(w*.8)*.09+G.coup*.45-lance*.22+ch*.9;
   // le cou part du corps, se cambre vers l'arrière et revient vers le héros
   const ax=bx+(o.x>60?70:46)*q,ay=by-(by-hy)*.55,dx=hx+(o.grand?78:52)*q,dy=hy+(o.grand?64:50)*q;
   o.R.forEach((p,j)=>{const u=j/17,w_=1-u;p.set((w_*w_*w_*bx+3*w_*w_*u*ax+3*w_*u*u*dx+u*u*u*hx)/z,(w_*w_*w_*by+3*w_*w_*u*ay+3*w_*u*u*dy+u*u*u*hy)/z)});
   o.cou.setScale(z).setAlpha(al).setColors(c);o.cou.setDirty();
   o.im.setPosition(hx,hy).setScale(o.e*q).setRotation(r_).setTint(c).setAlpha(al);
   const ex=(-.44+(o.n===1?-.06:0))*610*o.e*q,ey=-.355*500*o.e*q,co=Math.cos(r_),si=Math.sin(r_);o.oeil.setPosition(hx+ex*co-ey*si,hy+ex*si+ey*co).setScale(o.e*q*(.62+.1*Math.sin(t*.004+o.i))).setAlpha(al*(.95-.4*m))}
  // la fumée : elle monte pendant la mue, puis traîne au sol
  const fu=m&&m<1?Math.sin(m*Math.PI):0;B.f.forEach((o,i)=>{const z=i/31,a=t*.0009*(i%2?1:-1)+i*2.4;o.setPosition(X+Math.cos(a)*(60+150*(1-z)*(.6+fu))*K,670-(z*(70+370*fu))*K+Math.sin(a*1.3)*8).setScale((.55+.75*fu)*K).setRotation(a).setAlpha(L*(.16*G.fis*(1-z)+.8*fu))});
  B.e.forEach(o=>o.setAlpha(0))},
 majBoss(t,dt){const B=this.bossU,c=this.cameras.main;if(!B)return;this.cadreBoss(B,dt);if(B.mort)return;""".replace('return G},\n','return G}\n').replace('T_.setPosition(tx,bas)}},\n','T_.setPosition(tx,bas)}}\n').replace('this.scale.width},\n','this.scale.width}\n').replace('o.setAlpha(0))},\n','o.setAlpha(0))}\n'))
r("B.k+(B.fini?-dt/1600:B.la?dt/1900:0)","B.k+(B.fini?-dt/(B.G?2400:1600):B.la?dt/1900:0)")
r("if(B.fini&&!B.k){B.mort=1;for(const o of[...B.f,...B.e])o.destroy();return}",
  "if(B.fini&&!B.k){B.mort=1;for(const o of[...B.f,...B.e])o.destroy();if(B.G){const G=B.G;for(const[o,a]of G.halo)if(o.active)o.setAlpha(a);for(const o of[G.nuit,G.gloire,G.corps,G.a,G.b,...G.T.flatMap(o=>[o.cou,o.im,o.oeil])])o.destroy();B.G=0}return}")
r("*Math.min(1,dt/160);const X=B.x+B.dx,p=Math.sin(t*.0011)*10;","*Math.min(1,dt/160);if(B.la&&this.monteBoss(B))return this.peintBoss(B,t,dt);const X=B.x+B.dx,p=Math.sin(t*.0011)*10;")
r("bossRate(){dit(","bossRate(){this.bossU.mord=performance.now()+420;dit(")
# la victoire : il tombe, et le verset le dit
r("B.fini=1;jeuPts.plus(300);S.gros();","B.fini=1;jeuPts.plus(300);S.gros();son(52,2.2,'sawtooth',.13,.4);this.time.delayedCall(2500,()=>{if(B.t.active)B.t.setText('« Et il fut précipité, le grand dragon, le serpent ancien… »\\nApocalypse 12.9');this.time.delayedCall(6500,()=>{B.libre=1;if(B.t.active)B.t.setText('')})});")
# pendant le combat, l'annonce du temps (ed334) couvrirait le héros et le dragon : la barre de temps suffit
r("if(g.T)indice('Les mots s’effacent à la fin du temps affiché.',5200);","if(g.T&&!this.bossU)indice('Les mots s’effacent à la fin du temps affiché.',5200);")
