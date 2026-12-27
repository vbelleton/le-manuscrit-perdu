// saut réel : clavier, souris, doigt (horloge normale)
const {chromium}=require('/opt/node22/lib/node_modules/playwright');
(async()=>{const b=await chromium.launch({args:['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader']});const H={'access-control-allow-origin':'*'};
const c=await b.newContext({viewport:{width:844,height:390},hasTouch:!!process.env.TT}),p=await c.newPage();p.on('pageerror',e=>console.log('ERR',e.stack.slice(0,300)));
await p.route('**/phaser.min.js',r=>r.fulfill({path:'/tmp/npmph/package/dist/phaser.min.js',headers:H}));await p.route('**/three@*/**',r=>r.fulfill({path:'/tmp/npm3/package/build/'+r.request().url().split('/').pop(),headers:H,contentType:'text/javascript'}));
await p.addInitScript(()=>{localStorage.sansintro=1;localStorage.sanschoix=1;localStorage.combat=1;localStorage.volmus=0});
await p.goto('http://localhost:8123/index.html');await p.waitForFunction('window.partie?.m');await p.waitForTimeout(800);await p.click('#jouer');await p.waitForFunction(()=>partie.scene.key==='jerusalem'&&!partie.busy);await p.waitForTimeout(3500);
console.log(await p.evaluate(()=>JSON.stringify({act:document.activeElement?.id||document.activeElement?.tagName,gel:partie.gel,sol:partie.h.body.blocked.down,dit:document.querySelector('#dit').textContent,fps:partie.game.loop.actualFps})));
console.log(await p.evaluate(()=>new Promise(r=>{const L=[];let a=performance.now();const f=(t,d)=>{const n=performance.now();L.push([Math.round(n-a),Math.round(d),partie.h.body.blocked.down?1:0,Math.round(partie.h.y)]);a=n;if(L.length>12){partie.events.off('update',f);r(JSON.stringify(L))}};partie.events.on('update',f)})));if(process.env.DT){await b.close();return}
const essai=async(n,f)=>{await p.evaluate(()=>{window.y0=partie.h.y;window.mn=0;clearInterval(window.iv);window.iv=setInterval(()=>mn=Math.max(mn,y0-partie.h.y),8)});await f();await p.waitForTimeout(1800);console.log(n,'hauteur',Math.round(await p.evaluate('mn')))};
for(const k of['Space','ArrowUp','z','w'])await essai(k,()=>p.keyboard.press(k,{delay:200}));
await essai('souris',async()=>{await p.mouse.move(420,120);await p.mouse.down();await p.waitForTimeout(200);await p.mouse.up()});
if(process.env.TT)await essai('doigt',()=>p.touchscreen.tap(600,150));
await b.close()})().catch(e=>{console.log('ECHEC',e.message.slice(0,300));process.exit(1)})
