// Niveau 8, le palais bleu : un lion se franchit en sautant. Le « plus près » du ticket 277 n'est pas tranché ici.
const {ouvre,echec}=require('../aide-dist');
(async()=>{
  const g=await ouvre('fosse',{w:1100,h:680});
  await g.p.evaluate(()=>{partie.tombe_=1;partie.invu=1e12;partie.h.body.reset(3360,960)});
  await g.p.keyboard.down('ArrowRight');
  for(let i=0;i<12;i++){await g.p.keyboard.press('Space');await g.p.waitForTimeout(380)}
  await g.p.keyboard.up('ArrowRight');
  const s=await g.p.evaluate(()=>({x:partie.h.x|0,lion:partie.lions[0].x|0}));
  if(s.x<3800) echec('fosse : le saut ne permet pas de dépasser le premier lion '+JSON.stringify(s));
  await g.p.screenshot({path:'/opt/cursor/artifacts/essai-277-fosse.png'});
  console.log('fosse',JSON.stringify(s));
  if(g.err.length) echec(g.err.join(' | '));
  await g.ferme();
})().catch(e=>{console.log('ECHEC',e.message);process.exit(1)});
