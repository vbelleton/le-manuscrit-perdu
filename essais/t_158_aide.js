// aide commune aux essais de l’étape psaumes (#158)
const {chromium}=require(require('fs').existsSync('/opt/node22/lib/node_modules/playwright')?'/opt/node22/lib/node_modules/playwright':'/tmp/pw/node_modules/playwright');
const H={'access-control-allow-origin':'*'};
async function ouvre(opt={}){
 const b=await chromium.launch({args:['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader']});
 const c=await b.newContext({viewport:{width:opt.w||900,height:opt.h||560},hasTouch:!!opt.tel,isMobile:!!opt.tel});
 const p=await c.newPage();p.setDefaultTimeout(30000);p.on('pageerror',e=>console.log('ERR',e.message.slice(0,200)));
 await p.route('**/phaser.min.js',r=>r.fulfill({path:'/tmp/npmph/package/dist/phaser.min.js',headers:H}));
 await p.route('**/three@*/**',r=>r.fulfill({path:'/tmp/npm3/package/build/'+r.request().url().split('/').pop(),headers:H,contentType:'text/javascript'}));
 await p.addInitScript(()=>{localStorage.sansintro=1;localStorage.sanschoix=1;localStorage.combat=1});
 await p.goto('file:///tmp/w/jeu/vite.html');await p.waitForSelector('#jouer:enabled');await p.waitForFunction('partie.m');
 return {b,p};
}
async function niveau(p,k){
 await p.evaluate(k=>{jeu.registry.set('direct',1);partie.scene.start(k)},k);
 await p.waitForFunction(k=>partie.scene.key===k&&partie.h?.body&&!partie.busy,k);
}
module.exports={ouvre,niveau};
