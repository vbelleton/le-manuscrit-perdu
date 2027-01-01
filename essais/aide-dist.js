// Sert le jeu construit dans dist/, comme en ligne. Le crochet __jeu n'existe que pour les essais.
const {chromium}=require('/opt/node22/lib/node_modules/playwright');
const http=require('http'),fs=require('fs'),path=require('path');
const RACINE=process.env.RACINE||path.join(__dirname,'..','dist');
const H={'access-control-allow-origin':'*'};
function serveur(){
  const s=http.createServer((q,r)=>{
    const u=decodeURI((q.url||'/').split('?')[0]);
    const f=path.join(RACINE,u==='/'?'index.html':u);
    if(!f.startsWith(RACINE)||!fs.existsSync(f)||!fs.statSync(f).isFile()){r.writeHead(404);return r.end()}
    const ext=path.extname(f);
    r.writeHead(200,{'content-type':ext==='.html'?'text/html':ext==='.js'?'text/javascript':ext==='.json'?'application/json':ext==='.webp'?'image/webp':ext==='.mp3'?'audio/mpeg':'application/octet-stream'});
    if(ext==='.html'){
      let html=fs.readFileSync(f,'utf8');
      const i=html.lastIndexOf('const three=import(');
      if(i>0&&!html.includes('window.__jeu=')) html=html.slice(0,i)+'window.__jeu=c=>eval(c);\n'+html.slice(i);
      return r.end(html);
    }
    fs.createReadStream(f).pipe(r);
  });
  return new Promise(ok=>s.listen(0,()=>ok(s)));
}
async function ouvre(scene,opt={}){
  const srv=await serveur();
  const b=await chromium.launch({args:['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader']});
  const p=await b.newPage({viewport:{width:opt.w||1100,height:opt.h||680},hasTouch:!!opt.touch,isMobile:!!opt.touch});
  p.setDefaultTimeout(50000);
  const err=[];
  p.on('pageerror',e=>err.push(e.message));
  await p.route('**/phaser.min.js',r=>r.fulfill({path:'/tmp/npmph/package/dist/phaser.min.js',headers:H}));
  await p.route('**/three@*/**',r=>r.fulfill({path:'/tmp/npm3/package/build/'+r.request().url().split('/').pop(),headers:H,contentType:'text/javascript'}));
  await p.addInitScript(()=>{
    localStorage.sansintro=1;localStorage.sanschoix=1;localStorage.combat=1;
    localStorage.definition='basse';localStorage.lecon=1;localStorage.appris=1;
    localStorage.difficulte=localStorage.difficulte||'normal';
  });
  await p.goto('http://127.0.0.1:'+srv.address().port+'/index.html');
  await p.waitForSelector('#jouer:enabled');
  await p.waitForFunction('window.partie?.m');
  await p.click('#jouer');
  await p.waitForFunction("partie.h&&!partie.busy&&document.getElementById('titre').hidden");
  if(scene&&scene!=='jerusalem'){
    await p.evaluate(s=>{jeu.registry.set('direct',1);partie.scene.start(s)},scene);
    await p.waitForFunction(s=>partie.scene.key===s&&partie.h&&!partie.busy,scene);
  }
  await p.waitForTimeout(400);
  return {b,p,srv,err,ferme:async()=>{await b.close();srv.close()}};
}
function echec(m){console.log('ECHEC',m);process.exit(1)}
module.exports={ouvre,echec};
