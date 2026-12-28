// Sur téléphone, même le texte replié (#dit.bas) reste en haut et ne masque pas les commandes de saut.
// Usage : node essais/t_dit_tel.js  (JEU=... pour viser un autre index construit)
const {chromium}=require('/opt/node22/lib/node_modules/playwright');
(async()=>{
 const b=await chromium.launch({args:['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--allow-file-access-from-files','--autoplay-policy=no-user-gesture-required']});
 const H={'access-control-allow-origin':'*'};
 const c=await b.newContext({viewport:{width:390,height:844},hasTouch:true,isMobile:true,deviceScaleFactor:1});
 const p=await c.newPage();p.setDefaultTimeout(40000);let erreurs=0;p.on('pageerror',e=>{erreurs++;console.log('ERR',e.message)});
 await p.route('**/phaser.min.js',r=>r.fulfill({path:process.env.PHASER||'/tmp/npmph/package/dist/phaser.min.js',headers:H}));
 await p.route('**/three@*/**',r=>r.fulfill({path:(process.env.TROIS||'/tmp/npm3/package/build')+'/'+r.request().url().split('/').pop(),headers:H,contentType:'text/javascript'}));
 await p.addInitScript(()=>{localStorage.sansintro=1;localStorage.sanschoix=1;localStorage.combat=1;localStorage.double=1});
 await p.goto('file://'+(process.env.JEU||'/tmp/w/jeu/vite.html'));
 await p.waitForSelector('#jouer:enabled');await p.waitForFunction('window.partie?.m');
 await p.click('#jouer');await p.waitForTimeout(400);
 await p.evaluate(()=>partie.scene.start('mer'));
 await p.waitForFunction(()=>partie.scene.key==='mer'&&partie.h&&!partie.busy);
 await p.waitForTimeout(300);
 await p.evaluate(()=>__jeu("ligne.cache();$('dit').textContent='Attention aux serpents !';$('dit').classList.add('bas');$('dit').classList.remove('off')"));
 await p.waitForTimeout(120);
 const r=await p.evaluate(()=>{const d=document.getElementById('dit'),b=d.getBoundingClientRect(),t=document.getElementById('tact').getBoundingClientRect(),hud=document.getElementById('hud').getBoundingClientRect();return{texte:d.textContent,classe:d.className,rect:{top:b.top,bottom:b.bottom,left:b.left,right:b.right},tact:{top:t.top,bottom:t.bottom,height:t.height},hud:{bottom:hud.bottom},h:innerHeight,w:innerWidth,style:{top:getComputedStyle(d).top,bottom:getComputedStyle(d).bottom}}});
 if(!r.classe.includes('bas'))throw new Error('le texte replié a perdu sa classe');
 if(r.rect.top>r.h*.4)throw new Error('texte encore en bas : '+JSON.stringify(r));
 if(r.rect.left<0||r.rect.right>r.w)throw new Error('texte hors largeur : '+JSON.stringify(r));
 if(r.tact.height>0&&r.rect.bottom>r.tact.top)throw new Error('texte recouvre les commandes : '+JSON.stringify(r));
 if(r.rect.top<r.hud.bottom-4)throw new Error('texte sous le bandeau : '+JSON.stringify(r));
 if(erreurs)throw new Error(erreurs+' erreur(s) JavaScript');
 console.log('OK telephone : texte replié en haut et zone de saut libre',JSON.stringify(r));
 await b.close();
})().catch(e=>{console.log('ECHEC',e.message.slice(0,600));process.exit(1)});
