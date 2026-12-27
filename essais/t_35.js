// photos vraies : estrades, caisses, baissé, glissade, chrono, versets ; node t_29.js → w29.jpg
const {chromium}=require('/opt/node22/lib/node_modules/playwright'),{execFileSync}=require('child_process');
(async()=>{const b=await chromium.launch({args:['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader']});const H={'access-control-allow-origin':'*'},p=await b.newPage({viewport:{width:900,height:520}});p.setDefaultTimeout(40000);p.on('pageerror',e=>console.log('ERR',e.message));
await p.route('**/phaser.min.js',r=>r.fulfill({path:'/tmp/npmph/package/dist/phaser.min.js',headers:H}));await p.route('**/three@*/**',r=>r.fulfill({path:'/tmp/npm3/package/build/'+r.request().url().split('/').pop(),headers:H,contentType:'text/javascript'}));await p.addInitScript(()=>{localStorage.sansintro=1;localStorage.sanschoix=1;localStorage.combat=1});
await p.goto('file:///tmp/w/jeu/vite.html');await p.waitForSelector('#jouer:enabled');await p.waitForFunction('partie.m');await p.click('#jouer');await p.waitForTimeout(500);const F=[];
const va=async k=>{await p.evaluate(k=>{jeu.registry.set('direct',1);partie.scene.start(k)},k);await p.waitForFunction(k=>partie.scene.key===k&&partie.h?.body&&!partie.busy,k);await p.evaluate(()=>{partie.invu=1e12;for(const e of document.querySelectorAll('#dit,#tact,#lecon,#niv'))e.style.display='none'})};
const prend=async()=>{await p.evaluate(()=>new Promise(f=>{const g=()=>{jeu.events.off('postrender',g);__jeu('D3').rendu(partie,performance.now(),16);jeu.loop.sleep();f()};jeu.events.on('postrender',g)}));const f=`/tmp/w/w29_${F.length}.jpg`;await p.screenshot({path:f,type:'jpeg',quality:88});F.push(f);await p.evaluate(()=>jeu.loop.wake())};
const pose=(x,y=960)=>p.evaluate(([x,y])=>partie.h.body.reset(x,y),[x,y]);
await va('jerusalem');const X=await p.evaluate(()=>{const Z=__jeu('ZJ');partie.h.body.reset(Z(3660),960);return Z(3660)});await p.waitForTimeout(400);await prend();F.pop();await prend();await p.evaluate(()=>{partie.dechiffre(1)});await p.waitForTimeout(3300);await prend();
await p.waitForFunction("partie.children.list.find(o=>o.g?.b&&Math.abs(o.x-partie.h.x)<300)?.g.ouvert");await p.waitForTimeout(800);await prend();await p.evaluate(()=>{const e=document.querySelector('#dit');e.style.display=''});
await p.evaluate(()=>{const G=partie.children.list.find(o=>o.g?.b&&Math.abs(o.x-partie.h.x)<300).g;const b=G.b[2];partie.h.body.reset(b.x,960);partie.buf=1e12});await p.waitForTimeout(900);await p.evaluate(()=>0);for(let i=0;i<30;i++){if(/humains/.test(await p.evaluate(()=>document.querySelector('#introt')?.textContent||document.querySelector('#intro').innerText)))break;await p.waitForTimeout(500)}await p.waitForTimeout(700);{const f='/tmp/w/w29_9.jpg';await p.screenshot({path:f,type:'jpeg',quality:88});F.push(f)}
execFileSync('python3',['-c',`import sys
from PIL import Image
F=[Image.open(f) for f in sys.argv[1:]];w,h=F[0].size;W=Image.new('RGB',(w*2,h*2))
for i,f in enumerate(F):W.paste(f,(w*(i%2),h*(i//2)))
W.save('/tmp/w/w35.jpg',quality=88)`,...F]);await b.close()})().catch(e=>{console.log('ECHEC',e.message.slice(0,300));process.exit(1)})
