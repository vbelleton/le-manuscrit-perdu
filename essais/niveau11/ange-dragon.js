// niveau 11, Le Temple : le boss est l'ange, puis l'ange fissuré et l'ombre, puis le dragon, puis il tombe.
// Aucun autre démon avant lui ; sa voix change à chaque étape (lumiere, froid, sombre, dragon).
// À chaque étape : tout le combat dans l'écran, le verset au-dessus des mots. Ensuite, retour dans le Temple : tout est remis à zéro.
// Usage : node essais/niveau11/ange-dragon.js [largeur hauteur tactile]   (jeu servi sur PAGE, comme boss.js)
const {chromium}=require('/opt/node22/lib/node_modules/playwright'),path=require('path'),fs=require('fs');
const [,,W=1180,H=740,TEL]=process.argv,OUT=process.env.SORTIE||path.join(__dirname,'captures'),PAGE=process.env.PAGE||'http://127.0.0.1:8765/index.html';
const echec=m=>{console.log('ECHEC',W+'x'+H,m);process.exit(1)};
(async()=>{
  fs.mkdirSync(OUT,{recursive:true});
  const b=await chromium.launch({args:['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader']});
  const p=await(await b.newContext({viewport:{width:+W,height:+H},hasTouch:!!TEL,isMobile:!!TEL})).newPage(),err=[],h={'access-control-allow-origin':'*'};
  p.setDefaultTimeout(90000);p.on('pageerror',e=>err.push(e.message));
  await p.route('**/phaser.min.js',r=>r.fulfill({path:'/tmp/npmph/package/dist/phaser.min.js',headers:h}));
  await p.route('**/three@*/**',r=>r.fulfill({path:'/tmp/npm3/package/build/'+r.request().url().split('/').pop(),headers:h,contentType:'text/javascript'}));
  await p.addInitScript(()=>{for(const k of['sansintro','sanschoix','combat','lecon','appris'])localStorage[k]=1;localStorage.chaines=9;localStorage.definition='basse'});
  await p.goto(PAGE);await p.waitForSelector('#jouer:enabled');await p.click('#jouer');await p.waitForTimeout(1200);
  const entre=async()=>{
    await p.evaluate(()=>{jeu.registry.set('direct',1);partie.scene.start('temple')});
    await p.waitForFunction(()=>partie.scene.key==='temple'&&partie.h&&!partie.busy);
    await p.evaluate(()=>{const s=partie;if(s.tnb?.length)throw Error('un autre démon attend avant le boss');s.fini_=1;s.ouvre(s.d3);s.invu=1e12;s.h.body.reset(6960,600)});
    await p.waitForFunction(()=>partie.bossU?.la&&partie.bossU.k===1&&partie.bossU.G&&partie.bossG?.b.length===3);
    await p.waitForTimeout(700);
  };
  const etat=()=>p.evaluate(()=>{
    const s=partie,B=s.bossU,G=B.G,v=s.cameras.main.worldView,bas=v.y+document.getElementById('hud').getBoundingClientRect().bottom/s.cameras.main.zoom,t=B.t.getBounds();
    return{manche:B.manche,voix:s.tonBoss().q,ange:G.a.alpha,noir:G.b.alpha,dragon:G.corps.alpha,rouge:G.corps.tintTopLeft===0xffffff,tetes:G.T.length,
      hors:Math.round(Math.max(v.x-6900,7290-v.right,v.x-s.h.x+20,bas-Math.min(...G.T.map(o=>o.im.getBounds().y)),bas-t.y,0)),verset:Math.round(t.bottom)};
  });
  const verifie=(e,m)=>{if(e.manche!==m.manche||e.tetes!==7||Object.keys(m).some(k=>typeof m[k]==='function'&&!m[k](e[k])))echec('étape '+m.manche+' '+JSON.stringify(e));if(e.hors>12||e.verset>484)echec('cadre '+JSON.stringify(e))};
  const passe=n=>p.evaluate(n=>{partie.bossU.manche=partie.bossU.etape=n;partie.bossU.vie=4-n},n),photo=n=>p.screenshot({path:path.join(OUT,`boss-${W}x${H}-${n}.png`)});
  await entre();verifie(await etat(),{manche:0,voix:q=>q==='lumiere',ange:a=>a>.9,noir:a=>a<.05,dragon:a=>a<.05});await photo('ange');
  await passe(1);await p.waitForTimeout(1500);verifie(await etat(),{manche:1,voix:q=>q==='froid',ange:a=>a>.9,noir:a=>a<.05,dragon:a=>a<.05});await photo('ombre');
  await passe(2);await p.waitForTimeout(4000);verifie(await etat(),{manche:2,voix:q=>q==='sombre',noir:a=>a>.9,dragon:a=>a>.5,rouge:r=>!r});await photo('fissure');
  await passe(3);await p.waitForTimeout(4500);verifie(await etat(),{manche:3,voix:q=>q==='dragon',noir:a=>a<.05,ange:a=>a<.05,dragon:a=>a>.95,rouge:r=>r});await photo('dragon');
  await p.evaluate(()=>partie.victoireBoss());await p.waitForFunction(()=>partie.bossU.bas_);await p.waitForTimeout(300);await photo('chute');await p.waitForFunction(()=>partie.bossU.mort);
  const reste=await p.evaluate(()=>partie.children.list.filter(o=>/^boss_/.test(o.texture?.key)).length);if(reste)echec('il reste '+reste+' morceaux du boss');
  await entre();verifie(await etat(),{manche:0,voix:q=>q==='lumiere',ange:a=>a>.9,noir:a=>a<.05,dragon:a=>a<.05});
  if(err.length)echec(err.join(' | '));
  console.log('OK',W+'x'+H);await b.close();
})().catch(e=>echec(e.message));
