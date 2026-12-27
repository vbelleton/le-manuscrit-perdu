// photos vraies : estrades, caisses, baissé, glissade, chrono, versets ; node t_29.js → w50.jpg
const {chromium}=require('/opt/node22/lib/node_modules/playwright'),{execFileSync}=require('child_process');
(async()=>{const b=await chromium.launch({args:['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader']});const H={'access-control-allow-origin':'*'},p=await b.newPage({viewport:{width:900,height:520}});p.setDefaultTimeout(40000);p.on('pageerror',e=>console.log('ERR',e.message));
await p.route('**/phaser.min.js',r=>r.fulfill({path:'/tmp/npmph/package/dist/phaser.min.js',headers:H}));await p.route('**/three@*/**',r=>r.fulfill({path:'/tmp/npm3/package/build/'+r.request().url().split('/').pop(),headers:H,contentType:'text/javascript'}));await p.addInitScript(()=>{localStorage.sansintro=1;localStorage.sanschoix=1;localStorage.combat=1});
await p.goto('file:///tmp/w/jeu/vite.html');await p.waitForSelector('#jouer:enabled');await p.waitForFunction('partie.m');await p.click('#jouer');await p.waitForTimeout(500);const F=[];
const va=async k=>{await p.evaluate(k=>{jeu.registry.set('direct',1);partie.scene.start(k)},k);await p.waitForFunction(k=>partie.scene.key===k&&partie.h?.body&&!partie.busy,k);await p.evaluate(()=>{partie.invu=1e12;for(const e of document.querySelectorAll('#dit,#tact,#lecon,#niv'))e.style.display='none'})};
const prend=async()=>{await p.evaluate(()=>new Promise(f=>{const g=()=>{jeu.events.off('postrender',g);{let t=performance.now();for(let i=0;i<9;i++)__jeu('D3').rendu(partie,t+=16,16)};jeu.loop.sleep();f()};jeu.events.on('postrender',g)}));const f=`/tmp/w/w50_${F.length}.jpg`;await p.screenshot({path:f,type:'jpeg',quality:88});F.push(f);await p.evaluate(()=>jeu.loop.wake())};
const pose=(x,y=960)=>p.evaluate(([x,y])=>partie.h.body.reset(x,y),[x,y]);

await va('desert');console.log(await p.evaluate(()=>[partie.tnb?.[0]?.bx,__jeu('souffle').v]));await pose(1900);await p.waitForTimeout(500);await prend();F.pop();await prend();await pose(2010);await p.waitForFunction("!document.getElementById('pan').hidden");await p.waitForTimeout(900);await p.screenshot({path:'/tmp/w/w50_1.jpg',type:'jpeg'});F.push('/tmp/w/w50_1.jpg');
await p.click('[data-mot="0"]');await p.click('[data-mot="1"]');await p.waitForTimeout(600);await p.screenshot({path:'/tmp/w/w50_2.jpg',type:'jpeg'});F.push('/tmp/w/w50_2.jpg');await p.click('#carte .go');await p.waitForTimeout(2200);console.log('sphère',await p.evaluate(()=>[__jeu('souffle').v,__jeu('tenebres').cout(partie.tnb[0]),partie.busy,partie.tnb[0].b.visible]));
await p.evaluate(()=>__jeu('souffle').mot_(1));await p.waitForTimeout(1500);console.log('mot',await p.evaluate(()=>__jeu('souffle').v));
execFileSync('python3',['-c',`import sys
from PIL import Image
F=[Image.open(f) for f in sys.argv[1:]];w,h=F[0].size;W=Image.new('RGB',(w*2,h*2))
for i,f in enumerate(F):W.paste(f,(w*(i%2),h*(i//2)))
W.save('/tmp/w/w50.jpg',quality=88)`,...F]);await b.close()})().catch(e=>{console.log('ECHEC',e.message.slice(0,300));process.exit(1)})
