// Essais des tickets 265 (puzzle en petite fenêtre), 273 (trois cartes du puzzle), 254 (portes et panneaux), 289 (jarres) et 320 (musique à l'arrivée).
// Usage : node essais/corrections-affichage.js puzzle|cartes|portes|annonces|jarre|musique [L H] [touch] [scène N]
// RACINE=dossier pour comparer avec une autre construction, NOM=suffixe et SORTIE=dossier des captures.
const {ouvre}=require('./aide-dist'),fs=require('fs');
const [quoi,L=560,H=440,touch='',scene='bethesda',N='6']=process.argv.slice(2),NOM=process.env.NOM||'apres',OUT=process.env.SORTIE||'/tmp/captures';
fs.mkdirSync(OUT,{recursive:true});let mal=0;
const dit=(n,ok,x='')=>{if(!ok)mal++;console.log(ok?'ok ':'MAL',n,typeof x==='string'?x:JSON.stringify(x))};
// la page d'accueil, avec et sans l'autorisation de jouer du son sans geste
async function musique(){
 const{chromium}=require('/opt/node22/lib/node_modules/playwright'),g=await ouvre('jerusalem'),port=g.srv.address().port;await g.b.close();
 const H={'access-control-allow-origin':'*'},etat=p=>p.evaluate(()=>{const m=window.__jeu('musique'),a=window.__jeu('typeof ac==="undefined"?null:ac');return{joue:!!m.on,son:a?.state||null,note:m.pas||0}});
 const page=async(regle,avant)=>{const b=await chromium.launch({args:['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--autoplay-policy='+regle]}),p=await b.newPage({viewport:{width:900,height:560},serviceWorkers:'block'});p.on('pageerror',e=>dit('erreur de page',0,e.message));
  await p.route('**/phaser.min.js',r=>r.fulfill({path:'/tmp/npmph/package/dist/phaser.min.js',headers:H}));await p.route('**/three@*/**',r=>r.fulfill({path:'/tmp/npm3/package/build/'+r.request().url().split('/').pop(),headers:H,contentType:'text/javascript'}));
  if(avant)await p.addInitScript(avant);await p.goto('http://127.0.0.1:'+port+'/index.html');await p.waitForSelector('#jouer:enabled');await p.waitForTimeout(1200);return{b,p}};
 let x=await page('no-user-gesture-required'),e=await etat(x.p);dit('son permis : musique dès l’arrivée',e.joue&&e.son==='running',e);
 await x.p.evaluate(()=>document.getElementById('son').click());await x.p.waitForTimeout(900);e=await etat(x.p);dit('bouton son : elle se tait et ne revient pas',!e.joue,e);await x.p.reload();await x.p.waitForSelector('#jouer:enabled');await x.p.waitForTimeout(1200);await x.p.mouse.click(5,300);e=await etat(x.p);dit('toujours coupée à la visite suivante',!e.joue&&await x.p.getAttribute('#son','aria-pressed')==='false',e);
 await x.p.evaluate(()=>document.getElementById('son').click());await x.p.waitForTimeout(900);e=await etat(x.p);dit('bouton son : elle revient sur l’accueil',e.joue&&e.son==='running',e);await x.b.close();
 x=await page('document-user-activation-required');e=await etat(x.p);dit('son bloqué : silence, sans erreur',!e.joue,e);await x.p.mouse.move(450,540);await x.p.mouse.down();await x.p.waitForTimeout(700);e=await etat(x.p);dit('premier geste n’importe où : musique',e.joue&&e.son==='running',e);await x.b.close();
 g.srv.close();process.exit(mal?1:0)}
(async()=>{
 if(quoi==='musique')return musique();
 const g=await ouvre(scene,{w:+L,h:+H,touch:touch==='touch'}),{p}=g;
 const photo=n=>p.screenshot({path:`${OUT}/${n}-${scene}-${L}x${H}-${NOM}.jpg`,type:'jpeg',quality:80});
 if(quoi==='puzzle'){
  await p.evaluate(()=>{try{localStorage.puzzleAppris=1}catch{}});
  await p.evaluate(N=>partie.fragment_(N,{x:partie.h.x,y:partie.h.y}),+N);await p.waitForSelector('.eclats');await p.waitForTimeout(2200);
  const m=await p.evaluate(()=>{const r=document.querySelector('.eclats').getBoundingClientRect();return{haut:Math.round(r.top),bas:Math.round(r.bottom),large:Math.round(r.width),H:innerHeight}});
  dit('puzzle entier à l’écran',m.haut>=0&&m.bas<=m.H,m);await photo('puzzle');
 }
 if(quoi==='cartes'){
  await p.evaluate(()=>{localStorage.removeItem('puzzleAppris')});if(touch)await p.tap('#jeu').catch(()=>0);else await p.keyboard.press('ArrowRight');
  await p.evaluate(N=>partie.fragment_(N,{x:partie.h.x,y:partie.h.y}),+N);await p.waitForTimeout(2000);
  const etat=()=>p.evaluate(()=>{const c=document.querySelector('.cartes3'),b=c?.querySelector('.bas3')?.getBoundingClientRect();return{n:c?.querySelector('span')?.textContent,t:c?.querySelector('.vue p')?.textContent,vu:b?b.top>0&&b.bottom<=innerHeight:null,ordre:[...document.querySelectorAll('.eclats button')].map(b=>b.getAttribute('aria-label').slice(-1)).join('')}});
  const suit=()=>touch?p.tap('.cartes3 .go'):p.keyboard.press('Enter');let e;
  for(let i=1;i<4;i++){e=await etat();dit('carte '+i,e.n===i+' / 3'&&e.vu,e);if(i===2)dit('consigne de la bonne commande',(touch?/doigt/:/Entrée/).test(e.t));await photo('carte'+i);await suit();await p.waitForTimeout(450)}
  e=await etat();dit('puis le puzzle',!e.n&&await p.evaluate(()=>!!document.querySelector('.eclats').getClientRects().length));await photo('apres-cartes');
  if(!touch){const a=e.ordre;await p.keyboard.press('ArrowRight');await p.keyboard.press('Enter');await p.keyboard.press('ArrowRight');await p.keyboard.press('Enter');await p.waitForTimeout(200);e=await etat();dit('les flèches et Entrée échangent deux éclats',e.ordre!==a,a+' > '+e.ordre)}
  const o=e.ordre;await p.click('.puzaide');e=await etat();dit('« ? » remontre les cartes',e.n==='1 / 3');await p.click('.cartes3 .bas3 button:not(.go)');e=await etat();dit('Passer revient au même puzzle',!e.n&&e.ordre===o);
  for(let i=0;i<6;i++){const w=(await etat()).ordre;if(w[i]===String(i+1))continue;const B=p.locator('.eclats button');await B.nth(i).click();await B.nth(w.indexOf(String(i+1))).click();await p.waitForTimeout(150)}
  await p.waitForTimeout(1900);dit('puzzle fini, bilan ouvert',await p.evaluate(()=>/Tes versets/.test(document.getElementById('carte').innerText)));
  await p.evaluate(N=>partie.fragment_(N,{x:partie.h.x,y:partie.h.y}),+N);await p.waitForTimeout(300);dit('les cartes ne reviennent pas seules',!(await etat()).n);
 }
 if(quoi==='portes'){
  const R=await p.evaluate(()=>{const P=partie.children.list.filter(o=>o.texture?.key==='porte').map(o=>o.x);return partie.groupes_.map(g=>{const t=g.q?.t,m=t?Math.max(t.width,t.displayWidth)/2+28:0,X=g.b.map(b=>b.x),d=Math.max(t?t.x+m:0,...X.map(x=>x+54)),a=Math.min(t?t.x-m:1e9,...X.map(x=>x-54));return{a:Math.round(a),d:Math.round(d),porte:P.find(x=>x+32>a&&x-32<d)||0}})});
  dit('aucune énigme sur une porte',R.every(r=>!r.porte),R);
 }
 if(quoi==='annonces'){
  // les annonces du haut ne se posent pas sur le texte du décor
  const B=scene==='bethesda',gene=async id=>{let m=null;for(let i=0;i<9;i++){await p.waitForTimeout(170);const x=await p.evaluate(id=>{const e=document.getElementById(id);if(!e||+getComputedStyle(e).opacity<.5)return null;const b=e.getBoundingClientRect(),j=partie.game.canvas.getBoundingClientRect(),v=partie.cameras.main.worldView,k=j.width/v.width;let n=0;for(const o of partie.children.list)if(o.type==='Text'&&o.visible&&o.alpha>.3&&o.scaleY>.5&&o.text.length>1){const q=o.getBounds(),x=j.left+(q.x-v.x)*k,y=j.top+(q.y-v.y)*k;n+=Math.max(0,Math.min(b.right,x+q.width*k)-Math.max(b.left,x))*Math.max(0,Math.min(b.bottom,y+q.height*k)-Math.max(b.top,y))}return Math.round(n)},id);if(x!==null&&i>1){if(m===null)await photo('annonce-'+id);m=Math.max(m||0,x)}}return m};
  await p.evaluate(B=>{partie.invu=1e12;const Z=window.__jeu('ZJ');if(!B){Object.assign(partie.dits,{j:1,c:1,m:1});for(const e of partie.classe)e.x=e.but}partie.h.body.reset(B?1525:Z(3560),B?960:940)},B);await p.waitForTimeout(B?3500:6500);
  if(B){await p.evaluate(()=>window.__jeu('souffle').fruit(0));const n=await gene('fruit');dit('« Amour » à côté du panneau',n===0,String(n))}
  await p.evaluate(()=>window.__jeu('psautier').gagne('Psaume 23.1'));const n=await gene('gagne');dit('« Psaume … » à côté des textes',n===0,String(n));
 }
 if(quoi==='jarre'){
  const r=await p.evaluate(async()=>{const s=partie,j=s.jarre||s.jarres[0],w=ms=>new Promise(f=>setTimeout(f,ms));s.invu=1e12;const n0=+localStorage.etoiles||0;s.h.body.reset(j.x-70,j.y-6);window.J=j;for(let i=0;i<60&&!j.pris;i++){s.h.body.setVelocityX(160);await w(25)}jeu.loop.sleep();let q=s.time.now;for(let i=0;i<22;i++)jeu.step(q+=16.667,16.667);return{pris:j.pris,vu:j.visible,corps:j.body.enable,gagne:(+localStorage.etoiles||0)-n0}});
  dit('la jarre se brise et donne deux étoiles',r.pris&&!r.vu&&!r.corps&&r.gagne>=2,r);await photo('jarre-brisee');await p.evaluate(()=>jeu.loop.wake());await p.waitForTimeout(3500);
  dit('puis ce qu’elle contenait s’affiche',await p.evaluate(()=>/Dans la jarre/.test(document.getElementById('carte').innerText)&&!document.getElementById('pan').hidden));await photo('jarre-texte');
 }
 dit('aucune erreur de page',!g.err.length,g.err.join());await g.ferme();process.exit(mal?1:0)
})().catch(e=>{console.log('ÉCHEC',e.message.slice(0,300));process.exit(1)});
