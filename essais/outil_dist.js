// Ouvre le jeu construit (dist/) dans Chromium pour les essais rangés par niveau.
// JEU=dossier pour essayer une autre construction, SORTIE=dossier des captures, NOM=suffixe des captures (apres par défaut).
// Phaser et three sont lus dans /tmp/npmph et /tmp/npm3 (paquets npm, mêmes versions que la page).
const {chromium}=require('/opt/node22/lib/node_modules/playwright'),http=require('http'),fs=require('fs'),path=require('path');
const D=path.resolve(process.env.JEU||path.join(__dirname,'../dist')),NOM=process.env.NOM||'apres',T={html:'text/html',js:'text/javascript',json:'application/json',webp:'image/webp',mp3:'audio/mpeg'};
module.exports=async(niveau,dossier,fn)=>{
 const S=http.createServer((q,r)=>{let u=decodeURI(q.url.split('?')[0]);if(u==='/')u='/index.html';const f=path.join(D,u);if(!f.startsWith(D)||!fs.existsSync(f)){r.writeHead(404);return r.end()}r.writeHead(200,{'content-type':T[f.split('.').pop()]||'application/octet-stream'});fs.createReadStream(f).pipe(r)});
 await new Promise(f=>S.listen(0,f));let b,mal=0;
 try{
  b=await chromium.launch({args:['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader']});
  const p=await b.newPage({viewport:{width:900,height:560}}),H={'access-control-allow-origin':'*'};p.setDefaultTimeout(45000);
  p.on('pageerror',e=>{mal++;console.log('ERREUR',e.message)});p.on('console',m=>{if(m.type()==='error'&&!/404/.test(m.text()))console.log('console :',m.text().slice(0,200))});
  await p.route('**/phaser.min.js',r=>r.fulfill({path:'/tmp/npmph/package/dist/phaser.min.js',headers:H}));await p.route('**/three@*/**',r=>r.fulfill({path:'/tmp/npm3/package/build/'+r.request().url().split('/').pop(),headers:H,contentType:'text/javascript'}));
  await p.addInitScript(()=>{localStorage.sansintro=1;localStorage.sanschoix=1;localStorage.combat=1;localStorage.chaines=9;const C={d:['ArrowRight',39],g:['ArrowLeft',37],s:['Space',32]},E={};
   // de vrais événements clavier, envoyés par la page : le robot décide à chaque image
   window.touche=(k,on)=>{if(!!E[k]===!!on)return;E[k]=on;const[c,n]=C[k];document.body.dispatchEvent(new KeyboardEvent(on?'keydown':'keyup',{code:c,key:c==='Space'?' ':c,keyCode:n,which:n,bubbles:true,cancelable:true}))};
   window.robot=(f,ms)=>new Promise(ok=>{const t0=performance.now();let n=0;const F=()=>{const b=partie.h.body,r=f({x:partie.h.x,bas:b.bottom,sol:b.blocked.down||b.touching.down,n:n++})||{},fin=r.fin||performance.now()-t0>ms&&'temps écoulé';for(const k in C)touche(k,!fin&&r[k]);if(fin){jeu.events.off('step',F);ok(r.fin||'temps écoulé')}};jeu.events.on('step',F)});
   // la boucle arrêtée, on avance de ms en ms par pas de 1/60 s
   window.arrete=()=>{jeu.loop.sleep();window.T_=partie.time.now};window.avance=ms=>{for(let i=Math.round(ms/16.667);i>0;i--)jeu.step(T_+=16.667,16.667)}});
  await p.goto('http://127.0.0.1:'+S.address().port+'/');await p.waitForFunction('window.partie&&!document.getElementById("jouer").disabled');await p.click('#jouer');await p.waitForTimeout(500);
  if(niveau!=='jerusalem')await p.evaluate(k=>{setTimeout(()=>partie.scene.start(k),0)},niveau);await p.waitForFunction(k=>partie.scene.key===k&&partie.h&&!partie.busy,niveau);await p.waitForTimeout(600);
  const sortie=process.env.SORTIE||path.join(dossier,'captures');
  await fn({p,dit:(quoi,ok,x='')=>{if(!ok)mal++;console.log(ok?'ok ':'MAL',quoi,x)},photo:async n=>{fs.mkdirSync(sortie,{recursive:true});await p.screenshot({path:path.join(sortie,n+'-'+NOM+'.jpg'),type:'jpeg',quality:80})}});
 }catch(e){mal++;console.log('ÉCHEC',e.message.slice(0,300))}
 await b?.close();S.close();process.exit(mal?1:0)};
