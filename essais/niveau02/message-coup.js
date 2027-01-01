// ticket 298 : sphère juste assez pleine, puis un coup. L'explication vient, l'annonce devenue fausse ne vient pas.
// node essais/niveau02/message-coup.js
require('../outil_dist.js')('desert',__dirname,async({p,dit,photo})=>{
 const r=await p.evaluate(async()=>{const a=ms=>new Promise(f=>setTimeout(f,ms)),$=i=>document.getElementById(i);
  // la phrase et le verset du début du niveau passent d'abord, comme dans une vraie partie
  for(let i=0,n=0;i<250&&(n<25||i<60);i++){n=$('dit').classList.contains('off')?n+1:0;await a(80)}
  partie.h.body.reset(1885,960);touche('d',1);for(let i=0;i<120&&$('pan').hidden;i++)await a(80);touche('d',0);
  document.querySelector('#pan [data-mot="1"]').click();await a(400);document.querySelector('#pan .go').click();await a(1900);
  // il touche le rideau de ténèbres : l'annonce est alors vraie, puis le coup la rend fausse
  for(const s of partie.serp)s.body.enable=false;await robot(o=>o.x>2085||o.n>120?{fin:1}:{d:1},5000);while(partie.time.now<=partie.invu)await a(50); // protégé un court instant après une fenêtre
  const t0=performance.now(),L=[],sph=()=>+/\d+/.exec($('esprit').getAttribute('aria-label'))[0],avant=sph();partie.blesse(partie.h.x+40);await a(120);const apres=sph();await a(300);partie.h.body.reset(1900,960); // sinon le recul peut rouvrir le rouleau
 
  while(performance.now()-t0<14000){const t=$('dit').innerText.replace(/\s+/g,' ');if(t&&!$('dit').classList.contains('off')&&L[L.length-1]?.[1]!==t)L.push([Math.round((performance.now()-t0)/100)/10,t,sph()]);if((/coup a baissé/.test(t)||/Libère ta lumière/.test(t)&&performance.now()-t0>700)&&!$('dit').classList.contains('off'))break;await a(50)}return[avant+' % puis '+apres,...L]});
 await photo('298-message');console.log('sphère :',r.shift(),'% ; il en faut 33');const i=r.findIndex(x=>/coup a baissé/.test(x[1]));
 dit('explication affichée',i>=0,JSON.stringify(r));dit('pas d’annonce fausse après le coup',!r.some(x=>x[0]>.15&&x[2]<33&&/Libère ta lumière/.test(x[1])))});
