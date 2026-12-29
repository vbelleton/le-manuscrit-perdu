// aucune jarre solide ne doit boucher un passage : place au-dessus et à côté, et traversée vraie sous la gueule de la grotte
const K=process.argv[2];require('./pilote')(K,0,async g=>{
console.log(K,JSON.stringify(await g.js(`(()=>{const S=[...partie.physics.world.staticBodies].filter(o=>o.enable&&o.checkCollision.down),R=[];
for(const j of S.filter(o=>o.gameObject.texture?.key==='jarre'))for(const o of S){if(o===j||/rouleau/.test(o.gameObject.texture?.key))continue;const dx=Math.max(o.left-j.right,j.left-o.right),h=j.top-o.bottom;
 if(dx<28&&h>-2&&h<70||dx>0&&dx<28&&o.top<j.bottom-8&&o.bottom>j.top)R.push([j.x|0,j.y|0,o.gameObject.texture?.key||'zone',o.left|0,o.right|0,o.top|0,o.bottom|0])}return R})()`)));
if(K==='grotte')for(const fleches of[0,1]){await g.js('partie.p.courage=1;partie.children.list.forEach(o=>{if(o.texture?.key==="rouleau")o.pris=1});partie.h.body.reset(4120,740);partie.ombres.forEach(o=>o.body.enable=false);attends(20)');let e;
 for(let r=0;r<10;r++){if(await g.js('partie.busy')){await g.js('rouleau()');if(await g.js('partie.busy'))await g.ferme()}
  e=await g.js('(()=>{for(let i=0;i<140;i++){rouleau();if(partie.busy)break;const b=partie.h.body,x=b.x;partie.coeur=3;'+(fleches?'':'partie.fleches.clear(true,true);')+'pas({d:1,s:x>4335&&x<4400&&b.y>640});if(b.x>4560)break}const b=partie.h.body;return[b.x|0,b.y|0,partie.busy?1:0]})()');if(e[0]>4560)break}
 console.log(fleches?'avec les flèches':'sans flèches',e[0]>4560?'PASSE':'BLOQUE',e+'')}})
