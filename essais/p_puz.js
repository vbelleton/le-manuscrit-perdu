// parchemin brisé : node p_puz.js page scene mode(clic|glisse)
const {chromium}=require('/opt/node22/lib/node_modules/playwright');const[,,pg,sc,mode]=process.argv;
(async()=>{const b=await chromium.launch({args:['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader']});const H={'access-control-allow-origin':'*'},p=await b.newPage({viewport:{width:1000,height:640}});const L=(...a)=>console.log(pg,sc,mode,...a);p.on('pageerror',e=>L('ERR',e.stack.slice(0,300)));
await p.route('**/phaser.min.js',r=>r.fulfill({path:'/tmp/npmph/package/dist/phaser.min.js',headers:H}));await p.route('**/three@*/**',r=>r.fulfill({path:'/tmp/npm3/package/build/'+r.request().url().split('/').pop(),headers:H,contentType:'text/javascript'}));
await p.goto('file:///tmp/w/jeu/'+pg);await p.waitForSelector('#jouer:enabled');await p.click('#jouer');await p.evaluate(s=>partie.scene.start(s),sc);await p.waitForFunction(s=>partie.scene.key===s&&partie.h&&!partie.busy,sc);await p.waitForTimeout(500);
await p.evaluate(()=>{const N=partie.n||1;partie.fragment(N,{x:partie.h.x,y:partie.h.y})});await p.waitForTimeout(1900);await p.screenshot({path:`/tmp/w/v${sc[0]}${pg.length}.jpg`});
const bs=()=>p.$$('#carte canvas >> xpath=..');L('hauteur',await p.evaluate(()=>[document.getElementById('carte').offsetHeight,innerHeight]));
const ord=async()=>p.evaluate(()=>[...document.querySelectorAll('#carte div button')].map(b=>+(b.getAttribute('aria-label')||'').slice(-1)-1));
const pt=k=>p.evaluate(k=>{const r=document.querySelector(`#carte [aria-label="Éclat ${k+1}"]`).getBoundingClientRect();return[r.x+r.width/2,r.y+r.height/2]},k);
for(let i=0;i<6;i++){const o=await ord();if(o[i]===i)continue;const A=await pt(i),B=await pt(o[i]);if(mode==='clic'){await p.mouse.click(...A);await p.mouse.click(...B)}else{await p.mouse.move(...A);await p.mouse.down();await p.mouse.move(...B,{steps:6});await p.mouse.up()}}
L('ordre',(await ord()).join());await p.waitForTimeout(2600);L(await p.evaluate(()=>document.getElementById('carte').innerText.slice(0,70).replace(/\n/g,' / ')));
const g=await p.$('#carte .go');if(g){await g.click();await p.waitForTimeout(5000);L('suite',await p.evaluate(()=>partie.scene.key+' '+partie.busy+' '+document.getElementById('pan').hidden))}await b.close()})().catch(e=>{console.log('ECHEC',pg,sc,mode,e.message.slice(0,300));process.exit(1)})
