// Niveau 8, la fosse : un passage au sol traverse la fosse sans toucher un lion.
// Capture avant : fosse-277-avant.png, prise avant le replacement. Après : fosse-277-apres.png.
const {ouvre,echec}=require('../aide-dist');
(async()=>{
  const g=await ouvre('fosse',{w:1100,h:680});
  const pret=async()=>{
    await g.p.evaluate(()=>{
      partie.tombe_=1;partie.invu=1e12;partie.busy=false;
      if(!document.getElementById('pan').hidden){try{fermer(()=>partie.va())}catch(e){}}
      __jeu('souffle').charge(1);
      partie.h.body.reset(3000,960);
    });
    await g.p.waitForTimeout(250);
  };
  await pret();
  // les ténèbres de la fosse barrent le sol : un appui les chasse, puis le passage se fait à pied
  await g.p.evaluate(()=>{__jeu('souffle').charge(1);partie.h.body.reset(3000,960)});
  await g.p.waitForTimeout(400);
  await g.p.keyboard.press('KeyV');
  for(let i=0;i<70;i++){
    const reste=await g.p.evaluate(()=>(partie.tnb||[]).some(o=>o.v));
    if(!reste) break;
    await g.p.waitForTimeout(150);
  }
  if(await g.p.evaluate(()=>(partie.tnb||[]).some(o=>o.v))) echec('fosse : les ténèbres restent devant le passage');
  await g.p.evaluate(()=>{partie.h.body.reset(3000,960);partie.busy=false});
  await g.p.waitForTimeout(200);
  const debut=await g.p.evaluate(()=>({
    x:partie.h.x|0,
    lions:partie.lions.map(o=>({x:o.x|0,y:o.y|0,sol:o.sol,a:o.a,b:o.b})),
  }));
  if(debut.lions.some(o=>o.sol>=980)) echec('fosse : un lion est encore au sol '+JSON.stringify(debut.lions));
  await g.p.screenshot({path:'/opt/cursor/artifacts/fosse-277-depart.png'});

  await g.p.keyboard.down('ArrowRight');
  let contact=null, max=0;
  for(let i=0;i<280;i++){
    await g.p.evaluate(()=>{
      const b=[...document.querySelectorAll('#pan button')].find(x=>/Plus tard/.test(x.textContent));
      if(b) b.click();
      else if(!document.getElementById('pan').hidden){try{fermer(()=>partie.va())}catch(e){}}
    });
    await g.p.waitForTimeout(80);
    const s=await g.p.evaluate(()=>{
      const h=partie.h,b=h.body;
      const touche=partie.lions.find(o=>Math.abs(o.x-h.x)<62&&Math.abs((o.y||0)-h.y)<70);
      return {x:h.x|0,y:h.y|0,sol:!!(b.blocked.down||b.touching.down),touche:touche?{x:touche.x|0,y:touche.y|0}:null,busy:partie.busy,pan:document.getElementById('pan').hidden};
    });
    if(s.touche){contact=s;break}
    if(s.x>max) max=s.x;
    // ne sauter que devant un rocher, pour ne pas monter sur une plateforme où se tient un lion
    const rocher=s.sol && ((s.x>3820&&s.x<3920)||(s.x>4920&&s.x<5020));
    if(rocher){
      await g.p.keyboard.down('Space');
      await g.p.waitForTimeout(260);
      await g.p.keyboard.up('Space');
    }
    if(s.x>6080) break;
  }
  await g.p.keyboard.up('ArrowRight');
  const fin=await g.p.evaluate(()=>({x:partie.h.x|0,y:partie.h.y|0}));
  await g.p.screenshot({path:'/opt/cursor/artifacts/fosse-277-apres.png'});
  if(contact) echec('fosse : contact avec un lion '+JSON.stringify(contact));
  if(fin.x<6080) echec('fosse : le passage au sol n’atteint pas le bout '+JSON.stringify({fin,max}));
  console.log('fosse',JSON.stringify({debut,fin,max}));
  if(g.err.length) echec(g.err.join(' | '));
  await g.ferme();
})().catch(e=>{console.log('ECHEC',e.message);process.exit(1)});
