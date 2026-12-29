// tutoriel au téléphone : la course au toucher est apprise ; node t_tutotact.js largeur hauteur
const fs=require('fs');let s=fs.readFileSync('/tmp/w/t_tactile.js','utf8');const i=s.indexOf('const cdp='),j=s.indexOf('const P=await');
let a=s.slice(0,i).replace("scene.start('desert')","scene.start('tuto')").replace("key==='desert'","key==='tuto'");
a=a.replace(/await p\.evaluate\("Object\.assign.*$/m,'')+s.slice(i,j)+`
const lit=()=>p.evaluate(()=>document.getElementById('consigne').textContent+' | '+(partie.h.x|0)),tap=async()=>{const r=await p.evaluate(()=>{const b=document.querySelector('#tact [data-k=d]').getBoundingClientRect();return[b.x+30,b.y+30]});D.set(1,r);await env('touchStart');await p.waitForTimeout(60);await haut(1)};
let t=await lit();dit('première consigne',/Touche une fois/.test(t),t);await p.screenshot({path:'/tmp/kk/tt1.png'});await tap();await p.waitForTimeout(250);t=await lit();dit('il court',/Touche encore/.test(t),t);await p.screenshot({path:'/tmp/kk/tt2.png'});await tap();await p.waitForTimeout(300);t=await lit();dit('arrêté',/Bravo/.test(t),t);await p.waitForTimeout(3000);t=await lit();dit('suite',/Cours vers|Saute/.test(t),t);
await b.close();console.log(mal?'ECHEC':'OK')})().catch(e=>{console.log('ECHEC',e.message.slice(0,300));process.exit(1)})`;
fs.writeFileSync('/tmp/w/t_tutotact_.js',a);require('/tmp/w/t_tutotact_.js');
