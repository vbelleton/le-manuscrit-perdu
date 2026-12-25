const {chromium}=require('/opt/node22/lib/node_modules/playwright');const [,,quoi='intro',a='0',z='99']=process.argv;
(async()=>{const b=await chromium.launch({args:['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader']});const H={'access-control-allow-origin':'*'},p=await b.newPage({viewport:{width:1000,height:600}});p.setDefaultTimeout(40000);p.on('pageerror',e=>console.log('ERR',e.stack.slice(0,400)));
await p.route('**/phaser.min.js',r=>r.fulfill({path:'/tmp/npmph/package/dist/phaser.min.js',headers:H}));await p.route('**/three@*/**',r=>r.fulfill({path:'/tmp/npm3/package/build/'+r.request().url().split('/').pop(),headers:H,contentType:'text/javascript'}));
await p.goto('file:///tmp/w/'+(process.env.J||'jeu')+'/vite.html');await p.waitForSelector('#jouer:enabled');await p.waitForFunction('partie.m');await p.evaluate("partie.game.loop.stop();document.getElementById('titre').hidden=true");
// chaque réplique est dessinée sur un seul instant choisi
const S=quoi==='intro'?"INTRO":"[1,2,3,4,5,6].flatMap(n=>{const f=.35+n*.1,r=REVES[n];return[{d:'reve',f,q:'heros',a:'toi',t:r[0]},{d:'reve',f,a:'jesus',g:r[1],t:r[2]}]})";
const N=await p.evaluate(S=>{window.L=__jeu(S);return L.length},S);
for(let i=+a;i<Math.min(N,+z);i++){await p.evaluate(i=>{const l=L[i],D=__jeu('decor')(l.d,{f:l.f});D.image(1000);for(let k=0;k<14;k++)D.image(l.d==='car'?4500+k*33:2600+k*33,l.a,l.g?{t:l.g,k:.1,a:1}:0);const c=document.createElement('canvas');c.width=1280;c.height=720;c.getContext('2d').drawImage(D.cv,0,0);window.U=c.toDataURL('image/jpeg',.85)},i);require('fs').writeFileSync(`/tmp/w/rv_${quoi}${i}.jpg`,Buffer.from((await p.evaluate('U')).split(',')[1],'base64'));console.log(i)}
await b.close()})().catch(e=>{console.log('ECHEC',e.message.slice(0,300));process.exit(1)})
