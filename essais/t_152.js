// photos des plateformes d'un niveau, vrai rendu : node t_152.js lieu sortie x,y x,y ...
const {chromium}=require('/opt/node22/lib/node_modules/playwright'),{execFileSync}=require('child_process');
(async()=>{const[k,out,...P]=process.argv.slice(2),b=await chromium.launch({args:['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader']});const H={'access-control-allow-origin':'*'},p=await b.newPage({viewport:{width:1000,height:560}});p.setDefaultTimeout(40000);p.on('pageerror',e=>console.log('ERR',e.message));
await p.route('**/phaser.min.js',r=>r.fulfill({path:'/tmp/npmph/package/dist/phaser.min.js',headers:H}));await p.route('**/three@*/**',r=>r.fulfill({path:'/tmp/npm3/package/build/'+r.request().url().split('/').pop(),headers:H,contentType:'text/javascript'}));await p.addInitScript(()=>{localStorage.sansintro=1;localStorage.sanschoix=1;localStorage.combat=1});
await p.goto('file:///tmp/w/jeu/vite.html');await p.waitForSelector('#jouer:enabled');await p.waitForFunction('partie.m');await p.click('#jouer');await p.waitForTimeout(500);await p.evaluate(k=>partie.scene.start(k),k);await p.waitForFunction(k=>partie.scene.key===k&&partie.h&&!partie.busy,k);await p.waitForTimeout(300);
await p.evaluate(()=>{for(const e of document.querySelectorAll('#hud,#dit,#tact,#libere'))e.style.display='none';window.photo=(x,y)=>new Promise(f=>{const s=partie,c=s.cameras.main;s.busy=true;s.physics.world.pause();c.stopFollow();c.centerOn(x,y);s.invu=1e12;let n=0;const g=()=>{if(++n<3)return;jeu.events.off('postrender',g);__jeu('D3').rendu(s,performance.now(),16);f()};jeu.events.on('postrender',g)})});
const F=[];for(const q of P){await p.evaluate(([x,y])=>photo(x,y),q.split(',').map(Number));const f=`/tmp/w/pf_${out}_${F.length}.jpg`;await p.screenshot({path:f,type:'jpeg',quality:85});F.push(f)}
execFileSync('python3',['-c',`import sys
from PIL import Image
F=sys.argv[2:];W=Image.new('RGB',(1800,504*((len(F)+1)//2)))
for i,f in enumerate(F):W.paste(Image.open(f).resize((900,504)),(900*(i%2),504*(i//2)))
W.save(sys.argv[1],quality=85)`,`/tmp/w/${out}.jpg`,...F]);await b.close()})().catch(e=>{console.log('ECHEC',e.message.slice(0,300));process.exit(1)})
