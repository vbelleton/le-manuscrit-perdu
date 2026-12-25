const {chromium}=require('/opt/node22/lib/node_modules/playwright');
(async()=>{const b=await chromium.launch({args:['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader']});const H={'access-control-allow-origin':'*'},p=await b.newPage({viewport:{width:1000,height:600}});p.setDefaultTimeout(60000);p.on('pageerror',e=>console.log('ERR',e.stack.slice(0,400)));
await p.route('**/phaser.min.js',r=>r.fulfill({path:'/tmp/npmph/package/dist/phaser.min.js',headers:H}));await p.route('**/three@*/**',r=>r.fulfill({path:'/tmp/npm3/package/build/'+r.request().url().split('/').pop(),headers:H,contentType:'text/javascript'}));
await p.goto('file:///tmp/w/'+(process.env.J||'jeu')+'/vite.html');await p.waitForSelector('#jouer:enabled');await p.waitForFunction('partie.m');
await p.evaluate(`__jeu("window.__f=0;document.getElementById('titre').hidden=true;intro(()=>{window.__f=1})")`);let q=0,rep=[0,3,2,0,1,1];
for(let i=0;i<80&&!await p.evaluate('window.__f');i++){const B=await p.$$('#intror button');if(B.length===4){if(q<2)await p.screenshot({path:`vd_${q}.jpg`,type:'jpeg'});await p.keyboard.press(String(rep[q]+1));q++;await p.waitForTimeout(500);if(q<3)await p.screenshot({path:`vd_${q}r.jpg`,type:'jpeg'})}else if(B.length)await B[0].click();else await p.click('#introv').catch(()=>{});await p.waitForTimeout(260)}
console.log('questions',q,await p.evaluate('[window.__f,localStorage.savoir]'));
console.log(await p.evaluate(`__jeu("[savoir.fait_(1)===FAITS[1],savoir.fait_(4)===FAITS[4],savoir.fait_(4).slice(0,40),savoir.compte('avant')]")`));
// une deuxième intro ne repose pas les questions
await p.evaluate(`__jeu("window.__f=0;intro(()=>{window.__f=1})")`);let n=0;for(let i=0;i<60&&!await p.evaluate('window.__f');i++){const B=await p.$$('#intror button');if(B.length===4)n++;if(B.length)await B[0].click();else await p.click('#introv').catch(()=>{});await p.waitForTimeout(260)}console.log('deuxième intro : questions',n);
await b.close()})().catch(e=>{console.log('ECHEC',e.message.slice(0,300));process.exit(1)})
