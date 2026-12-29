// commandes tactiles, vrais appuis à plusieurs doigts : node t_tactile.js largeur hauteur
const {chromium}=require('/opt/node22/lib/node_modules/playwright');
(async()=>{const W=+process.argv[2]||390,Hh=+process.argv[3]||760,b=await chromium.launch({args:['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader']});const H={'access-control-allow-origin':'*'},c=await b.newContext({viewport:{width:W,height:Hh},hasTouch:true,isMobile:true}),p=await c.newPage();p.setDefaultTimeout(40000);let mal=0;const dit=(n,ok,x='')=>{if(!ok)mal++;console.log((ok?'ok    ':'ECHEC ')+n,x)};p.on('pageerror',e=>dit('erreur '+e.message,0));
await p.route('**/phaser.min.js',r=>r.fulfill({path:'/tmp/npmph/package/dist/phaser.min.js',headers:H}));await p.route('**/three@*/**',r=>r.fulfill({path:'/tmp/npm3/package/build/'+r.request().url().split('/').pop(),headers:H,contentType:'text/javascript'}));await p.addInitScript(()=>{localStorage.sansintro=1;localStorage.sanschoix=1;localStorage.combat=1;localStorage.appris=1});
await p.goto('file:///tmp/w/'+(process.env.J||'jeu')+'/vite.html'+(process.env.Q||''));await p.waitForSelector('#jouer:enabled');await p.waitForFunction('partie.m');await p.tap('#jouer');await p.waitForFunction("partie.h&&!partie.busy&&document.getElementById('titre').hidden");await p.waitForTimeout(900);
await p.evaluate("0");await p.evaluate(()=>{for(const i of['tb','tl'])document.getElementById(i).hidden=false});await p.waitForTimeout(300);

for(const N of (process.argv[4]||'desert').split(',')){await p.evaluate(n=>partie.scene.start(n),N);await p.waitForFunction(n=>partie.scene.key===n&&partie.h,N);await p.waitForTimeout(1800);
const r=await p.evaluate(async()=>{const b=document.querySelector('#tact [data-k=d]'),T=__jeu('T'),q=b.getBoundingClientRect(),att=n=>new Promise(r=>setTimeout(r,n));let trous=0,faux=0,chutes=0,cours=0;const h=partie.h;
 const S=[...partie.physics.world.staticBodies].filter(o=>o.enable&&o.width>150&&!o.checkCollision.none).sort((a,b)=>a.x-b.x),pas=Math.max(1,Math.floor(S.length/9)),fin_=performance.now()+42000;
 for(let i=0;i<S.length&&performance.now()<fin_;i+=pas){const o=S[i];if(partie.busy||partie.h!==h){await att(300);if(partie.h!==h)break;if(partie.busy)continue}
  partie.invu=1e12;h.setPosition(o.right-110,o.y-h.body.height);h.body.reset(o.right-110,o.y-h.body.height-2);await att(350);if(!h.body.blocked.down&&!h.body.touching.down)continue;const y0=h.body.bottom;if(Math.abs(y0-o.y)>6)continue;cours++;
  const t=new Touch({identifier:5+i,target:b,clientX:q.x+30,clientY:q.y+30});b.dispatchEvent(new TouchEvent('touchstart',{touches:[t],changedTouches:[t],bubbles:true,cancelable:true}));await att(60);b.dispatchEvent(new TouchEvent('touchcancel',{touches:[],changedTouches:[t],bubbles:true}));
  const t0=performance.now();while(T.d&&performance.now()-t0<2200)await att(30);const x=h.x;await att(500);
  if(h.body.bottom>y0+140)chutes++;else if(!T.d&&performance.now()-t0<2500)Math.abs(o.right-x)<70?trous++:faux++;
  const u=new Touch({identifier:900+i,target:b,clientX:q.x+30,clientY:q.y+30});b.dispatchEvent(new TouchEvent('touchstart',{touches:[u],changedTouches:[u],bubbles:true,cancelable:true}));b.dispatchEvent(new TouchEvent('touchend',{touches:[],changedTouches:[u],bubbles:true}))}
 return{plateformes:S.length,cours,trous,faux,chutes}});dit(N,!r.chutes,JSON.stringify(r))}
await b.close();console.log(mal?'ECHEC':'OK')})().catch(e=>{console.log('ECHEC',e.message.slice(0,300));process.exit(1)})
