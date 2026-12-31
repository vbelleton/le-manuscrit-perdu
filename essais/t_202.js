// explication des démons (demande 202) : plus de musique du début à la fin, puis elle reprend ; aussi si on la passe
(async()=>{const{b,p}=await require('/tmp/w/tete.js')(900,500,'desert');let mal=0;const dit=(n,ok,x)=>{if(!ok)mal++;console.log(ok?'ok ':'MAL',n,x??'')};
const M=()=>p.evaluate(()=>JSON.parse(__jeu("JSON.stringify([!!musique.on,+musique.v?.gain.value.toFixed(3),musique.silence_||0,document.getElementById('intro').hidden])")));
await p.evaluate(()=>__jeu('musique.joue()'));await p.waitForTimeout(1500);let m=await M();dit('musique avant',m[0]&&m[1]>0,m+'');
await p.evaluate(()=>{localStorage.removeItem('combat');__jeu('combat.montre(partie)')});let coupee=1;const V=[];for(let i=0;i<12;i++){await p.waitForTimeout(1000);m=await M();V.push(m[0]);if(m[0]||await p.evaluate(()=>!!__jeu('!!vraie.s')))coupee=0}dit('silence pendant 12 s de scène',coupee&&!m[3],V+' '+m);
await p.evaluate(async()=>{const c=()=>document.getElementById('introp').click();c();await new Promise(r=>setTimeout(r,150));c()});await p.waitForTimeout(2500);m=await M();dit('elle reprend',m[0]&&m[1]>0&&m[3]&&!m[2],m+'');
await b.close();console.log(mal?'ECHEC':'OK')})().catch(e=>{console.log('ECHEC',e.message);process.exit(1)});
