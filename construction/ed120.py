# 2.12.0 : se baisser au lieu de rétrécir, personnage cohérent, vrais modèles au départ, pains peints, réveil dans la chambre
r("// héros animé en temps réel","""// passer sous une pierre basse : on se baisse, chacun à sa façon. k = combien (0 debout, 1 tout en bas), ph = tours de pas, m = marche
//   canard : genoux pliés, buste droit, coudes en ailes ; course : plié en avant, une main sur la tête ; voute : dos rond, petits pas, main sur le genou
const BAISSE_={toi:'canard',elle:'course',david:'canard',daniel:'course',ruth:'course',anne:'voute',moise:'voute',salomon:'voute',asaph:'canard'},
 baisse_=(b,sty,k,ph,m,t)=>{const S=BAISSE_[sty]||'canard',R=S==='canard'?{D:.24,l:.5,t:.04,z:.11,p:.17}:S==='course'?{D:.34,l:.86,t:-.12,z:.05,p:.22}:{D:.38,l:.92,t:-.14,z:.06,p:.16};
  const D=.985-(.985-R.D)*k,l=R.l*k,pas=o=>{const u=((ph+o)%1+1)%1;return u<.5?[R.p*(1-4*u),0]:[R.p*(-1+4*(u-.5)),Math.sin((u-.5)*6.283)*.11]},[z1,h1]=m?pas(0):[.13*k,0],[z2,h2]=m?pas(.5):[-.13*k,0],A=b.jambes(D-h1,z1,z1,l),B=b.jambes(D-h2,z2,z2,l),s=Math.sin(ph*6.283)*(m?1:0),q=Math.sin(t/520)*(m?0:1);
  const w={j1:A.j1,p1:A.p1,j2:B.j2,p2:B.p2,e1:h1*2.4,e2:h2*2.4,l,t:R.t*k,v:0,y:0,z:s*R.z*k,tw:s*.1*k,tz:-s*R.z*.8*k,ty:.1*q,ch:s*.12+.1*q,q:-1,oj:(S==='canard'?.34:.1)*k,re:q};
  return Object.assign(w,S==='canard'?{b1:-.75,b2:-.75,c1:1.75,c2:1.75,oa:.42+s*.1,m1:.15,m2:.15}:S==='course'?{b1:2.35,c1:1.75,oa:.05,b2:-.35+s*.4,c2:1.2,m1:.25,m2:.7}:{b1:.95-s*.15,b2:-.5,c1:.35,c2:1.15,oa:-.1,m1:.4,m2:.5})};
// héros animé en temps réel""")
r("tas=0,air=false,eti=0,pla=1;","tas=0,air=false,eti=0,pla=1,bas_=0,vb_=0,phb=0;")
# la place sous la pierre se mesure avant de choisir la pose
_a="   // sous une plateforme basse, le personnage se tasse au lieu de la traverser\n";i_=s.index(_a);j_=s.index("\n",i_+len(_a));s=s[:i_]+"   if(1-pla>.012)sy=1+(sy-1)*.3;"+s[j_:]
r("   const sx=1/Math.sqrt(Math.max(.6,sy*pla));b.g.scale.set(sx,sy*pla,sx)}","   const sx=1/Math.sqrt(Math.max(.6,sy)),re_=Math.max(.9,Math.min(1,reste_));b.g.scale.set(sx,sy*re_,sx)}")
r("  // la réception : genoux qui plient","""  // sous une plateforme basse, il se baisse ; il anticipe d'un pas et ne se relève qu'une fois sorti
  let reste_=1;if(b.peint&&D3&&!sc.garde){const H=b.haut*TAILLE_,pied=h.body.bottom,top=h.body.top,a=h.x-17+Math.min(0,v.x)*.11,z=h.x+17+Math.max(0,v.x)*.11;let pl=1;for(const L of[[...(sc.physics.world.staticBodies.entries.length?sc.physics.world.staticBodies.entries:sc.physics.world.staticBodies)],[...sc.physics.world.bodies]])for(const o of L){if(!o.enable||o===h.body||!o.checkCollision.down||o.right<a||o.left>z||o.bottom>top+6||o.bottom<pied-H-2)continue;if(!o.immovable&&o.physicsType!==1)continue;pl=Math.min(pl,(pied-o.bottom-1)/H)}
   const vise=sol?(pl<.985?Math.min(1,.62+.4*Math.max(0,(1-pl)/.255)):0):Math.min(.8,Math.max(0,(1-pl)/.255));bas_+=(vise-bas_)*(1-Math.exp(-dt/(vise>bas_?55:130)));pla=pl;reste_=pl/(1-.255*bas_);phb+=vit*dt/1000/64;
   if(bas_>.01){const B=baisse_(b,sty,1,phb,sol&&vit>20,t),m=Math.min(1,bas_*1.05);for(const n in B)w[n]=(w[n]||0)+(B[n]-(w[n]||0))*m;w.be=0}}
  // la réception : genoux qui plient""")
# ---- « Qui part en voyage ? » : les vrais modèles du jeu, animés en direct (ils suivent donc toutes les mises à jour)
r("const v=el('canvas');v.width=432;v.height=456;const m=A3.bonhomme(p.q||TENUE,1);","const v=el('canvas');") if 0 else None
_i=s.index("m.g.rotation.y=k==='toi'?.4:-.4;");_j=s.index("b.type='button'",_i)
s=s[:_i]+"vivant_(m,v,k==='toi'?.5:-.5,k==='toi'?0:1);"+s[_j:]
r("// héros animé en temps réel","""// un personnage du jeu vivant dans une page : il respire, fait signe, court et passe sous une pierre comme dans les niveaux
const vivant_=(m,v,yaw,n)=>{const x=v.getContext('2d'),c=CORPS_(),V={},b=v.closest?.('button');let der=0,y=yaw,sty=n?'elle':'toi',t0=performance.now(),vu=0;const tour=t=>{if(!v.isConnected){if(vu||t-t0>3000)return;return requestAnimationFrame(tour)}if($('pan').hidden&&vu)return;vu=1;requestAnimationFrame(tour);if(t-der<32||document.hidden)return;const dt=Math.min(60,t-der);der=t;
  const B=v.parentElement,act=B?.matches(':hover,:focus-visible'),u=((t-t0)/1000+n*4.5)%9,F=calme.matches?0:act?1:u>4.5&&u<6.6?1:0,S=!F&&!calme.matches&&u>1&&u<3;let w=F?course((t-t0)/560,.92):debout_(m,t,n*2);if(S){const q=Math.min(1,(u-1)*3,(3-u)*3);w.b2+=(2.55-w.b2)*q;w.c2+=(.45+Math.sin(t/110)*.32-w.c2)*q;w.m2=.1}
  souple_(c,V,w,dt,F?34:60,!F&&!S,LENT_);const but=F?(yaw>0?1.05:-1.05):yaw+Math.sin(t/2600+n)*.18;y+=(but-y)*(1-Math.exp(-dt/140));m.g.rotation.y=y;m.pose({...c,f:t*.009,be:S||act?-1:0});x.clearRect(0,0,v.width,v.height);A3.photo(m.g,72,76,v.width/72,x)};requestAnimationFrame(tour)};
// héros animé en temps réel""")
# ---- niveau d'un personnage : on arrive tel qu'on est, une lumière tourne, et on devient lui, du début à la fin, même si on revient
r("ro=sc.role&&!tresor.vus.includes(sc.role)?sc.role:0,b=","ro=sc.role&&!sc.avant_?sc.role:0,b=")
r("A3.bonhomme(ro?{...TROUPE.find(p=>p.k===ro).q,harpe:0}","A3.bonhomme(ro?{...TROUPE.find(p=>p.k===ro).q,...tresor.vus.includes(ro)?{}:{harpe:0}}")
r("this.m=A3?heros3d(this):null;if(this.m)h.setVisible(false);","this.avant_=this.role&&D3&&!calme.matches?1:0;this.mue_=0;this.m=A3?heros3d(this):null;if(this.m)h.setVisible(false);")
r(" bouge(t,dt){const h=this.h,b=h.body,k=this.k;"," bouge(t,dt){const h=this.h,b=h.body,k=this.k;if(this.avant_)this.devient(dt);",)
r(" bouge(t,dt){const h=this.h,b=h.body,k=this.k;if("," devient(dt){const h=this.h,u=this.mue_+=dt;if(u<900)return;if(!this.mue){this.mue=1;[523,659,784,1047].forEach((f,i)=>son(f,.6,'sine',.07,1,i*.13));for(let i=0;i<14;i++){const o=this.add.image(h.x,h.y,'halo').setDepth(11).setScale(.12).setTint(i%2?0xffe2a0:0x9ff5e6),a0=i*.9;this.tweens.addCounter({from:0,to:1,duration:900,delay:i*22,onUpdate:q=>{const p=q.getValue(),r=58*Math.sin(p*3.14);o.setPosition(h.x+Math.cos(a0+p*7)*r,h.y+44-p*110).setAlpha(Math.sin(p*3.14))},onComplete:()=>o.destroy()})}}if(u<1450)return;this.avant_=0;this.mue=0;this.m?.im.destroy();this.m=heros3d(this);this.eclat(h.x,h.y-10,0xfff3b8,26)}\n bouge(t,dt){const h=this.h,b=h.body,k=this.k;if(")
r("this.choisit(p);son(660,.2)}","this.choisit(p);son(660,.2);if(partie.role&&partie.role!==p.k)setTimeout(()=>{txt.textContent=p.nom+(p.k==='toi'||p.k==='elle'?', c’est noté':' est prêt'+(p.q?.fille?'e':''))+'. Ici, tu gardes ce costume jusqu’à la fin du lieu.'},0)}")
# ---- le réveil a lieu dans la chambre, là où le rêve a commencé ; dans le car, on en parle à ses camarades
r("{d:'car',q:'0',a:'prof',t:'Réveille-toi, on arrive !'},","{d:'matin',q:'mere',a:'mere',t:'Réveille-toi, c’est l’heure ! Le car part bientôt.'},")
r(" combat:{gens:{toi:{x:330"," matin:{fond:()=>'matin_'+(elle_()?'heroine':'heros'),zoom:1.05,haut:.66,gens:{mere:{x:255,y:668,h:478,a:'1c',p:'a3'}},lum:{x:200,ombre:'#4a2a5a',f:.24,clair:'#ffd0a0',c:.2},apres:(X,u)=>{halo_(X,250,200,420,'#ffd9a8',.3);poussiere(X,u,'#fff0c8',14)}},\n combat:{gens:{toi:{x:330")
r("'fond_chambre_heroine'].forEach","'fond_chambre_heroine','fond_matin_heroine'].forEach")
r("const decor=(nom,o={})=>{","const decor=(nom,o={})=>{if(nom==='matin')nom='chambre';")
# ---- les pains : une vraie miche peinte, une croûte qui tombe quand on en perd une, un rebond quand on en gagne
import base64,os
_p=base64.b64encode(open('/tmp/w/pain.webp','rb').read()).decode()
_i=s.index("function coeurs(n){");_j=s.index("\n",_i)
s=s[:_i]+"""function coeurs(n){const d=$('coeurs'),a=d.childElementCount?+d.dataset.n:n,N=Math.max(3,n);n=Math.max(0,n);d.dataset.n=n;while(d.childElementCount>N)d.lastChild.remove();while(d.childElementCount<N)d.append(el('i',null,'pain'));[...d.children].forEach((e,i)=>{e.classList.toggle('vide',i>=n);if(i>=n&&i<a||i>=a&&i<n){const k=i<n?'gagne':'perdu';e.classList.remove('gagne','perdu');void e.offsetWidth;e.classList.add(k)}});d.classList.toggle('dernier',n===1);d.setAttribute('aria-label','Courage : '+n+(n>1?' pains':' pain'))}"""+s[_j:]
r("#coeurs{display:flex;gap:4px;flex:none}#coeurs svg{width:28px;height:28px}","#coeurs{display:flex;flex:none;align-items:center;background:#3a2f60;border-radius:99px;padding:3px 12px 3px 8px}.pain{display:block;flex:none;width:40px;height:34px;margin-right:-2px;background:url(data:image/webp;base64,"+_p+") center/contain no-repeat;position:relative;filter:drop-shadow(0 2px 1px #0006);transition:filter .3s,opacity .3s}.pain.vide{filter:grayscale(1) brightness(.6);opacity:.38}.pain.gagne{animation:painG .5s}.pain.perdu{animation:painP .55s}#coeurs.dernier .pain:first-child{animation:painD 1.3s infinite}@keyframes painG{0%{transform:scale(.3)}55%{transform:scale(1.35) rotate(-8deg)}}@keyframes painP{0%{filter:none;opacity:1}35%{transform:translateY(-6px) rotate(14deg);filter:none;opacity:1}100%{transform:none}}@keyframes painD{50%{transform:scale(1.14)}}@media(prefers-reduced-motion:reduce){.pain{animation:none!important}}")
r("#coeurs{gap:1px}#coeurs svg{width:20px;height:20px}","#coeurs{padding:2px 9px 2px 5px}.pain{width:28px;height:25px;margin-right:-3px}")
r("pain.innerHTML=$('coeurs').innerHTML.match(/<svg.*?<\\/svg>/s)?.[0]||'';","pain.append(el('i',null,'pain'));")
