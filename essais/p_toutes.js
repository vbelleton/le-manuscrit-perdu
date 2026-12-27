// chaque manette de la base, simulée : gauche, droite, saut, retour et pause doivent être compris
const {chromium}=require('/opt/node22/lib/node_modules/playwright');const fs=require('fs');
(async()=>{const b=await chromium.launch(),p=await b.newPage();p.on('pageerror',e=>console.log('ERR',e.stack.slice(0,300)));
await p.route('**/phaser.min.js',r=>r.fulfill({path:'/tmp/npmph/package/dist/phaser.min.js',headers:{'access-control-allow-origin':'*'}}));
await p.addInitScript(()=>{localStorage.sansintro=1;localStorage.sanschoix=1;Object.defineProperty(navigator,'platform',{get:()=>'MacIntel'});window.GP=null;navigator.getGamepads=()=>[GP]});
await p.goto('file:///tmp/w/'+(process.env.J||'jeu')+'/vite.html');await p.waitForSelector('#jouer:enabled');await p.click('#jouer');await p.waitForTimeout(600);
const E=fs.readFileSync('gcdb.txt','utf8').split('\n').filter(l=>/platform:Mac OS X/.test(l)&&l.slice(8,12)!=='0000').map(l=>{const q=l.split(','),g=q[0];return{n:q[1],v:g.slice(10,12)+g.slice(8,10),d:g.slice(18,20)+g.slice(16,18),m:Object.fromEntries(q.slice(2).filter(x=>x.includes(':')).map(x=>x.split(':')))}});
const vus=new Set(),L=E.filter(e=>!vus.has(e.v+e.d)&&vus.add(e.v+e.d));
const R=await p.evaluate(async L=>{partie.game.loop.stop();const Q=[];window.requestAnimationFrame=f=>Q.push(f);await new Promise(r=>setTimeout(r,200));const im=()=>Q.splice(0).forEach(f=>f(performance.now())),K=[];for(const e of L){GP={index:0,id:`${e.n} (Vendor: ${e.v} Product: ${e.d})`,mapping:'',axes:Array(10).fill(0),buttons:[...Array(32)].map(()=>({pressed:false,value:0}))};GP.axes[9]=3.28;await im();
 const pose=(x,v)=>{if(!x)return 0;x=x.replace('~','');const c=x[0]==='h'?x.split('.')[1]:0;if(c)GP.axes[9]=v?{1:-1,2:-.4286,4:.1429,8:.7143}[c]:3.28;else if(x[0]==='b'){const q=GP.buttons[+x.slice(1)];if(!q)return 0;q.pressed=v}else{const s=x[0]==='-'?-1:1;GP.axes[+x.replace(/\D/g,'')]=v?s:0}return 1};
 const T=__jeu('T'),F=[];partie.busy=false;for(const[k,f,d]of[['dpleft','g'],['dpright','d'],['leftx','d'],['a','s']]){const x=e.m[k];if(!pose(x,true))continue;await im();if(!T[f])F.push(k+'='+x);pose(x,false);await im()}if(F.length)K.push(e.n+' : '+F.join(' '))}return K},L);
console.log(L.length,'modèles essayés,',R.length,'incomplets');R.slice(0,15).forEach(x=>console.log('  ',x));await b.close()})().catch(e=>{console.log('ECHEC',e.message.slice(0,300));process.exit(1)})
