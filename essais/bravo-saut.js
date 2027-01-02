// Fin de message « Bravo ! » : un clic ou Saut doit aussi faire sauter.
const {ouvre,echec}=require('./aide-dist');
(async()=>{
  const g=await ouvre('desert',{w:1100,h:680});
  await g.p.evaluate(()=>{partie.invu=1e12;partie.h.body.reset(400,960)});
  await g.p.waitForTimeout(500);
  const saute=async()=>{
    // le rendu logiciel avance parfois à quelques images par seconde : on attend le saut, sans le rater
    let vy=0;
    for(let i=0;i<40;i++){await g.p.waitForTimeout(40);vy=await g.p.evaluate(()=>partie.h.body.velocity.y);if(vy<-200)return vy}
    return vy;
  };
  await g.p.mouse.click(770,370);
  const sans=await saute();
  if(!(sans<-200)) echec('clic sans félicitation : pas de saut, vy='+Math.round(sans));
  await g.p.waitForFunction('partie.auSol_&&partie.auSol_()');
  await g.p.evaluate(()=>{bravo.gel=1;bravo('Bravo !')});
  await g.p.waitForTimeout(450);
  await g.p.mouse.click(770,370);
  const clicVy=await saute();
  const clic=await g.p.evaluate(()=>({gel:partie.gel}));
  if(clic.gel) echec('le clic n’a pas fermé la félicitation');
  if(!(clicVy<-200)) echec('clic pendant Bravo : pas de saut, vy='+Math.round(clicVy));
  await g.p.screenshot({path:'/opt/cursor/artifacts/essai-281-clic.png'});

  await g.p.waitForFunction('partie.auSol_&&partie.auSol_()');
  await g.p.evaluate(()=>{bravo.gel=1;bravo('Bravo !')});
  await g.p.waitForTimeout(450);
  await g.p.keyboard.press('Space');
  const toucheVy=await saute();
  const touche=await g.p.evaluate(()=>({gel:partie.gel}));
  if(touche.gel) echec('Saut n’a pas fermé la félicitation');
  if(!(toucheVy<-200)) echec('Saut pendant Bravo : pas de saut, vy='+Math.round(toucheVy));
  console.log('bravo',JSON.stringify({sans:Math.round(sans),clic:{gel:clic.gel,vy:Math.round(clicVy)},touche:{gel:touche.gel,vy:Math.round(toucheVy)}}));
  if(g.err.length) echec(g.err.join(' | '));
  await g.ferme();
})().catch(e=>{console.log('ECHEC',e.message);process.exit(1)});
