# ticket 61 (Jonathan) : les serpents tentent de mordre si on s'approche trop, les animaux sont un peu agressifs à l'approche, Goliath parle à l'arrivée du héros, pas quand il est vaincu
# ---- serpents : à moins de 170 px, de temps en temps (toutes les 2,6 à 4,4 s, plus rarement en facile), le serpent se dresse en sifflant 380 ms, puis s'élance vers le héros ; la morsure coûte un cœur via blesse() (recul + invulnérabilité habituels), jamais plus. À l'approche, il patrouille aussi plus vite (96 au lieu de 62). Les deux boucles (Monde.vie et le désert) sont remplacées.
r("for(const o of this.serp){if(o.x<o.a)o.s=1;if(o.x>o.b)o.s=-1;o.body.setVelocityX(o.s*62);o.setFlipX(A3?o.s<0:o.s>0)}",
"""for(const o of this.serp){const T_=this.time.now,D=h.x-o.x,A=Math.abs(D),pr=A<170&&Math.abs(h.y-o.y)<80&&!o.mort;
  if(o.elan>T_){o.body.setVelocityX(o.s*360);if(!o.touche&&A<58&&Math.abs(h.y-o.y)<64){o.touche=1;this.blesse(o.x)}}
  else if(o.mord>T_){o.body.setVelocityX(0)}
  else{if(o.x<o.a)o.s=1;if(o.x>o.b)o.s=-1;
   if(pr&&T_>(o.mord_||0)&&h.body.blocked.down){o.mord_=T_+(typeof difficulte!=='undefined'&&difficulte.k==='facile'?4200:2600)+Math.random()*1800;o.mord=T_+380;o.elan=T_+760;o.touche=0;o.s=Math.sign(D)||1;o.body.setVelocityX(0);o.setTint(0xffd34d);this.time.delayedCall(760,()=>o.active&&o.clearTint());son(1500,.2,'sawtooth',.04,1.9)}
   else o.body.setVelocityX(o.s*(pr?96:62))}
  o.setFlipX(A3?o.s<0:o.s>0)}""",2)
# ---- lions : déjà rugissants puis chargeants (ticket 51) ; à l'approche, ils se tournent maintenant vers le héros au lieu de continuer leur patrouille dos à lui. Les brebis/agneaux alliés de la vallée restent doux : ce sont les brebis du berger, pas des bêtes sauvages.
r("if(o.ch>T_){if(Math.abs(D)>30)o.s=vers;if(o.x<o.a+4&&o.s<0||o.x>o.b-4&&o.s>0)o.ch=0}o.body.setVelocityX(o.s*(o.ch>T_?",
"if(o.ch>T_){if(Math.abs(D)>30)o.s=vers;if(o.x<o.a+4&&o.s<0||o.x>o.b-4&&o.s>0)o.ch=0}else if(pr&&A>90)o.s=vers;o.body.setVelocityX(o.s*(o.ch>T_?")
# ---- Goliath, petite scène d'arrivée (précision de Jonathan) : quand il voit David, il se tourne vers lui, fait un geste de menace et lui parle (sa réplique et sa voix existantes, qui:'geant', en priorité, aucun nouveau clip) ; pendant la réplique il n'attaque pas et ne blesse pas (état e=3, le contact et les pierres ne comptent qu'en e=1), le joueur reste libre de bouger et peut écourter la scène en s'approchant franchement ; après la réplique, le combat commence. Une seule fois, et à la chute on coupe sa phrase si elle joue encore : il ne parle pas vaincu.
r("if(g.e===0){if(h.x>6130&&h.y>800){g.e=1;g.c=-3800;this.cameras.main.shake(400,.005);dit('« Suis-je un chien, pour que tu viennes à moi avec des bâtons ? »',5200,'geant')}return}if(g.e!==1)return;",
"""if(g.e===0){if(h.x>6130&&h.y>800){g.e=3;g.c=0;g.setFlipX(h.x<g.x);g.body.setVelocityX(0);this.cameras.main.shake(400,.005);son(58,1.1,'sawtooth',.13,.6);this.tweens.add({targets:g,scaleX:1.06,scaleY:1.06,duration:280,yoyo:true,repeat:1});voix.coupe();ligne.vide();dit('« Suis-je un chien, pour que tu viennes à moi avec des bâtons ? »',5200,'geant')}return}
  if(g.e===3){g.setFlipX(h.x<g.x);g.body.setVelocityX(0);g.c+=dt;if(g.c>=5200||(g.c>900&&Math.abs(h.x-g.x)<230)){g.e=1;g.c=0;g.setScale(1);dit('Le combat commence !',2200)}return}
  if(g.e!==1)return;""")
r("chute_(){const g=this.g;g.e=2;",
"chute_(){const g=this.g;if(ligne.vu?.qui==='geant'){voix.coupe();ligne.vide()}g.e=2;")
