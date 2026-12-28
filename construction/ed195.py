# ticket 111 : une étoile oubliée, et le joueur choisit de la chercher : une phrase dit de quel côté aller,
# puis une petite étoile et une flèche au bord de l'écran le guident, sans montrer la cachette.
# Seules comptent les étoiles que l'on peut encore atteindre d'ici.
r("class Base extends Phaser.Scene{","""const cap={e:null,
 proche(h,L){let m=null,d=1e9;for(const e of L||[])if(!e.pris){const q=Math.hypot(e.x-h.x,e.y-h.y);if(q<d){d=q;m=e}}return m},
 phrase(h,e,seule){const x=e.x-h.x,y=e.y-h.y,v=y<-120?'plus haut':y>120?'plus bas':'';return(seule?'Elle est ':'La plus proche est ')+(Math.abs(x)<240?'tout près d’ici':x>0?'devant toi':'derrière toi')+(v?', '+v:'')+'.'},
 distance:d=>d<700?'Tout près':d<2000?'Tu approches':'Loin',
 cache(){if(this.e&&!this.e.hidden)this.e.hidden=true},
 suit(s){s.capL_=s.capL_||(s.events.on('postupdate',()=>this.maj(s)),s.events.once('shutdown',()=>{this.cache();s.cherche_=0;s.capL_=0}),1)},
 maj(s){const h=s.h,c=s.cherche_&&!s.busy&&$('pan').hidden&&h?.body?this.proche(h,s.cherche_):null;if(!c)return this.cache();
  const v=s.cameras.main.worldView,r=s.game.canvas.getBoundingClientRect(),X=(c.x-v.x)/v.width,Y=(c.y-v.y)/v.height;if(!v.width||X>.03&&X<.97&&Y>.05&&Y<.95)return this.cache();
  if(!this.e){const e=this.e=el('div');e.id='cap';e.setAttribute('role','status');e.innerHTML='<svg viewBox="-32 -32 64 64" width="64" height="64" aria-hidden="true"><g><path d="M30 0L17 -9V9Z" fill="#ffd34d" stroke="#2a2047" stroke-width="3" stroke-linejoin="round"/></g><path d="M0 -15L4.4 -5 15 -4.6 6.8 2.4 9.4 13 0 7 -9.4 13 -6.8 2.4 -15 -4.6 -4.4 -5Z" fill="#ffd34d" stroke="#7a3d12" stroke-width="2.5" stroke-linejoin="round"/></svg><span></span>';document.body.append(e)}
  const e=this.e,x=Math.max(70,Math.min(r.width-70,X*r.width)),y=Math.max(r.height*.3,Math.min(r.height*.58,Y*r.height)),t=this.distance(Math.hypot(c.x-h.x,c.y-h.y));e.hidden=false;e.style.transform='translate('+(r.left+x|0)+'px,'+(r.top+y|0)+'px) translate(-50%,-50%)';
  e.querySelector('g').setAttribute('transform','rotate('+(Math.atan2(Y*r.height-y,X*r.width-x)*57.3|0)+')');const p=e.lastChild;if(p.textContent!==t)p.textContent=t}};
class Base extends Phaser.Scene{""")
r("const retour=retourEtoile_({sols:this.sols,etoiles:this.et,","this.cherche_=0;const ret_=et=>retourEtoile_({sols:this.sols,etoiles:et,")
r("mobiles:[...(this.barques||[]),...(this.nues||[])]});panneau(","mobiles:[...(this.barques||[]),...(this.nues||[])]}),la_=(this.et||[]).filter(e=>!e.pris&&ret_([e])),retour=la_.length>0;panneau(")
r("n.onclick=()=>fermer(reste);d.append(n)}c.append(d)})}","n.onclick=()=>{this.cherche_=la_;cap.suit(this);fermer(reste)};d.append(n);c.append(el('p',cap.phrase(this.h,cap.proche(this.h,la_),n_===1)))}c.append(d)})}")
i=s.index("</style>");s=s[:i]+"#cap{position:fixed;left:0;top:0;z-index:4;display:grid;justify-items:center;pointer-events:none}#cap[hidden]{display:none}#cap span{background:#2a2047e6;color:#ffe2a6;border-radius:12px;padding:2px 10px;font-weight:700;font-size:15px;white-space:nowrap}\n"+s[i:]
