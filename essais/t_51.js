// photos vraies : estrades, caisses, baissé, glissade, chrono, versets ; node t_29.js → w51.jpg
const {chromium}=require('/opt/node22/lib/node_modules/playwright'),{execFileSync}=require('child_process');
(async()=>{const b=await chromium.launch({args:['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader']});const H={'access-control-allow-origin':'*'},p=await b.newPage({viewport:{width:900,height:520}});p.setDefaultTimeout(40000);p.on('pageerror',e=>console.log('ERR',e.message));
await p.route('**/phaser.min.js',r=>r.fulfill({path:'/tmp/npmph/package/dist/phaser.min.js',headers:H}));await p.route('**/three@*/**',r=>r.fulfill({path:'/tmp/npm3/package/build/'+r.request().url().split('/').pop(),headers:H,contentType:'text/javascript'}));await p.addInitScript(()=>{localStorage.sansintro=1;localStorage.sanschoix=1;localStorage.combat=1});
await p.goto('file:///tmp/w/jeu/vite.html');await p.waitForSelector('#jouer:enabled');await p.waitForFunction('partie.m');await p.click('#jouer');await p.waitForTimeout(500);const F=[];
const va=async k=>{await p.evaluate(k=>{jeu.registry.set('direct',1);partie.scene.start(k)},k);await p.waitForFunction(k=>partie.scene.key===k&&partie.h?.body&&!partie.busy,k);await p.evaluate(()=>{partie.invu=1e12;for(const e of document.querySelectorAll('#dit,#tact,#lecon,#niv'))e.style.display='none'})};
const prend=async()=>{await p.evaluate(()=>new Promise(f=>{const g=()=>{jeu.events.off('postrender',g);{let t=performance.now();for(let i=0;i<9;i++)__jeu('D3').rendu(partie,t+=16,16)};jeu.loop.sleep();f()};jeu.events.on('postrender',g)}));const f=`/tmp/w/w51_${F.length}.jpg`;await p.screenshot({path:f,type:'jpeg',quality:88});F.push(f);await p.evaluate(()=>jeu.loop.wake())};
const pose=(x,y=960)=>p.evaluate(([x,y])=>partie.h.body.reset(x,y),[x,y]);

await va('vallee');await p.evaluate(()=>{partie.arme(1);partie.invu=0});await pose(3380);await p.waitForTimeout(300);await prend();F.pop();await pose(3400);const V=[];await p.waitForFunction(()=>partie.lions[0].rug,null,{timeout:20000});await p.waitForTimeout(350);await prend();await p.waitForFunction(()=>partie.lions[0].ch>partie.time.now&&partie.lions[0].arret<partie.time.now);await p.waitForTimeout(150);console.log(await p.evaluate(()=>[partie.lions[0].x,partie.lions[0].body.velocity.x,partie.h.x]));await prend();await p.evaluate(()=>partie.calme_(partie.lions[0]));await p.waitForTimeout(4000);await prend();
execFileSync('python3',['-c',`import sys
from PIL import Image
F=[Image.open(f) for f in sys.argv[1:]];w,h=F[0].size;W=Image.new('RGB',(w*2,h*2))
for i,f in enumerate(F):W.paste(f,(w*(i%2),h*(i//2)))
W.save('/tmp/w/w51.jpg',quality=88)`,...F]);await b.close()})().catch(e=>{console.log('ECHEC',e.message.slice(0,300));process.exit(1)})
