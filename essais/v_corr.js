// photos d'un niveau : node v_ray.js préfixe niveau x,y ...
const {chromium}=require('/opt/node22/lib/node_modules/playwright');const [pre,niv,...pts]=process.argv.slice(2);
(async()=>{const b=await chromium.launch({args:['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader']});const H={'access-control-allow-origin':'*'},p=await b.newPage({viewport:{width:1280,height:720}});p.setDefaultTimeout(30000);p.on('pageerror',e=>console.log('ERR',e.stack.slice(0,400)));p.on('console',m=>m.type()=='error'&&console.log('C',m.text().slice(0,600)));
await p.route('**/phaser.min.js',r=>r.fulfill({path:'/tmp/npmph/package/dist/phaser.min.js',headers:H}));await p.route('**/three@*/**',r=>r.fulfill({path:'/tmp/npm3/package/build/'+r.request().url().split('/').pop(),headers:H,contentType:'text/javascript'}));await p.addInitScript(()=>{localStorage.sansintro=1;localStorage.sanschoix=1;localStorage.combat=1;localStorage.double=1});
await p.goto('file:///tmp/w/'+(process.env.J||'jeu')+'/vite.html');await p.waitForSelector('#jouer:enabled');await p.waitForFunction('partie.m');await p.waitForFunction("__jeu('!!D3')");await p.click('#jouer');await p.waitForTimeout(400);
await p.evaluate(k=>partie.scene.start(k),niv);await p.waitForFunction(k=>partie.scene.key===k&&partie.h&&!partie.busy,niv);
await p.evaluate(()=>{const j=partie.game;j.loop.stop();window.t=performance.now()+100;window.pas=n=>{for(let i=0;i<n;i++){t+=16.7;j.step(t,16.7)}};window.photo=()=>{pas(1);if(!__jeu('D3'))return -1;const a=performance.now();__jeu('D3').rendu(partie,t,16);return performance.now()-a}});
const P=async(n)=>{await p.evaluate('photo()');await p.waitForTimeout(150);await p.evaluate('photo()');await p.screenshot({path:n,type:'jpeg',quality:85})};
const va=async(x,y)=>p.evaluate(([x,y])=>{partie.h.body.reset(x,y);pas(90)},[x,y]);
await P('vc0.jpg');
await p.evaluate(()=>__jeu("ligne.vide?.()"));await va(5640,950);await p.evaluate(()=>{partie.parole(4,'Presque ! Par où entre-t-on dans une ville ?',0,9000,1);pas(30)});await P('vc1.jpg');
await va(7500,950);await p.evaluate(()=>{__jeu('ligne.vide()');pas(5);partie.parole(4,'Les pèlerins chantaient ce psaume en arrivant ici. Vas-y, entre !',0,9000,1);pas(30)});await P('vc2.jpg');console.log(await p.evaluate('JSON.stringify([partie.texte.visible,partie.texte.x,partie.texte.y,partie.texte.place])'));
await p.evaluate(()=>partie.scene.start('jericho'));await p.waitForFunction(()=>{pas(1);return partie.scene.key==='jericho'&&partie.h&&!partie.busy});await p.waitForTimeout(900);await P('vc3.jpg');
await p.evaluate(()=>partie.scene.start('grotte'));await p.waitForFunction(()=>{pas(1);return partie.scene.key==='grotte'&&partie.h&&!partie.busy});await va(2480,950);await P('vc4.jpg');
await p.evaluate(`__jeu("savoir.refait(()=>{})")`);await p.waitForTimeout(1200);await p.click('#introv');await p.waitForTimeout(1500);await p.screenshot({path:'vc5.jpg',type:'jpeg'});
await b.close()})().catch(e=>{console.log('ECHEC',e.message.slice(0,400));process.exit(1)})
