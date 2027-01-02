// ticket 296 : marcher à droite, sans sauter, suffit pour passer d'une passerelle à la suivante ; le saut marche toujours.
// node essais/niveau03/passerelles.js
require('../outil_dist.js')('grotte',__dirname,async({p,dit,photo})=>{
 const va=(x,y,haut,saut)=>p.evaluate(([x,y,haut,saut])=>{partie.h.body.reset(x,y-38);let js=0;return robot(o=>{if(o.sol&&Math.abs(o.bas-haut)<2&&o.n>10)return{fin:'monté x='+Math.round(o.x)};if(o.bas>y+60)return{fin:'tombé x='+Math.round(o.x)};if(saut&&!js&&o.n>12&&o.sol&&o.x>x+40)js=o.n;return{d:1,s:js&&o.n-js<14}},6000)},[x,y,haut,saut]);
 const a=await va(1050,880,805);await photo('296-passerelle');dit('de 1010 à 1190 en marchant',/^monté/.test(a),a+', héros x='+await p.evaluate(()=>Math.round(partie.h.x)));
 const c=await va(1050,880,805,1);dit('en sautant',/^monté/.test(c),c);
 // en dernier : la jarre posée sur cette passerelle ouvre une fenêtre
 const b=await va(1640,880,800);dit('de 1610 à 1760 en marchant',/^monté/.test(b),b)});
