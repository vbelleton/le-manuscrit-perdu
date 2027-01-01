// Cinématiques peintes hors ligne (ed370). Après construire.sh : node essais/cinematiques/hors_ligne.js [installe|manque|arrive]
// MOTEURS = dossier contenant phaser.min.js, three.module.js et three.core.js ; JEU = autre construction que dist ; PHOTOS = dossier des captures.
const fs=require('fs'),path=require('path'),http=require('http');
let pw;try{pw=require('playwright')}catch{pw=require('/opt/node22/lib/node_modules/playwright')}
const JEU=path.resolve(process.env.JEU||'dist'),MOT=process.env.MOTEURS||'/tmp/moteurs',PH=process.env.PHOTOS||'/tmp',cas=process.argv[2]||'installe';
const TY={html:'text/html',js:'text/javascript',json:'application/json',webp:'image/webp',mp3:'audio/mpeg',png:'image/png'};
const vus=[],rates={};let bloque=()=>false;
const srv=http.createServer((q,r)=>{let f=decodeURIComponent(q.url.split('?')[0]).slice(1)||'index.html';vus.push(f);if(bloque(f)){rates[f]=(rates[f]||0)+1;r.writeHead(503);return r.end()}
 let b;try{b=fs.readFileSync(path.join(JEU,f))}catch{r.writeHead(404);return r.end()}
 if(f==='index.html')b=b.toString().replace('let cineN=0;function cinema(','window.__t={get peints(){return peints},LIEUXP,get A3(){return A3},cinema:(...a)=>cinema(...a)};let cineN=0;function cinema(');
 r.writeHead(200,{'content-type':TY[f.split('.').pop()]||'text/plain'});r.end(b)});
const verifie=(ok,t)=>{console.log((ok?'ok     ':'ECHEC  ')+cas+' : '+t);if(!ok)process.exitCode=1};
(async()=>{await new Promise(f=>srv.listen(0,f));const U='http://localhost:'+srv.address().port+'/';
const b=await pw.chromium.launch({args:['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader']});
const c=await b.newContext({viewport:{width:800,height:400},hasTouch:true,isMobile:true}),H={'access-control-allow-origin':'*'};
await c.route(/cdn\.jsdelivr\.net/,r=>r.fulfill({path:path.join(MOT,r.request().url().split('/').pop()),headers:H,contentType:'text/javascript'}));
await c.route(/fonts\.g/,r=>r.abort());
const p=await c.newPage(),err=[];p.setDefaultTimeout(40000);p.on('pageerror',e=>err.push(e.message));
await p.addInitScript(i=>{localStorage.sansintro=1;localStorage.sanschoix=1;localStorage.atelier=1;if(i)Object.defineProperty(navigator,'standalone',{value:true})},cas==='installe');
if(cas==='installe'){let n=0;bloque=f=>f==='peints/ami2.webp'&&++n<3||f==='musique/babylon.mp3'&&!rates[f]}
await p.goto(U+'?test=1');await p.waitForSelector('#jouer:enabled');await p.waitForFunction(()=>window.__t&&__t.A3);
const ouvre=async d=>{const t=Date.now();await p.evaluate(d=>{document.querySelector('#intros').replaceChildren();__t.cinema([{d,t:'Essai hors ligne',q:'heros',a:'toi',ms:60000}],()=>{})},d);await p.waitForSelector('#intros canvas',{state:'attached'});return Date.now()-t},
 photo=n=>p.screenshot({path:`${PH}/hors-ligne-${n}.jpg`,type:'jpeg',quality:82});
if(cas==='installe'){
 const F=JSON.parse(fs.readFileSync(path.join(JEU,'fichiers.json')));
const t0=Date.now();
 const fini=await p.waitForFunction(()=>localStorage.horsligne,{},{timeout:90000}).then(()=>1,()=>0);verifie(fini,'tous les fichiers rangés en '+Math.round((Date.now()-t0)/1000)+' s malgré des échecs '+JSON.stringify(rates));
 const K=await p.evaluate(async()=>(await(await caches.open('manuscrit-perdu-v1')).keys()).map(q=>new URL(q.url)).filter(u=>!u.search).map(u=>u.pathname.slice(1)));verifie(F.every(f=>K.includes(f)),F.filter(f=>K.includes(f)).length+' fichiers sur '+F.length);
 const der=Math.max(...F.filter(f=>/^peints/.test(f)&&f!=='peints/ami2.webp').map(f=>vus.indexOf(f))),mus=vus.indexOf('musique/zanzibar-tension.mp3');verifie(der<mus,'les dessins passent avant les musiques');
 await c.setOffline(true);srv.closeAllConnections();await p.reload();await p.waitForSelector('#jouer:enabled');await p.waitForFunction(()=>window.__t&&__t.A3);
 for(const d of['classe','maison','cour','reve','anges','route','pains']){const ms=await ouvre(d);verifie(await p.evaluate(d=>__t.peints.pret(d),d),'relancé hors ligne, '+d+' peinte et complète en '+ms+' ms')}await photo('installe')}
else{ // des dessins n'ont jamais été chargés
 const P=cas==='manque'?/peints\/(fond_maison|pere\w+|mere3_b)\.webp/:/peints\/(fond_maison|pere\w+)\.webp/;bloque=f=>P.test(f);
 const ms=await ouvre('maison');await p.waitForTimeout(1500);await photo(cas);
 verifie(await p.evaluate(()=>!__t.peints.pret('maison')),'la scène s’ouvre en '+ms+' ms sans tous ses dessins (voir la capture : rien en 3D)');
 if(cas==='arrive'){bloque=()=>false;const q=await p.waitForFunction(()=>__t.peints.pret('maison'),{},{timeout:20000}).then(()=>1,()=>0);await p.waitForTimeout(900);await photo('arrive-apres');verifie(q,'les dessins revenus complètent la scène ouverte')}}
verifie(!err.length,'aucune erreur de page '+err.join(' | ').slice(0,400));await b.close();srv.close()})().catch(e=>{console.log(cas,e.message.slice(0,300));process.exit(1)});
