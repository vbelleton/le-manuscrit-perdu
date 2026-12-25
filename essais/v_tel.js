// tous les écrans en taille téléphone : node v_tel.js 0|1|2 (tranche), images t_<format>_<écran>.jpg
const {chromium}=require('/opt/node22/lib/node_modules/playwright');const F={h:[844,390],v:[390,844],p:[667,375]},Q=process.argv.slice(2);
(async()=>{const b=await chromium.launch({args:['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader']});const H={'access-control-allow-origin':'*'},f=Q[0],[w,h]=F[f];const c=await b.newContext({viewport:{width:w,height:h},hasTouch:true,isMobile:true,deviceScaleFactor:1}),p=await c.newPage();p.setDefaultTimeout(12000);p.on('pageerror',e=>console.log('ERR',e.stack.slice(0,300)));
await p.route('**/phaser.min.js',r=>r.fulfill({path:'/tmp/npmph/package/dist/phaser.min.js',headers:H}));await p.route('**/three@*/**',r=>r.fulfill({path:'/tmp/npm3/package/build/'+r.request().url().split('/').pop(),headers:H,contentType:'text/javascript'}));await p.addInitScript(()=>{localStorage.sansintro=1;localStorage.combat=1;localStorage.double=1});
await p.goto('file:///tmp/w/'+(process.env.J||'jeu')+'/vite.html');await p.waitForSelector('#jouer:enabled');await p.waitForFunction('partie.m');
const P=async n=>{await p.screenshot({path:'t_'+f+'_'+n+'.jpg'});const r=await p.evaluate(()=>{const o=[];if(document.documentElement.scrollWidth>innerWidth)o.push('déborde '+document.documentElement.scrollWidth);for(const b of document.querySelectorAll('button,input,select')){const r=b.getBoundingClientRect();if(!r.width||getComputedStyle(b).visibility==='hidden')continue;if(r.width<40||r.height<40)o.push((b.id||b.textContent).slice(0,24)+' '+(r.width|0)+'x'+(r.height|0));if(r.left<-1||r.right>innerWidth+1)o.push('HORS '+(b.id||b.textContent).slice(0,24))}return o});console.log(f,n,r.join(' | '))};
const dors=n=>p.waitForTimeout(n),ferme=async()=>{await p.evaluate("__jeu('fermer(()=>0)')");await dors(650)};
await P('titre');await p.click('#jouer');await dors(500);
const S=async k=>{await p.evaluate(k=>partie.scene.start(k),k);await p.waitForFunction(k=>partie.scene.key===k&&partie.h&&!partie.busy,k);await dors(300)};
const V={jeu:async()=>{await S('vallee');await p.evaluate(()=>{const j=partie.game;j.loop.stop();window.t=performance.now()+100;window.pas=n=>{for(let i=0;i<n;i++){t+=16.7;j.step(t,16.7)}};partie.fronde=1;partie.pris=5;partie.arme(1);partie.h.body.reset(3400,960);pas(20);for(let i=0;i<8;i++){pas(1);__jeu('D3').rendu(partie,t,16)}});await P('jeu')},
 pause:async()=>{await p.evaluate("document.getElementById('pause').click()");await dors(1500);await P("pause");await ferme()},
 aide:async()=>{await p.evaluate("partie.busy=false;document.getElementById('aide').click()");await dors(900);await P('aide');await ferme()},
 perso:async()=>{await p.evaluate("__jeu('tresor.ouvre(()=>0)')");await dors(1500);await P('perso');await ferme()},
 psaumes:async()=>{await p.evaluate("__jeu('psautier.ouvre(()=>0)')");await dors(900);await P('psaumes');await ferme()},
 instru:async()=>{await p.evaluate("__jeu('instru.trouve(8,()=>0)')");await dors(2500);await P('instru');await ferme()},
 jarre:async()=>{await p.evaluate("__jeu('jarre(FAITS[9],{x:100,y:900},()=>0)')");await dors(1700);await P("jarre");await ferme()},
 lexique:async()=>{await p.evaluate("__jeu('lexique()')");await dors(900);await P('lexique');await ferme()},
 puzzle:async()=>{await S('temple');await p.evaluate("partie.fragment(8)");await dors(1900);await P('puzzle');await ferme()},
 bilan:async()=>{await S('temple');await p.evaluate("partie.bilan(8)");await dors(2800);await P('bilan');await p.evaluate("document.querySelector('#carte').scrollHeight;[...document.querySelectorAll('#pan,#pan *')].forEach(e=>{if(e.scrollHeight>e.clientHeight+20)e.scrollTop=1e5})");await dors(300);await P('bilan2');await ferme()},
 finale:async()=>{await S('temple');await p.evaluate("partie.boutDuVoyage()");await dors(1800);await P('finale')},
 classe:async()=>{await p.evaluate("__jeu('cinema(INTRO,()=>0)')");await dors(1500);await P('classe');for(let i=0;i<4;i++){await p.click('#introv');await dors(250)}await dors(1200);await P('maison')},
 reve:async()=>{await p.evaluate("__jeu('reve.montre(8,()=>0)')");await dors(4200);await P('reve0');await p.click('#introv');await dors(700);await P('reve1');await p.evaluate("document.querySelector('.reps button')?.click()");await dors(900);await P('reve2')}};
for(const k of Q.slice(1)){try{await V[k]()}catch(e){console.log('ECHEC',k,e.message.slice(0,200))}}await b.close()})().catch(e=>{console.log('ECHEC',e.message.slice(0,300));process.exit(1)})
