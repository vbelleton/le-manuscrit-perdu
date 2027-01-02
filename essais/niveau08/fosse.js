// Niveau 8, la fosse : lions au sol, rochers hauts, passage sans se poser sur un lion.
const {ouvre,echec}=require('../aide-dist');
(async()=>{
  const g=await ouvre('fosse',{w:1100,h:680}),p=g.p;
  await p.evaluate(()=>{
    setInterval(()=>{const b=[...document.querySelectorAll('#pan button')].find(x=>/Plus tard/.test(x.textContent));if(!document.getElementById('pan').hidden){if(b)b.click();else try{fermer(()=>partie.va())}catch(e){}}},200);
    partie.tombe_=1;partie.invu=1e12;partie.busy=false;
    for(const o of partie.tnb||[]){o.v=0;o.m=1}
    partie.h.body.reset(3000,960);
  });
  await p.waitForTimeout(400);
  const debut=await p.evaluate(()=>({
    lions:partie.lions.map(o=>({a:o.a,b:o.b,dodo:o.dodo,sol:o.sol,x:o.x|0})),
    rochers:partie.sols.filter(z=>z[0]===3900||z[0]===5000),
  }));
  if(debut.lions.length!==5||debut.lions.some(o=>o.sol!==1000)) echec('fosse : les lions ne sont pas au sol '+JSON.stringify(debut.lions));
  if(!debut.rochers.some(z=>z[0]===3900&&z[1]===660&&z[3]===340)||!debut.rochers.some(z=>z[0]===5000&&z[1]===650&&z[3]===350))
    echec('fosse : les rochers n’ont pas leur hauteur d’origine '+JSON.stringify(debut.rochers));
  await p.screenshot({path:'/opt/cursor/artifacts/fosse_277_sol_depart.png'});

  // le message de l'appui vivant se dit devant le premier rocher
  await p.evaluate(()=>{partie.h.body.reset(3840,960);partie.busy=false});
  await p.waitForTimeout(500);
  const dit=await p.evaluate(()=>document.getElementById('dit')?.textContent||'');
  if(!/appui/.test(dit)) {
    // le message peut déjà avoir été dit : on vérifie alors qu'il est bien dans le jeu
    const present=await p.evaluate(()=>document.documentElement.innerHTML.includes('appui… vivant'));
    if(!present) echec('fosse : le message de l’appui vivant a disparu '+JSON.stringify(dit));
  }

  // sauter par-dessus chaque lion, sans se poser dessus
  await p.evaluate(()=>{
    const s=partie,T=__jeu('T');let js=0;window.poseLion=0;
    s.events.on('update',()=>{
      const h=s.h,b=h.body;
      if(s.lions.some(o=>Math.abs(o.x-h.x)<50&&Math.abs(b.bottom-o.body.top)<12&&Math.abs(b.velocity.y)<40&&!(b.blocked.down||b.touching.down))) window.poseLion=1;
      const d=s.lions.filter(l=>!l.e).map(l=>l.x-h.x).filter(d=>d>-20).sort((a,c)=>a-c)[0];
      if(js&&performance.now()-js>420){T.s=0;js=0}
      if(!js&&!s.busy&&(b.blocked.down||b.touching.down)&&d<165){T.s=1;T.sj=1;js=performance.now()}
    });
  });
  const traverse=async(depart,but)=>{
    await p.evaluate(x=>{partie.invu=1e12;partie.busy=false;partie.h.body.reset(x,960)},depart);
    await p.keyboard.down('ArrowRight');
    const t=Date.now();
    let x=depart;
    while(Date.now()-t<20000&&(x=await p.evaluate(()=>partie.h.x))<but) await p.waitForTimeout(80);
    await p.keyboard.up('ArrowRight');
    const pose=await p.evaluate(()=>window.poseLion);
    if(pose) echec('fosse : le héros s’est posé sur un lion');
    if(x<but-20) echec('fosse : le passage sans se poser n’avance pas '+JSON.stringify({depart,but,x}));
    return x|0;
  };
  const passages=[];
  for(const [a,b] of [[3320,3860],[4120,4960],[5240,5680],[5680,6060]]) passages.push(await traverse(a,b));

  // l'appui vivant mène encore au rocher
  const grimpe=async(i,roc,haut)=>{
    await p.evaluate(i=>{
      partie.invu=1e12;partie.busy=false;
      const o=partie.lions[i];
      o.e=2;o.x=o.dodo;o.body.reset(o.dodo,o.sol-36);o.body.setSize(100,40).setOffset(-2,34);o.body.setVelocityX(0);
      partie.h.body.reset(o.dodo,880);partie.h.body.setVelocityY(220);
    },i);
    let phase=0;const t0=Date.now();
    while(Date.now()-t0<3600){
      await new Promise(r=>setTimeout(r,40));
      const s=await p.evaluate(({roc,haut,phase})=>{
        const b=partie.h.body;
        if(phase===0&&b.velocity.y<-180){b.setVelocityX(250);phase=1}
        if(phase===1&&b.velocity.y>=-40&&b.bottom<880){b.setVelocityY(-700);b.setVelocityX(270);phase=2}
        return {phase,x:partie.h.x|0,bottom:b.bottom|0,ok:partie.h.x>roc+8&&b.bottom<haut+48&&(b.blocked.down||b.touching.down||partie.accro)};
      },{roc,haut,phase});
      phase=s.phase;
      if(s.ok) return s;
    }
    return p.evaluate(()=>({x:partie.h.x|0,bottom:partie.h.body.bottom|0,ok:false}));
  };
  const grimpeSur=async(i,roc,haut,msg)=>{
    let dernier=null;
    for(let n=0;n<3;n++){dernier=await grimpe(i,roc,haut);if(dernier.ok) return dernier}
    echec(msg+' '+JSON.stringify(dernier));
  };
  const haut1=await grimpeSur(0,3900,660,'fosse : l’appui du premier lion ne mène plus au rocher');
  const haut2=await grimpeSur(2,5000,650,'fosse : l’appui du lion ne mène plus au second rocher');

  await p.evaluate(()=>{
    for(const o of partie.lions){o.e=0;o.body.setSize(88,58);o.body.reset((o.a+o.b)/2,o.sol-36)}
    partie.h.body.reset(3840,960);partie.busy=false;partie.invu=1e12;
  });
  await p.waitForTimeout(500);
  await p.screenshot({path:'/opt/cursor/artifacts/fosse_277_rocher_apres.png'});
  const fin=await p.evaluate(()=>({x:partie.h.x|0,lions:partie.lions.map(o=>({x:o.x|0,sol:o.sol}))}));
  console.log('fosse',JSON.stringify({debut,passages,haut1,haut2,fin,dit}));
  if(g.err.length) echec(g.err.join(' | '));
  await g.ferme();
})().catch(e=>{console.log('ECHEC',e.message);process.exit(1)});
