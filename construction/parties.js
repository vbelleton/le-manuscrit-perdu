/* ---- trois parties, comme trois carnets : tout ce qui appartient au joueur change d'un coup */
const parties={CLES:['manuscrit1','etoiles','decouverts','heros','uniques','instruments','psaumes','lieuxvus','record','reponses','don','double','combat','jn15','liresph','livre','reve','film','repos','aide','journal'],
 lit_(){try{const o=JSON.parse(localStorage.parties||'{}');return o&&typeof o==='object'?o:{}}catch{return{}}},
 active(){try{const n=+localStorage.partieno;return n>=1&&n<=3?n:1}catch{return 1}},
 photo(){const o={};try{for(const k of this.CLES){const v=localStorage.getItem(k);if(v!==null)o[k]=v}}catch{}return o},
 range(n,o){const t=this.lit_();if(o)t[n]={le:Date.now(),d:o};else delete t[n];localStorage.parties=JSON.stringify(t)},
 pose(o={}){for(const k of this.CLES){const v=o[k];if(typeof v==='string'&&v.length<200000)localStorage.setItem(k,v);else localStorage.removeItem(k)}},
 garde(){try{partie.sauve?.()}catch{}const o=this.photo();if(Object.keys(o).length)this.range(this.active(),o)},
 // changer de partie : on range celle-ci, on pose l'autre, et le jeu repart de l'accueil
 va(n){journal.stop();this.garde();const o=this.lit_()[n];this.pose(o?.d);localStorage.partieno=n;location.reload()},
 efface(n){this.range(n,null);if(n===this.active()){journal.stop();this.pose();location.reload()}},
 resume(d){const J=(k,z)=>{try{return JSON.parse(d[k])??z}catch{return z}},l=J('lieuxvus',[]),g=J('manuscrit1',null),n=Math.max(0,...(Array.isArray(l)?l:[]).map(k=>numero(k)||0)),et=Math.max(0,Math.round(+d.etoiles)||0),pe=(Array.isArray(J('decouverts',[]))?J('decouverts',[]):[]).length+1;
  const lieu=g?.sc&&NOMSCENE[g.sc]||(l.length?NOMSCENE[l[l.length-1]]:'')||'Au début du voyage';return{lieu,txt:[n?'Niveau '+n+' sur '+NIVEAUX.length:'',et+(et>1?' étoiles':' étoile'),pe+(pe>1?' personnages':' personnage')].filter(Boolean).join(' · ')}},
 ouvre(suite){this.garde();panneau(c=>{tete(c,'Tes parties');const er=el('p','','err');c.append(el('p','Le jeu garde ta partie tout seul, à chaque lampe. Tu peux en avoir trois : une par joueur, par exemple.','info'));
  const L=el('div',null,'parties'),T=this.lit_(),A=this.active(),essaie=f=>{try{f()}catch{er.textContent='Ton navigateur ne permet pas de garder les parties ici.'}};
  for(const n of[1,2,3]){const o=T[n],on=n===A,r=el('div',null,'une'+(on?' on':'')),t=el('div'),z=el('div',null,'choix');t.append(el('b','Partie '+n+(on?' : celle que tu joues':'')));if(o){const s=this.resume(o.d||{});t.append(el('span',s.lieu),el('span',s.txt));if(!on)t.append(el('span','Gardée le '+new Date(o.le).toLocaleString('fr-FR',{day:'numeric',month:'long',hour:'2-digit',minute:'2-digit'})))}else t.append(el('span',on?'Pas encore commencée':'Vide'));
   if(!on){const b=el('button',o?'Jouer cette partie':'Commencer une partie');b.onclick=()=>essaie(()=>this.va(n));z.append(b)}
   if(o){const e=el('button','Effacer');let sur=0;e.onclick=()=>{if(!sur){sur=1;e.textContent='Effacer pour toujours ?';e.classList.add('danger');setTimeout(()=>{sur=0;e.textContent='Effacer';e.classList.remove('danger')},4500);return}essaie(()=>{this.efface(n);if(n!==A)fermer(()=>this.ouvre(suite))})};z.append(e)}
   r.append(t,z);L.append(r)}
  c.append(L,er,copie.boutons());const f=el('button','Fermer','go');f.onclick=()=>fermer(suite);c.append(f)})}};
/* ---- plein écran : le bouton du haut, le menu, ou la touche F */
const plein={iphone:/iP(hone|od)/.test(navigator.userAgent),seul:()=>!!navigator.standalone||matchMedia('(display-mode:standalone),(display-mode:fullscreen)').matches,on:()=>!!(document.fullscreenElement||document.webkitFullscreenElement),
 async va(){const E=document.documentElement;if(this.on()){(document.exitFullscreen||document.webkitExitFullscreen).call(document);return}
  const f=E.requestFullscreen||E.webkitRequestFullscreen;if(f&&!this.iphone)try{await f.call(E,{navigationUI:'hide'});await new Promise(r=>setTimeout(r,160));if(this.on()){try{await screen.orientation?.lock?.('landscape')}catch{}return}}catch{}
  this.explique()},
 explique(){if(!$('pan').hidden)return fermer(()=>this.explique());const jeu_=$('titre').hidden&&!!window.partie?.h;if(jeu_){if(partie.busy)return;partie.stop()}const ad=document.querySelector('meta[name=adresse]')?.content;
  panneau(c=>{tete(c,'Jouer en plein écran');const l=el('ol',null,'etapes'),P=t=>l.append(el('li',t));c.append(el('p',this.iphone?'Sur iPhone, un site ne peut pas se mettre en plein écran tout seul. Mais il peut devenir une application :':'Cette page ne laisse pas le jeu se mettre en plein écran. Voici comment faire :','info'));
   if(ad){const li=el('li'),a=el('a','Ouvre le jeu sur son site');a.href=ad;a.target='_blank';a.rel='noopener';li.append(a,this.iphone?', dans Safari.':', puis appuie de nouveau sur ce bouton.');l.append(li)}
   if(this.iphone||!ad){P('Appuie sur Partager, le carré avec une flèche vers le haut.');P('Choisis « Sur l’écran d’accueil », puis « Ajouter ».');P('Ouvre le jeu avec sa nouvelle icône : il prend tout l’écran.')}
   c.append(l);if(this.iphone)c.append(el('p','Pour y retrouver ta partie : Parties, puis « Garder ma partie dans un fichier ».','info'));continuer(c,()=>jeu_&&partie.va())})},
 bouton(b,court){const maj=()=>{const o=this.on();if(!court)b.textContent=o?'Quitter le plein écran':'Plein écran';b.setAttribute('aria-label',o?'Quitter le plein écran':'Plein écran');b.setAttribute('aria-pressed',o)};b.onclick=()=>{b.blur();this.va()};for(const e of['fullscreenchange','webkitfullscreenchange'])document.addEventListener(e,maj);maj();if(this.seul()&&!this.on())b.hidden=true;return b}};
