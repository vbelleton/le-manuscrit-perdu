// menu et jeu dans trois formats : node v_ecrans.js prefixe
const {chromium}=require('/opt/node22/lib/node_modules/playwright');const P=process.argv[2]||'/tmp/ec';
const un=async(b,n,W,H,tt)=>{const h={'access-control-allow-origin':'*'},c=await b.newContext({viewport:{width:W,height:H},hasTouch:!!tt,isMobile:!!tt}),p=await c.newPage();p.setDefaultTimeout(80000);
await p.route('**/phaser.min.js',r=>r.fulfill({path:'/tmp/npmph/package/dist/phaser.min.js',headers:h}));await p.route('**/three@*/**',r=>r.fulfill({path:'/tmp/npm3/package/build/'+r.request().url().split('/').pop(),headers:h,contentType:'text/javascript'}));
await p.addInitScript(()=>{localStorage.sansintro=1;localStorage.sanschoix=1;localStorage.combat=1;localStorage.volmus=0});await p.goto('http://localhost:8123/index.html');await p.waitForFunction('window.partie?.m&&!document.querySelector("#jouer").disabled');
await p.evaluate(()=>{const j=window.jeu||partie.game;j.loop.stop();window.T0=performance.now();window.av=(n,K='')=>{for(let i=0;i<n;i++){const k=partie.k;if(k){k.d.isDown=K.includes('d')}T0+=33;j.step(T0,33)}};av(4)});await p.screenshot({path:P+'_'+n+'_menu.jpg',type:'jpeg'});
if(process.env.MENU){await c.close();return}
await p.evaluate(()=>document.querySelector('#jouer').click());for(let i=0;i<40;i++){if(await p.evaluate(()=>{av(1);return partie.scene.key==='jerusalem'&&!partie.busy}))break;await p.waitForTimeout(150)}
for(const x of process.env.X.split(',')){await p.evaluate(x=>{partie.h.body.reset(x,900);av(14);av(8,'d')},+x);await p.screenshot({path:P+'_'+x+'.jpg',type:'jpeg'})}await c.close()};
(async()=>{const b=await chromium.launch({args:['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader']});const F={bureau:[1280,720],tel:[844,390,1],portrait:[390,844,1]};for(const f of(process.argv[3]||'bureau,tel,portrait').split(','))await un(b,f,...F[f]);await b.close()})().catch(e=>{console.log('ECHEC',e.message.slice(0,300));process.exit(1)})
