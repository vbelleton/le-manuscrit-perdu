// photos du niveau où l'on apprend tout ; node t_117v.js → w117v.jpg
const {chromium}=require('/opt/node22/lib/node_modules/playwright'),{execFileSync}=require('child_process');
(async()=>{const b=await chromium.launch({args:['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader']});const H={'access-control-allow-origin':'*'},p=await b.newPage({viewport:{width:900,height:520}});p.setDefaultTimeout(60000);p.on('pageerror',e=>console.log('ERR',e.stack.slice(0,300)));
await p.route('**/phaser.min.js',r=>r.fulfill({path:'/tmp/npmph/package/dist/phaser.min.js',headers:H}));await p.route('**/three@*/**',r=>r.fulfill({path:'/tmp/npm3/package/build/'+r.request().url().split('/').pop(),headers:H,contentType:'text/javascript'}));await p.addInitScript(()=>{localStorage.combat=1;localStorage.sansintro=1;localStorage.sanschoix=1});
await p.goto('file:///tmp/w/jeu/vite.html');await p.waitForFunction('window.partie?.m');const F=[];
const photo=async()=>{const f=`/tmp/w/w117v_${F.length}.jpg`;await p.evaluate(()=>new Promise(f=>{const g=()=>{jeu.events.off('postrender',g);let t=performance.now();for(let i=0;i<9;i++)__jeu('D3').rendu(partie,t+=16,16);jeu.loop.sleep();f()};jeu.events.on('postrender',g)}));await p.screenshot({path:f,type:'jpeg',quality:88});F.push(f);await p.evaluate(()=>jeu.loop.wake())};
await p.evaluate(()=>__jeu('tuto_()'));await p.waitForFunction(()=>partie.scene.key==='tuto'&&partie.h?.body&&!partie.busy);await p.waitForTimeout(5500);
for(const x of[620,1000,1420,1580,2240,2620,3080,7000]){await p.evaluate(x=>{partie.blesse=()=>{};partie.h.body.reset(x,x===1000?940:960)},x);await p.waitForTimeout(1100);await photo()}
execFileSync('python3',['-c',`import sys
from PIL import Image
F=[Image.open(f) for f in sys.argv[1:]];w,h=F[0].size;W=Image.new('RGB',(w*2,h*4))
for i,f in enumerate(F):W.paste(f,(w*(i%2),h*(i//2)))
W.save('/tmp/w/w117v.jpg',quality=85)`,...F]);await b.close()})().catch(e=>{console.log('ECHEC',e.message.slice(0,400));process.exit(1)})
