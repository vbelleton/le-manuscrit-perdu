// tickets 21 à 33 : se baisser, glisser, fenêtre en l'air, cascade, chrono, bloc contre serpent
const P=require('./pilote'),l=(...a)=>console.log(JSON.stringify(a));
(async()=>{
await P('desert',0,async g=>{
 l('baissé',await g.js(`(()=>{const h=partie.h;for(let i=0;i<30;i++)pas({});const a=h.body.height,y=h.body.bottom;for(let i=0;i<20;i++)pas({z:1});const b=[h.body.height,h.body.bottom-y,partie.bas];for(let i=0;i<60;i++)pas({z:1,d:1});const v=h.body.velocity.x|0;for(let i=0;i<10;i++)pas({});return[a,b,v,h.body.height,partie.bas]})()`));
 l('glissade',await g.js(`(()=>{const o=partie.serp[0];partie.h.body.reset(o.x-190,966);for(let i=0;i<5;i++)pas({});const n=partie.serp.length,c=partie.coeur;for(let i=0;i<22;i++)pas({d:1});for(let i=0;i<40;i++)pas({d:1,z:1});return[n,partie.serp.length,c,partie.coeur]})()`));
 l('jarre en l’air',await g.js(`(()=>{const h=partie.h,j=partie.jarre;h.body.reset(j.x-4,560);h.body.velocity.y=-200;let r=[];for(let i=0;i<120;i++){pas({});if(j.pris&&!r.length)r.push('prise',h.body.blocked.down,partie.busy);if(partie.busy){r.push('fenêtre',h.body.blocked.down||h.body.touching.down);break}}return r})()`));await g.ferme();await g.dodo(900);
 l('cascade',await g.js(`(()=>{partie.va();partie.jaillit(1);for(let i=0;i<20;i++)pas({});const h=partie.h,e=partie.et.find(e=>e.x===5300);h.body.reset(5300,640);let m=1e9;for(let i=0;i<240;i++){pas({});m=Math.min(m,h.y)}return[m|0,h.y|0,!!e.pris]})()`));
});
await P('mer',0,async g=>{await g.js(`(()=>{const E=partie.en;va(E.x+72,900);for(let i=0;i<420&&!E.q;i++)pas({});window.G=partie.children.list.filter(o=>o.g).pop().g;va(G.x,900,{bord:20});for(let i=0;i<130&&!G.ouvert;i++)pas({})})()`);
 l('chrono',await g.js(`(()=>{__jeu('voix.coupe()');const a=[G.ouvert,G.t|0];let n=0;while(G.ouvert&&n++<4000){__jeu('voix').on=0;pas({})}for(let i=0;i<5;i++)pas({});return[...a,'refermé après',(n/60).toFixed(1),G.ouvert,partie.en.fini|0,__jeu('jeuPts.err')]})()`));});
await P('grotte',2,async g=>{l('bloc',await g.js(`(()=>{const c=partie.caisse,o=partie.ombres.find(o=>o.i===5);partie.invu=1e12;partie.h.body.reset(3745,750);o.x=3880;let n=0;while(!o.mort&&n++<500){partie.invu=1e12;partie.h.x<c.x&&pas({d:1})}return[o.mort,n,c.x|0,partie.ombres.length]})()`))});
})()
