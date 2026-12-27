# 2.13.0 : plein écran dès le début, chaînes sur les mots, sphère à usage unique, définition, menu principal, étoiles manquantes, salles des langues aérées
import re as _re
# --- plein écran dès le titre et l'introduction ; message sans JavaScript
_svg=_re.search(r'<button id="ecran".*?</button>',s).group(0)
r('<div id="hud">',_svg.replace('id="ecran"','id="ecran0"')+'<div id="hud">')
r('noarchive"></head><body>','noarchive"></head><body><noscript><div class="sansjs"><b>Le manuscrit perdu</b><p>Pour jouer, active JavaScript dans les réglages de ton navigateur, puis recharge cette page.</p></div></noscript>')
r('#ecran svg{display:block}','''#ecran svg,#ecran0 svg{display:block}
#ecran0{display:none;position:fixed;top:max(12px,env(safe-area-inset-top));right:max(12px,env(safe-area-inset-right));z-index:9;width:48px;height:48px;padding:0;place-items:center;border-radius:12px;background:#2a2047cc;color:#fff4dc}
body:has(#titre:not([hidden])) #ecran0,body:has(#intro:not([hidden])) #ecran0{display:grid}
@media(max-width:900px){body:has(#pan:not([hidden])) #ecran0{display:none}}
#ecran0[aria-pressed=true]{background:#35c9b5;color:#10302b}
#reglb{display:none;position:fixed;top:max(12px,env(safe-area-inset-top));right:calc(max(12px,env(safe-area-inset-right)) + 56px);z-index:9;width:48px;height:48px;padding:0;place-items:center;border-radius:12px;background:#2a2047cc;color:#fff4dc}#reglb svg{display:block}body:has(#titre:not([hidden])) #reglb{display:grid}
.sansjs{position:fixed;inset:0;z-index:99;background:#211a3a;color:#fff4dc;display:grid;place-content:center;text-align:center;padding:28px;font:20px/1.45 Rubik,Arial,sans-serif}
.sansjs b{font-size:36px}.sansjs p{max-width:24em;margin:14px auto 0}
#pmanque{position:fixed;left:50%;bottom:44%;transform:translateX(-50%);width:min(90vw,20em);color:#2a2047;font:700 clamp(20px,4.4vw,30px)/1.25 Rubik,Arial,sans-serif;text-align:center;margin:0}
.manque{display:flex;align-items:center;justify-content:center;gap:9px;font-weight:700;font-size:20px;text-align:center}.manque svg{width:28px;height:28px;flex:none}''')
r("plein.bouton($('ecran'),1);","plein.bouton($('ecran'),1);plein.bouton($('ecran0'),1);")
# --- réglages : plus de choix de musique, mêmes curseurs dans les deux sens de l'écran, définition de l'image
r("const NIV=.6;try{if(AMBI[localStorage.musique2])musique.style=localStorage.musique2}catch{}","""const NIV=.6;
/* ---- définition de l'image : plus fine, ou plus légère pour un appareil lent */
const definition={k:(()=>{try{return localStorage.definition}catch{}})()||'auto',noms:{auto:'Automatique',haute:'Haute',moyenne:'Moyenne',basse:'Basse'},
 ratio(){const d=devicePixelRatio||1;return{haute:Math.max(1.5,Math.min(d,2.5)),moyenne:1,basse:.6}[this.k]||Math.min(d,1.75)},
 choix(){const d=el('div',null,'choix styles');d.append(el('span','Résolution'));for(const k in this.noms){const b=el('button',this.noms[k]);b.type='button';b.dataset.def=k;b.setAttribute('aria-pressed',k===this.k);b.onclick=()=>{this.k=k;try{localStorage.definition=k}catch{}document.querySelectorAll('[data-def]').forEach(x=>x.setAttribute('aria-pressed',x.dataset.def===k));b.blur()};d.append(b)}return d}};
const difficulte={k:(()=>{try{return localStorage.difficulte}catch{}})()||'normal',noms:{facile:'Facile',normal:'Normal',difficile:'Difficile'},
 choix(){const d=el('div',null,'choix styles');d.append(el('span','Difficulté des mots'));for(const k in this.noms){const b=el('button',this.noms[k]);b.type='button';b.dataset.diff=k;b.setAttribute('aria-pressed',k===this.k);b.onclick=()=>{this.k=k;try{localStorage.difficulte=k}catch{}document.querySelectorAll('[data-diff]').forEach(x=>x.setAttribute('aria-pressed',x.dataset.diff===k));b.blur()};d.append(b)}return d}};""")
r("d.append(musique.choix(),g);","d.append(g);")
r("$('styles').append(reglages());","{const R_=reglages();R_.append(definition.choix(),difficulte.choix());$('styles').append(R_)}")
r(".vol{grid-template-columns:auto minmax(0,170px) auto minmax(0,170px);margin:0}",".vol{margin:0}")
r("ratio=Math.min(devicePixelRatio||1,1.750),lent=0","defk=definition.k,ratio=definition.ratio(),lent=0")
r("if(L!==larg||H!==haut){larg=L;","if(defk!==definition.k){defk=definition.k;ratio=definition.ratio();lent=0;larg=0}if(L!==larg||H!==haut){larg=L;")
r("if(lent>90&&ratio>1){","if(lent>90&&ratio>1&&defk==='auto'){")
# --- pause : retour au menu principal, et recommencer vraiment ce niveau
r("""const r=el('button','Recommencer');r.onclick=()=>!r.sur?(r.sur=1,r.textContent='Quitter ce niveau ? Appuie encore'):fermer(()=>{voix.coupe();ligne.vide();musique.arrete();$('titre').hidden=false;jeu.registry.set('direct',0);partie.scene.start('jerusalem');reprise_();$('jouer').focus()});const d=el('div',null,'choix');d.append(b);""",
"""const mn=el('button','Menu principal');mn.id='menup';mn.onclick=()=>fermer(()=>{voix.coupe();ligne.vide();musique.arrete();souffle.charge(souffle.v);$('titre').hidden=false;$('titre').classList.remove('regl');jeu.registry.set('direct',0);partie.scene.start('jerusalem');reprise_();($('suite').hidden?$('jouer'):$('suite')).focus()});
 const r=el('button','Recommencer ce niveau');r.onclick=()=>!r.sur?(r.sur=1,r.textContent='Tout reprendre au début ? Appuie encore'):fermer(()=>{voix.coupe();ligne.vide();jeuPts.raz();jeu.registry.set('direct',1);partie.scene.start(partie.scene.key)});const d=el('div',null,'choix');d.append(b,mn);""")
r("d.append(plein.bouton(el('button')))}c.append(d,reglages())","d.append(plein.bouton(el('button')))}const R_=reglages();if(D3)R_.append(definition.choix(),difficulte.choix());c.append(d,R_)")
# --- salles des langues : plus d'air entre les mots
r("const b=this.blocs(E.choix.map((c,i)=>[c,E.x+(i-1)*122,g-146])","const b=this.blocs(E.choix.map((c,i)=>[c,E.x+(i-1)*(E.pas||144),g-146])")
r(".setScale(E.droite===1?.76:1,1).setDepth(3);const HF",".setScale(E.large||1.1,1).setDepth(3);const HF")
r("[['latin',ZJ(3300)],['grec',ZJ(3420)],['hébreu',ZJ(3540)]]","[['latin',ZJ(3280)],['grec',ZJ(3420)],['hébreu',ZJ(3560)]]")
r("[['maison',3400,850],['zèle',3510,850],['marché',3620,850]]","[['maison',3380,850],['zèle',3510,850],['marché',3640,850]]")
# --- les mots enchaînés : on reste dessous, les chaînes cèdent, puis on frappe
i=s.index(" blocs(l,ordre,ok,fin,faux){");j=s.index("\n allume(l){",i)
s=s[:i]+""" blocs(l,ordre,ok,fin,faux){const h=this.h,g={n:0};
  if(!this.textures.exists('maillon')){toile(this,'maillon',26,18,c=>{c.lineCap='round';for(const[k,w]of[['#1d1830',8],['#8d93a8',5],['#d9dfee',1.6]]){c.strokeStyle=k;c.lineWidth=w;c.beginPath();c.ellipse(13,k==='#d9dfee'?8.2:9,8.6,4.6,0,k==='#d9dfee'?3.4:0,k==='#d9dfee'?5.6:7);c.stroke()}});
   toile(this,'cadenas',34,40,c=>{c.lineCap='round';c.strokeStyle='#1d1830';c.lineWidth=9;c.beginPath();c.arc(17,15,8,3.14,0);c.stroke();c.strokeStyle='#aab1c4';c.lineWidth=4.5;c.stroke();const q=c.createLinearGradient(0,14,0,38);q.addColorStop(0,'#ffd873');q.addColorStop(1,'#a8641f');c.fillStyle=q;c.strokeStyle='#1d1830';c.lineWidth=3;c.beginPath();c.roundRect(4,15,26,22,6);c.fill();c.stroke();c.fillStyle='#1d1830';c.beginPath();c.arc(17,24,3.2,0,7);c.fill();c.fillRect(15.6,25,2.8,6)})}
  const libre=b=>!b.ch.length||b.libre;
  g.b=l.map(([m,x,y=850])=>{const b=this.physics.add.staticImage(x,y,'mot').setDepth(6),t=this.add.text(x,y+3,m,{...POLICE,fontSize:'20px'}).setOrigin(.5).setDepth(22);if(t.width>98)t.setFontSize(20*98/t.width);b.m=m;b.p=0;b.ch=[];
   for(const dy of[-21,24])for(let i=0;i<7;i++)b.ch.push(Object.assign(this.add.image(x-48+i*16,y+dy,'maillon').setDepth(22.5).setScale(.8,i%2?.42:.8),{sx:.8,sy:i%2?.42:.8,rg:i}));b.ch.push(Object.assign(this.add.image(x,y+29,'cadenas').setDepth(23).setScale(.62),{sx:.62,sy:.62,rg:7}));for(const o of b.ch){o.x0=o.x;o.y0=o.y}
   this.physics.add.collider(h,b,()=>{if(!(h.body.touching.up&&b.body.touching.down)||b.attend>this.time.now||g.n>=ordre.length)return;b.attend=this.time.now+500;b.y=y;t.y=y+3;
    if(!b.fait&&!b.libre){ // encore enchaîné : les maillons tintent, rien n'est validé
     for(const[f,q]of[[1760,0],[2350,.05],[1320,.11]])son(f,.14,'square',.018,.8,q);for(const o of b.ch)this.tweens.add({targets:o,x:o.x0+(o.rg%2?3:-3),duration:45,yoyo:true,repeat:3,onComplete:()=>b.libre||o.setX(o.x0)});let d=0;try{d=+localStorage.chaines||0;localStorage.chaines=d+1}catch{}
     if(d<6&&difficulte.k!=='difficile'){g.mq?.destroy();const e=g.mq=this.add.text(x,y+62,'Reste dessous',{...POLICE,fontSize:'16px',color:'#ffe2a6',stroke:'#2a2047',strokeThickness:5}).setOrigin(.5).setDepth(24);this.time.delayedCall(2200,()=>e.destroy())}if(!d)dit('Ce mot est enchaîné. Reste un instant dessous : ses chaînes vont céder.',5200);return}
    this.tweens.add({targets:[b,t],y:'-=7',duration:90,ease:'Sine.out',yoyo:true,onComplete:()=>{b.y=y;t.y=y+3}});if(b.fait)return;g.mq?.destroy();
    if(m===ordre[g.n]){g.n++;b.fait=1;b.setTint(0x9ff5e6);this.eclat(x,y-20,0xffe2a6,12);son(440+g.n*90,.4);this.gain(x,y-46,25);ok(g.n);if(g.n===ordre.length){for(const q of g.b)if(!q.fait&&!q.libre)tombe(q);S.gros();jeuPts.plus(100);this.epreuve(g.err,x,y-60);this.soigne();fin()}}
    else{S.non();g.err=1;jeuPts.err++;b.setTint(0xff8f7a);this.tweens.add({targets:[b,t],x:'+=5',duration:45,yoyo:true,repeat:3});b.attend=this.time.now+900;b.libre=0;this.time.delayedCall(700,()=>{if(b.fait)return;b.clearTint();remet(b)});faux?.()}});return b});
  // les maillons cèdent, tombent et disparaissent
  const tombe=b=>{b.p=0;b.libre=1;for(const o of b.ch){this.tweens.killTweensOf(o);o.clearTint();this.tweens.add({targets:o,x:o.x0+(o.x0-b.x)*.35+(o.rg%3-1)*9,y:o.y0+64+o.rg*5,angle:(o.rg%2?1:-1)*(70+o.rg*16),alpha:0,duration:430+o.rg*22,ease:'Quad.in'})}},
   remet=b=>{b.libre=0;b.p=0;for(const o of b.ch){this.tweens.killTweensOf(o);o.setPosition(o.x0,o.y0-16).setAngle(0).clearTint();this.tweens.add({targets:o,y:o.y0,alpha:1,duration:220,ease:'Back.out'})}son(620,.12,'square',.02,.7)},
   maj=(_,dt)=>{if(g.n>=ordre.length)return this.events.off('update',maj);if(this.busy||!h.body)return;const sol=h.body.blocked.down||h.body.touching.down;let c=null;if(sol)for(const b of g.b){const d=Math.abs(h.x-b.x);if(!b.fait&&h.y>b.y+40&&h.y-b.y<240&&d<52&&(!c||d<Math.abs(h.x-c.x)))c=b}
    for(const b of g.b){if(b.fait||b.libre)continue;const av=b.p;b.p=b===c&&!(b.attend>this.time.now)?Math.min(1,b.p+dt/(difficulte.k==='difficile'?1600:difficulte.k==='facile'?450:900)):Math.max(0,b.p-dt/500);if(b.p===av)continue;
     const k=b.p*8;for(const o of b.ch){if(k>o.rg)o.setTint(0xffc24a);else o.clearTint();if(b===c)o.x=o.x0+Math.sin(this.time.now*.05+o.rg)*1.6*b.p}if(Math.floor(k)>Math.floor(av*8)&&b===c)son(300+k*46,.07,'triangle',.05,1.1);
     if(b.p>=1){for(const q of g.b)if(q!==b&&!q.fait&&q.libre){q.clearTint();remet(q)}tombe(b);b.setTint(0xffd34d);this.eclat(b.x,b.y+20,0xffe2a6,14);for(const[f,q]of[[990,0],[1480,.06],[740,.12]])son(f,.2,'triangle',.07,.7,q)}}};
  if(difficulte.k==='facile'&&ordre.length>1){g.n=ordre.length-1;for(const m of ordre.slice(0,-1)){const b=g.b.find(q=>q.m===m&&!q.fait);if(b){b.fait=1;b.setTint(0x9ff5e6);tombe(b)}}try{ok(g.n)}catch{}}
  this.events.on('update',maj);this.events.once('shutdown',()=>this.events.off('update',maj));return g}"""+s[j:]
r("'Ces pierres ont l’air de vouloir qu’on les cogne par-dessous.'","'Des chaînes retiennent ces pierres. Et si tu restais un instant dessous ?'")
# --- la sphère : un appui, une utilisation ; elle se vide selon ce qu'il y a à chasser, puis s'arrête seule
r("const tenebres={COUT:1/3,","""// combien d'esprits mauvais se cachent dans la fumée de chaque lieu : chacun demande un sixième de la sphère
const DEMONS={desert:2,grotte:2,mer:3,ciel:3,bethesda:3,pains:4,fosse:4,vallee:4,jericho:5,temple:6};
const tenebres={cout:o=>(o?.n||2)/6,
 // les ténèbres qui restent à chasser dans ce lieu, les plus proches d'abord
 reste(s){return(s?.tnb||[]).filter(o=>o.v).sort((a,b)=>Math.abs(a.x-s.h.x)-Math.abs(b.x-s.h.x))},""")
r("const o={x,y0:y,v:1,","const N_=DEMONS[s.scene.key]||2,o={x,y0:y,v:1,n:N_,")
r("e:[0,1,2].map(i=>s.add.image(x,y,'regard').setDepth(12).setScale([1,.62,.5][i]))","e:Array.from({length:N_},(_,i)=>s.add.image(x,y,'regard').setDepth(12).setScale([1,.72,.62,.7,.58,.55][i]))")
r("+[0,-22,20][i],o.y0-[64,150,226][i]+","+[0,-24,22,-14,26,-26][i],o.y0-[64,138,196,262,322,384][i]+")
r("?.1:[.95,.7,.6][i])","?.1:[.95,.8,.75,.7,.62,.55][i])")
r("souffle.v<this.COUT-.001&&!souffle.on)","souffle.v<this.cout(o)-.001&&!souffle.on)")
r("if(souffle.on&&A<200&&bas){","if(souffle.on&&A<200&&bas&&souffle.v-souffle.du>=this.cout(o)-.001){")
r("const p=!s.busy&&!souffle.on&&souffle.v>=this.COUT-.001&&!!this.pres(s,300),L=","const o_=this.pres(s,300),p=!s.busy&&!souffle.on&&!!o_&&souffle.v>=this.cout(o_)-.001,L=")
r("m=1-souffle.v;if(souffle.on)souffle.arrete();","m=Math.min(1-souffle.v,Math.max(o.lu===1?1/6:0,this.cout(o)-souffle.v));if(souffle.on)souffle.arrete();")
r("setTimeout(()=>souffle.plus(1),850)}","setTimeout(()=>souffle.plus(m+.002),850)}")
r("guide(prem){const p=souffle.v>=this.COUT-.001;","guide(prem){const p=souffle.v>=this.cout(this.pres(partie,460))-.001;")
r("La Bible ouverte remplira ta sphère.'","La Bible ouverte te donnera la lumière qu’il faut.'")
r("&&Math.abs(o.y0-60-h.y)<400)this.chasse(s,o)}","&&Math.abs(o.y0-60-h.y)<400&&souffle.v-souffle.du>=this.cout(o)-.001)this.chasse(s,o)}")
r("souffle.v=Math.max(0,souffle.v-this.COUT);$('libere')","souffle.doit(this.cout(o));$('libere')")
i=s.index(" // ce qui menace le héros, assez près");j=s.index(" fin(){this.on=0;this.v=0;",i)
s=s[:i]+""" // ce qui menace le héros, assez près pour que la lumière serve : les ténèbres d'un côté, le reste compté
 menace(s){const h=s?.h,M={nuit:null,n:0};if(!h)return M;const q=(o,r=340)=>o&&o.active!==false&&!o.mort&&Math.abs(o.x-h.x)<r&&Math.abs(o.y-h.y)<230,L=x=>Array.isArray(x)?x:x?.getChildren?.()||[];M.nuit=tenebres.pres(s,460)||null;
  M.n=L(s.serp).filter(o=>q(o)).length+L(s.lions).filter(o=>!o.e&&q(o)).length*2+(s.g?.e===1&&q(s.g,640)?3:0)+['ombres','pieces','fleches','lances'].filter(k=>L(s[k]).some(o=>o.visible!==false&&q(o,420))).length+(s.referme>0&&Math.abs(h.x-s.referme)<420?2:0);return M},
 danger(s){const M=this.menace(s);return!!M.nuit||M.n>0},
 // prête à servir : quelque chose menace, et il y a assez de lumière
 prete(s){const M=this.menace(s);return M.nuit?this.v>=tenebres.cout(M.nuit)-.001||M.n>0&&this.v>.03:M.n>0&&this.v>.03},
 du:0,debit:0,part:n=>Math.min(6,n)/12,
 // la lumière à dépenser s'ajoute, puis s'écoule doucement
 doit(x){this.du=Math.min(this.v,this.du+x);this.du0=this.du;this.debit=this.du/(REGL.duree*270)},
 arrete(){this.on=0;this.du=0;$('esprit').classList.remove('souffle');$('esprit').classList.toggle('plein',this.v>=1);if(this.a){this.a.destroy();this.a=null}son(523,.35,'sine',.08,.7)},
 lance(){if(!window.partie?.h||partie.busy||this.on)return;const M=this.menace(partie),t=performance.now(),info=m=>{son(150,.3,'sine',.12,.6);if(t>(this.dv||0)){this.dv=t+6000;dit(m,4200)}};
  if(!M.nuit&&!M.n)return info('Rien ne te menace ici : ta sphère garde sa lumière.');
  const assez=M.nuit&&this.v>=tenebres.cout(M.nuit)-.001;if(!assez&&(M.nuit&&!M.n)){son(150,.3,'sine',.12,.6);return tenebres.guide()}
  if(this.v<.03)return info('Ta sphère est vide. Lire la Bible la remplit.');
  this.on=1;this.t=0;this.calme=0;this.du=0;$('esprit').classList.remove('plein');$('esprit').classList.add('souffle');[196,294,392,587,880].forEach((f,i)=>son(f,1.500,'triangle',.09,1.500,i*.07));partie.eclat(partie.h.x,partie.h.y,0x7fd4ff,50);if(assez)tenebres.vague(partie);if(M.n)this.doit(this.part(M.n));
  if(!this.dit){this.dit=1;dit('« Ce n’est pas un esprit de timidité que Dieu nous a donné, mais un esprit de force, d’amour et de sagesse. » (2 Timothée 1.7)',6500)}},
"""+s[j:]
r(" fin(){this.on=0;this.v=0;"," fin(){this.on=0;this.v=0;this.du=0;")
r("if(this.danger(s)){this.calme=0;this.v=Math.max(0,this.v-dt/(REGL.duree*1000))}else if((this.calme+=dt)>5000)return this.arrete(1);","""{const a=Math.min(this.du,this.v,this.debit*dt);this.v-=a;this.du-=a}
  // tant qu'un ennemi reste tout près, la lumière continue ; dès qu'il n'y a plus rien, elle s'arrête d'elle-même
  if(this.du<=1e-4&&this.v>0){const n=this.menace(s).n;if(n){this.calme=0;this.doit(this.part(n))}else if((this.calme+=dt)>350)return this.arrete()}""")
r(".setScale(1.150+Math.sin(this.t/140)*.1).setAlpha(this.v<.2&&(this.t/160|0)%2?.35:.85);",".setScale(.75+.4*Math.min(1,this.du/(this.du0||1))+Math.sin(this.t/140)*.06).setAlpha(.45+.4*Math.min(1,this.du/(this.du0||1)));")
r("{const y=56+R-tenebres.COUT*2*R,x=Math.sqrt(R*R-(y-56)**2);","for(let i=1;i<6;i++){const y=56+R-i/6*2*R,x=Math.sqrt(R*R-(y-56)**2);c.strokeStyle='#ffffff3a';c.lineWidth=1.5;c.beginPath();c.moveTo(56-x,y);c.lineTo(56-x+11,y);c.moveTo(56+x-11,y);c.lineTo(56+x,y);c.stroke()}const o_=tenebres.reste(window.partie)[0],C_=o_?tenebres.cout(o_):1/6;if(o_&&C_<1){const y=56+R-C_*2*R,x=Math.sqrt(R*R-(y-56)**2);")
r("this.on||this.v>=tenebres.COUT-.001?'#d8f3ff'","this.on||this.v>=C_-.001?'#d8f3ff'")
r("charge(v){this.on=0;","charge(v){this.on=0;this.du=0;")
r("const p=!souffle.on&&souffle.v>=tenebres.COUT-.001&&!!window.partie?.h&&(souffle.v>=1||souffle.danger(partie));","const p=!souffle.on&&!!window.partie?.h&&souffle.prete(partie);")
r(":souffle.on?'Arrêter : '+(matchMedia('(pointer:coarse)').matches?'touche':manette.active()?manette.nomme('e'):'V'):'';",":'';")
r("Dès qu’elle atteint le trait doré, '+v+' libère sa lumière : elle chasse les ténèbres, te protège et te donne de l’élan. Elle ne se vide que près d’un danger. Appuie encore pour l’arrêter.'","Le trait doré montre la lumière qu’il faut pour chasser les ténèbres du lieu : plus il y a d’yeux dans la fumée, plus il est haut. Un seul appui sur '+v+' suffit : elle chasse, te protège, se vide de ce qu’il faut, puis s’arrête toute seule.'")
r("un doigt sur la sphère","la sphère du haut")
# --- fin de niveau : ce qui manque, écrit et dit
r(" bilan(N=1){",""" // les étoiles que l'on n'a pas prises dans ce lieu, en toutes lettres pour que la voix les dise
 manque_(){const n=(this.et||[]).filter(e=>!e.pris).length;return MANQUE[Math.min(n,MANQUE.length-1)]}
 manqueT_(){const n=(this.et||[]).filter(e=>!e.pris).length;return n>1?'Il te manque '+n+' étoiles.':MANQUE[n]}
 // un lieu qui finit sans bilan : la phrase s'affiche pendant le passage
 quitte_(){const p=$('passage'),e=el('p',this.manqueT_());e.id='pmanque';p.append(e);voix.lit([this.manque_()],{prio:1});setTimeout(()=>e.remove(),3900)}
 bilan(N=1){""")
import json as _j
r("class Base extends Phaser.Scene{","const MANQUE="+_j.dumps([x[1] for x in _j.load(open('/tmp/w/tts/lignes31.json'))],ensure_ascii=False)+";\nclass Base extends Phaser.Scene{")
r("const p=$('passage');p.classList.add('on');setTimeout(()=>{this.scene.start('desert');setTimeout(()=>p.classList.remove('on'),500)},1700","const p=$('passage');p.classList.add('on');this.quitte_();setTimeout(()=>{this.scene.start('desert');setTimeout(()=>p.classList.remove('on'),500)},3000")
r("const p=$('passage');p.classList.add('on');setTimeout(()=>{this.scene.start('grotte');setTimeout(()=>p.classList.remove('on'),500)},1000","const p=$('passage');p.classList.add('on');this.quitte_();setTimeout(()=>{this.scene.start('grotte');setTimeout(()=>p.classList.remove('on'),500)},3000")
r("[['Étoiles',J.et+' sur '+tot],","[[N===1?'Étoiles depuis Jérusalem':'Étoiles',J.et+' sur '+tot],")
r("d.append(x)}c.append(d);\n","d.append(x)}c.append(d);{const p=el('p',null,'manque');p.innerHTML=etoile('#ffd34d');p.append(el('span',this.manqueT_()));c.append(p);setTimeout(()=>p.isConnected&&!$('pan').hidden&&voix.lit([this.manque_()]),3000)}\n")
r("'Pour gagner les autres étoiles : fais moins d’erreurs dans les versets et ramasse plus d’étoiles en chemin.'","'Pour une meilleure note : fais moins d’erreurs dans les versets et ramasse plus d’étoiles en chemin.'")
r("'Il te manque une étoile : trompe-toi '+3+' fois au maximum dans les versets.'","'Pour la meilleure note : trompe-toi '+3+' fois au maximum dans les versets.'")
r("'Il te manque une étoile : ramasse plus d’étoiles en chemin.'","'Pour la meilleure note : ramasse plus d’étoiles en chemin.'")
# les mots de l'inscription changent de colonne sans se croiser : ils s'effacent, puis reviennent à leur place
r("if(n===4&&E.droite)for(const m of E.m)this.tweens.add({targets:m.f,x:2*E.x-m.x,duration:650,ease:'Sine.inOut'});","if(n===4&&E.droite)for(const m of E.m)this.tweens.add({targets:m.f,alpha:0,duration:260,delay:500,onComplete:()=>{m.f.x=2*E.x-m.x;this.tweens.add({targets:m.f,alpha:1,duration:320})}});")
r("this.time.delayedCall(2600,()=>this.quelle(E))","this.time.delayedCall(n===4&&E.droite?3000:2600,()=>this.quelle(E))")
# le gain de lumière s'affiche au même endroit que le psaume trouvé, l'un après l'autre : il ne passe plus sur un texte du décor
r("const r=e.getBoundingClientRect();g.style.left=r.left+'px';g.classList.remove('vu');void g.offsetWidth;g.classList.add('vu')}","const G=$('gagne'),va=()=>{g.classList.remove('vu');void g.offsetWidth;g.classList.add('vu')},reste=G?.classList.contains('vu')?G.getAnimations().reduce((m,a)=>Math.max(m,a.playState==='running'?3000-(a.currentTime||0):0),0):0;clearTimeout(this.ta);this.ta=setTimeout(va,reste)}")
r("#plusesprit{position:fixed;top:90px;","#plusesprit{position:absolute;left:50%;top:50%;")
_k=_re.search(r"@keyframes plusesprit\{.*?\}\}",s).group(0)
r(_k,_k.replace("translateY(16px)","translate(-50%,40%)").replace("transform:none","transform:translate(-50%,-50%)").replace("translateY(-10px)","translate(-50%,-50%)"))
# la sphère : un appui dépense exactement ce que demandent les dangers présents, puis s'arrête
_i=s.index("  // tant qu'un ennemi reste tout près");_j=s.index("const h=s.h;if(!this.a||this.a.scene!==s)",_i)
s=s[:_i]+"  if(this.du<=1e-4&&(this.calme+=dt)>250)return this.arrete();"+s[_j:]
r("doit(x){this.du=Math.min(this.v,this.du+x);this.du0=this.du;this.debit=this.du/(REGL.duree*270)}","doit(x,n=0){this.du=Math.min(this.v,this.du+x);this.du0=this.du;this.debit=this.du/(REGL.duree*270*(1+Math.min(6,n)*.25))}")
r("if(M.n)this.doit(this.part(M.n));","if(M.n)this.doit(this.part(M.n),M.n);")
# --- le héros est protégé un court moment : une aura le montre, sans aucun clignotement (six lueurs bleu clair qui s'éteignent une à une)
AURA_='lueurs'  # lueurs bleu clair, comme l'Esprit Saint
r("class Base extends Phaser.Scene{","""const aura={k:'"""+AURA_+"""',
 maj(s,t){const h=s.h,r=s.invu-t;if(r>0&&!(s.invu===this.fin&&s===this.s)){this.fin=s.invu;this.s=s;this.duree=r;this.mal=s.mal_===s.invu}
  const p=r>0?Math.min(1,r/(this.duree||1)):0;h.aura_=p;h.auraMal=this.mal;h.alphaV=this.k==='clignote'&&t<s.invu&&(t/80|0)%2?.35:1;
  const veut=p>0&&this.k!=='clignote';if(!veut){if(this.o){this.o.destroy();this.o=null}return}
  if(!this.o||this.o.scene!==s){this.o?.destroy();if(this.k==='bulle'){toile(s,'aurabulle',220,220,c=>{const g=c.createRadialGradient(110,110,40,110,110,104);g.addColorStop(0,'#ffffff00');g.addColorStop(.72,'#ffffff16');g.addColorStop(.93,'#ffffff70');g.addColorStop(1,'#ffffff00');c.fillStyle=g;c.fillRect(0,0,220,220);c.strokeStyle='#ffffffcc';c.lineWidth=2.5;c.beginPath();c.arc(110,110,100,0,7);c.stroke();c.lineCap='round';c.lineWidth=7;c.strokeStyle='#ffffffb0';c.beginPath();c.arc(110,110,84,3.6,4.35);c.stroke()});this.o=s.add.image(h.x,h.y,'aurabulle').setDepth(12)}else this.o=s.add.graphics().setDepth(9)}
  const c=0x7fd4ff,o=this.o,e=Math.min(1,p*5);if(this.k==='bulle')o.setTint(c).setPosition(h.x,h.y-16).setScale(.56+.05*p).setAlpha(.9*e);
  else if(this.k==='lueurs'){o.clear();o.setDepth(12);const n=6;for(let i=0;i<n;i++){const v=Math.min(1,Math.max(0,p*n-i)*2);if(!v)continue;const a=t*.0028+i/n*6.283,X=h.x+Math.cos(a)*44,Y=h.y+4+Math.sin(a)*13+Math.sin(a*2+i)*12,k=(Math.sin(a)>0?1:.72)*v;o.fillStyle(0x3a9bff,.2*v);o.fillCircle(X,Y,13*k);o.fillStyle(c,.6*v);o.fillCircle(X,Y,7.5*k);o.fillStyle(0xf2fbff,v);o.fillCircle(X,Y,3.8*k)}}
  else{const y=h.body.bottom+3;o.clear();o.fillStyle(c,.28*e);o.fillEllipse(h.x,y,104,22);o.lineStyle(7,0x2a2047,.55*e);const arc=(w,k,a,q)=>{o.lineStyle(w,k,a);o.beginPath();for(let i=0;i<=40*q;i++){const z=-1.571+i/40*6.283,X=h.x+Math.cos(z)*52,Y=y+Math.sin(z)*11;i?o.lineTo(X,Y):o.moveTo(X,Y)}o.strokePath()};arc(6,0x2a2047,.5*e,1);arc(4,c,e,p)}}};
class Base extends Phaser.Scene{""")
r("h.alphaV=t<this.invu&&(t/80|0)%2?.35:1","aura.maj(this,t)")
for _q in ("this.invu=this.time.now+1300;S.mal();",):r(_q,"this.invu=this.mal_=this.time.now+1300;S.mal();",3)
# saut : la touche tenue est suivie ici même ; Phaser ignore un appui dont l'effet du navigateur est annulé (Espace et flèche haut)
r("const commandes_={saute:0,","const commandes_={saute:0,tenues:new Set(),")
r("/^(INPUT|TEXTAREA|SELECT|BUTTON)$/.test(document.activeElement?.tagName))return;T.sj=1;","/^(INPUT|TEXTAREA|SELECT|BUTTON)$/.test(document.activeElement?.tagName))return;T.sj=1;commandes_.tenues.add(e.code);")
r("{ // le rappel des touches, au tout début","addEventListener('keyup',e=>commandes_.tenues.delete(e.code),true);addEventListener('blur',()=>commandes_.tenues.clear());\n{ // le rappel des touches, au tout début")
r("k.s4.isDown||T.s;T.sj=0;","k.s4.isDown||T.s||commandes_.tenues.size>0;T.sj=0;")
# Jérusalem : le dernier camarade s'arrêtait sur une caisse à mi-chemin ; il rejoint maintenant le groupe
r("[236,1.020,2,ZJ(1128)]","[236,1.020,2,ZJ(1214)-86]")
# La colline : l'enfant attend après la porte, plus dedans
r("this.enfant=this.add.image(620,1000,","this.enfant=this.add.image(705,1000,")
