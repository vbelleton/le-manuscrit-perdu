# 1.5.0 suite : paysages de Jérusalem, personnages mieux distincts et aperçu, page des psaumes
import re as _re
# ---- la ville vue de loin, dans l'intro et depuis la rue
r("{d:'car',q:'heros',a:'toi',t:'J’ai rêvé de quelqu’un. Qu’est-ce qu’il m’a dit, déjà ?'}]","{d:'car',q:'heros',a:'toi',t:'J’ai rêvé de quelqu’un. Qu’est-ce qu’il m’a dit, déjà ?'},\n {d:'jerusalem',q:'0',a:'prof',t:'Voilà Jérusalem.',ms:3200},{d:'jerusalem',q:'heros',a:'toi',t:'C’est encore plus beau que sur les photos !',ms:3000}]")
r(" const z=el('canvas');z.width=W;z.height=H;const Z=z.getContext('2d');let t0=0;",rd('vue_jeru.js')+" const z=el('canvas');z.width=W;z.height=H;const Z=z.getContext('2d');let t0=0;")
r("R.forEach(([x,h,t],i)=>E.maison(","const vue=(x,m=0)=>x>250-m&&x<1330+m||x>3560-m&&x<4260+m;R.forEach(([x,h,t],i)=>vue(x)||E.maison(")
r("semer(-200,8500,210,(x,i,h)=>E.maison(","semer(-200,8500,210,(x,i,h)=>vue(x,520)||E.maison(")
r("semer(-500,8900,300,(x,i,h)=>E.maison(","semer(-500,8900,300,(x,i,h)=>vue(x,900)||E.maison(")
r("f(demi,3900,420,-1500,300,300,300,'#d89a2b','#fff0b0');f(cyl,3900,500,-1500,310,200,310,'#4f8fa8','#a9dbe2');f(boite,3900,700,-1500,820,300,500,'#d9c49a','#fff2d0',{arr:20});",rd('vue_jeru3.js'))
r("for(let x=-300;x<7500;x+=400)f(boite,x,870,-250,402,280,30,'#a98256','#ecd3a4',{arr:4,ech:1});","for(let x=-300;x<7500;x+=400)[500,900,1300,3700,4100].includes(x)||f(boite,x,870,-250,402,280,30,'#a98256','#ecd3a4',{arr:4,ech:1});f(boite,1415,870,-250,176,280,30,'#a98256','#ecd3a4',{arr:4,ech:1});")
# ---- des silhouettes différentes
r("  const pose=p=>{if(robe)robe.scale.z",rd('tenues.js')+"  const pose=p=>{if(robe)robe.scale.z")
def q_(k,a,b):
    global s
    i=s.index("{k:'"+k+"'");j=s.index("}}",i);t=s[i:j];assert a in t,(k,a);s=s[:i]+t.replace(a,b,1)+s[j:]
q_('david',"harpe:1","harpe:1,toison:1,large:.93,tete:1.07")
q_('daniel',"bandeau:'#e0b04a'","bandeau:'#e0b04a',bonnet:'#e0b04a',rouleau:1,large:.96")
q_('ruth',"ble:1","ble:1,cheveux:'#2a1a14',panier:1,large:.92")
q_('moise',"baton:1","baton:1,longue:1,tables:1,large:1.12")
q_('anne',"voile:'#f7e6f5'","voile:'#f7e6f5',cheveux:'#4a2418',chale:'#f08ab8',large:.95")
q_('salomon',"couronne:1","couronne:1,cape:'#8a1f3f',large:1.08")
q_('asaph',"harpe:1","turban:'#fff4dc',cymbales:1,large:1.05")
# ---- choisir en voyant le personnage en grand
i=s.index(" ouvre(suite){$('pause').classList.remove('neuf');panneau(");j=s.index("continuer(c,suite)})}};",i)+len("continuer(c,suite)})}};")
s=s[:i]+rd('choix.js')+s[j:]
# ---- la page des psaumes
r("const PSAUMES=",rd('psautier.js')+"const PSAUMES=");0 and r("let bravoT;",rd('psautier.js')+"let bravoT;")
r(" lit(l,{suivi,vite,leger,prio,qui,nu=1}={}){"," lit(l,{suivi,vite,leger,prio,qui,nu=1}={}){if(!vite)for(const x of l)if(x?.ref)psautier.gagne(x.ref);")
r("bilan(N=1){const B=BILANS[N],","bilan(N=1){const B=BILANS[N];for(const v of B.v)psautier.gagne(v.ref);const ")
r("if(A3){const mi=el('button','Mes instruments');","{const mp=el('button','Mes psaumes');mp.onclick=()=>fermer(()=>psautier.ouvre(()=>partie.va()));d.append(mp)}if(A3){const mi=el('button','Mes instruments');")
r("ins:instru.vus,","ins:instru.vus,psa:[...psautier.vus],")
r("instru.vus=L(o.ins,40)","psautier.charge(o.psa);instru.vus=L(o.ins,40)")
r("trouve(i,suite){const I=INSTR[i];","trouve(i,suite){const I=INSTR[i];psautier.gagne('Psaume '+I.ps);")
r('<button id="persos" style="background:#fff4dc26">Personnages</button>','<button id="persos" style="background:#fff4dc26">Personnages</button><button id="mespsaumes" style="background:#fff4dc26">Psaumes</button>')
r("$('persos').onclick=","$('mespsaumes').onclick=()=>{if(!window.partie?.h)return;$('mespsaumes').blur();psautier.ouvre()};$('persos').onclick=")
r('</style><meta name="robots"',""".apercu{display:grid;grid-template-columns:minmax(190px,280px) 1fr;gap:20px;align-items:start}.apercu .scene{position:relative;text-align:center;background:radial-gradient(circle at 50% 38%,#fff8e6,#e9cf98);border-radius:18px;padding:8px 8px 14px}.apercu .scene canvas{width:min(100%,236px);display:block;margin:auto}.apercu .scene b{display:block;font:400 28px/1 Lalezar,sans-serif;margin:2px 0 8px}.apercu .scene p{margin:0 6px 10px;font-size:16px;line-height:1.35;min-height:4.1em}.apercu .troupe{margin:0}.apercu .scene button:disabled{background:#e3cf9f;color:#5a4030;opacity:1}
@media(max-width:640px){.apercu{grid-template-columns:1fr}.apercu .scene canvas{width:150px}.apercu .scene p{min-height:0}}
.psautier{display:grid;grid-template-columns:repeat(auto-fill,minmax(92px,1fr));gap:8px;margin:12px 0}.psautier button{min-height:64px;padding:6px 4px;background:#fff8e6;border-radius:12px;display:flex;flex-direction:column;align-items:center;justify-content:center;line-height:1.1}.psautier button b{font:400 27px/1 Lalezar,sans-serif}.psautier button span{font-size:12.5px;font-weight:400}.psautier button:disabled{background:#d9c08e;opacity:.75}.psautier button.entier{box-shadow:inset 0 0 0 3px #ffb52e}
.jaugep{height:14px;border-radius:9px;background:#d9c08e;overflow:hidden;margin:6px 0 4px}.jaugep i{display:block;height:100%;background:linear-gradient(90deg,#35c9b5,#ffd34d);border-radius:9px}
#gagne{position:absolute;left:50%;top:50%;transform:translate(-50%,-50%);background:#ffd34d;color:#2a2047;font-weight:700;border-radius:20px;padding:6px 16px;white-space:nowrap;opacity:0;pointer-events:none}#gagne.vu{animation:gagne 3s ease-out}@keyframes gagne{0%{opacity:0;transform:translate(-50%,40%)}12%,82%{opacity:1;transform:translate(-50%,-50%)}100%{opacity:0;transform:translate(-50%,-50%)}}
</style><meta name="robots\"""")
r("b.replaceChildren(el('b',t));if(t===","b.replaceChildren(el('b',t));if(t.length>17)b.firstChild.style.fontSize='min(8.5vw,84px)';if(t===")
