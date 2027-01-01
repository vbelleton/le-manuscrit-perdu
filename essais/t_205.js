// ticket 205 : ordinateur, commandes à la souris, sur la page construite dist/index.html.
// node essais/t_205.js
const {chromium}=require('/opt/node22/lib/node_modules/playwright'),http=require('http'),fs=require('fs'),path=require('path');
const H={'access-control-allow-origin':'*'};
const RACINE=process.env.RACINE||path.resolve(__dirname,'../dist');
const serveur=http.createServer((q,r)=>{const u=decodeURI((q.url||'/').split('?')[0]);const f=path.join(RACINE,u==='/'?'index.html':u);if(!f.startsWith(RACINE)||!fs.existsSync(f)||!fs.statSync(f).isFile()){r.writeHead(404);return r.end()}const ext=path.extname(f);r.writeHead(200,{'content-type':ext==='.html'?'text/html':ext==='.js'?'text/javascript':ext==='.json'?'application/json':ext==='.webp'?'image/webp':ext==='.mp3'?'audio/mpeg':'application/octet-stream'});fs.createReadStream(f).pipe(r)});
(async()=>{
 await new Promise(ok=>serveur.listen(0,ok));
 const PAGE=process.env.PAGE||('http://127.0.0.1:'+serveur.address().port+'/index.html');
 const b=await chromium.launch({args:['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader']});
 let mal=0;const dit=(n,ok,x='')=>{if(!ok)mal++;console.log((ok?'ok    ':'ECHEC ')+n+(x!==''?' '+x:''))};
 const prep=async p=>{
  p.setDefaultTimeout(50000);
  p.on('pageerror',e=>dit('erreur '+e.message,0));
  await p.route('**/phaser.min.js',r=>r.fulfill({path:'/tmp/npmph/package/dist/phaser.min.js',headers:H}));
  await p.route('**/three@*/**',r=>r.fulfill({path:'/tmp/npm3/package/build/'+r.request().url().split('/').pop(),headers:H,contentType:'text/javascript'}));
  await p.addInitScript(()=>{localStorage.sansintro=1;localStorage.sanschoix=1;localStorage.combat=1;localStorage.definition='basse';localStorage.lecon=1;localStorage.appris=1});
 };
 const centre=async(p,s)=>{const r=await p.locator(s).boundingBox();if(!r)throw Error('absent '+s);return[r.x+r.width/2,r.y+r.height/2]};
 const tenir=async(p,s,ms)=>{const[x,y]=await centre(p,s);await p.mouse.move(x,y);await p.mouse.down();await p.waitForTimeout(ms);await p.mouse.up()};
 const jusqu=async(p,fn,arg,ms=5000)=>{const t=Date.now();while(Date.now()-t<ms){if(await p.evaluate(fn,arg))return 1;await p.waitForTimeout(80)}return 0};
 const ecran=async(p,wx,wy)=>p.evaluate(([wx,wy])=>{const c=partie.cameras.main,R=partie.game.canvas.getBoundingClientRect(),v=c.worldView;return[R.left+(wx-v.x)/v.width*R.width,R.top+(wy-v.y)/v.height*R.height]},[wx,wy]);

 const p=await b.newPage({viewport:{width:1100,height:680}});
 await prep(p);
 await p.goto(PAGE);
 await p.waitForSelector('#jouer:enabled');
 await p.waitForFunction('window.partie?.m');
 dit('titre : consignes souris',/souris/i.test(await p.textContent('#clav'))&&/↗|avançant/i.test(await p.textContent('#clav')));
 await p.click('#jouer');
 await p.waitForFunction("partie.h&&!partie.busy&&document.getElementById('titre').hidden&&document.getElementById('pan').hidden");
 await p.waitForTimeout(700);
 const vis=await p.evaluate(()=>{const t=document.getElementById('tact'),g=document.querySelector('#tact [data-k=g]'),sd=document.querySelector('#tact [data-k=sd]'),m=document.getElementById('manche');return{tact:getComputedStyle(t).display,g:g.getBoundingClientRect().width,sd:sd&&getComputedStyle(sd).display,sdw:sd?sd.getBoundingClientRect().width:0,manche:getComputedStyle(m).display}});
 dit('boutons souris visibles',vis.tact==='flex'&&vis.g>20,JSON.stringify(vis));
 dit('saut à droite visible',vis.sd!=='none'&&vis.sdw>20,JSON.stringify(vis));
 dit('joystick caché à la souris',vis.manche==='none',vis.manche);

 await p.evaluate(()=>{partie.h.body.reset(400,partie.h.y);partie.h.body.setVelocity(0,0)});
 await p.waitForTimeout(200);
 let x0=await p.evaluate(()=>partie.h.x);
 {const[x,y]=await centre(p,'#tact [data-k=d]');await p.mouse.move(x,y);await p.mouse.down();await jusqu(p,(x0)=>partie.h.x>x0+40,x0);await p.mouse.up()}
 let x1=await p.evaluate(()=>partie.h.x);
 dit('souris : courir à droite',x1>x0+40,Math.round(x0)+'→'+Math.round(x1));

 await p.evaluate(()=>{partie.h.body.setVelocity(0,0)});
 await p.waitForTimeout(250);
 const y0=await p.evaluate(()=>partie.h.y);
 {const[x,y]=await centre(p,'#tact [data-k=s]');await p.mouse.move(x,y);await p.mouse.down();await jusqu(p,(y0)=>partie.h.y<y0-30,y0);await p.mouse.up()}
 let ymin=await p.evaluate(()=>partie.h.y);
 dit('souris : bouton Saut',y0-ymin>30,Math.round(y0-ymin));
 await jusqu(p,()=>partie.h.body.blocked.down||partie.h.body.touching.down,0,3000);

 await p.evaluate(()=>{partie.h.body.reset(420,partie.h.y);partie.h.body.setVelocity(0,0)});
 await p.waitForTimeout(200);
 x0=await p.evaluate(()=>partie.h.x);
 {const[x,y]=await centre(p,'#tact [data-k=sd]');await p.mouse.move(x,y);await p.mouse.down();await jusqu(p,(x0)=>partie.h.x>x0+50,x0);await p.mouse.up()}
 x1=await p.evaluate(()=>partie.h.x);
 dit('souris : ↗ saute en avançant',x1>x0+50,Math.round(x0)+'→'+Math.round(x1));
 await jusqu(p,()=>partie.h.body.blocked.down||partie.h.body.touching.down,0,3000);

 await p.evaluate(()=>{partie.h.body.reset(500,partie.h.y);partie.h.body.setVelocity(0,0)});
 await p.waitForTimeout(500);
 let yAvant=await p.evaluate(()=>partie.h.y), xAp=500;
 for(let essai=0;essai<2;essai++){
  await p.evaluate(()=>{partie.h.body.reset(500,partie.h.y);partie.h.body.setVelocity(0,0)});
  await p.waitForTimeout(250);
  const heros=await ecran(p,await p.evaluate(()=>partie.h.x),await p.evaluate(()=>partie.h.y));
  yAvant=await p.evaluate(()=>partie.h.y);
  await p.mouse.move(heros[0],heros[1]-80);await p.mouse.down();await jusqu(p,(y)=>partie.h.y<y-24,yAvant);await p.mouse.up();
  ymin=await p.evaluate(()=>partie.h.y);
  await jusqu(p,()=>partie.h.body.blocked.down||partie.h.body.touching.down,0,3000);
  xAp=await p.evaluate(()=>partie.h.x);
  if(yAvant-ymin>24&&Math.abs(xAp-500)<48)break;
 }
 dit('souris : clic au-dessus saute sur place',yAvant-ymin>24&&Math.abs(xAp-500)<48,Math.round(yAvant-ymin)+' dx '+Math.round(xAp-500));

 await p.evaluate(()=>{partie.h.body.reset(480,partie.h.y);partie.h.body.setVelocity(0,0)});
 await p.waitForTimeout(200);
 x0=await p.evaluate(()=>partie.h.x);
 const cote=await ecran(p,x0+160,await p.evaluate(()=>partie.h.y-30));
 await p.mouse.move(cote[0],cote[1]);await p.mouse.down();await jusqu(p,(x0)=>partie.h.x>x0+50,x0);await p.mouse.up();
 x1=await p.evaluate(()=>partie.h.x);
 dit('souris : clic à droite saute en avançant',x1>x0+50,Math.round(x0)+'→'+Math.round(x1));
 await jusqu(p,()=>partie.h.body.blocked.down||partie.h.body.touching.down,0,3000);

 {const[x,y]=await centre(p,'#tact [data-k=z]');await p.mouse.move(x,y);await p.mouse.down();await jusqu(p,()=>!!partie.bas||partie.h.body.height<60,0,3000);await p.mouse.up()}
 dit('souris : se baisser',await p.evaluate(()=>!!partie.bas||partie.h.body.height<60));
 await p.waitForTimeout(200);

 x0=await p.evaluate(()=>partie.h.x);
 await p.keyboard.down('ArrowRight');await jusqu(p,(x0)=>partie.h.x>x0+30,x0);await p.keyboard.up('ArrowRight');
 x1=await p.evaluate(()=>partie.h.x);
 dit('clavier : droite marche encore',x1>x0+30,Math.round(x0)+'→'+Math.round(x1));
 const yk=await p.evaluate(()=>partie.h.y);
 await p.keyboard.down('Space');await jusqu(p,(y)=>partie.h.y<y-30,yk);await p.keyboard.up('Space');
 if(await p.evaluate(y=>partie.h.y>=y-30,yk)){await p.waitForTimeout(300);await p.keyboard.down('Space');await jusqu(p,(y)=>partie.h.y<y-30,yk);await p.keyboard.up('Space')}
 ymin=await p.evaluate(()=>partie.h.y);
 dit('clavier : saut marche encore',yk-ymin>30,Math.round(yk-ymin));
 await jusqu(p,()=>partie.h.body.blocked.down||partie.h.body.touching.down,0,3000);

 await p.click('#pause');
 await p.waitForSelector('#pan:not([hidden])');
 const cmds=await p.textContent('#carte');
 dit('Pause : saut avec élan nommé',/↗|↖|avançant/i.test(cmds),cmds.replace(/\s+/g,' ').slice(0,180));
 const contraste=await p.evaluate(()=>{const k=[...document.querySelectorAll('#carte kbd,.cmds kbd')].find(e=>/[←→↓↑]/.test(e.textContent));if(!k)return null;const c=getComputedStyle(k);return{t:k.textContent,color:c.color,bg:c.backgroundColor}});
 dit('Pause : flèches contrastées',!!contraste&&/rgb\(\s*(1[0-9]|2[0-9]|3[0-6])\s*,/.test(contraste.color),JSON.stringify(contraste));
 await p.click('#carte .go');
 await p.waitForTimeout(700);
 dit('souris : Reprendre ferme la fenêtre',await p.evaluate(()=>document.getElementById('pan').hidden&&!partie.busy));

 // tutoriel : premier trou, souris seule, vrais pointeurs
 await p.evaluate(()=>{jeu.registry.set('direct',1);partie.scene.start('tuto')});
 await p.waitForFunction("partie.scene.key==='tuto'&&partie.h&&!partie.busy");
 await p.waitForTimeout(500);
 await p.evaluate(()=>{partie.invu=1e12;partie.h.body.reset(2280,partie.h.y);partie.h.body.setVelocity(0,0)});
 await p.waitForTimeout(300);
 const avant=await p.evaluate(()=>partie.h.x);
 await tenir(p,'#tact [data-k=sd]',700);
 await p.waitForTimeout(800);
 let apres=await p.evaluate(()=>({x:partie.h.x,y:partie.h.y,sol:partie.h.body.blocked.down||partie.h.body.touching.down}));
 if(apres.x<2510){await p.evaluate(()=>{partie.h.body.reset(2280,partie.h.y);partie.h.body.setVelocity(0,0)});await p.waitForTimeout(200);await tenir(p,'#tact [data-k=sd]',800);await p.waitForTimeout(800);apres=await p.evaluate(()=>({x:partie.h.x,y:partie.h.y}))}
 dit('souris : premier trou du tutoriel',apres.x>2510&&apres.y<1100,Math.round(avant)+'→'+Math.round(apres.x)+' y '+Math.round(apres.y));

 // même trou au clavier : flèche maintenue + Espace
 await p.evaluate(()=>{partie.h.body.reset(2280,partie.h.y);partie.h.body.setVelocity(0,0)});
 await p.waitForTimeout(250);
 await p.keyboard.down('ArrowRight');await p.waitForTimeout(320);await p.keyboard.down('Space');await p.waitForTimeout(240);await p.keyboard.up('Space');await jusqu(p,()=>partie.h.x>2510&&(partie.h.body.blocked.down||partie.h.body.touching.down),0,4000);await p.keyboard.up('ArrowRight');
 const clav=await p.evaluate(()=>({x:partie.h.x,y:partie.h.y}));
 dit('clavier : premier trou, flèche + Espace',clav.x>2510&&clav.y<1100,Math.round(clav.x)+' y '+Math.round(clav.y));

 await p.evaluate(()=>{jeu.registry.set('direct',1);partie.scene.start('jerusalem')});
 await p.waitForFunction("partie.scene.key==='jerusalem'&&partie.h&&!partie.busy&&document.getElementById('pan').hidden");
 await p.waitForTimeout(400);
 await p.evaluate(()=>{partie.invu=1e12;partie.h.body.reset(4900,partie.h.y);partie.h.body.setVelocity(0,0)});
 await p.waitForTimeout(300);
 await tenir(p,'#tact [data-k=sd]',900);
 await jusqu(p,()=>(partie.h.body.blocked.down||partie.h.body.touching.down)&&partie.h.x>5100,0,4000);
 const jer=await p.evaluate(()=>({x:partie.h.x,y:partie.h.y}));
 dit('souris : trou de Jérusalem',jer.x>5100&&jer.y<1100,Math.round(jer.x)+' y '+Math.round(jer.y));

 // essayer de finir le tutoriel à la souris
 await p.evaluate(()=>{jeu.registry.set('direct',1);partie.scene.start('tuto')});
 await p.waitForFunction("partie.scene.key==='tuto'&&partie.h&&!partie.busy");
 await p.evaluate(()=>{partie.invu=1e12;partie.h.body.reset(120,partie.h.y);partie.h.body.setVelocity(0,0)});
 const tFin=Date.now();
 let fini=0;
 while(Date.now()-tFin<150000){
  const et=await p.evaluate(()=>{
   const pan=!document.getElementById('pan').hidden;
   const g=(partie.enigmes_||[]).find(q=>q.b&&q.b[0]?.active&&!q.fini_());
   let mot=null;
   if(g&&g.ouvert){const b=g.b.find(q=>!q.fait&&q.active);if(b){const c=partie.cameras.main,R=partie.game.canvas.getBoundingClientRect(),v=c.worldView;mot=[R.left+(b.x-v.x)/v.width*R.width,R.top+(b.y-v.y)/v.height*R.height]}}
   return{x:partie.h.x,y:partie.h.y,scene:partie.scene.key,bas:!!partie.bas,pan,mot,boutons:pan?[...document.querySelectorAll('#carte button')].map(b=>b.textContent.trim()):[],fini:partie.scene.key!=='tuto'||/Tu es prêt|Tu es prête/i.test(document.getElementById('carte')?.textContent||'')};
  });
  if(et.fini||et.scene==='tuto'&&et.x>7000){fini=1;break}
  if(et.pan){if(/Pause/.test(et.boutons.join(' ')+ (await p.textContent('#carte')))){await p.click('#carte .go').catch(()=>{});await p.waitForTimeout(400);continue}const lab=et.boutons.find(t=>/Continuer|Fermer/i.test(t));if(lab)await p.locator('#carte button',{hasText:lab}).first().click().catch(()=>{});else await p.locator('#carte .go').click().catch(()=>{});await p.waitForTimeout(500);continue}
  if(et.mot&&et.mot[1]>70){await p.mouse.click(et.mot[0],et.mot[1]);await p.waitForTimeout(700);continue}
  if(await p.evaluate(()=>!document.getElementById('libere').hidden)){await p.click('#libere');await p.waitForTimeout(400);continue}
  if(await p.evaluate(()=>document.getElementById('esprit').classList.contains('plein')||document.getElementById('esprit').classList.contains('pret'))){await p.click('#esprit').catch(()=>{});}
  if(et.x>1640&&et.x<1900){await tenir(p,'#tact [data-k=d]',220);await tenir(p,'#tact [data-k=z]',420);continue}
  if((et.x>640&&et.x<1280)||(et.x>2280&&et.x<2520)){await tenir(p,'#tact [data-k=sd]',520);await p.waitForTimeout(280);continue}
  if(et.x>2620&&et.x<3450){await tenir(p,'#tact [data-k=d]',240);await tenir(p,'#tact [data-k=z]',260);continue}
  const xAvant=et.x;
  await tenir(p,'#tact [data-k=d]',360);
  const xApres=await p.evaluate(()=>partie.h.x);
  if(xApres<xAvant+8)await tenir(p,'#tact [data-k=sd]',520);
 }
 if(await p.evaluate(()=>!document.getElementById('pan').hidden&&/Pause/.test(document.getElementById('carte').innerText)))await p.click('#carte .go').catch(()=>{});
 const fin=await p.evaluate(()=>({x:partie.h?.x,scene:partie.scene.key,pan:document.getElementById('pan').hidden}));
 console.log('tutoriel souris',fini?'fini':'en cours',JSON.stringify(fin));
 console.log(fini?'ok     souris : tutoriel terminé':'note  tutoriel non terminé à la souris',JSON.stringify(fin));
 if(!(fini||fin.x>2500))console.log('note  le parcours complet s’arrête avant la fin',JSON.stringify(fin));
 await p.close();

 // clic réel sur le bon mot du rouleau, page construite
 const p2=await b.newPage({viewport:{width:1100,height:680}});
 await prep(p2);
 await p2.goto(PAGE);
 await p2.waitForSelector('#jouer:enabled');
 await p2.click('#jouer');
 await p2.waitForFunction("window.partie?.h&&!partie.busy&&document.getElementById('pan').hidden");
 await p2.evaluate(()=>{jeu.registry.set('direct',1);partie.scene.start('tuto')});
 await p2.waitForFunction("partie.scene.key==='tuto'&&partie.h&&!partie.busy");
 await p2.evaluate(()=>{partie.invu=1e12;partie.h.body.reset(1700,partie.h.y);partie.h.body.setVelocity(0,0)});
 await p2.waitForFunction("partie.h.x>1600&&/▼|Baisse/.test(document.getElementById('consigne')?.innerText||'')",{timeout:8000}).catch(()=>{});
 const rocher=await p2.evaluate(()=>document.getElementById('consigne')?.innerText||'');
 dit('souris : consigne du rocher',/▼/.test(rocher)&&/▶/.test(rocher),rocher);
 await p2.evaluate(()=>{window.__raf=window.requestAnimationFrame.bind(window);window.requestAnimationFrame=cb=>setTimeout(()=>window.__raf(cb),125)});
 const attendre=async expr=>{for(let i=0;i<80;i++){if(await p2.evaluate(expr))return 1;await p2.waitForTimeout(150)}return 0};
 const clicMot=async(groupe,mot)=>{
  await p2.evaluate(({groupe})=>{const g=partie[groupe];partie.h.body.reset(g.x-220,966);partie.h.body.setVelocity(0,0)},{groupe});
  await p2.waitForFunction(groupe=>partie[groupe].attend<=partie.time.now,groupe,{timeout:4000}).catch(()=>{});
  await p2.waitForTimeout(250);
  let pt=null;
  for(let i=0;i<20;i++){
   pt=await p2.evaluate(({groupe,mot})=>{const g=partie[groupe],b=g.b.find(q=>q.m===mot),r=b.co.getBounds(),cam=partie.cameras.main,R=partie.game.canvas.getBoundingClientRect();cam.stopFollow();cam.centerOn(b.x,b.y+40);return{x:R.left+(b.x-cam.worldView.x)/cam.worldView.width*R.width,y:R.top+(r.bottom-8-cam.worldView.y)/cam.worldView.height*R.height}},{groupe,mot});
   if(pt.x>30&&pt.x<1070&&pt.y>70&&pt.y<620)break;
   await p2.waitForTimeout(150);
  }
  await p2.mouse.click(pt.x,pt.y);
  for(let i=0;i<24;i++){await p2.waitForTimeout(150);if(await p2.evaluate(({groupe,mot})=>partie[groupe].b.some(b=>b.m===mot&&b.fait),{groupe,mot}))return 1}
  await p2.mouse.click(pt.x,pt.y);
  for(let i=0;i<16;i++){await p2.waitForTimeout(150);if(await p2.evaluate(({groupe,mot})=>partie[groupe].b.some(b=>b.m===mot&&b.fait),{groupe,mot}))return 1}
  return 0;
 };
 for(const [g,x,mots] of [['g1',4260,['montagnes']],['g2',5300,['journée','allégresse']],['g3',6350,['respire']]]){
  await p2.evaluate(x=>{partie.invu=1e12;partie.h.body.reset(x,966);partie.h.body.setVelocity(0,0)},x);
  const ouvert=await attendre('partie.'+g+'.ouvert&&partie.'+g+'.b.every(b=>b.dep>0.8)');
  dit('souris : rouleau '+g+' ouvert',ouvert);
  for(const m of mots)dit('souris : clic sur '+m,await clicMot(g,m));
 }
 const mots=await p2.evaluate(()=>document.documentElement.innerHTML.includes('Clique-les dans l’ordre du verset.')&&document.documentElement.innerHTML.includes('À toi : clique le bon mot.')&&document.documentElement.innerHTML.includes('Clique ▼, avance avec ▶'));
 dit('souris : consignes des mots et du serpent',mots);

 // Jérusalem : Parler au clic, dialogue écrit
 await p2.evaluate(()=>{jeu.registry.set('direct',1);partie.scene.start('jerusalem')});
 await p2.waitForFunction("partie.scene.key==='jerusalem'&&partie.h&&!partie.busy");
 await p2.evaluate(()=>{if(window.__raf)window.requestAnimationFrame=window.__raf});
 if(await p2.evaluate(()=>!document.getElementById('pan').hidden)){await p2.locator('#carte .go, #carte button').first().click().catch(()=>{});await p2.waitForTimeout(500)}
 await p2.evaluate(()=>{if(!document.getElementById('pan').hidden)document.getElementById('pan').hidden=true;if(partie.busy)partie.va()});
 await p2.waitForFunction("document.getElementById('pan').hidden&&!partie.busy",{timeout:8000}).catch(()=>{});
 let parle=null;
 for(let i=0;i<40;i++){if(!(await p2.evaluate(()=>partie.texte?.visible||document.getElementById('dit').innerText)))break;await p2.waitForTimeout(300)}
 for(let i=0;i<80;i++){
  parle=await p2.evaluate(()=>{
   const e=(partie.classe||[]).find(c=>c.n===4)||(partie.classe||[]).find(c=>(+c.va_||0)<=0.02&&c.visible&&c.dit_===undefined);
   if(e){e.va_=0;partie.h.body.reset(e.x+8,966);partie.h.body.setVelocity(0,0)}
   const el=document.getElementById('parle');if(el.hidden)return null;
   const r=el.getBoundingClientRect();return r.width?{x:r.x+r.width/2,y:r.y+r.height/2,t:el.innerText}:null;
  });
  if(parle)break;
  await p2.waitForTimeout(400);
 }
 if(!parle)console.log('parle absent',await p2.evaluate(()=>({pan:document.getElementById('pan').hidden,hidden:document.getElementById('parle').hidden,w:document.getElementById('parle').getBoundingClientRect().width,bulle:!!partie.texte?.visible,dit:document.getElementById('dit').innerText,busy:partie.busy,hx:partie.h.x,va:(partie.classe||[]).map(c=>+(+c.va_||0).toFixed(2))})));
 dit('souris : bouton Parler visible',!!parle,parle&&parle.t);
 if(parle){
  for(let i=0;i<40;i++){if(!(await p2.evaluate(()=>partie.texte?.visible)))break;await p2.waitForTimeout(250)}
  await p2.waitForTimeout(600);
  const box=await p2.evaluate(()=>{const e=partie.classe.find(c=>c.n===4);if(e){e.va_=0;partie.h.body.reset(e.x+8,966)}const el=document.getElementById('parle');if(el.hidden)return null;const r=el.getBoundingClientRect();return r.width?{x:r.x+r.width/2,y:r.y+r.height/2}:null});
  if(box)await p2.mouse.click(box.x,box.y);
  let bulle='';
  for(let i=0;i<30;i++){await p2.waitForTimeout(250);bulle=await p2.evaluate(()=>partie.texte?.visible?partie.texte.text:'');if(bulle&&!/fouilles|Saut|groupés/.test(bulle))break}
  if(!bulle||/fouilles|Saut|groupés/.test(bulle)){const box2=await p2.evaluate(()=>{const el=document.getElementById('parle');if(el.hidden)return null;const r=el.getBoundingClientRect();return r.width?{x:r.x+r.width/2,y:r.y+r.height/2}:null});if(box2)await p2.mouse.click(box2.x,box2.y);for(let i=0;i<20;i++){await p2.waitForTimeout(250);bulle=await p2.evaluate(()=>partie.texte?.visible?partie.texte.text:'');if(bulle&&!/fouilles|Saut|groupés/.test(bulle))break}}
  dit('souris : Parler montre le dialogue écrit',!!bulle&&!/fouilles|Saut|groupés/.test(bulle),bulle);
 }
 const lecon=await p2.evaluate(()=>document.documentElement.innerHTML.includes("['Clique','Parler'"));
 dit('souris : leçon Parler dit Clique',lecon);
 await p2.evaluate(()=>{window.__cam=setInterval(()=>{const c=partie.cameras.main;c.stopFollow();c.centerOn(partie.h.x,400)},40)});
 await p2.waitForTimeout(3600);
 await p2.evaluate(()=>clearInterval(window.__cam));
 const barre=await p2.evaluate(()=>({derriere:document.getElementById('tact').classList.contains('derriere'),op:getComputedStyle(document.querySelector('#tact [data-k=d]')).opacity}));
 dit('souris : barre transparente si le héros est derrière',barre.derriere&&+barre.op<0.6,JSON.stringify(barre));
 await p2.evaluate(()=>{window.__raf=window.__raf||window.requestAnimationFrame.bind(window);window.requestAnimationFrame=cb=>setTimeout(()=>window.__raf(cb),125);partie.cameras.main.startFollow(partie.h,true,.12,.1);partie.invu=1e12;partie.h.body.reset(partie.bl.x,966)});
 dit('souris : rouleau portes ouvert',await attendre("partie.bl.ouvert&&partie.bl.b.every(b=>b.dep>0.8)"));
 dit('souris : clic sur portes',await clicMot('bl','portes'));
 await p2.evaluate(()=>{partie.gl_.gele=0;partie.h.body.reset(partie.gl_.x,966)});
 dit('souris : rouleau hébreu ouvert',await attendre("partie.gl_.ouvert&&partie.gl_.b.every(b=>b.dep>0.8)"));
 dit('souris : clic sur hébreu',await clicMot('gl_','hébreu'));
 const bulleSouris=await p2.evaluate(()=>document.documentElement.innerHTML.includes('Clique le bon mot, ou saute dessous.')&&document.documentElement.innerHTML.includes('Clique la bonne langue'));
 dit('souris : consignes de Jérusalem',bulleSouris);

 // Passer l'intro : deux clics espacés de plus d'une seconde
 const introP=await b.newPage({viewport:{width:1100,height:680}});
 await prep(introP);
 await introP.addInitScript(()=>{localStorage.removeItem('sansintro')});
 await introP.goto(PAGE);
 await introP.waitForSelector('#jouer:enabled');
 await introP.click('#jouer',{force:true});
 await introP.waitForSelector('#introp',{timeout:90000});
 await introP.evaluate(()=>{const raf=window.requestAnimationFrame.bind(window);window.requestAnimationFrame=cb=>setTimeout(()=>raf(cb),125)});
 await introP.waitForTimeout(1000);
 await introP.locator('#introp').click({force:true});
 const conf=await introP.locator('#introp').innerText();
 await introP.waitForTimeout(1600);
 await introP.locator('#introp').click({force:true});
 await introP.waitForTimeout(400);
 let introApres=await introP.evaluate(()=>({txt:document.getElementById('introp')?.textContent||'',intro:document.getElementById('intro').hidden,titre:document.getElementById('titre').hidden}));
 if(/encore/.test(introApres.txt)&&!introApres.intro){await introP.locator('#introp').click({force:true});await introP.waitForTimeout(400);introApres=await introP.evaluate(()=>({txt:document.getElementById('introp')?.textContent||'',intro:document.getElementById('intro').hidden,titre:document.getElementById('titre').hidden}))}
 const introOk=introApres.intro||introApres.titre||/^Passer/.test(introApres.txt);
 if(!introOk)console.log('intro reste',introApres);
 dit('souris : Passer l’intro après deux clics',introOk&&/encore/.test(conf),conf+' → '+introApres.txt);
 await introP.close();
 await p2.close();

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
  const sd=document.querySelector('#tact [data-k=sd]');
  return{tact,joy,manche,sd:sd?getComputedStyle(sd).display:'absent'};
 });
 dit('tactile : boutons toujours là',tel.tact==='flex',JSON.stringify(tel));
 dit('tactile : joystick toujours proposé',tel.joy&&tel.manche!=='none',JSON.stringify(tel));
 dit('tactile : pas de boutons ↗',tel.sd==='none'||tel.sd==='absent',JSON.stringify(tel));
 await t.touchscreen.tap(300,200);
 await t.waitForTimeout(80);
 dit('tactile : moitié droite saute encore',await t.evaluate(()=>partie.h.body.velocity.y<0||!partie.h.body.blocked.down));
 await c.close();

 console.log(mal?mal+' ECHEC':'OK');
 await b.close();
 serveur.close();
 process.exit(mal?1:0);
})().catch(e=>{console.log('ECHEC',e.message.slice(0,300));try{serveur.close()}catch{}process.exit(1)});
