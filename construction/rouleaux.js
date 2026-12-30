/* ------------------------------------------------------------------ bibliothèque : rouleaux cachés, psaumes scellés tant qu'on ne les a pas trouvés */
const PLACE=[
 {n:122,sc:'jerusalem',x:ZJ(900),y:940},{n:48,sc:'jerusalem',x:ZJ(3000),y:700},
 {n:23,sc:'desert',x:980,y:940},{n:63,sc:'desert',x:2680,y:560},
 {n:142,sc:'grotte',x:980,y:940},
 {n:46,sc:'mer',x:1100,y:940},{n:107,sc:'mer',x:3100,y:900},
 {n:121,sc:'ciel',x:620,y:940},{n:125,sc:'ciel',x:2280,y:360},
 {n:30,sc:'bethesda',x:900,y:940},{n:103,sc:'bethesda',x:2680,y:640},
 {n:78,sc:'pains',x:900,y:940},
 {n:91,sc:'fosse',x:900,y:360},{n:57,sc:'fosse',x:2100,y:360},
 {n:27,sc:'vallee',x:900,y:940},
 {n:114,sc:'jericho',x:900,y:940},{n:47,sc:'jericho',x:2800,y:940},
 {n:100,sc:'temple',x:900,y:940},{n:150,sc:'temple',x:2500,y:940}];
const LIEU_PS={jerusalem:'Jérusalem',desert:'Le désert',grotte:'La grotte',mer:'La mer',ciel:'La montagne',bethesda:'Béthesda',pains:'La colline',fosse:'Le palais bleu',vallee:'La vallée',jericho:'Jéricho',temple:'Le Temple'};
const PAGE=4;
const rouleaux={vus:new Set((()=>{try{return JSON.parse(localStorage.rouleaux||'[]')}catch{return[]}})()),
 nums:()=>[...new Set([...PLACE.map(p=>p.n),84])].sort((a,b)=>a-b),
 lieu(n){if(n===84)return 'Le Temple';const p=PLACE.find(x=>x.n===n);return p?LIEU_PS[p.sc]:''},
 a(n){return this.vus.has(n)||n===84&&psautier.vus.has(84)},
 garde(){try{localStorage.rouleaux=JSON.stringify([...this.vus])}catch{}},
 charge(L){this.vus=new Set(Array.isArray(L)?L.filter(n=>Number.isInteger(n)&&n>0&&n<151).slice(0,150):[]);this.garde()},
 gagne(n){if(!n||this.vus.has(n))return;this.vus.add(n);this.garde();psautier.gagne('Psaume '+n);let g=$('gagne');if(!g){g=el('div',null);g.id='gagne';g.setAttribute('role','status');$('hud').append(g)}g.textContent='Psaume '+n+' trouvé';g.classList.remove('vu');void g.offsetWidth;g.classList.add('vu')},
 cmd(){if(manette.active())return manette.nomme('g')+' et '+manette.nomme('d')+' : pages. '+manette.nomme('s')+' : valider. '+manette.nomme('r')+' : retour.';
  if(matchMedia('(pointer:coarse)').matches)return 'Touche Précédent, Suivant ou Fermer.';
  return clavier.nomAction('g')+' et '+clavier.nomAction('d')+' : pages. '+clavier.nomAction('s')+' : valider.';},
 pose(sc){if(!sc?.h)return;if(!sc.textures.exists('rouleau'))return;
  if(sc.scene.key==='temple'&&(this.a(84)||psautier.vus.has(84)))this.gagne(84);
  for(const P of PLACE){if(P.sc!==sc.scene.key||this.vus.has(P.n))continue;
   const o=sc.physics.add.image(P.x,P.y,'rouleau').setDepth(9).setScale(1.15);o.body.setAllowGravity(false).setSize(50,40);const h=sc.add.image(P.x,P.y-6,'halo').setBlendMode('ADD').setScale(1.1).setAlpha(.55).setDepth(21);
   sc.tweens.add({targets:[o,h],y:'-=7',duration:1200,yoyo:true,repeat:-1,ease:'Sine.inOut'});
   sc.physics.add.overlap(sc.h,o,()=>{if(sc.busy||o.pris)return;o.pris=1;sc.eclat(o.x,o.y,0xffe2a6,18);o.destroy();h.destroy();sc.stop();this.trouve(P.n,()=>sc.va())})}
  if(!sc.rouleaux_){sc.rouleaux_=1;const u=sc.update.bind(sc);sc.update=(t,dt)=>{u(t,dt);if(sc.scene.key==='temple'&&sc.h&&Math.abs(sc.h.x-5038)<90)this.gagne(84)}}},
 trouve(n,suite){this.gagne(n);panneau(c=>{tete(c,'Psaume '+n);c.append(el('p','Un rouleau. Tu peux le lire dans la bibliothèque.','info'));const d=el('div',null,'choix'),b=el('button','Lire','go'),f=el('button','Continuer');b.onclick=()=>fermer(()=>this.lit(n,suite));f.onclick=()=>fermer(suite);d.append(b,f);c.append(d)})},
 ouvre(ret){panneau(c=>{tete(c,'Bibliothèque');const k=this.nums().filter(n=>this.a(n)).length;c.append(el('p',k+(k>1?' psaumes trouvés':' psaume trouvé')+' sur '+this.nums().length+' pour cette étape. Les autres restent scellés.','info'));
  const g=el('div',null,'psautier');for(let n=1;n<=150;n++){const ok=this.a(n),place=this.lieu(n),b=el('button');b.type='button';b.append(el('b',ok?String(n):'?' ),el('span',ok?'ouvert':place||'scellé'));b.disabled=!ok;b.setAttribute('aria-label',ok?'Psaume '+n:place?'Rouleau scellé : '+place:'Rouleau scellé');if(!ok)b.classList.add('scelle');b.onclick=()=>fermer(()=>this.lit(n,()=>this.ouvre(ret)));g.append(b)}
  c.append(g);c.append(el('p',this.cmd(),'info'));const f=el('button','Fermer','go');f.onclick=()=>fermer(ret);c.append(f)})},
 lit(n,ret,page=0){const T=BIBLIO_LSG[n];if(!T)return this.ouvre(ret);const d=DECALE(n),pages=Math.max(1,Math.ceil(T.length/PAGE)),p=Math.max(0,Math.min(pages-1,page|0));
  panneau(c=>{tete(c,'Psaume '+n);c.append(el('p','Louis Segond 1910','info'));const u=el('div',null,'versets');u.tabIndex=0;c.append(u);
   T.slice(p*PAGE,p*PAGE+PAGE).forEach((t,i)=>{const k=p*PAGE+i,q=el('p',null);q.append(el('sup',d&&!k?'1-'+(1+d):String(k+1+d)),' '+t);u.append(q)});
   c.append(el('p','Page '+(p+1)+' / '+pages+' · versets par groupes de '+PAGE,'info'));c.append(el('p',this.cmd(),'info'));
   const z=el('div',null,'choix'),av=el('button','Précédent'),ap=el('button','Suivant'),f=el('button','Fermer','go');
   av.disabled=!p;ap.disabled=p>=pages-1;av.onclick=()=>fermer(()=>this.lit(n,ret,p-1));ap.onclick=()=>fermer(()=>this.lit(n,ret,p+1));f.onclick=()=>fermer(ret);z.append(av,ap,f);c.append(z);
   const tc=e=>{if($('pan').hidden)return;if(e.code==='ArrowLeft'||typeof clavier!=='undefined'&&clavier.codes('g').includes(e.code)){if(p){e.preventDefault();fermer(()=>this.lit(n,ret,p-1))}}
    if(e.code==='ArrowRight'||typeof clavier!=='undefined'&&clavier.codes('d').includes(e.code)){if(p<pages-1){e.preventDefault();fermer(()=>this.lit(n,ret,p+1))}}};
   addEventListener('keydown',tc);const fin=()=>removeEventListener('keydown',tc);f.addEventListener('click',fin,{once:true});av.addEventListener('click',fin,{once:true});ap.addEventListener('click',fin,{once:true})})}};
