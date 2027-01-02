// Niveau 2, le désert : plateformes visibles avant le saut, serpent près du pupitre.
const {ouvre,echec}=require('../aide-dist');
(async()=>{
  const g=await ouvre('desert',{w:1100,h:680});
  await g.p.evaluate(()=>{partie.invu=1e12;partie.h.body.reset(1688,960)});
  await g.p.waitForTimeout(1100);
  const vue=await g.p.evaluate(()=>{const w=partie.cameras.main.worldView;return {left:w.x,right:w.right,top:w.y,bottom:w.bottom}});
  // le bord d'en face (x=1860) doit être dans l'écran avant de sauter
  if(!(vue.right>1860&&vue.left<1740)) echec('désert : le bord d’en face n’est pas visible '+JSON.stringify(vue));
  await g.p.screenshot({path:'/opt/cursor/artifacts/essai-258-bord.png'});

  await g.p.evaluate(()=>{partie.invu=1e12;partie.h.body.reset(2260,960)});
  await g.p.waitForTimeout(500);
  await g.p.evaluate(()=>{if(!document.getElementById('pan').hidden){try{fermer(()=>partie.va())}catch(e){}} partie.busy=false;partie.invu=0;partie.coeur=3;partie.h.body.reset(2260,960)});
  const hits=[]; let prev=3; const t0=Date.now();
  for(let i=0;i<18;i++){
    await g.p.waitForTimeout(200);
    const s=await g.p.evaluate(()=>{const h=partie.h;const p=partie.serp.map(o=>Math.round(Math.abs(o.x-h.x))).sort((a,b)=>a-b)[0];return {c:partie.coeur,x:h.x|0,d:p}});
    if(s.c<prev) hits.push({ms:Date.now()-t0,...s});
    prev=s.c;
  }
  // deux touches trop rapprochées voudraient dire que l'invulnérabilité ne tient pas
  for(let i=1;i<hits.length;i++) if(hits[i].ms-hits[i-1].ms<1100) echec('désert : le serpent retouche trop tôt '+JSON.stringify(hits));
  console.log('desert',JSON.stringify({vue,hits}));
  if(g.err.length) echec(g.err.join(' | '));
  await g.ferme();
})().catch(e=>{console.log('ECHEC',e.message);process.exit(1)});
