// photos vraies : estrades, caisses, baissé, glissade, chrono, versets ; node t_29.js → w56.jpg
const {chromium}=require('/opt/node22/lib/node_modules/playwright'),{execFileSync}=require('child_process');
(async()=>{const b=await chromium.launch({args:['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader']});const H={'access-control-allow-origin':'*'},p=await b.newPage({viewport:{width:900,height:520}});p.setDefaultTimeout(40000);p.on('pageerror',e=>console.log('ERR',e.message));
await p.route('**/phaser.min.js',r=>r.fulfill({path:'/tmp/npmph/package/dist/phaser.min.js',headers:H}));await p.route('**/three@*/**',r=>r.fulfill({path:'/tmp/npm3/package/build/'+r.request().url().split('/').pop(),headers:H,contentType:'text/javascript'}));await p.addInitScript(()=>{localStorage.sansintro=1;localStorage.sanschoix=1;localStorage.combat=1});
await p.goto('file:///tmp/w/jeu/vite.html');await p.waitForSelector('#jouer:enabled');await p.waitForFunction('partie.m');await p.click('#jouer');await p.waitForTimeout(500);const F=[];
const va=async k=>{await p.evaluate(k=>{jeu.registry.set('direct',1);partie.scene.start(k)},k);await p.waitForFunction(k=>partie.scene.key===k&&partie.h?.body&&!partie.busy,k);await p.evaluate(()=>{partie.invu=1e12;for(const e of document.querySelectorAll('#dit,#tact,#lecon,#niv'))e.style.display='none'})};
const prend=async()=>{await p.evaluate(()=>new Promise(f=>{const g=()=>{jeu.events.off('postrender',g);{let t=performance.now();for(let i=0;i<9;i++)__jeu('D3').rendu(partie,t+=16,16)};jeu.loop.sleep();f()};jeu.events.on('postrender',g)}));const f=`/tmp/w/w56_${F.length}.jpg`;await p.screenshot({path:f,type:'jpeg',quality:88});F.push(f);await p.evaluate(()=>jeu.loop.wake())};
const pose=(x,y=960)=>p.evaluate(([x,y])=>partie.h.body.reset(x,y),[x,y]);

await va('temple');for(const x of [4700,4960,5210]){await pose(x,600);await p.waitForTimeout(x===4700?700:900);if(x===4700){await prend();F.pop()}await prend()}
await p.setViewportSize({width:390,height:760});await p.waitForTimeout(700);await pose(4960,600);await p.waitForTimeout(700);console.log(await p.evaluate(()=>[partie.h.x,partie.h.y,partie.cameras.main.zoom,JSON.stringify(partie.cameras.main.worldView)]));await p.screenshot({path:'/tmp/w/z2.jpg',type:'jpeg'});
execFileSync('python3',['-c',`import sys
from PIL import Image
F=[Image.open(f) for f in sys.argv[1:]];w,h=F[0].size;W=Image.new('RGB',(w*2,h*2))
for i,f in enumerate(F):W.paste(f,(w*(i%2),h*(i//2)))
W.save('/tmp/w/w56.jpg',quality=88)`,...F]);await b.close()})().catch(e=>{console.log('ECHEC',e.message.slice(0,300));process.exit(1)})
