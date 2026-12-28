// Plein écran : une fois ajoutée à l’écran d’accueil, l’application ne doit plus proposer d’installation ni afficher le message iPhone.
// Usage : node essais/t_plein_pwa.js  (JEU=... pour viser un autre index construit)
const {chromium}=require('/opt/node22/lib/node_modules/playwright');
(async()=>{
 const b=await chromium.launch({args:['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--allow-file-access-from-files','--autoplay-policy=no-user-gesture-required']});
 const H={'access-control-allow-origin':'*'},U='Mozilla/5.0 (iPhone; CPU iPhone OS 18_0 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/18.0 Mobile/15E148 Safari/604.1';
 async function ouvrir(installee){
  const c=await b.newContext({viewport:{width:390,height:844},hasTouch:true,isMobile:true,deviceScaleFactor:1,userAgent:U});
  const p=await c.newPage();p.setDefaultTimeout(40000);let erreurs=0;p.on('pageerror',e=>{erreurs++;console.log('ERR',e.message)});
  await p.route('**/phaser.min.js',r=>r.fulfill({path:process.env.PHASER||'/tmp/npmph/package/dist/phaser.min.js',headers:H}));
  await p.route('**/three@*/**',r=>r.fulfill({path:(process.env.TROIS||'/tmp/npm3/package/build')+'/'+r.request().url().split('/').pop(),headers:H,contentType:'text/javascript'}));
  if(installee)await p.addInitScript(()=>{Object.defineProperty(navigator,'standalone',{configurable:true,get:()=>true});const mm=window.matchMedia.bind(window);window.matchMedia=q=>q.includes('display-mode')?{matches:true,media:q,onchange:null,addListener(){},removeListener(){},addEventListener(){},removeEventListener(){},dispatchEvent(){return false}}:mm(q)});
  await p.addInitScript(()=>{localStorage.sansintro=1;localStorage.sanschoix=1;localStorage.combat=1});
  await p.goto('file://'+(process.env.JEU||'/tmp/w/jeu/vite.html'));await p.waitForFunction('window.partie?.m&&typeof plein!=="undefined"');return{p,c,erreurs};
 }
 {const {p,c,erreurs}=await ouvrir(true);
  const etat=await p.evaluate(()=>['ecran','ecran0'].map(id=>{const b=document.getElementById(id),r=b.getBoundingClientRect();return{id,hidden:b.hidden,display:getComputedStyle(b).display,l:r.left,t:r.top,w:r.width,h:r.height}}));
  for(const e of etat)if(!e.hidden||e.display!=='none'||e.w||e.h)throw new Error('bouton plein écran encore visible dans l’application : '+JSON.stringify(etat));
  await p.evaluate(()=>__jeu('plein.va()'));await p.waitForTimeout(150);
  const pan=await p.evaluate(()=>({cache:document.getElementById('pan').hidden,texte:document.getElementById('carte')?.textContent||''}));
  if(!pan.cache||/plein écran|écran d’accueil/i.test(pan.texte))throw new Error('message de plein écran affiché dans l’application : '+JSON.stringify(pan));
  if(erreurs)throw new Error(erreurs+' erreur(s) JavaScript');console.log('OK application installée : boutons masqués, aucun message');await c.close()}
 {const {p,c,erreurs}=await ouvrir(false);
  const etat=await p.evaluate(()=>['ecran','ecran0'].map(id=>{const b=document.getElementById(id);return{id,hidden:b.hidden,display:getComputedStyle(b).display}}));
  const e0=etat.find(x=>x.id==='ecran0');if(e0.hidden||e0.display==='none')throw new Error('bouton plein écran disparu sur Safari iPhone : '+JSON.stringify(etat));
  await p.evaluate(()=>__jeu('plein.va()'));await p.waitForTimeout(150);
  const pan=await p.evaluate(()=>({ouvert:!document.getElementById('pan').hidden,texte:document.getElementById('carte')?.textContent||''}));
  if(!pan.ouvert||!pan.texte.includes('Sur iPhone'))throw new Error('l’aide d’installation n’apparaît plus sur Safari iPhone : '+JSON.stringify(pan));
  if(erreurs)throw new Error(erreurs+' erreur(s) JavaScript');console.log('OK Safari iPhone : l’aide reste accessible');await c.close()}
 await b.close();
})().catch(e=>{console.log('ECHEC',e.message.slice(0,700));process.exit(1)});
