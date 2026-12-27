// photographie les parchemins scellés : fermés, qui se fendent, déroulés, juste ; node t_sceau.js [W H] → sceau.jpg
const {chromium}=require('/opt/node22/lib/node_modules/playwright'),{execFileSync}=require('child_process');
(async()=>{const W=+process.argv[2]||700,Hh=+process.argv[3]||440,b=await chromium.launch({args:['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader']});const H={'access-control-allow-origin':'*'},p=await b.newPage({viewport:{width:W,height:Hh}});p.setDefaultTimeout(40000);p.on('pageerror',e=>console.log('ERR',e.message));
await p.route('**/phaser.min.js',r=>r.fulfill({path:'/tmp/npmph/package/dist/phaser.min.js',headers:H}));await p.route('**/three@*/**',r=>r.fulfill({path:'/tmp/npm3/package/build/'+r.request().url().split('/').pop(),headers:H,contentType:'text/javascript'}));await p.addInitScript(()=>{localStorage.sansintro=1;localStorage.sanschoix=1;localStorage.combat=1});
await p.goto('file:///tmp/w/jeu/vite.html');await p.waitForSelector('#jouer:enabled');await p.waitForFunction('partie.m');await p.click('#jouer');await p.waitForTimeout(500);
await p.evaluate(()=>partie.scene.start('vallee'));await p.waitForFunction(()=>partie.scene.key==='vallee'&&partie.h&&!partie.busy);await p.waitForTimeout(300);
await p.evaluate(()=>{for(const e of document.querySelectorAll('#dit,#tact,#libere'))e.style.display='none';window.B=partie.children.list.filter(o=>o.ch&&o.x<2100);partie.invu=1e12;partie.h.setPosition(B[0].x-90,960);window.photo=n=>new Promise(f=>{const g=()=>{if(!n())return;jeu.events.off('postrender',g);__jeu('D3').rendu(partie,performance.now(),16);jeu.loop.sleep();f()};jeu.events.on('postrender',g)})});
const F=[],prend=async(n,k)=>{await p.evaluate(n=>photo(eval(n)),n);const f=`/tmp/w/sc${k}.jpg`;await p.screenshot({path:f,quality:88,type:'jpeg'});F.push(f);await p.evaluate(()=>jeu.loop.wake())};
let i=0;await p.waitForTimeout(600);await prend('()=>true',i++);await p.evaluate(()=>{partie.h.setPosition(B[1].x,960)});await prend('()=>B[0].g.p>.5',i++);await prend('()=>B[1].dep>.3',i++);await p.waitForTimeout(700);await prend('()=>true',i++);
console.log(await p.evaluate(()=>B.map(b=>[b.m,b.dep,b.g.ouvert])));
await p.evaluate(()=>{partie.h.body.reset(B[2].x,940);partie.h.body.setVelocityY(-640)});await p.waitForTimeout(700);await prend('()=>true',i++);await p.evaluate(()=>partie.scene.start('jericho'));await p.waitForFunction(()=>partie.scene.key==='jericho'&&partie.h&&!partie.busy);await p.evaluate(()=>{partie.invu=1e12;partie.h.body.reset(5290,960)});await p.waitForTimeout(1500);await prend('()=>true',i++);
execFileSync('python3',['-c',`import sys
from PIL import Image
F=[Image.open(f) for f in sys.argv[1:]];w,h=F[0].size;W=Image.new('RGB',(w*3,h*2))
for i,f in enumerate(F):W.paste(f,(w*(i%3),h*(i//3)))
W.save('/tmp/w/sceau.jpg',quality=88)`,...F]);await b.close()})().catch(e=>{console.log('ECHEC',e.message.slice(0,300));process.exit(1)})
