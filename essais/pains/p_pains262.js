// ticket 262 : à La colline, le message du panier et celui du rouleau scellé disparaissent dès que l'étape est finie.
require('../pilote')('pains',0,async g=>{
 const pause=ms=>g.dodo(ms),j=code=>g.js('__jeu('+JSON.stringify(code)+')');
 const etat=()=>j("({t:ligne.vu?.t||null,q:ligne.q.map(e=>e.t),off:document.getElementById('dit').classList.contains('off'),txt:document.getElementById('dit').textContent})");
 const reste=(e,m)=>{if(e.t===m||e.q.includes(m)||(e.txt===m&&!e.off)){console.log('RESTE',JSON.stringify(m));process.exitCode=1}};
 await j('ligne.vide();voix.coupe();0');await pause(80);
 const panier='Le panier est à toi. Donne du pain à chaque groupe.';
 await j('partie.servis=0;partie.rangs.forEach(o=>o.e=0);ligne.vide();voix.coupe();dit('+JSON.stringify(panier)+',99999);0');
 let e=await etat();if(e.t!==panier){console.log('PANIER ABSENT',JSON.stringify(e));process.exitCode=1}
 await g.js('partie.sert(partie.rangs[0]);0');await pause(100);e=await etat();reste(e,panier);console.log('panier',e.t?'reste':'partie');
 const guide='Les ténèbres te barrent la route. Le rouleau scellé te donnera la lumière qu’il faut.';
 await j('ligne.vide();voix.coupe();souffle.v=0;window.__o=(partie.tnb&&partie.tnb[0])||(tenebres.cree(partie),partie.tnb[0]);__o.encore=0;__o.dit=0;tenebres.lit(partie,__o);0');
 if(await g.js("document.querySelector('#pan').hidden")){console.log('ROULEAU NON OUVERT');process.exitCode=1;return}
 await j('ligne.ajoute({t:'+JSON.stringify(guide)+',ms:99999});0');
 await g.js(`document.querySelector('#carte [data-mot="1"]').click();0`);await pause(80);
 e=await etat();reste(e,guide);console.log('bonne reponse',e.t?'reste':'partie');
 await g.js(`document.querySelector('#carte [data-va]').click();0`);await pause(1200);
 e=await etat();reste(e,guide);console.log('apres continuer',e.t?'reste':'partie');
 await j('partie.h.x=8150;partie.h.y=940;tenebres.guide();0');await pause(100);
 e=await etat();reste(e,guide);console.log('pendant remplissage',e.t?'reste':'partie');
})
