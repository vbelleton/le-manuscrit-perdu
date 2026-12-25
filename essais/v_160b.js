const {chromium}=require('/opt/node22/lib/node_modules/playwright');
(async()=>{const b=await chromium.launch({args:['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader']});const H={'access-control-allow-origin':'*'},p=await b.newPage({viewport:{width:1000,height:620}});p.setDefaultTimeout(6000);p.on('pageerror',e=>console.log('ERR',e.stack.slice(0,400)));
await p.route('**/phaser.min.js',r=>r.fulfill({path:'/tmp/npmph/package/dist/phaser.min.js',headers:H}));await p.route('**/three@*/**',r=>r.fulfill({path:'/tmp/npm3/package/build/'+r.request().url().split('/').pop(),headers:H,contentType:'text/javascript'}));
await p.addInitScript(()=>{localStorage.lieuxvus='["jerusalem","mer"]'});
await p.goto('file:///tmp/w/'+(process.env.J||'jeu')+'/vite.html');await p.waitForSelector('#jouer:enabled');await p.waitForFunction('partie.m');await p.evaluate("partie.game.loop.stop()");
const ph=n=>p.screenshot({path:'/tmp/w/n_'+n+'.jpg'});
await p.evaluate("__jeu('atelierMet')(0)");await p.click('#persos');await p.waitForTimeout(900);await p.evaluate("[...document.querySelectorAll('.troupe button')][4].click()");await p.waitForTimeout(1500);await ph('perso');await p.keyboard.press('Escape');await p.waitForTimeout(900);
await p.evaluate("__jeu('parchemin_test')").catch(()=>0);
await p.click('#lexique').catch(()=>0);
await p.evaluate("__jeu(`panneau(c=>{tete(c,'Psaume 119.105');const q=el('p','Ta parole est une lampe à mes pieds, et une lumière sur mon sentier.');c.append(q);explique(c,['Sentier','Un petit chemin étroit, souvent difficile à voir.'])})`)");await p.waitForTimeout(1800);await ph('def');await p.evaluate("__jeu('fermer')()");await p.waitForTimeout(1500);
await b.close()})().catch(e=>{console.log('ECHEC',e.message.slice(0,300));process.exit(1)})
