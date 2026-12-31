// ticket 220, pains : quand le héros se baisse, l'enfant qui le suit se baisse aussi.
// node t_220.js
const {chromium}=require('/opt/node22/lib/node_modules/playwright'),http=require('http'),fs=require('fs'),path=require('path');
const RACINE='/tmp/w/jeu';
const serveur=http.createServer((q,r)=>{const u=decodeURI((q.url||'/').split('?')[0]);const f=path.join(RACINE,u==='/'?'vite.html':u);if(!f.startsWith(RACINE)||!fs.existsSync(f)||!fs.statSync(f).isFile()){r.writeHead(404);return r.end()}fs.createReadStream(f).pipe(r)});
(async()=>{
 await new Promise(ok=>serveur.listen(8780,ok));
 const b=await chromium.launch({args:['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader']});
 const p=await b.newPage({viewport:{width:900,height:520}});
 p.setDefaultTimeout(30000);
 await p.addInitScript(()=>{localStorage.sansintro=1;localStorage.sanschoix=1;localStorage.combat=1});
 await p.goto('http://127.0.0.1:8780/vite.html');
 await p.waitForSelector('#jouer:enabled');
 await p.waitForFunction('partie.m');
 await p.click('#jouer');
 await p.waitForTimeout(400);
 await p.evaluate(()=>{setTimeout(()=>partie.scene.start('pains'),0)});
 await p.waitForFunction("partie.scene.key==='pains'&&partie.h&&!partie.busy");
 await p.evaluate(()=>{partie.pris=7;partie.enfant.x=partie.h.x-70;partie.bas=1;partie.suit_(16)});
 const e=await p.evaluate(()=>({tex:partie.enfant.texture.key, sy:+partie.enfant.scaleY.toFixed(2), bas:partie.bas}));
 console.log('pains enfant', JSON.stringify(e));
 const ok=e.bas===1&&(e.tex==='gaminbas'||e.sy<0.28);
 console.log(ok?'OK':'ECHEC');
 await b.close(); serveur.close(); process.exit(ok?0:1);
})().catch(e=>{console.log('ECHEC',e.message.slice(0,240)); try{serveur.close()}catch{} process.exit(1)});
