// Rotation : partie lancée en portrait, puis téléphone basculé en paysage. Le jeu et son décor doivent remplir le nouvel écran et recadrer la caméra.
// Usage : node essais/t_rotation.js  (JEU=... pour viser un autre index construit)
const {chromium}=require('/opt/node22/lib/node_modules/playwright');
(async()=>{
 const b=await chromium.launch({args:['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--allow-file-access-from-files','--autoplay-policy=no-user-gesture-required']});
 const H={'access-control-allow-origin':'*'};
 const c=await b.newContext({viewport:{width:390,height:844},hasTouch:true,isMobile:true,deviceScaleFactor:1});
 const p=await c.newPage();p.setDefaultTimeout(40000);let erreurs=0;p.on('pageerror',e=>{erreurs++;console.log('ERR',e.message)});
 await p.route('**/phaser.min.js',r=>r.fulfill({path:process.env.PHASER||'/tmp/npmph/package/dist/phaser.min.js',headers:H}));
 await p.route('**/three@*/**',r=>r.fulfill({path:(process.env.TROIS||'/tmp/npm3/package/build')+'/'+r.request().url().split('/').pop(),headers:H,contentType:'text/javascript'}));
 await p.addInitScript(()=>{localStorage.sansintro=1;localStorage.sanschoix=1;localStorage.combat=1});
 await p.goto('file://'+(process.env.JEU||'/tmp/w/jeu/vite.html'));
 await p.waitForFunction('window.partie?.m');
 await p.tap('#jouer');await p.waitForTimeout(500);
 const mesure=()=>p.evaluate(()=>{const g=window.jeu,c=partie.cameras.main,h=partie.h,cv=g.canvas,r=cv.getBoundingClientRect(),z=c.zoom;return{w:innerWidth,h:innerHeight,gw:g.scale.width,gh:g.scale.height,cw:cv.width,ch:cv.height,rect:{w:r.width,h:r.height},zoom:z,zb:partie.zb,ciel:{w:partie.ciel.displayWidth*z,h:partie.ciel.displayHeight*z},heros:{x:(h.x-c.worldView.x)*z,y:(h.y-c.worldView.y)*z}}});
 const avant=await mesure();
 if(Math.abs(avant.gw-390)>1||Math.abs(avant.gh-844)>1)throw new Error('portrait initial mal dimensionné : '+JSON.stringify(avant));
 await p.setViewportSize({width:844,height:390});await p.waitForTimeout(500);
 const a=await mesure(),z=Math.min(2.150,Math.max(.45,Math.min((390-34)/432,844/430)));
 const loin=(x,y)=>Math.abs(x-y)>Math.max(1.5,Math.abs(y)*.01);
 if(loin(a.gw,844)||loin(a.gh,390))throw new Error('le jeu garde la taille portrait : '+JSON.stringify(a));
 if(loin(a.cw,a.gw)||loin(a.ch,a.gh))throw new Error('le canevas garde son ancienne taille : '+JSON.stringify(a));
 if(loin(a.rect.w,844)||loin(a.rect.h,390))throw new Error('le canevas ne remplit pas l’écran paysage : '+JSON.stringify(a));
 if(loin(a.zoom,z)||loin(a.zb,z))throw new Error('la caméra garde le zoom portrait : '+JSON.stringify({attendu:z,obtenu:a}));
 if(a.ciel.w<838||a.ciel.h<384)throw new Error('le décor ne couvre pas le paysage : '+JSON.stringify(a));
 if(a.heros.x<-20||a.heros.x>864||a.heros.y<-20||a.heros.y>410)throw new Error('le héros sort de l’écran après rotation : '+JSON.stringify(a));
 if(erreurs)throw new Error(erreurs+' erreur(s) JavaScript');
 console.log('OK rotation',JSON.stringify(a));
 await b.close();
})().catch(e=>{console.log('ECHEC',e.message.slice(0,700));process.exit(1)});
