// ticket 262 : à La montagne, les bandeaux de consigne et « Du latin ! » disparaissent dès que l'étape est finie.
require('../pilote')('ciel',0,async g=>{
 const pause=ms=>g.dodo(ms),j=code=>g.js('__jeu('+JSON.stringify(code)+')');
 const etat=()=>j("({t:ligne.vu?.t||null,q:ligne.q.map(e=>e.t),off:document.getElementById('dit').classList.contains('off'),txt:document.getElementById('dit').textContent})");
 const reste=(e,m)=>{if(e.t===m||e.q.includes(m)||(e.txt===m&&!e.off)){console.log('RESTE',JSON.stringify(m));process.exitCode=1}};
 await j('ligne.vide();voix.coupe();0');await pause(80);
 for(const[n,m]of[['a','La paroi est trop haute… Que cherche celui qui lève les yeux ?'],['b','Il en reste sans nom. Regarde celles qui sont encore éteintes.']]){
  await g.js('partie.bloque('+JSON.stringify(n)+',true,0,'+JSON.stringify(m)+',100)');
  let e=await etat();if(e.t!==m&&!e.q.includes(m)){console.log('ABSENT',n,JSON.stringify(m),JSON.stringify(e));process.exitCode=1}
  await g.js('partie.bloque('+JSON.stringify(n)+',false,0,'+JSON.stringify(m)+',16)');await pause(100);
  e=await etat();reste(e,m);console.log('consigne',n,e.t?'reste':'partie');
 }
 const info=await j('ECRITS.ciel.info');
 await j('ligne.vide();voix.coupe();dit(ECRITS.ciel.info,99999,undefined,1);0');
 let e=await etat();if(e.t!==info&&!e.q.includes(info)){console.log('LATIN ABSENT',JSON.stringify(e));process.exitCode=1}
 await j('partie.h.x+=421;ligne.verifie();0');await pause(100);e=await etat();reste(e,info);console.log('latin eloigne',e.t?'reste':'partie');
 const intro='Une montagne… et le soleil se couche.';
 await j('ligne.vide();voix.coupe();ligne.ajoute({t:'+JSON.stringify(intro)+',ms:99999});dit(ECRITS.ciel.info,99999,undefined,1);0');
 await g.js('partie.leve();0');await pause(100);e=await etat();reste(e,intro);reste(e,info);console.log('etape suivante',e.t?'reste':'partie');
 const puzzle=async N=>{
  const avant=await g.js('(()=>{partie.fragment_('+N+',{x:partie.h.x,y:partie.h.y});return document.querySelector(\'#carte\').innerText})()');
  if(!/Quelque chose est dessiné dessus|Glisse un éclat|Avec la croix/.test(avant)){console.log('CONSIGNE PARCHEMIN ABSENTE',JSON.stringify(avant.slice(0,120)));process.exitCode=1}
  const apres=await g.js("(()=>{const ord=()=>[...document.querySelectorAll('#carte div button')].map(b=>+(b.getAttribute('aria-label')||'').slice(-1)-1),sel=k=>'#carte [aria-label=\"Éclat '+(k+1)+'\"]';for(let i=0;i<6;i++){const o=ord();if(o[i]!==i){document.querySelector(sel(i)).click();document.querySelector(sel(o[i])).click()}}return [ord().join(),document.querySelector('#carte').innerText]})()");
  if(apres[0]!=='0,1,2,3,4,5'){console.log('PARCHEMIN NON RESOLU',apres[0]);process.exitCode=1}
  if(/Quelque chose est dessiné dessus|Glisse un éclat|Avec la croix/.test(apres[1])){console.log('CONSIGNE PARCHEMIN RESTE',JSON.stringify(apres[1].slice(0,120)));process.exitCode=1}
  console.log('parchemin brise',/Quelque chose est dessiné/.test(apres[1])?'reste':'partie');
 };
 await puzzle(3);
})
