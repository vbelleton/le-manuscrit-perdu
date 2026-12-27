// photographie le double saut toutes les 55 ms environ, pour chaque personnage demandé : node t_boule.js toi heroine… → boule.jpg
const {chromium}=require('/opt/node22/lib/node_modules/playwright'),{execFileSync}=require('child_process');
(async()=>{const b=await chromium.launch({args:['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader']});const H={'access-control-allow-origin':'*'},F=[];
for(const q of process.argv.slice(2)){const p=await b.newPage({viewport:{width:260,height:300}});p.setDefaultTimeout(40000);p.on('pageerror',e=>console.log('ERR',e.message));
await p.route('**/phaser.min.js',r=>r.fulfill({path:'/tmp/npmph/package/dist/phaser.min.js',headers:H}));await p.route('**/three@*/**',r=>r.fulfill({path:'/tmp/npm3/package/build/'+r.request().url().split('/').pop(),headers:H,contentType:'text/javascript'}));await p.addInitScript(q=>{localStorage.sansintro=1;localStorage.sanschoix=1;localStorage.combat=1;if(q!=='toi')localStorage.moi=q;localStorage.double=1},q);
await p.goto('file:///tmp/w/jeu/vite.html');await p.waitForSelector('#jouer:enabled');await p.waitForFunction('partie.m');await p.click('#jouer');await p.waitForTimeout(400);
await p.evaluate(()=>partie.scene.start('desert'));await p.waitForFunction(()=>partie.scene.key==='desert'&&partie.h&&!partie.busy);await p.waitForTimeout(300);
await p.evaluate(()=>{for(const e of document.querySelectorAll('#hud,#dit,#tact,#libere'))e.style.display='none';partie.invu=1e12;partie.h.setPosition(560,960);partie.h.body.setVelocity(0,0);__jeu('D3').rendu(partie,performance.now(),16);jeu.loop.sleep();window.T0=performance.now();window.pas=n=>{for(let i=0;i<n;i++){T0+=16.667;jeu.step(T0,16.667)}}});
await p.evaluate(()=>{pas(20);__jeu('T.sj=1,T.s=1');pas(17);__jeu('T.s=0');pas(2);__jeu('T.sj=1,T.s=1');pas(1)});
for(let i=0;i<9;i++){await p.evaluate(()=>{pas(3);const c=partie.cameras.main;c.stopFollow();c.setZoom(1.4);c.centerOn(partie.h.x,partie.h.y);partie.busy=0;__jeu('D3').rendu(partie,T0,16)});const f=`/tmp/w/bo_${F.length}.jpg`;await p.screenshot({path:f,type:'jpeg',quality:88});F.push(f)}
console.log(q,await p.evaluate(()=>[partie.saute2,partie.h.y|0]));await p.close()}
execFileSync('python3',['-c',`import sys
from PIL import Image
F=[Image.open(f) for f in sys.argv[1:]];w,h=F[0].size;W=Image.new('RGB',(w*9,h*(len(F)//9)))
for i,f in enumerate(F):W.paste(f,(w*(i%9),h*(i//9)))
W.save('/tmp/w/boule.jpg',quality=88)`,...F]);await b.close()})().catch(e=>{console.log('ECHEC',e.message.slice(0,300));process.exit(1)})
