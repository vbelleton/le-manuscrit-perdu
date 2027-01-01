// ticket 297 : la main est levée au contact, la tête reste sous le dessin ; les mots répondent toujours ; on passe debout sous les parchemins les plus bas.
// node essais/niveau01/main-parchemin.js
require('../outil_dist.js')('jerusalem',__dirname,async({p,dit,photo})=>{
 const c=await p.evaluate(()=>{partie.h.body.reset(5420,960);return robot(o=>({fin:o.sol&&o.n>15&&'posé'}),4000)});
 const r=await p.evaluate(()=>{arrete();const v=partie.m.touche;touche('s',1);for(let i=0;i<70;i++){avance(17);if(partie.m.touche!==v){touche('s',0);return partie.h.body.top}}touche('s',0);return 0});
 await photo('297-main');dit('tête sous le dessin (873)',r>=884,'haut du héros '+Math.round(r)+', '+c);await p.evaluate(()=>jeu.loop.wake());
 const m=await p.evaluate(()=>{const g=partie.groupes_[0];let js=-99;return robot(o=>{if(g.fini_())return{fin:'réussi'};const b=g.ouvert&&g.b.find(b=>!b.fait&&b.m===g.ordre[g.n]),dx=(b?b.x:g.x)-o.x;if(b&&Math.abs(dx)<36&&o.sol&&o.n-js>14)js=o.n;const v=partie.h.body.velocity.x;return{d:dx>30&&v<200,g:dx<-30&&v>-200,s:o.n-js<10}},25000)});
 dit('le mot juste répond au saut',m==='réussi',m);
 const q=await p.evaluate(()=>{partie.h.body.reset(7520,960);let b=0;return robot(o=>{b=b||partie.bas;return o.x>7990?{fin:b?'baissé':'debout'}:{d:1}},9000)});dit('passe debout sous les parchemins de la salle',q==='debout',q)});
