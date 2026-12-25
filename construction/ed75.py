# ---- étoiles comptées une seule fois ; personnages gagnés pour de vrai (nouveau compteur, l'ancien reste en réserve) ; intro à chaque nouvelle partie
r("if(v)return JSON.parse(v);if(+localStorage.tresor>=25)return['david']","if(v)return JSON.parse(v)")
r(" plus(){this.n++;"," uniques:new Set((()=>{try{return JSON.parse(localStorage.uniques||'[]')}catch{return[]}})()),\n // une même étoile ne compte qu'une fois, même si l'on rejoue le niveau\n plus(cle){if(this.uniques.has(cle))return false;this.uniques.add(cle);try{localStorage.uniques=JSON.stringify([...this.uniques])}catch{}this.n++;")
r("},900)},\n choisit(p)","},900);return true},\n choisit(p)")
r("jeuPts.et++;tresor.plus();","jeuPts.et++;tresor.plus(this.scene.key+this.et.indexOf(e));")
r("for(let i=0;i<3;i++){tresor.plus();this.time","for(let i=0;i<3;i++){tresor.plus(this.scene.key+'-e'+Math.round(x)+'-'+i);this.time")
r("if(pc){jeuPts.pc++;for(let i=0;i<3;i++)tresor.plus()}","let neuves=0;if(pc){jeuPts.pc++;for(let i=0;i<3;i++)neuves+=tresor.plus('v'+v.ref+'-'+i)}")
r("c.append(d,el('p','3 étoiles de plus dans ton sac','ref'))","c.append(d);if(neuves)c.append(el('p','3 étoiles de plus dans ton sac','ref'))")
r("decouverts:tresor.vus||[],","decouverts:tresor.vus||[],uniques:[...tresor.uniques],")
r("tresor.qui=TROUPE.some(p=>p.k===o.perso)?o.perso:'toi';","tresor.qui=TROUPE.some(p=>p.k===o.perso)?o.perso:'toi';tresor.uniques=new Set((Array.isArray(o.uniques)?o.uniques:[]).filter(k=>typeof k==='string'&&k.length<60).slice(0,2000));try{localStorage.uniques=JSON.stringify([...tresor.uniques])}catch{}")
for a,b in(('localStorage.tresor','localStorage.etoiles'),('localStorage.vus','localStorage.decouverts'),('localStorage.perso','localStorage.heros')):s=s.replace(a,b)
r("let vue=0;try{vue=localStorage.intro}catch{}","let vue=0;try{vue=localStorage.sansintro}catch{}")
i=s.index("if(A3!==undefined){let v=0;try{v=localStorage.intro}");j=s.index("$('revoir').onclick=",i);k=s.index("intro(()=>{musique.lieu='ville'})};",j)+len("intro(()=>{musique.lieu='ville'})};");s=s[:i]+s[k:]
r('<button id="revoir" hidden style="background:#fff4dc26">Revoir l’intro</button>','')
# ---- « Niveaux » aussi dans Pause
r("$('niveaux').onclick=()=>{if(!window.partie?.h)return;$('niveaux').blur();panneau(c=>{","const niveaux_=ret=>{panneau(c=>{")
r("fermer(()=>{$('titre').hidden=true;jeuPts.raz();","fermer(()=>{voix.coupe();ligne.vide();$('titre').hidden=true;jeuPts.raz();")
r("f.onclick=()=>fermer();c.append(copie.boutons(1),f)})};","f.onclick=()=>fermer(ret);c.append(copie.boutons(1),f)})};$('niveaux').onclick=()=>{if(!window.partie?.h)return;$('niveaux').blur();niveaux_()};")
r("d.append(q)}d.append(r);c.append(d,copie.boutons()","d.append(q)}const nv=el('button','Niveaux');nv.onclick=()=>fermer(()=>niveaux_(()=>partie.va()));d.append(nv,r);c.append(d,copie.boutons()")
# ---- « Recommencer » ramène à l'écran d'accueil
r("r.onclick=()=>fermer(()=>{voix.coupe();ligne.vide();partie.registry.set('direct',1);partie.scene.start('jerusalem')})","r.onclick=()=>fermer(()=>{voix.coupe();ligne.vide();musique.arrete();$('titre').hidden=false;jeu.registry.set('direct',0);partie.scene.start('jerusalem');reprise_();$('jouer').focus()})")
r("let garde=null;try{garde=JSON.parse(localStorage.manuscrit1||'null')}catch{}\nif(garde&&garde.p&&garde.r<RELAIS.length){","const reprise_=()=>{let garde=null;try{garde=JSON.parse(localStorage.manuscrit1||'null')}catch{}\n$('suite').hidden=true;if(garde&&garde.p&&garde.r<RELAIS.length){")
r("partie.scene.start(garde.sc||'grotte')}}\n","partie.scene.start(garde.sc||'grotte')}}};reprise_();\n")
# ---- les personnages s'achètent avec les étoiles (David et Daniel se découvrent dans leur niveau)
r("const ouvert_=p=>p.niv?tresor.vus.includes(p.k):p.prix<=tresor.n;","const ouvert_=p=>!p.niv&&!p.prix||tresor.vus.includes(p.k);")
for a,b in((60,40),(110,50),(170,60),(240,70)):r("prix:%d,dit"%a,"prix:%d,dit"%b)
i=s.index("const p=A3&&TROUPE.find(p=>p.prix&&p.prix===this.n);");j=s.index("return true},\n choisit(p)",i)
s=s[:i]+"""if(A3&&TROUPE.some(p=>p.prix===this.n&&!ouvert_(p)))setTimeout(()=>{S.gros();$('pause').classList.add('neuf');dit('Tu as assez d’étoiles pour un nouveau personnage. Ouvre Pause, puis Personnages.',6500);partie.eclat(partie.h.x,partie.h.y-20,0xffd34d,40)},900);"""+s[j:]
i=s.index("const pro=TROUPE.find(p=>!p.niv&&p.prix>this.n);");j=s.index("const g=el('div',null,'troupe')",i)
s=s[:i]+"c.append(el('p',this.n+(this.n>1?' étoiles':' étoile')+' dans ton sac.'));"+s[j:]
r("p.prix+' étoiles'));b.disabled=!ok;","(p.prix>this.n?'':'Acheter : ')+p.prix+' étoiles'));b.disabled=!ok&&(!!p.niv||p.prix>this.n);")
r("b.onclick=()=>{this.choisit(p);","b.onclick=()=>{if(!ok){i.replaceChildren('Acheter ce personnage pour '+p.prix+' étoiles ? Il t’en restera '+(this.n-p.prix)+'. ');const a=el('button','Acheter');a.type='button';a.style.cssText='background:var(--turq);color:#2a2047;padding:8px 18px';a.onclick=()=>{if(ouvert_(p)||this.n<p.prix)return;this.n-=p.prix;this.vus.push(p.k);try{localStorage.etoiles=this.n;localStorage.decouverts=JSON.stringify(this.vus)}catch{}this.choisit(p);[523,659,784,1047,1319].forEach((f,z)=>son(f,.35,'triangle',.1,1,z*.09));fermer(()=>this.ouvre(suite))};i.append(a);a.focus();son(500,.12);return}this.choisit(p);")
# ---- numéro de version
VERSION=open('/tmp/w/VERSION').read().strip()
r('</style></head>','.version{position:absolute;right:16px;bottom:12px;margin:0;font-size:14px;opacity:.8}\n</style></head>')
r("$('styles').append(reglages());","$('styles').append(reglages());$('titre').append(el('p','Version "+VERSION+"','version'));")
r("version:1,le:","version:1,jeu_version:'"+VERSION+"',le:")
# ---- sauvegarde en mots simples
r("d.append(el('span','Sauvegarde'));","d.append(el('span',seul?'Tu as déjà une partie dans un fichier ?':'Continuer sur un autre ordinateur ?','sauv'));")
r("const b=el('button','Télécharger');","const b=el('button','Garder ma partie dans un fichier');")
r("const c=el('button','Charger un fichier');","const c=el('button',seul?'Ouvrir ma partie':'Ouvrir une partie gardée');")
r('</style></head>','.sauv{flex-basis:100%;font-weight:500}\n</style></head>')
# ---- Échap et Espace ferment les fenêtres (pas dans la première seconde, pour ne pas la fermer en sautant)
r("addEventListener('keydown',e=>{if(e.code==='Escape')$('pause').click();if(!$('pan').hidden&&(e.code==='Enter'||e.code==='Space')){if(e.repeat||performance.now()-ouvert<900||e.code==='Space')e.preventDefault();else if(document.activeElement===$('carte')){e.preventDefault();$('carte').querySelector('.go')?.click()}}","let tabul=0;addEventListener('pointerdown',()=>tabul=0,true);addEventListener('keydown',e=>{if(e.code==='Tab')tabul=1;const pan=!$('pan').hidden,act=document.activeElement;if(e.code==='Escape'&&!pan&&!e.repeat&&$('titre').hidden)$('pause').click();else if(pan&&['Enter','Space','Escape'].includes(e.code)){const choisi=e.code!=='Escape'&&tabul&&act?.tagName==='BUTTON'&&$('carte').contains(act);if(e.repeat||performance.now()-ouvert<900)e.preventDefault();else if(!choisi&&(e.code!=='Enter'||act===$('carte'))){e.preventDefault();($('carte').querySelector('.fiche .go')||$('carte').querySelector('.go'))?.click()}}")
# ---- la caméra monte, puis recule un peu, pour garder en entier les textes placés au-dessus du héros
r("  c.followOffset.y+=(but-c.followOffset.y)*.06;if(Math.abs(zf","""  const L=this.scale.width/this.zb/2;if(!((this.nt=(this.nt||0)+1)%8)||this.hautT===undefined){let m=1e9;for(const o of this.children.list)if(o.type==='Text'&&o.visible&&o.alpha>.1&&o.scrollFactorY===1&&o.text.length>8&&Math.abs(o.x-h.x)<L+(this.hautT<1e9?40:-60)){const y=o.y-o.displayHeight*o.originY;if(y<h.y-60&&y>h.y-560&&y<m)m=y}this.hautT=m}
  if(this.hautT<1e9){const V=this.scale.height/this.zb/zf,y=h.y-but,T=this.hautT-24;let ht=y-V/2,ba=y+V/2;const pied=Math.max(h.y+104,(this.trous||[]).some(([a,b])=>h.x>a-170&&h.x<b+50)?Math.min(ba,1090):0);if(T<ht){const m=Math.min(ht-T,Math.max(0,ba-pied));ht-=m;ba-=m;if(T<ht-1){zf=Math.max(.62,this.scale.height/this.zb/(ba-T));const V2=this.scale.height/this.zb/zf;ht=ba-V2}but=h.y-(ht+ba)/2}}
  const dv=Math.min(.12,(this.game.loop.delta||16.7)/1000);c.followOffset.y+=(but-c.followOffset.y)*(1-Math.exp(-dv*4.500));if(Math.abs(zf""")
r("this.zf+=(zf-this.zf)*.035;","this.zf+=(zf-this.zf)*(1-Math.exp(-dv*3));")
