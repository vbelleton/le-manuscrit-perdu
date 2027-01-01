// Ténèbres : un appui suffit, et le texte le dit. La mer, la montagne, Béthesda, la colline.
const {ouvre,echec}=require('./aide-dist');
const niveaux=[
  ['mer','/opt/cursor/artifacts/essai-261-mer.png'],
  ['ciel','/opt/cursor/artifacts/essai-261-montagne.png'],
  ['bethesda','/opt/cursor/artifacts/essai-261-bethesda.png'],
  ['pains','/opt/cursor/artifacts/essai-261-colline.png'],
];
(async()=>{
  const out=[];
  for(const [scene,shot] of niveaux){
    const g=await ouvre(scene,{w:1100,h:680});
    await g.p.evaluate(()=>{if(!document.getElementById('pan').hidden){try{fermer(()=>partie.va())}catch(e){}}});
    await g.p.waitForFunction(()=>document.getElementById('pan').hidden && !partie.busy);
    const cible=await g.p.evaluate(()=>{
      const o=(partie.tnb||[]).find(t=>t.v)||(partie.tnb||[])[0];
      const y=(o&& (o.y0||o.f&&o.f[0]&&o.f[0].y))||900;
      return o?{x:o.x,y,n:(partie.tnb||[]).length}:null;
    });
    if(!cible) echec(scene+' : aucune ténèbre');
    let place=0;
    for(const dx of [140, 80, 40]){
      for(const y of [960, 700, 500, 350, 220, 180, cible.y]){
        await g.p.evaluate(({c,y,dx})=>{
          partie.invu=1e12;
          if(!document.getElementById('pan').hidden){try{fermer(()=>partie.va())}catch(e){}}
          partie.busy=false;
          __jeu('souffle').charge(1);
          partie.h.body.reset(c.x-dx, y);
          partie.h.body.setVelocity(0,0);
        },{c:cible,y,dx});
        await g.p.waitForTimeout(550);
        place=await g.p.evaluate(()=>{
          const o=partie.tnb.find(t=>t.v)||partie.tnb[0];
          const sol=!!(partie.h.body.blocked.down||partie.h.body.touching.down);
          return sol && __jeu('souffle').prete(partie) && Math.abs(partie.h.x-o.x)<220;
        });
        if(place) break;
      }
      if(place) break;
    }
    if(!place) echec(scene+' : le héros n’arrive pas près des ténèbres');
    await g.p.waitForTimeout(900);
    await g.p.evaluate(()=>{const b=[...document.querySelectorAll('#pan button')].find(x=>/Plus tard/.test(x.textContent)); if(b) b.click(); else if(!document.getElementById('pan').hidden){try{fermer(()=>partie.va())}catch(e){}}});
    await g.p.waitForTimeout(700);
    const pret=await g.p.evaluate(()=>({
      txt:document.getElementById('libere').innerText,
      touche:document.getElementById('touche2').textContent,
      dit:document.getElementById('dit').textContent||'',
      nuit:partie.tnb.some(t=>t.v),
      hidden:document.getElementById('libere').hidden,
    }));
    const vu=pret.txt+' '+pret.touche+' '+pret.dit;
    if(!/un appui/i.test(vu)) echec(scene+' : l’appui unique n’est pas indiqué '+JSON.stringify(pret));
    if(/maintien|maintenir/i.test(vu)) echec(scene+' : le texte parle encore de maintien');
    await g.p.evaluate(()=>{const b=[...document.querySelectorAll('#pan button')].find(x=>/Plus tard/.test(x.textContent)); if(b) b.click(); else if(!document.getElementById('pan').hidden){try{fermer(()=>partie.va())}catch(e){}}});
    await g.p.waitForTimeout(700);
    const avant=await g.p.evaluate(()=>({n:partie.tnb.filter(t=>t.v).length,busy:partie.busy,pan:document.getElementById('pan').hidden,x:partie.h.x|0,y:partie.h.y|0}));
    if(avant.busy||!avant.pan) echec(scene+' : le panneau empêche encore l’appui '+JSON.stringify(avant));
    await g.p.keyboard.press('KeyV');
    let apres=avant;
    for(let i=0;i<40;i++){
      await g.p.waitForTimeout(200);
      apres=await g.p.evaluate(()=>partie.tnb.filter(t=>t.v).length);
      if(apres<avant.n) break;
    }
    if(!(apres<avant.n)) echec(scene+' : un appui sur V n’a pas dissipé les ténèbres '+JSON.stringify({avant,apres,pret}));
    await g.p.screenshot({path:shot});
    out.push({scene,avant,apres,touche:pret.touche});
    if(g.err.length) echec(scene+' : '+g.err.join(' | '));
    await g.ferme();
  }
  console.log('tenebres',JSON.stringify(out));

  const m=await ouvre('mer',{w:400,h:800,touch:true});
  await m.p.evaluate(()=>{if(!document.getElementById('pan').hidden){try{fermer(()=>partie.va())}catch(e){}}});
  await m.p.waitForFunction(()=>document.getElementById('pan').hidden && !partie.busy);
  await m.p.evaluate(()=>{partie.invu=1e12;__jeu('souffle').charge(1);partie.h.body.reset(6680,960)});
  await m.p.waitForTimeout(900);
  await m.p.evaluate(()=>{if(!document.getElementById('pan').hidden){try{fermer(()=>partie.va())}catch(e){}} partie.busy=false;__jeu('souffle').charge(1);partie.h.body.reset(6680,960)});
  await m.p.waitForTimeout(800);
  const pret=await m.p.evaluate(()=>({txt:document.getElementById('libere').innerText,touche:document.getElementById('touche2').textContent,dit:document.getElementById('dit').textContent||''}));
  const vu=pret.txt+' '+pret.touche+' '+pret.dit;
  if(!/Touche : un appui/i.test(vu)) echec('tactile : le texte ne dit pas « Touche : un appui » '+JSON.stringify(pret));
  await m.p.screenshot({path:'/opt/cursor/artifacts/essai-261-mobile.png'});
  if(m.err.length) echec('tactile : '+m.err.join(' | '));
  await m.ferme();
  console.log('tactile',JSON.stringify(pret));
})().catch(e=>{console.log('ECHEC',e.message);process.exit(1)});
