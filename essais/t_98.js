// demandes 98 à 107 : gueules solides, réponses mélangées, rouleau, « bravo » au sol, verset jamais coupé
const P=require('./pilote');const L=[];
const T=[
['grotte',2,async g=>{ // gueules
 await g.js(`(()=>{const h=partie.h;partie.pouvoir('bouclier');partie.pouvoir('courage');partie.porte3.destroy?.();partie.blesse=()=>{};for(const o of partie.ombres)o.destroy();partie.ombres=[];for(const r of Object.values(partie.roul))r.pris=1;document.querySelector('#carte .go')?.click();partie.va();h.body.reset(4400,750);for(let i=0;i<30;i++)pas({})})()`);
 L.push(['état',await g.js('[partie.busy,partie.h.x|0,partie.h.y|0,document.querySelector("#pan").hidden,document.querySelector("#carte").textContent.slice(0,80)]')]);L.push(['gueules',await g.js(`[...partie.physics.world.staticBodies].filter(b=>b.gameObject?.texture?.key==='gueule').map(b=>[b.left,b.top,b.right,b.bottom])`)]);
 L.push(['sort dessous sans se baisser',await g.js(`(()=>{let m=0;for(let i=0;i<150;i++){pas({d:1});m=Math.max(m,partie.h.x)}return[m|0,partie.h.y|0]})()`)]);
 L.push(['cogne dessous et de côté',await g.js(`(()=>{const h=partie.h,R=[];h.body.reset(4515,750);for(let i=0;i<20;i++)pas({});let y=1e9;for(let i=0;i<50;i++){pas({s:i<25});y=Math.min(y,h.body.top)}R.push(y|0);h.body.reset(4440,660);let x=0;for(let i=0;i<8;i++){pas({d:1});h.body.setVelocityY(0);h.y=660;x=Math.max(x,h.body.right)}R.push(x|0);return R})()`)]);
 L.push(['flèches',await g.js(`(()=>{const h=partie.h;h.body.reset(4200,750);const V=new Map();for(let i=0;i<260;i++){pas({});for(const f of partie.fleches.getChildren())V.set(f,[Math.round(f.x),Math.round(f.y)])}return[...V.values()]})()`)]);
}],
['desert',0,async g=>{
 L.push(['ordres des mots',await g.js(`(()=>{const s=new Set();for(let i=0;i<12;i++){const n=partie.children.list.length;partie.blocs([['a',9000],['b',9130],['c',9260]],['a'],()=>0,()=>0);s.add(partie.children.list.slice(n).filter(o=>o.g&&o.m).sort((a,b)=>a.x-b.x).map(o=>o.m).join(''))}return[...s]})()`)]);
 L.push(['bravo en l’air puis au sol',await g.js(`(()=>{const B=__jeu('window.__b=[];{const l=voix.lit;voix.lit=function(x,o){__b.push([typeof x[0]==="string"?x[0]:x[0].ref,partie.auSol_()]);return l.call(voix,x,o)}};0');const h=partie.h;for(let i=0;i<40;i++)pas({});for(let i=0;i<12;i++)pas({s:1});partie.epreuve(0,h.x,h.y);__jeu('voix.lit([V.lampe]);0');const a=[document.querySelector('#bravo').textContent,__jeu('voix.on')];for(let i=0;i<90;i++)pas({});return[a,document.querySelector('#bravo').textContent,__b,__jeu('[voix.e?.t,voix.q.map(e=>e.t.slice(0,30))]')]})()`)]);
}],
['mer',0,async g=>{
 const V=`(voix.e?voix.e.t.slice(0,24):0)+' | '+voix.q.map(e=>e.t.slice(0,24)).join(' / ')`;
 await g.js(`__jeu('voix.coupe();voix.fin=-1e9;voix.lit([V.lampe]);0')`);await g.dodo(700);
 L.push(['verset lancé',await g.js(`__jeu(${JSON.stringify(V)})`)]);
 await g.js(`__jeu("voix.lit(['Ici Dieu te parle.'],{vite:1});priere.va(partie);0")`);await g.dodo(500);
 L.push(['après phrase vite et prière',await g.js(`__jeu(${JSON.stringify(V)})`)]);
 await g.js(`__jeu("panneau(c=>{c.append(el('p','x'))});voix.lit([V.berger],{vite:1});0")`);await g.dodo(1200);
 L.push(['écoute dans une fenêtre',await g.js(`__jeu(${JSON.stringify(V)})`)]);
 await g.js(`__jeu("fermer(()=>partie.va());0")`);await g.dodo(1200);
 L.push(['fenêtre fermée',await g.js(`__jeu(${JSON.stringify(V)})`),await g.js(`document.querySelector('#pan').hidden`)]);
 await g.js(`__jeu("voix.coupe();voix.lit(['Que donne Dieu, et avec quoi le donne-t-il ?']);voix.lit([V.lampe]);voix.laisse_();0")`);await g.dodo(600);
 L.push(['ordinaire coupée, verset gardé',await g.js(`__jeu(${JSON.stringify(V)})`)]);
}],
['mer',0,async g=>{ // rouleau
 L.push(['rouleau',await g.js(`(async()=>{const o=partie.tnb[0],h=partie.h,R=[];__jeu('souffle.v=0;0');const w=ms=>new Promise(r=>setTimeout(r,ms)),P=()=>!document.querySelector('#pan').hidden;const la=async n=>{for(let i=0;i<n;i++){pas0();if(i%20===0)await w(20)}};h.body.reset(o.bx,o.b.y-20);await la(60);R.push(P());const f=async()=>{[...document.querySelectorAll('#carte button')].find(b=>b.textContent==='Plus tard')?.click();await w(900)};await f();R.push(P());await w(2700);await la(60);R.push(P());h.body.reset(o.bx-150,o.b.y-20);await la(30);h.body.reset(o.bx,o.b.y-20);await la(60);R.push(P());return R})()`)]);
}],
['temple',4,async g=>{ // duel du menteur : jamais en l'air
 L.push(['duel : en l’air, puis au sol',await g.js(`(()=>{const o=partie.tnb.find(o=>o.men),lit=()=>{window.o_=o;__jeu('tenebres.lit(partie,window.o_);0');return[partie.auSol_(),partie.busy]};for(let i=0;i<40;i++)pas({});for(let i=0;i<10;i++)pas({s:1});const a=lit();for(let i=0;i<70;i++)pas({});return[a,lit()]})()`)]);
}]];
(async()=>{await Promise.all(T.map(([s,r,f])=>P(s,r,f)));for(const l of L)console.log(JSON.stringify(l))})();
