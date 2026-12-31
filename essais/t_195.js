// leçon (demande 195) : une consigne déjà accomplie est sautée avec une félicitation, et la suivante s'affiche ; et 157 : phrase de la manette
(async()=>{const{b,p}=await require('/tmp/w/tete.js')(900,500,'jerusalem');let mal=0;const dit=(n,ok,x)=>{if(!ok)mal++;console.log(ok?'ok ':'MAL',n,x??'')};
const suite=async(f,ms)=>p.evaluate(async([f,ms])=>{const vu=[];const t0=performance.now();let k=0;const F=eval(f);while(performance.now()-t0<ms){F(performance.now()-t0);const e=document.getElementById('lecon'),t=e.hidden?'-':e.textContent;if(vu.at(-1)!==t)vu.push(t);const d=document.getElementById('dit').textContent;if(/l’essentiel/.test(d)&&vu.at(-1)!=='FIN')vu.push('FIN');await new Promise(requestAnimationFrame)}return vu.filter((x,i)=>x!==vu[i-1])},[f,ms]);
const debut=(x,court)=>p.evaluate(([x,court])=>{localStorage.removeItem('sanschoix');for(const e of partie.classe)delete e.dit_;__jeu('T.d=0;T.g=0;T.s=0;T.z=0;ligne.vide();voix.coupe();jeuPts.et=0;commandes_.apprend('+(court?1:0)+')');partie.h.body.reset(x,900);document.getElementById('dit').textContent=''},[x,court]);
const T=k=>`__jeu('${k}')`;
await debut(500);let v=await suite("t=>{}",900);dit('rien fait : première consigne',/courir/.test(v.at(-1)),JSON.stringify(v));
// tout de suite : course, saut long et étoile
await debut(500);v=await suite("t=>{const r=t<1500;__jeu('T.d='+(r?1:0));if(t>200&&!window.a1){a1=1;__jeu('T.s=1;T.sj=1')}if(t>700)__jeu('T.s=0')}",6500);dit('course et saut long d’avance, puis « se baisser » demandé',v.some(t=>/déjà fait/.test(t))&&/se baisser/.test(v.at(-1)),JSON.stringify(v));await p.screenshot({path:'/tmp/kk/l195.png'});
v=await suite("t=>{__jeu('jeuPts.et=1');__jeu('T.z='+(t>300&&t<1600?1:0));if(t>400)partie.classe[0].dit_=1}",6500);dit('la fin d’avance : félicitation puis message de fin',v.some(t=>/déjà fait/.test(t))&&v.includes('FIN')&&await p.evaluate(()=>!!localStorage.lecon),JSON.stringify(v));
await debut(3150);v=await suite("t=>{__jeu('T.d='+(t<1500?1:0));if(t>100&&!window.a2){a2=1}}",3500);dit('zone dépassée',v.at(-1)==='-'||v.includes('FIN'),JSON.stringify(v));
await debut(500,1);v=await suite("t=>{}",900);dit('retour court : parler à un camarade',/camarade/.test(v.at(-1)),JSON.stringify(v));
await b.close();console.log(mal?'ECHEC':'OK')})().catch(e=>{console.log('ECHEC',e.message);process.exit(1)});
