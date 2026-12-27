// ticket 3 : peut-on traverser une planche ou une plateforme, par-dessous (saut, double saut), par-dessus (chute) ou par le côté ?
const {chromium}=require('/opt/node22/lib/node_modules/playwright');
(async()=>{const b=await chromium.launch({args:['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader']});const H={'access-control-allow-origin':'*'},p=await b.newPage({viewport:{width:500,height:320}});p.setDefaultTimeout(20000);p.on('pageerror',e=>console.log('ERR',e.message));
await p.route('**/phaser.min.js',r=>r.fulfill({path:'/tmp/npmph/package/dist/phaser.min.js',headers:H}));await p.route('**/three@*/**',r=>r.fulfill({path:'/tmp/npm3/package/build/'+r.request().url().split('/').pop(),headers:H,contentType:'text/javascript'}));await p.addInitScript(()=>{localStorage.sansintro=1;localStorage.sanschoix=1;localStorage.combat=1});
await p.goto('file:///tmp/w/jeu/vite.html');await p.waitForSelector('#jouer:enabled');await p.waitForFunction('partie.m');await p.click('#jouer');await p.waitForTimeout(500);
for(const k of ["ciel"]){await p.evaluate(k=>{jeu.loop.wake();partie.scene.start(k)},k);await p.waitForFunction(k=>partie.scene.key===k&&partie.h&&!partie.busy,k);await p.waitForTimeout(300);await p.setViewportSize({width:1000,height:560});await p.evaluate(()=>{jeu.loop.stop();let t=performance.now()+100;partie.h.body.reset(4990,250);for(let i=0;i<60;i++){t+=16.7;jeu.step(t,16.7)}__jeu("D3").rendu(partie,t,16)});await p.screenshot({path:"pl_ciel.jpg"});}await b.close();return;for(const k of []){
 console.log(k,JSON.stringify(await p.evaluate(()=>{jeu.loop.stop();let t=performance.now()+100;const s=partie,h=s.h,b=h.body,K=s.k,pas=(o={})=>{s.invu=1e12;s.coeur=3;s.busy=false;K.d.isDown=!!o.d;K.g.isDown=!!o.g;if(o.s&&!K.s.isDown)K.s._justDown=true;K.s.isDown=!!o.s;t+=1000/60;jeu.headlessStep(t,1000/60)};
  const P=[...s.physics.world.staticBodies].filter(o=>o.enable&&o.height<=70&&o.width>=60),R=[];let n=0;for(const o of P){const cx=(o.left+o.right)/2,un=o.checkCollision;if(!o.enable)continue;
   // dessous
   for(const dx of[0,-o.width/2+14,o.width/2-14])for(const dbl of[0,12,22]){n++;h.body.reset(cx+dx,o.bottom+95);let vu=0;for(let i=0;i<60&&!vu;i++){const x0=h.x;pas({s:dbl?i<dbl||i>dbl+2:1});if(Math.abs(h.x-cx)>o.width/2-10)break;if(o.enable&&b.bottom<=o.top+4)vu=1}if(vu)R.push(['dessous',o.left|0,o.top|0,o.width|0,o.height|0,'dbl'+dbl,'bas:'+un.down])}
   // chute
   n++;h.body.reset(cx,o.top-520);h.body.velocity.y=900;for(let i=0;i<70;i++){pas();if(b.top>o.bottom+4&&Math.abs(h.x-cx)<o.width/2&&o.enable){R.push(['chute',o.left|0,o.top|0,o.width|0,o.height|0]);break}}}
  return{planches:P.length,essais:n,traverse:R.slice(0,12),nb:R.length}})))}
await b.close()})().catch(e=>{console.log('ECHEC',e.message.slice(0,300));process.exit(1)})
