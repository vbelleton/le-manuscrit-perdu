// photographie un lieu entier, vue après vue, avec le vrai rendu : node t_bande.js lieu... → bande_<lieu>.jpg (rangées de trois vues)
const {chromium}=require('/opt/node22/lib/node_modules/playwright'),{execFileSync}=require('child_process');
(async()=>{const b=await chromium.launch({args:['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader']});const H={'access-control-allow-origin':'*'},p=await b.newPage({viewport:{width:1000,height:560}});p.setDefaultTimeout(40000);p.on('pageerror',e=>console.log('ERR',e.message));
await p.route('**/phaser.min.js',r=>r.fulfill({path:'/tmp/npmph/package/dist/phaser.min.js',headers:H}));await p.route('**/three@*/**',r=>r.fulfill({path:'/tmp/npm3/package/build/'+r.request().url().split('/').pop(),headers:H,contentType:'text/javascript'}));await p.addInitScript(()=>{localStorage.sansintro=1;localStorage.sanschoix=1;localStorage.combat=1});
await p.goto('file:///tmp/w/jeu/vite.html');await p.waitForSelector('#jouer:enabled');await p.waitForFunction('partie.m');await p.click('#jouer');await p.waitForTimeout(600);
for(const k of process.argv.slice(2)){await p.evaluate(k=>partie.scene.start(k),k);await p.waitForFunction(k=>partie.scene.key===k&&partie.h&&!partie.busy,k);await p.waitForTimeout(300);
const L=await p.evaluate(()=>{for(const e of document.querySelectorAll('#hud,#dit,#tact,#libere'))e.style.display='none';const k=partie.scene.key,ZJL=k==="jerusalem"?__jeu("JL"):0;window.photo=(x,y)=>new Promise(f=>{const s=partie,c=s.cameras.main;s.busy=true;s.physics.world.pause();c.stopFollow();c.centerOn(x,y);s.invu=1e12;let n=0;const g=()=>{if(++n<3)return;jeu.events.off('postrender',g);__jeu('D3').rendu(s,performance.now(),16);f()};jeu.events.on('postrender',g)});return k==="jerusalem"?ZJL:partie.L||partie.physics.world.bounds.right}),F=[];
const S=await p.evaluate(()=>partie.sols.map(s=>s.slice(0,2)));for(let x=450;x<L-200;x+=900){const y=await p.evaluate(x=>{const s=partie.sols.filter(s=>s[0]<x&&s[0]+s[2]>x&&s[1]>100).map(s=>s[1]);return(s.length?Math.max(...s.filter(v=>v<1250),600):1000)-170},x);await p.evaluate(([x,y])=>photo(x,y),[x,y]);const f=`/tmp/w/bd_${k}_${F.length}.jpg`;await p.screenshot({path:f,type:'jpeg',quality:80});F.push(f)}
execFileSync('python3',['-c',`import sys
from PIL import Image
F=sys.argv[2:];W=Image.new('RGB',(2100,392*((len(F)+2)//3)))
for i,f in enumerate(F):W.paste(Image.open(f).resize((700,392)),(700*(i%3),392*(i//3)))
W.save(sys.argv[1],quality=85)`,`/tmp/w/bande_${k}.jpg`,...F]);console.log(k,L,F.length)}
await b.close()})().catch(e=>{console.log('ECHEC',e.message.slice(0,300));process.exit(1)})
