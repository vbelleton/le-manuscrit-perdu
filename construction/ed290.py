# 2.32.0 : un toucher bref sur une flèche fait courir seul, un autre arrête (carré à la place de la flèche), appris dans le tutoriel ; le héros attrape le bord d'une plateforme et grimpe
def r(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:100])
    s=s.replace(a,b)
# --- course au toucher
r("if(k==='g'||k==='d'){k=sens(e);doigts.delete('garde')}else if(doigts.has('garde'))garde.t=performance.now();e.preventDefault();doigts.set(e.pointerId,k);",
"""if(k==='g'||k==='d'){k=sens(e);if(b&&!souris)brefs.add(e.pointerId);if(doigts.get('garde')===k){finGarde();course_.arrets++;brefs.delete(e.pointerId);e.preventDefault();const id=e.pointerId;arret=id;setTimeout(()=>{if(arret!==id)return;arret=0;doigts.set(id,k);montre()},260);return}doigts.delete('garde')}e.preventDefault();doigts.set(e.pointerId,k);""")
r(" finGarde=()=>{if(doigts.delete('garde'))montre()},"," arret=0,brefs=new Set(),finGarde=()=>{if(doigts.delete('garde'))montre()},")
r("const B=k=>document.querySelector('#tact [data-k='+k+']'),doigts=new Map(),montre=","let arret=0;const B=k=>document.querySelector('#tact [data-k='+k+']'),doigts=new Map(),montre=")
r(" arret=0,brefs="," brefs=")
r("garde=k=>{doigts.set('garde',k);","garde=k=>{doigts.set('garde',k);course_.departs++;")
r("||performance.now()-garde.t>10000&&(window.partie?.h?.body?.blocked.down||performance.now()-garde.t>13000))return finGarde()",")return finGarde()")
r("garde.t=performance.now();","")
r("lache=e=>{const k=doigts.get(e.pointerId);if(!doigts.delete(e.pointerId))return;if(TOUCHE&&e.type==='pointercancel'&&(k==='g'||k==='d')",
"lache=e=>{const k=doigts.get(e.pointerId);if(arret===e.pointerId)arret=0;const bref=brefs.delete(e.pointerId)&&performance.now()-nes.get(e.pointerId)<230;if(!doigts.delete(e.pointerId))return;if(TOUCHE&&(e.type==='pointercancel'||bref)&&(k==='g'||k==='d')")
r("B(k).classList.toggle('tenu',!!v)}B('z')","B(k).classList.toggle('tenu',!!v);if(k==='g'||k==='d'){const q=doigts.get('garde')===k;B(k).classList.toggle('seul',q);B(k).setAttribute('aria-label',q?'S’arrêter':k==='g'?'Gauche':'Droite')}}B('z')")
r("const touche_c=(...L)","const course_={departs:0,arrets:0};\nconst touche_c=(...L)")
r("#tact svg{width:28px;height:28px;pointer-events:none}","#tact svg{width:28px;height:28px;pointer-events:none}#tact .seul{position:relative}#tact .seul svg{visibility:hidden}#tact .seul::after{content:'';position:absolute;left:50%;top:50%;width:24px;height:24px;margin:-12px 0 0 -12px;border-radius:5px;background:#fff4dc;pointer-events:none}")
r("[clavier.nomAction('g'),clavier.nomAction('d')]],['Sauter'","[clavier.nomAction('g'),clavier.nomAction('d')],d?'Un toucher : il court seul. Un autre : il s’arrête':''],['Sauter'")
# --- tutoriel
r("  if(x<520)return[0,'Cours vers la droite.'];","""  // sur téléphone : lancer la course d'un toucher, puis l'arrêter
  if(x<900&&!this.arret_&&commandes_.liste()[0][2]){const c=this.cours0_??=course_.arrets;if(course_.arrets>c)this.arret_=t_();else return T.d&&document.querySelector('#tact .seul')?[['■'],'Il court tout seul ! Touche encore pour l’arrêter.']:[['▶'],'Touche une fois, sans rester appuyé.']}
  if(this.arret_&&t_()-this.arret_<2600)return'Bravo ! Tu peux aussi garder le pouce appuyé.';
  if(x<520)return[0,'Cours vers la droite.'];""")
r("l=typeof k==='string'?[]:commandes_.liste()[k[0]][1]","l=typeof k==='string'?[]:Array.isArray(k[0])?k[0]:commandes_.liste()[k[0]][1]")
r("class Tuto extends Monde{","const t_=()=>performance.now();\nclass Tuto extends Monde{")
# --- accroche au bord
a=s.index("  if(b.velocity.y>-160&&!auSol){const cote=");e=s.index("\n",a)
s=s[:a]+"""  this.accroche_(t,g,d,auSol,dt)
 }
 // un saut un peu court : il attrape le bord, puis se hisse
 accroche_(t,g,d,auSol,dt){const h=this.h,b=h.body;let A=this.accro;
  if(A){const u=A.t+=Math.min(dt,50),fin=()=>{this.accro=0;b.setAllowGravity(true)};
   if(Math.abs(b.x-A.x)>60||Math.abs(b.y-A.y0)>150||this.ko>t||(A.c>0?g:d)||clavier.down('z')||T.z||u>1100)return fin();
   if(u<150){b.setVelocity(0,0);return}
   if(!A.m){A.m=1;b.setAllowGravity(true);b.setVelocityY(-Math.sqrt(3000*(b.bottom-A.y+10)));this.monte=0}
   if(auSol&&u>220||b.bottom<A.y+4&&b.velocity.y>=0&&(A.c>0?b.right>A.b+14:b.left<A.b-14))return fin();
   b.velocity.x=A.c*(b.bottom<A.y+3?190:40);return}
  if(auSol||b.velocity.y<=-160||this.ko>t||!(d||g)||d&&g)return;const c=d?1:-1;
  for(const[x,y,w]of this.sols){const e=b.bottom-y,q=c>0?x:x+w,z=c>0?q-b.right:b.left-q;if(e<=0||e>=84||z<-6||z>10)continue;
   if(e<44){if(z<6&&(c>0?b.blocked.right:b.blocked.left)){b.setVelocityY(-330);return}continue}
   if(this.bas||this.porte_?.i!=null)continue;
   // le bord doit être solide, et la place libre au-dessus
   const L=(X,Y,W,H)=>this.physics.overlapRect(X,Y,W,H,true,true).some(o=>o!==b&&o.enable&&(o.immovable||o.physicsType===1)&&this.dur_(o));
   if(!L(c>0?q+1:q-9,y+2,8,8)||L(c>0?q+3:q-31,y-70,28,64)||L(b.left+3,y-72,20,60))continue;
   this.accro={t:0,c,y,b:q,x:b.x,y0:b.y,m:0};this.salto=-1e9;this.vise=c;b.setAllowGravity(false);b.setVelocity(0,0);son(180,.12,'triangle',.08,1.3);this.eclat(q,y,0xf0dcae,6);return}"""+s[e:]
r("if(t<this.geste){w.b1=1.650;w.c1=.05}","if(sc.accro){const m=sc.accro.m,R={b1:m?1.5:2.75,b2:m?1.35:2.6,c1:m?.9:.2,c2:m?.9:.25,j1:m?1.5:.55,p1:m?1.7:.9,j2:m?.2:.15,p2:m?.8:.6,l:m?.3:.04,q:-.4,e1:.3,e2:.5,oa:.1,t:-.12,tw:0,v:0};for(const n in R)w[n]=(w[n]||0)+(R[n]-(w[n]||0))*.9}\n  if(t<this.geste){w.b1=1.650;w.c1=.05}")
r("creeHeros(x,y){releve_();","creeHeros(x,y){releve_();this.accro=0;")
