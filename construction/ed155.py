# ticket 61, demande 63 : serpents qui tentent de mordre, lions tournés vers le héros, Goliath parle quand il voit David
# il ne mord que sur son terrain (jamais pendant qu’on choisit un mot à côté) ; l’élan ne sort presque pas du terrain du serpent ; c'est le contact habituel qui blesse, sauter dessus reste possible
r("class Monde extends","""function serpents_(sc){const h=sc.h,t=sc.time.now,fa=difficulte.k==='facile';for(const o of sc.serp){const D=h.x-o.x,A=Math.abs(D),pr=A<180&&Math.abs(h.y-o.y)<80;
  if(o.elan>t){o.body.setVelocityX(o.s>0&&o.x>o.b+36||o.s<0&&o.x<o.a-36?0:o.s*(fa?270:350))}
  else if(o.garde_>t)o.body.setVelocityX(0);
  else{if(o.x<o.a)o.s=1;if(o.x>o.b)o.s=-1;
   if(pr&&t>(o.mord_||0)&&t>sc.invu&&!souffle.on&&sc.auSol_()&&h.x>o.a-50&&h.x<o.b+50){const q=fa?650:450;o.mord_=t+(fa?4600:3000)+Math.random()*1800;o.garde_=t+q;o.elan=0;o.s=Math.sign(D)||1;o.body.setVelocityX(0);o.setTint(0xffd34d);son(1500,.24,'sawtooth',.04,1.9);const e=o.scaleY,y=o.y;sc.tweens.add({targets:o,scaleY:e*1.22,y:y-5,duration:q*.45,yoyo:true,onComplete:()=>{if(o.mort)return;o.scaleY=e;o.y=y}});
    sc.time.delayedCall(q,()=>{if(o.mort||!o.active)return;o.clearTint();o.elan=sc.time.now+400})}
   else o.body.setVelocityX(o.s*(pr?90:62))}
  o.setFlipX(A3?o.s<0:o.s>0)}}
class Monde extends""")
r("for(const o of this.serp){if(o.x<o.a)o.s=1;if(o.x>o.b)o.s=-1;o.body.setVelocityX(o.s*62);o.setFlipX(A3?o.s<0:o.s>0)}","serpents_(this);",2)
# un lion se tourne vers le héros quand celui-ci approche, puis reprend sa ronde (il ne reste pas planté devant un passage)
r("const T_=this.time.now,D=this.h.x-o.x,A=Math.abs(D),vers=Math.sign(D)||1;","const T_=this.time.now,D=this.h.x-o.x,A=Math.abs(D),vers=Math.sign(D)||1;if(pr&&!o.pres&&(vers>0?o.x<o.b-30:o.x>o.a+30))o.s=vers;o.pres=pr;")
# Goliath : e = 3 pendant qu'il parle ; il n'attaque pas, ne blesse pas, et on ne passe pas derrière lui
r("g.e=1;g.c=-3800;this.cameras.main.shake(400,.005);dit(","g.e=3;g.c=0;this.cameras.main.shake(400,.005);son(58,1.1,'sawtooth',.13,.6);voix.coupe();ligne.vide();dit(")
r("return}if(g.e!==1)return;g.c+=dt;if(g.c<0)return;const k=g.c%3000;","return}if(g.e===3){g.c+=dt;if(h.x>g.x-120){h.x=g.x-120;if(h.body.velocity.x>0)h.body.setVelocityX(0)}if(g.c>1200&&(g.c>16000||ligne.vu?.qui!=='geant'&&!voix.on||h.x>g.x-240)){g.e=1;g.c=0;dit('Le combat commence !',2200)}return}if(g.e!==1)return;g.c+=dt;if(g.c<0)return;const k=g.c%3000;")
r("chute_(){const g=this.g;g.e=2;","chute_(){const g=this.g;ligne.q=ligne.q.filter(o=>o.qui!=='geant');if(ligne.vu?.qui==='geant'){voix.coupe();ligne.vide()}g.e=2;")
r("this.g.e<2&&h.x>7690","this.g.e!==2&&h.x>7690")
# recommencer la vallée après avoir eu la fronde arrêtait le jeu : l'étiquette « Lance » de la partie précédente était détruite mais encore utilisée
r("{lions:[],pris:0,rentre:0,fronde:0,","{mi:null,lions:[],pris:0,rentre:0,fronde:0,")
# il parle quand on le voit : le géant doit être à l'écran
r("h.x>6830&&h.y>800","h.x>7030&&h.y>800")
