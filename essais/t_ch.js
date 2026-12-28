// parchemins : frapper roulé ne valide rien, sur le côté rien ne s'ouvre, au milieu tout s'ouvre ensemble, erreur, bon mot
require('./pilote')('mer',0,async g=>{const l=(...a)=>console.log(JSON.stringify(a));
await g.js(`(()=>{const E=partie.en;va(E.x+72,900);for(let i=0;i<420&&!E.q;i++)pas({});window.B=partie.children.list.filter(o=>o.g).slice(-3);window.G=B[0].g;window.bon=B.findIndex(b=>b.m===E.bon);window.saut=()=>{for(let i=0;i<22;i++)pas({s:1});for(let i=0;i<50;i++)pas({})}})()`);
const etat=async n=>l(n,await g.js(`[G.ouvert,+G.p.toFixed(2),partie.en.fini|0,partie.h.x-G.x|0,B.map(b=>[b.m,b.fait|0,+b.dep.toFixed(2),b.te.visible])]`));
await g.js(`(()=>{va(B[(bon+1)%3].x,900,{bord:20});saut()})()`);await etat('roulé, frappé');
await g.js(`(()=>{va(B[0].x-10,900,{bord:20});for(let i=0;i<200;i++)pas({})})()`);await etat('sur le côté');
await g.js(`(()=>{va(G.x,900,{bord:20});for(let i=0;i<130;i++)pas({})})()`);await etat('au milieu');
await g.js(`(()=>{va(B[(bon+1)%3].x,900,{bord:20});saut();for(let i=0;i<60;i++)pas({})})()`);await etat('mauvais');
await g.js(`sous(B[bon].x)`);await etat('bon');await g.js(`(()=>{for(let i=0;i<60;i++)pas({})})()`);await etat('ensuite')})
