// ticket 205 : ordinateur, commandes à la souris, sans casser clavier ni tactile.
// node essais/t_205.js
const {chromium}=require('/opt/node22/lib/node_modules/playwright'),http=require('http'),fs=require('fs'),path=require('path');
const H={'access-control-allow-origin':'*'};
const RACINE='/tmp/w/jeu';
const serveur=http.createServer((q,r)=>{const u=decodeURI((q.url||'/').split('?')[0]);const f=path.join(RACINE,u==='/'?'vite.html':u);if(!f.startsWith(RACINE)||!fs.existsSync(f)||!fs.statSync(f).isFile()){r.writeHead(404);return r.end()}fs.createReadStream(f).pipe(r)});
(async()=>{
 await new Promise(ok=>serveur.listen(0,ok));
 const PAGE=process.env.PAGE||('http://127.0.0.1:'+serveur.address().port+'/vite.html');
 const b=await chromium.launch({args:['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader']});
 let mal=0;const dit=(n,ok,x='')=>{if(!ok)mal++;console.log((ok?'ok    ':'ECHEC ')+n+(x!==''?' '+x:''))};
 const prep=async p=>{
  p.setDefaultTimeout(40000);
  p.on('pageerror',e=>dit('erreur '+e.message,0));
  await p.route('**/phaser.min.js',r=>r.fulfill({path:'/tmp/npmph/package/dist/phaser.min.js',headers:H}));
  await p.route('**/three@*/**',r=>r.fulfill({path:'/tmp/npm3/package/build/'+r.request().url().split('/').pop(),headers:H,contentType:'text/javascript'}));
  await p.addInitScript(()=>{localStorage.sansintro=1;localStorage.sanschoix=1;localStorage.combat=1;localStorage.definition='basse';localStorage.lecon=1});
 };
 const centre=async(p,s)=>{const r=await p.locator(s).boundingBox();if(!r)throw Error('absent '+s);return[r.x+r.width/2,r.y+r.height/2]};
 const tenir=async(p,s,ms)=>{const[x,y]=await centre(p,s);await p.mouse.move(x,y);await p.mouse.down();await p.waitForTimeout(ms);await p.mouse.up()};

 // --- ordinateur, souris ---
 const p=await b.newPage({viewport:{width:1100,height:680}});
 await prep(p);
 await p.goto(PAGE);
 await p.waitForSelector('#jouer:enabled');
 await p.waitForFunction('window.partie?.m');
 dit('titre : consignes souris',/souris/i.test(await p.textContent('#clav')));
 await p.click('#jouer');
 await p.waitForFunction("partie.h&&!partie.busy&&document.getElementById('titre').hidden");
 await p.waitForTimeout(600);
 const vis=await p.evaluate(()=>{const t=document.getElementById('tact'),g=document.querySelector('#tact [data-k=g]'),m=document.getElementById('manche');return{tact:getComputedStyle(t).display,g:g.getBoundingClientRect().width,manche:getComputedStyle(m).display}});
 dit('boutons souris visibles',vis.tact==='flex'&&vis.g>20,JSON.stringify(vis));
 dit('joystick caché à la souris',vis.manche==='none',vis.manche);
 const pauseTxt=await p.evaluate(()=>__jeu('commandes_.texte()'));
 dit('pause : texte souris',/souris/i.test(pauseTxt)&&/clic/i.test(pauseTxt),pauseTxt.slice(0,180));

 await p.evaluate(()=>{partie.h.body.reset(400,partie.h.y);partie.h.body.setVelocity(0,0)});
 await p.waitForTimeout(200);
 let x0=await p.evaluate(()=>partie.h.x);
 await tenir(p,'#tact [data-k=d]',700);
 let x1=await p.evaluate(()=>partie.h.x);
 dit('souris : courir à droite',x1>x0+40,Math.round(x0)+'→'+Math.round(x1));
 x0=x1;
 await tenir(p,'#tact [data-k=g]',700);
 x1=await p.evaluate(()=>partie.h.x);
 dit('souris : courir à gauche',x1<x0-40,Math.round(x0)+'→'+Math.round(x1));

 await p.evaluate(()=>{partie.h.body.setVelocity(0,0)});
 await p.waitForTimeout(250);
 const y0=await p.evaluate(()=>partie.h.y);
 await tenir(p,'#tact [data-k=s]',220);
 let ymin=y0;for(let i=0;i<18;i++){ymin=Math.min(ymin,await p.evaluate(()=>partie.h.y));await p.waitForTimeout(30)}
 dit('souris : bouton Saut',y0-ymin>30,Math.round(y0-ymin));
 await p.waitForTimeout(700);

 const y1=await p.evaluate(()=>partie.h.y);
 await p.mouse.move(550,180);await p.mouse.down();await p.waitForTimeout(200);await p.mouse.up();
 ymin=y1;for(let i=0;i<18;i++){ymin=Math.min(ymin,await p.evaluate(()=>partie.h.y));await p.waitForTimeout(30)}
 dit('souris : clic dans le jeu saute encore',y1-ymin>30,Math.round(y1-ymin));
 await p.waitForTimeout(700);

 await tenir(p,'#tact [data-k=z]',400);
 dit('souris : se baisser',await p.evaluate(()=>!!partie.bas||partie.h.body.height<60),await p.evaluate(()=>[partie.bas,partie.h.body.height|0].join()));
 await p.waitForTimeout(200);

 x0=await p.evaluate(()=>partie.h.x);
 await p.keyboard.down('ArrowRight');await p.waitForTimeout(500);await p.keyboard.up('ArrowRight');
 x1=await p.evaluate(()=>partie.h.x);
 dit('clavier : droite marche encore',x1>x0+30,Math.round(x0)+'→'+Math.round(x1));
 const yk=await p.evaluate(()=>partie.h.y);
 await p.keyboard.down('Space');await p.waitForTimeout(180);await p.keyboard.up('Space');
 ymin=yk;for(let i=0;i<16;i++){ymin=Math.min(ymin,await p.evaluate(()=>partie.h.y));await p.waitForTimeout(30)}
 dit('clavier : saut marche encore',yk-ymin>30,Math.round(yk-ymin));
 await p.waitForTimeout(600);

 await p.click('#pause');
 await p.waitForSelector('#pan:not([hidden])');
 dit('souris : Pause ouvre la fenêtre',await p.evaluate(()=>!document.getElementById('pan').hidden));
 const cmds=await p.textContent('#carte');
 dit('Pause : boutons souris nommés',/Saut|◀|souris|clic/i.test(cmds),cmds.replace(/\s+/g,' ').slice(0,160));
 await p.click('#carte .go');
 await p.waitForTimeout(800);
 dit('souris : Reprendre ferme la fenêtre',await p.evaluate(()=>document.getElementById('pan').hidden&&!partie.busy));

 await p.evaluate(()=>{partie.scene.start('tuto')});
 await p.waitForFunction("partie.scene.key==='tuto'&&partie.h&&!partie.busy");
 await p.waitForTimeout(400);
 const mot=await p.evaluate(()=>{
  const g=(partie.enigmes_||partie.groupes_||[])[0]||[...new Set(partie.children.list.filter(o=>o.g?.b).map(o=>o.g))][0];
  if(!g)return{ok:0,pourquoi:'pas de rouleau'};
  g.ouvert=1;g.p=1;for(const b of g.b){b.fait=0;b.setActive?.(true)}
  const b=g.b.find(q=>!q.fait)||g.b[0];
  partie.h.body.reset(g.x,partie.h.y);partie.invu=1e12;
  partie.cameras.main.centerOn(g.x,g.y+80);
  const c=partie.cameras.main,R=partie.game.canvas.getBoundingClientRect(),v=c.worldView;
  const sx=R.left+(b.x-v.x)/v.width*R.width,sy=R.top+(b.y-v.y)/v.height*R.height;
  return{ok:1,x:sx,y:sy,mot:b.m,ouvert:g.ouvert,bx:b.x,by:b.y,vx:v.x,vy:v.y};
 });
 if(!mot.ok)dit('énigme : rouleau du tutoriel',0,mot.pourquoi);
 else{
  await p.waitForTimeout(250);
  const vise0=await p.evaluate(m=>{
   const g=(partie.enigmes_||partie.groupes_||[])[0]||[...new Set(partie.children.list.filter(o=>o.g?.b).map(o=>o.g))][0];
   const b=g.b.find(q=>q.m===m)||g.b[0];
   const c=partie.cameras.main,R=partie.game.canvas.getBoundingClientRect(),v=c.worldView;
   return{x:R.left+(b.x-v.x)/v.width*R.width,y:R.top+(b.y-v.y)/v.height*R.height};
  },mot.mot);
  await p.mouse.click(vise0.x,vise0.y);
  await p.waitForTimeout(250);
  const vise=await p.evaluate(()=>!!partie.vers_);
  dit('souris : clic sur un mot d’énigme',vise,JSON.stringify({...mot,...vise0}));
 }

 // réponses de fenêtre : le choix du personnage se clique
 await p.evaluate(()=>{document.getElementById('titre').hidden=false;partie.stop()});
 await p.close();

 // --- iPhone : le tactile ne change pas ---
 const c=await b.newContext({viewport:{width:390,height:760},hasTouch:true,isMobile:true});
 const t=await c.newPage();
 await prep(t);
 await t.goto(PAGE);
 await t.waitForSelector('#jouer:enabled');
 await t.waitForFunction('window.partie?.m');
 await t.tap('#jouer');
 await t.waitForFunction("partie.h&&!partie.busy&&document.getElementById('titre').hidden");
 await t.waitForTimeout(700);
 const tel=await t.evaluate(()=>{
  const tact=getComputedStyle(document.getElementById('tact')).display;
  const joy=document.body.classList.contains('joy');
  const manche=getComputedStyle(document.getElementById('manche')).display;
  const g=document.querySelector('#tact [data-k=g]');
  return{tact,joy,manche,g:g?getComputedStyle(g).display:'?'};
 });
 dit('tactile : boutons toujours là',tel.tact==='flex',JSON.stringify(tel));
 dit('tactile : joystick toujours proposé',tel.joy&&tel.manche!=='none',JSON.stringify(tel));
 await t.touchscreen.tap(300,200);
 await t.waitForTimeout(80);
 dit('tactile : moitié droite saute encore',await t.evaluate(()=>partie.h.body.velocity.y<0||!partie.h.body.blocked.down));
 await c.close();

 console.log(mal?mal+' ECHEC':'OK');
 await b.close();
 serveur.close();
 process.exit(mal?1:0);
})().catch(e=>{console.log('ECHEC',e.message.slice(0,300));try{serveur.close()}catch{}process.exit(1)});
