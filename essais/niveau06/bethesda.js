// Niveau 6, Béthesda : caisse pleine, minuteur annoncé, énigme refermée avec une raison.
const {ouvre,echec}=require('../aide-dist');
(async()=>{
  const g=await ouvre('bethesda',{w:1100,h:680});
  await g.p.evaluate(()=>{partie.invu=1e12;partie.h.body.reset(1160,960)});
  await g.p.keyboard.down('ArrowRight');
  await g.p.waitForTimeout(1800);
  await g.p.keyboard.up('ArrowRight');
  const caisse=await g.p.evaluate(()=>{const h=partie.h,b=h.body;return {x:h.x,y:h.y,right:b.right,crate:1230}});
  // arrêté avant la face de la caisse, encore au sol, sans traverser
  if(!(caisse.x<1230&&caisse.right<=1230-28&&caisse.y>940)) echec('béthesda : le héros entre encore dans la caisse '+JSON.stringify(caisse));
  await g.p.screenshot({path:'/opt/cursor/artifacts/essai-274-caisse.png'});
  // le dessus de la caisse porte encore le héros
  await g.p.evaluate(()=>{partie.invu=1e12;partie.h.body.reset(1275,860);partie.h.body.setVelocity(0,40)});
  let dessus=null;
  for(let i=0;i<20;i++){
    await g.p.waitForTimeout(120);
    dessus=await g.p.evaluate(()=>({x:partie.h.x,y:partie.h.y,bot:partie.h.body.bottom,sol:!!(partie.h.body.blocked.down||partie.h.body.touching.down)}));
    if(dessus.sol&&dessus.bot<=946) break;
  }
  if(!(dessus.sol&&dessus.x>1230&&dessus.x<1320&&dessus.bot<=946&&dessus.y<930)) echec('béthesda : la caisse ne porte plus le héros '+JSON.stringify(dessus));
  await g.p.screenshot({path:'/opt/cursor/artifacts/essai-274-dessus.png'});
  // en sautant, le corps ne traverse pas la caisse tant que les pieds sont sous son dessus
  await g.p.evaluate(()=>{partie.h.body.reset(1160,960)});
  await g.p.keyboard.down('ArrowRight');
  await g.p.keyboard.down('Space');
  let traverse=0;
  for(let i=0;i<12;i++){
    await g.p.waitForTimeout(80);
    const s=await g.p.evaluate(()=>({x:partie.h.x,bot:partie.h.body.bottom}));
    if(s.bot>952&&s.x>1240&&s.x<1310) traverse=1;
  }
  await g.p.keyboard.up('ArrowRight');
  await g.p.keyboard.up('Space');
  if(traverse) echec('béthesda : le saut traverse encore la caisse');

  await g.p.evaluate(()=>{partie.invu=1e12;partie.h.body.reset(1610,960)});
  let ouvert=0, msg='';
  for(let i=0;i<40;i++){
    await g.p.waitForTimeout(200);
    const s=await g.p.evaluate(()=>({ouvert:!!partie.enigmes_?.some(q=>q.ouvert&&Math.abs(q.x-1610)<50),dit:partie.enigmes_?.find(q=>Math.abs(q.x-1610)<50)?.mq?.text||''}));
    ouvert=s.ouvert; if(/^Si tu t’écartes, les mots s’effacent en 30 s/.test(s.dit)) msg=s.dit;
    if(ouvert&&msg) break;
  }
  if(!ouvert) echec('béthesda : l’énigme maladies ne s’ouvre pas');
  if(!msg) echec('béthesda : le minuteur n’est pas annoncé');
  await g.p.screenshot({path:'/opt/cursor/artifacts/essai-263-minuteur.png'});
  // l'annonce est vraie : dessous, le temps ne bouge pas ; à côté, il court
  const temps=()=>g.p.evaluate(()=>partie.enigmes_.find(q=>Math.abs(q.x-1610)<50).t);
  await g.p.waitForTimeout(1500);
  if(await temps()!==30000) echec('béthesda : le temps court sous les mots');
  await g.p.evaluate(()=>partie.h.body.reset(1860,960));
  await g.p.waitForFunction(()=>partie.enigmes_.find(q=>Math.abs(q.x-1610)<50).t<29500,null,{timeout:20000});
  // sous le parchemin, le temps s'arrête : on s'écarte un peu pour le laisser finir
  await g.p.evaluate(()=>{const q=partie.enigmes_.find(q=>Math.abs(q.x-1610)<50);q.t=500;partie.h.body.reset(q.x+280,960)});
  let finTemps='';
  for(let i=0;i<20;i++){
    await g.p.waitForTimeout(200);
    finTemps=await g.p.evaluate(()=>{const q=partie.enigmes_.find(q=>Math.abs(q.x-1610)<50);return (q?.mq?.text||'')+' '+(document.getElementById('dit').textContent||'')});
    if(/Temps écoulé/.test(finTemps)) break;
  }
  if(!/Temps écoulé/.test(finTemps)) echec('béthesda : la fin du temps n’explique pas l’effacement : '+finTemps);
  await g.p.screenshot({path:'/opt/cursor/artifacts/essai-263-fin.png'});

  await g.p.evaluate(()=>{partie.invu=1e12;partie.h.body.reset(1610,960)});
  let rouvert=0;
  for(let i=0;i<40;i++){await g.p.waitForTimeout(200);rouvert=await g.p.evaluate(()=>!!partie.enigmes_?.some(q=>q.ouvert&&Math.abs(q.x-1610)<50));if(rouvert)break}
  if(!rouvert) echec('béthesda : l’énigme ne se rouvre pas');
  await g.p.evaluate(()=>{partie.invu=0;partie.coeur=1;partie.blesse(1500)});
  let referme='';
  for(let i=0;i<40;i++){
    await g.p.waitForTimeout(250);
    const s=await g.p.evaluate(()=>{const q=partie.enigmes_?.find(q=>Math.abs(q.x-1610)<50);return {ouvert:q?.ouvert,dit:document.getElementById('dit').textContent||'',x:partie.h.x|0}});
    if(s.ouvert===0&&/referme|éloigné|eloigne/.test(s.dit)){referme=s.dit;break}
    if(s.ouvert===0&&s.x<400&&!referme) referme=s.dit;
  }
  if(!/referme|éloigné|eloigne/.test(referme)) echec('béthesda : la fermeture n’est pas expliquée : '+referme);
  await g.p.screenshot({path:'/opt/cursor/artifacts/essai-264-referme.png'});
  console.log('bethesda',JSON.stringify({caisse,msg,referme}));
  if(g.err.length) echec(g.err.join(' | '));
  await g.ferme();
})().catch(e=>{console.log('ECHEC',e.message);process.exit(1)});
