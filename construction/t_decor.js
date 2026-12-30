// photos vraies : estrades, caisses, baissé, glissade, chrono, versets ; node t_29.js → w29.jpg
const {chromium}=require('/opt/node22/lib/node_modules/playwright'),{execFileSync}=require('child_process');
(async()=>{const b=await chromium.launch({args:['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader']});const H={'access-control-allow-origin':'*'},p=await b.newPage({viewport:{width:1300,height:560}});p.setDefaultTimeout(40000);p.on('pageerror',e=>console.log('ERR',e.message));
await p.route('**/phaser.min.js',r=>r.fulfill({path:'/tmp/npmph/package/dist/phaser.min.js',headers:H}));await p.route('**/three@*/**',r=>r.fulfill({path:'/tmp/npm3/package/build/'+r.request().url().split('/').pop(),headers:H,contentType:'text/javascript'}));await p.addInitScript(()=>{localStorage.sansintro=1;localStorage.sanschoix=1;localStorage.combat=1});
// par http : en file://, les plantes peintes ne se chargent pas et manquent sur la photo
const fs=require('fs'),S=require('http').createServer((q,r)=>fs.readFile('/tmp/w/'+(process.env.J||'jeu')+decodeURIComponent(q.url.split('?')[0]),(e,d)=>{r.writeHead(e?404:200,{'content-type':/html/.test(q.url)?'text/html':'application/octet-stream'});r.end(d)}));await new Promise(f=>S.listen(0,f));await p.goto('http://localhost:'+S.address().port+'/vite.html');await p.waitForSelector('#jouer:enabled');await p.waitForFunction('partie.m');await p.click('#jouer');await p.waitForTimeout(500);const F=[];
const va=async k=>{await p.evaluate(k=>{jeu.registry.set('direct',1);partie.scene.start(k)},k);await p.waitForFunction(k=>partie.scene.key===k&&partie.h?.body&&!partie.busy,k);await p.evaluate(()=>{partie.invu=1e12;for(const e of document.querySelectorAll('#dit,#tact,#lecon,#niv'))e.style.display='none'})};
const prend=async()=>{await p.evaluate(()=>{__jeu('D3').rendu(partie,performance.now(),16)});await p.waitForLoadState('networkidle').catch(()=>{});await p.waitForTimeout(250);await p.evaluate(()=>new Promise(f=>{const g=()=>{jeu.events.off('postrender',g);__jeu('D3').rendu(partie,performance.now(),16);jeu.loop.sleep();f()};jeu.events.on('postrender',g)}));const f=`/tmp/w/wjer_${process.argv[3]}_${F.length}.jpg`;await p.screenshot({path:f,type:'jpeg',quality:88});F.push(f);await p.evaluate(()=>jeu.loop.wake())};
const pose=(x,y=960)=>p.evaluate(([x,y])=>partie.h.body.reset(x,y),[x,y]);
const N=process.argv[2]||'jerusalem',D=(process.argv[3]||'').split(',').map(Number),out=process.argv[4]||'/tmp/kk/jer.jpg';await va(N);await p.waitForTimeout(900);await prend();F.pop();
for(const x of D){await p.evaluate(x=>{partie.physics.pause();partie.busy=true;const c=partie.cameras.main;c.stopFollow();c.setZoom(.95);c.centerOn(x,800);document.getElementById('hud').style.display='none'},x);await p.waitForTimeout(200);await prend()}
execFileSync('python3',['-c',`import sys
from PIL import Image
o=sys.argv[1];F=[Image.open(f) for f in sys.argv[2:]];w,h=F[0].size;W=Image.new('RGB',(w,h*len(F)))
for i,f in enumerate(F):W.paste(f,(0,h*i))
W.save(o,quality=85)`,out,...F]);await b.close();S.close()})().catch(e=>{console.log('ECHEC',e.message.slice(0,300));process.exit(1)})
