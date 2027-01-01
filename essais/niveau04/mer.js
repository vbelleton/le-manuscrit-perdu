// Niveau 4, la mer : on ne passe pas l'épreuve sans l'avoir finie ; un appui suffit pour les ténèbres.
const {ouvre,echec}=require('../aide-dist');
(async()=>{
  const g=await ouvre('mer',{w:1100,h:680});
  await g.p.mouse.click(700,400);
  await g.p.evaluate(()=>{partie.invu=1e12;if(partie.jarre){partie.jarre.pris=1;partie.jarre.body&&(partie.jarre.body.enable=false)}partie.h.body.reset(3780,900)});
  await g.p.waitForTimeout(400);
  await g.p.keyboard.down('ArrowRight');
  let max=0;
  for(let i=0;i<22;i++){
    if(i%4===1){await g.p.keyboard.down('Space');await g.p.waitForTimeout(180);await g.p.keyboard.up('Space')}
    await g.p.waitForTimeout(200);
    const x=await g.p.evaluate(()=>partie.h.x);
    if(x>max) max=x;
  }
  await g.p.keyboard.up('ArrowRight');
  const fin=await g.p.evaluate(()=>({x:partie.h.x|0,calme:partie.calme|0,dit:document.getElementById('dit').textContent}));
  if(fin.calme) echec('mer : l’épreuve s’est finie toute seule');
  if(max>3850) echec('mer : passage sans finir l’épreuve, x='+Math.round(max));
  await g.p.screenshot({path:'/opt/cursor/artifacts/essai-275-mer.png'});
  await g.p.evaluate(()=>{partie.apaise(1);partie.h.body.reset(3780,900)});
  await g.p.keyboard.down('ArrowRight');
  await g.p.waitForTimeout(1400);
  await g.p.keyboard.up('ArrowRight');
  const apres=await g.p.evaluate(()=>({x:partie.h.x|0,calme:partie.calme|0}));
  if(!(apres.calme&&apres.x>3900)) echec('mer : après l’épreuve, le passage reste fermé '+JSON.stringify(apres));

  await g.p.evaluate(()=>{partie.invu=1e12;partie.h.body.reset(6680,960)});
  await g.p.waitForTimeout(1200);
  await g.p.evaluate(()=>{if(!document.getElementById('pan').hidden){try{fermer(()=>partie.va())}catch(e){}} partie.busy=false;__jeu('souffle').charge(1);partie.h.body.reset(6680,960)});
  await g.p.waitForTimeout(700);
  const pret=await g.p.evaluate(()=>({txt:document.getElementById('libere').innerText,touche:document.getElementById('touche2').textContent,nuit:partie.tnb[0].v}));
  if(!/un appui/i.test(pret.txt+' '+pret.touche)) echec('mer : l’appui unique n’est pas indiqué '+JSON.stringify(pret));
  if(/maintien|maintenir/i.test(pret.txt+' '+pret.touche)) echec('mer : le texte parle de maintien alors qu’un appui suffit');
  await g.p.keyboard.press('KeyV');
  let dissipe=0;
  for(let i=0;i<30;i++){await g.p.waitForTimeout(200);if(!(await g.p.evaluate(()=>partie.tnb[0].v))){dissipe=1;break}}
  if(!dissipe) echec('mer : un appui sur V n’a pas dissipé les ténèbres');
  await g.p.screenshot({path:'/opt/cursor/artifacts/essai-261-mer.png'});
  console.log('mer',JSON.stringify({max:Math.round(max),fin,pret,dissipe}));
  if(g.err.length) echec(g.err.join(' | '));
  await g.ferme();
})().catch(e=>{console.log('ECHEC',e.message);process.exit(1)});
