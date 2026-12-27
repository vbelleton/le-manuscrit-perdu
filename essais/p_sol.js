const {chromium}=require('/opt/node22/lib/node_modules/playwright');
(async()=>{const b=await chromium.launch({args:['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader']});const H={'access-control-allow-origin':'*'};
const p=await b.newPage({viewport:{width:844,height:390}});
await p.route('**/phaser.min.js',r=>r.fulfill({path:'/tmp/npmph/package/dist/phaser.min.js',headers:H}));await p.route('**/three@*/**',r=>r.fulfill({path:'/tmp/npm3/package/build/'+r.request().url().split('/').pop(),headers:H,contentType:'text/javascript'}));
await p.addInitScript(()=>{localStorage.sansintro=1;localStorage.sanschoix=1;localStorage.combat=1;localStorage.volmus=0});
await p.goto('file:///tmp/w/jeu/index.html');await p.waitForFunction('window.partie?.m');await p.waitForTimeout(500);await p.click('#jouer');await p.waitForFunction(()=>partie.scene.key==='jerusalem'&&!partie.busy);await p.waitForTimeout(1500);
console.log(await p.evaluate(()=>{const j=partie.game;j.loop.stop();const R=j.renderer.render;let t=performance.now(),o='';const k=partie.k;const run=(ms,n,s)=>{let r=[];for(let i=0;i<n;i++){if(s&&i===1){k.s._justDown=true;k.s.isDown=true}if(s&&i===1+Math.ceil(200/ms)){k.s.isDown=false}t+=ms;j.step(t,ms);r.push((partie.h.body.blocked.down?'S':'-')+Math.round(partie.h.y))}return r.join(' ')};run(16.7,40);for(const ms of[17,50,100,240])o+=ms+' repos '+run(ms,6)+'\n  saut '+run(ms,Math.ceil(1000/ms)+3,1).slice(0,420)+'\n';return o}));
await b.close()})().catch(e=>{console.log('ECHEC',e.message.slice(0,300));process.exit(1)})
