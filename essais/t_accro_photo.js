// photos vraies : estrades, caisses, baissé, glissade, chrono, versets ; node t_29.js → w29.jpg
const {chromium}=require('/opt/node22/lib/node_modules/playwright'),{execFileSync}=require('child_process');
(async()=>{const b=await chromium.launch({args:['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader']});const H={'access-control-allow-origin':'*'},p=await b.newPage({viewport:{width:900,height:520}});p.setDefaultTimeout(40000);p.on('pageerror',e=>console.log('ERR',e.message));
await p.route('**/phaser.min.js',r=>r.fulfill({path:'/tmp/npmph/package/dist/phaser.min.js',headers:H}));await p.route('**/three@*/**',r=>r.fulfill({path:'/tmp/npm3/package/build/'+r.request().url().split('/').pop(),headers:H,contentType:'text/javascript'}));await p.addInitScript(()=>{localStorage.sansintro=1;localStorage.sanschoix=1;localStorage.combat=1});
await p.goto('file:///tmp/w/jeu/vite.html');await p.waitForSelector('#jouer:enabled');await p.waitForFunction('partie.m');await p.click('#jouer');await p.waitForTimeout(500);const F=[];
const va=async k=>{await p.evaluate(k=>{jeu.registry.set('direct',1);partie.scene.start(k)},k);await p.waitForFunction(k=>partie.scene.key===k&&partie.h?.body&&!partie.busy,k);await p.evaluate(()=>{partie.invu=1e12;for(const e of document.querySelectorAll('#dit,#tact,#lecon,#niv'))e.style.display='none'})};
const prend=async()=>{await p.evaluate(()=>new Promise(f=>{const g=()=>{jeu.events.off('postrender',g);__jeu('D3').rendu(partie,performance.now(),16);jeu.loop.sleep();f()};jeu.events.on('postrender',g)}));const f=`/tmp/w/wacc_${F.length}.jpg`;await p.screenshot({path:f,type:'jpeg',quality:88});F.push(f);await p.evaluate(()=>jeu.loop.wake())};
const pose=(x,y=960)=>p.evaluate(([x,y])=>partie.h.body.reset(x,y),[x,y]);
await va('jericho');await pose(3600,700);await p.waitForTimeout(900);await prend();F.pop();
await p.evaluate(()=>{const T=__jeu('T'),h=partie.h;partie.children;partie.invu=0;window.OK_=0;const o=partie.sols.find(q=>q[0]===3640&&q[1]===740),y=o[1];h.body.reset(o[0]-22,y-60);const e=h.body.bottom-(y+55);h.body.reset(o[0]-22,y-60-e);h.body.setVelocity(140,0);T.d=1});
for(const n of['partie.accro&&!partie.accro.m','partie.accro&&partie.accro.m','!partie.accro']){await p.waitForFunction(n,null,{polling:8,timeout:6000}).catch(()=>console.log('raté '+n));await prend();console.log(await p.evaluate(()=>JSON.stringify([partie.h.x|0,partie.h.body.bottom|0,partie.accro])))}
execFileSync('python3',['-c',`import sys
from PIL import Image
F=[Image.open(f).crop((200,80,700,480)) for f in sys.argv[1:]];W=Image.new('RGB',(1500,400))
for i,f in enumerate(F):W.paste(f,(500*i,0))
W.save('/tmp/kk/acc.jpg',quality=88)`,...F]);await b.close()})().catch(e=>{console.log('ECHEC',e.message.slice(0,300));process.exit(1)})
