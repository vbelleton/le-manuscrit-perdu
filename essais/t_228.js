// ticket 228, mer : le panneau se lit en entier sans avancer jusqu'au bout de l'ancienne zone.
// node t_228.js
const {chromium}=require('/opt/node22/lib/node_modules/playwright'),http=require('http'),fs=require('fs'),path=require('path');
const RACINE='/tmp/w/jeu';
const serveur=http.createServer((q,r)=>{const u=decodeURI((q.url||'/').split('?')[0]);const f=path.join(RACINE,u==='/'?'vite.html':u);if(!f.startsWith(RACINE)||!fs.existsSync(f)||!fs.statSync(f).isFile()){r.writeHead(404);return r.end()}fs.createReadStream(f).pipe(r)});
(async()=>{
 await new Promise(ok=>serveur.listen(8779,ok));
 const b=await chromium.launch({args:['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader']});
 const p=await b.newPage({viewport:{width:390,height:700}});
 p.setDefaultTimeout(30000);
 await p.addInitScript(()=>{localStorage.sansintro=1;localStorage.sanschoix=1;localStorage.combat=1});
 await p.goto('http://127.0.0.1:8779/vite.html');
 await p.waitForSelector('#jouer:enabled');
 await p.waitForFunction('partie.m');
 await p.click('#jouer');
 await p.waitForTimeout(400);
 await p.evaluate(()=>{setTimeout(()=>partie.scene.start('mer'),0)});
 await p.waitForFunction("partie.scene.key==='mer'&&partie.h&&!partie.busy");
 await p.evaluate(()=>partie.h.body.reset(400,900));
 let lu=0;
 for(let i=0;i<40;i++){await p.waitForTimeout(100); if(await p.evaluate(()=>partie.en?.lu&&partie.h.x<460)){lu=1;break}}
 const x=await p.evaluate(()=>Math.round(partie.h.x)), fini=await p.evaluate(()=>!!partie.en?.lu);
 console.log('mer panneau lu', fini, 'x', x);
 const ok=!!fini&&x<460;
 console.log(ok?'OK':'ECHEC');
 await b.close(); serveur.close(); process.exit(ok?0:1);
})().catch(e=>{console.log('ECHEC',e.message.slice(0,240)); try{serveur.close()}catch{} process.exit(1)});
