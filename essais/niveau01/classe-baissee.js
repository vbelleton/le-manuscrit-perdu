// ticket 294 : chaque membre de la classe se baisse sous la première plateforme basse, et se relève après.
// node essais/niveau01/classe-baissee.js
require('../outil_dist.js')('jerusalem',__dirname,async({p,dit,photo})=>{
 const v=await p.evaluate(()=>new Promise(ok=>{const sous={},apres={},t0=performance.now();let vu=0;touche('d',1);const f=()=>{if(partie.h.x>1000&&!vu){vu=1;touche('d',0)}
  for(const e of partie.classe){if(e.x>750&&e.x<850)sous[e.n]=sous[e.n]||!!e.bas;if(e.x>900&&e.x<1100)apres[e.n]=!!e.bas}
  if(partie.classe.some(e=>e.n===3&&e.x>1230&&e.x<1310)||performance.now()-t0>35000){jeu.loop.sleep();touche('d',0);return ok({sous,apres})}requestAnimationFrame(f)};f()}));
 await photo('294-classe');const S=Object.values(v.sous),A=Object.values(v.apres);
 dit('se baissent dessous',S.length===4&&S.every(Boolean),JSON.stringify(v.sous));dit('se relèvent après',A.length===4&&!A.some(Boolean),JSON.stringify(v.apres))});
