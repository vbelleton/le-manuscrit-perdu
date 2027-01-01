// ticket 295 : le serpent écrasé près de la marche reste épais, posé sur le sol, et s'écarte de la marche.
// node essais/niveau02/serpent-ecrase.js
require('../outil_dist.js')('desert',__dirname,async({p,dit,photo})=>{
 const e=await p.evaluate(()=>new Promise(ok=>{const c=window.cible=partie.serp[0],h=partie.h,t0=performance.now();let la=0;const f=()=>{if(c.mort){jeu.events.off('poststep',f);arrete();return ok(1)}if(performance.now()-t0>22000){jeu.events.off('poststep',f);return ok(0)}if(!la&&c.x>c.b-30){la=1;h.body.reset(c.x,c.y-110)}else if(!la)h.body.reset(700,760)};jeu.events.on('poststep',f)}));
 dit('écrasé en tombant dessus',!!e);const L=[];for(const ms of[200,150,200]){await p.evaluate(ms=>avance(ms),ms);L.push(await p.evaluate(()=>({h:+(cible.scaleY/cible.scaleX).toFixed(2),x:Math.round(cible.x),sol:cible.sol_?Math.round(cible.sol_):null})));if(L.length===1)await photo('295-serpent')}
 dit('épais et posé',L.every(o=>o.h>.25&&o.sol&&Math.abs(o.sol-1000)<12),JSON.stringify(L));dit('loin de la marche (900)',L[2].x<=816,L[2].x);
 await p.evaluate(()=>jeu.loop.wake());await p.waitForTimeout(2500);const r=await p.evaluate(()=>cible.active);dit('disparaît ensuite',!r)});
