// écran éteint puis rallumé : la musique reprend, même si le son du téléphone reste figé
const {chromium}=require('/opt/node22/lib/node_modules/playwright');const H={'access-control-allow-origin':'*'};
(async()=>{const srv=require('http').createServer((q,r)=>{const f='/tmp/w/jeu'+decodeURIComponent(q.url.split('?')[0]);require('fs').readFile(f,(e,d)=>{r.writeHead(e?404:200,{'content-type':f.endsWith('html')?'text/html':f.endsWith('mp3')?'audio/mpeg':'application/octet-stream'});r.end(d)})}).listen(0);const port=srv.address().port;
const b=await chromium.launch({args:['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--autoplay-policy=no-user-gesture-required']});
for(const panne of[0]){const p=await b.newPage({viewport:{width:900,height:500}});p.setDefaultTimeout(40000);p.on('pageerror',e=>console.log('ERR',e.message.slice(0,200)));
await p.route('**/phaser.min.js',r=>r.fulfill({path:'/tmp/npmph/package/dist/phaser.min.js',headers:H}));await p.route('**/three@*/**',r=>r.fulfill({path:'/tmp/npm3/package/build/'+r.request().url().split('/').pop(),headers:H,contentType:'text/javascript'}));if(panne)await p.route('**/musique/*',r=>r.abort());
await p.addInitScript(()=>{localStorage.sansintro=1;localStorage.sanschoix=1;localStorage.combat=1});await p.goto(`http://localhost:${port}/vite.html`);await p.waitForSelector('#jouer:enabled');await p.waitForFunction('partie.m');await p.click('#jouer');await p.waitForTimeout(3500);
const et=()=>p.evaluate(()=>{const v=__jeu('vraie'),m=__jeu('musique');return{lieu:m.lieu,piste:m.piste,joue:!!v.s,tension:v.tension,gp:+(v.s?.gp.gain.value??0).toFixed(2),g:+(v.s?.g.gain.value??0).toFixed(2),f:v.s?.f.frequency.value|0,pos:v.s?+(v.s.p0+__jeu('ac').currentTime-v.s.t).toFixed(1):null}});

const cache=v=>p.evaluate(v=>{Object.defineProperty(document,'hidden',{value:v,configurable:true});document.dispatchEvent(new Event('visibilitychange'))},v);
const ok=async()=>{const a=await p.evaluate(()=>[__jeu('ac').currentTime,__jeu('ac').state]);await p.waitForTimeout(500);const b=await p.evaluate(()=>[__jeu('ac').currentTime,__jeu('musique').v?.gain.value.toFixed(2),!!__jeu('musique').on,!!__jeu('vraie').s]);return{avance:b[0]>a[0],etat:a[1],vol:b[1],on:b[2],vraie:b[3]}};
console.log('avant',await ok(),'veille demandée',await p.evaluate(()=>!!navigator.wakeLock));
await cache(true);await p.evaluate(()=>__jeu('ac').suspend());await p.waitForTimeout(1500);console.log('éteint',await ok());await cache(false);await p.waitForTimeout(1500);console.log('retour simple',await ok());
// cas dur : resume() n'a plus d'effet
await cache(true);await p.evaluate(()=>{const a=__jeu('ac');a.suspend();a.resume=()=>Promise.reject(Error('interrompu'));window.vieux=a});await p.waitForTimeout(800);await cache(false);await p.waitForTimeout(2200);console.log('figé',await ok());
for(let i=0;i<3;i++){await p.mouse.click(450,300);await p.waitForTimeout(1100)}console.log('après trois touchers',await ok(),'sortie neuve',await p.evaluate(()=>__jeu('ac')!==vieux));
console.log('voix',await p.evaluate(async()=>{__jeu('voix.lit([V.lampe]);0');await new Promise(f=>setTimeout(f,900));return!!__jeu('voix').on}));await p.close()}
await b.close();srv.close()})().catch(e=>{console.log('ECHEC',e.message.slice(0,300));process.exit(1)});
