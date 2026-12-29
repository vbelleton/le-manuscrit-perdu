// vraies musiques (demande 175) : elles partent, se tendent près d'un danger, se calment, reprennent après la pause, et le repli marche sans réseau
const {chromium}=require('/opt/node22/lib/node_modules/playwright');const H={'access-control-allow-origin':'*'};
(async()=>{const srv=require('http').createServer((q,r)=>{const f='/tmp/w/jeu'+decodeURIComponent(q.url.split('?')[0]);require('fs').readFile(f,(e,d)=>{r.writeHead(e?404:200,{'content-type':f.endsWith('html')?'text/html':f.endsWith('mp3')?'audio/mpeg':'application/octet-stream'});r.end(d)})}).listen(0);const port=srv.address().port;
const b=await chromium.launch({args:['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--autoplay-policy=no-user-gesture-required']});
for(const panne of[0,1]){const p=await b.newPage({viewport:{width:900,height:500}});p.setDefaultTimeout(40000);p.on('pageerror',e=>console.log('ERR',e.message.slice(0,200)));
await p.route('**/phaser.min.js',r=>r.fulfill({path:'/tmp/npmph/package/dist/phaser.min.js',headers:H}));await p.route('**/three@*/**',r=>r.fulfill({path:'/tmp/npm3/package/build/'+r.request().url().split('/').pop(),headers:H,contentType:'text/javascript'}));if(panne)await p.route('**/musique/*',r=>r.abort());
await p.addInitScript(()=>{localStorage.sansintro=1;localStorage.sanschoix=1;localStorage.combat=1});await p.goto(`http://localhost:${port}/vite.html`);await p.waitForSelector('#jouer:enabled');await p.waitForFunction('partie.m');await p.click('#jouer');await p.waitForTimeout(3500);
const et=()=>p.evaluate(()=>{const v=__jeu('vraie'),m=__jeu('musique');return{lieu:m.lieu,piste:m.piste,joue:!!v.s,tension:v.tension,gp:+(v.s?.gp.gain.value??0).toFixed(2),g:+(v.s?.g.gain.value??0).toFixed(2),f:v.s?.f.frequency.value|0,pos:v.s?+(v.s.p0+__jeu('ac').currentTime-v.s.t).toFixed(1):null}});
const force=()=>p.evaluate(async()=>{const m=__jeu('musique'),a=__jeu('ac').createAnalyser();a.fftSize=4096;m.v.connect(a);const x=new Float32Array(4096);let s=0,n=0;__jeu('voix.coupe();0');for(let i=0;i<60;i++){await new Promise(f=>setTimeout(f,50));a.getFloatTimeDomainData(x);for(const q of x)s+=q*q;n+=4096}return+Math.sqrt(s/n).toFixed(4)});
const niv=async l=>{await p.evaluate(l=>{document.getElementById('pan').hidden=true;partie.scene.start(l)},l);await p.waitForFunction(l=>partie.scene.key===l&&partie.h&&!partie.busy,l);await p.waitForTimeout(2500)};
if(panne){console.log('sans réseau',await et(),'force',await force());await niv('pains');console.log('sans réseau, pains',await et());await p.close();continue}
console.log('jerusalem',await et(),'force',await force());
await p.evaluate(()=>{const m=__jeu('musique');m.pause_=1;m.arrete()});await p.waitForTimeout(700);const a=await et();await p.evaluate(()=>{const m=__jeu('musique');m.pause_=0;m.joue()});await p.waitForTimeout(500);console.log('pause puis reprise',a.joue,(await et()).pos);
await niv('pains');console.log('pains',await et(),'force',await force());
await p.evaluate(()=>{const s=partie;s.blesse=()=>{};const o=s.serp?.[0]||s.serp?.getChildren?.()[0];window.x0=s.h.x;if(o){s.h.setPosition(o.x-60,o.y-60);s.h.body.moves=false}});await p.waitForTimeout(1500);console.log('près d’un serpent',await et());
await p.evaluate(()=>{const s=partie,o=s.tnb?.[0];if(o){s.h.setPosition(o.x-150,o.y0-60)}});await p.waitForTimeout(1500);console.log('près des ténèbres',await et());await p.evaluate(()=>{partie.h.setPosition(200,partie.h.y)});await p.waitForTimeout(5000);console.log('loin',await et());
await niv('desert');console.log('desert (musique du jeu)',await et(),'force',await force());
for(const st of['electro','auto']){await niv('pains');await p.evaluate(s=>__jeu('musique').choisit(s),st);await p.waitForTimeout(1800);console.log('ambiance',st,await et(),'force',await force())}
await p.close()}
await b.close();srv.close()})().catch(e=>{console.log('ECHEC',e.message.slice(0,300));process.exit(1)});
