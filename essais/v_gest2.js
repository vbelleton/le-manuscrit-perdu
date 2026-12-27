// films des gestes : node v_gestes.js david,ruth
const {chromium}=require('/opt/node22/lib/node_modules/playwright');
(async()=>{const b=await chromium.launch({args:['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader']});const H={'access-control-allow-origin':'*'},p=await b.newPage({viewport:{width:520,height:400}});p.setDefaultTimeout(30000);p.on('pageerror',e=>console.log('ERR',e.stack.slice(0,400)));
await p.route('**/phaser.min.js',r=>r.fulfill({path:'/tmp/npmph/package/dist/phaser.min.js',headers:H}));await p.route('**/three@*/**',r=>r.fulfill({path:'/tmp/npm3/package/build/'+r.request().url().split('/').pop(),headers:H,contentType:'text/javascript'}));
const L=process.argv[2].split(',');await p.addInitScript(q=>{localStorage.sansintro=1;localStorage.sanschoix=1;localStorage.decouverts=JSON.stringify(['david','daniel','ruth','moise','anne','salomon','asaph']);localStorage.heros=q},L[0]);
for(const k of L){if(k!==L[0]){await p.addInitScript(q=>{localStorage.heros=q},k)}await p.goto('file:///tmp/w/jeu/index.html');await p.waitForSelector('#jouer:enabled');await p.waitForFunction('partie.m');await p.click('#jouer');await p.waitForTimeout(500);
await p.evaluate(()=>{const s=partie;s.h.body.reset(1500,950);const j=s.game;j.loop.stop();window.T0=performance.now();window.av=n=>{for(let i=0;i<n;i++){T0+=16.7;j.step(T0,16.7)}};av(50)});
console.log(k,await p.evaluate(()=>{const s=partie,R=[];const L=s.et.filter(e=>!e.pris&&!e.cache).slice(0,4);s.vise=-1;L.forEach((e,i)=>{e.setPosition(s.h.x-30*i,s.h.y-60);s.range_(e);av(9)});av(100);return[L.map(e=>e.visible),s.m.file.length]}))}
await b.close()})().catch(e=>{console.log('ECHEC',e.message.slice(0,300));process.exit(1)})
