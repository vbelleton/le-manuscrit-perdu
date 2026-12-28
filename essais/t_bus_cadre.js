// Défi du bus : le cadre de l'image reste fixe pendant que le texte s'écrit, et la carte ne bloque jamais les réponses.
// Usage : node essais/t_bus_cadre.js  (JEU=... pour viser un autre index construit)
const {chromium}=require('/opt/node22/lib/node_modules/playwright');
(async()=>{
 const b=await chromium.launch({args:['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--allow-file-access-from-files','--autoplay-policy=no-user-gesture-required']});
 const H={'access-control-allow-origin':'*'};
 const c=await b.newContext({viewport:{width:390,height:844},hasTouch:true,isMobile:true,deviceScaleFactor:1});
 const p=await c.newPage();p.setDefaultTimeout(40000);let erreurs=0;p.on('pageerror',e=>{erreurs++;console.log('ERR',e.message)});
 await p.route('**/phaser.min.js',r=>r.fulfill({path:process.env.PHASER||'/tmp/npmph/package/dist/phaser.min.js',headers:H}));
 await p.route('**/three@*/**',r=>r.fulfill({path:(process.env.TROIS||'/tmp/npm3/package/build')+'/'+r.request().url().split('/').pop(),headers:H,contentType:'text/javascript'}));
 await p.goto('file://'+(process.env.JEU||'/tmp/w/jeu/vite.html'));
 await p.waitForFunction('window.partie?.m');
 await p.evaluate(()=>__jeu("savoir.refait(()=>{})"));
 await p.waitForSelector('#intro:not([hidden]) canvas');
 const mesurer=()=>p.evaluate(()=>{const i=document.getElementById('intros'),cv=i.querySelector('canvas'),b=document.querySelector('#intro .bas');const r=b.getBoundingClientRect();return{bottom:i.style.bottom,hauteurCadre:i.clientHeight,hauteurCarte:Math.round(r.height),texte:document.getElementById('introt').textContent.length}});
 await p.waitForTimeout(150);
 const a=await mesurer();
 if(a.texte<1)throw new Error('la phrase du défi n’est pas affichée');
 for(let k=0;k<24;k++){await p.waitForTimeout(100);const m=await mesurer();if(m.bottom!==a.bottom||Math.abs(m.hauteurCadre-a.hauteurCadre)>1)throw new Error('cadre déplacé pendant l’écriture : '+JSON.stringify({avant:a,apres:m}));}
 // Jusqu'au premier écran à réponses : tout doit rester visible ou accessible dans la carte.
 for(let k=0;k<10&&!(await p.locator('.reps button').count());k++){await p.click('#introv').catch(()=>{});await p.waitForTimeout(250)}
 const q=await p.evaluate(()=>{const rep=document.querySelector('.reps button'),b=document.querySelector('#intro .bas'),v=document.getElementById('introv');if(!rep)return{absent:true};const r=rep.getBoundingClientRect(),p=b.getBoundingClientRect(),c=v.getBoundingClientRect();return{rep:{top:r.top,bottom:r.bottom},panneau:{top:p.top,bottom:p.bottom},continuer:{top:c.top,bottom:c.bottom},h:innerHeight,w:innerWidth,defile:b.scrollHeight>b.clientHeight+1,tactile:getComputedStyle(b).touchAction}});
 if(q.absent)throw new Error('les réponses du défi ne sont pas apparues');
 if(q.rep.top<0||q.rep.bottom>q.h||q.continuer.top<0||q.panneau.bottom>q.h+1)throw new Error('question hors écran : '+JSON.stringify(q));
 if(erreurs)throw new Error(erreurs+' erreur(s) JavaScript');
 console.log('OK bus : cadre immobile',a.bottom,'et question accessible',JSON.stringify(q));
 await b.close();
})().catch(e=>{console.log('ECHEC',e.message.slice(0,600));process.exit(1)});
