// Niveau 8, la fosse : les lions sont au sol, à leur place, et laissent toujours de quoi passer.
// On traverse en sautant par-dessus chacun, puis on vérifie où ils s'endorment.
const {ouvre,echec}=require('../aide-dist');
const OBST=[[3900,4090],[5000,5220],[6200,6400]],LIBRE=150,CORPS=50;
(async()=>{
  const g=await ouvre('fosse',{w:1100,h:680}),p=g.p;
  await p.evaluate(()=>{
    setInterval(()=>{const b=[...document.querySelectorAll('#pan button')].find(x=>/Plus tard/.test(x.textContent));if(!document.getElementById('pan').hidden){if(b)b.click();else try{fermer(()=>partie.va())}catch(e){}}},200);
    partie.tombe_=1;partie.coeur=3;for(const o of partie.tnb||[]){o.v=0;o.m=1}partie.h.body.reset(3000,960);
  });
  const lions=await p.evaluate(()=>partie.lions.map(o=>({a:o.a,b:o.b,dodo:o.dodo,sol:o.sol})));
  if(lions.length!==5||lions.some(o=>o.sol!==1000)) echec('fosse : les lions ne sont plus au sol '+JSON.stringify(lions));
  for(const o of lions)for(const x of[o.a,o.b,o.dodo])for(const[g0,d0]of OBST){
    const vide=x<g0?g0-x-CORPS:x-CORPS-d0;
    if(vide<LIBRE) echec('fosse : un lion s’arrête trop près '+JSON.stringify({o,x,vide}));
  }
  // le saut est décidé dans le jeu, à chaque image : le rendu logiciel est trop lent pour le décider d'ici
  await p.evaluate(()=>{
    const s=partie,T=__jeu('T');let js=0,c=s.coeur=99;window.morsures=0;
    s.events.on('update',t=>{
      const h=s.h;if(s.coeur<c){morsures++;c=s.coeur}
      const d=s.lions.map(l=>l.x-h.x).filter(d=>d>-20).sort((a,b)=>a-b)[0];
      if(js&&t-js>420){T.s=0;js=0}
      if(!js&&!s.busy&&h.body.blocked.down&&(d<165||(h.x>3800&&h.x<3900)||(h.x>4900&&h.x<5000))){T.s=1;T.sj=1;js=t}
    });
  });
  await p.keyboard.down('ArrowRight');
  let x=0;const t=Date.now();
  while(Date.now()-t<45000&&(x=await p.evaluate(()=>partie.h.x))<6080)await p.waitForTimeout(100);
  const duree=(Date.now()-t)/1000|0,morsures=await p.evaluate(()=>morsures);
  await p.keyboard.up('ArrowRight');
  if(x<6080) echec('fosse : on n’atteint pas le bout '+x);
  // chaque lion calmé s'endort à sa place, loin des rochers
  await p.evaluate(()=>{partie.invu=1e12;partie.h.body.reset(3800,960);partie.lions.forEach(o=>partie.calme_(o))});
  await p.waitForFunction(()=>partie.lions.every(o=>o.e===2),null,{timeout:20000});
  const fin=await p.evaluate(()=>partie.lions.map(o=>o.x|0));
  await p.waitForTimeout(600);await p.screenshot({path:'/opt/cursor/artifacts/fosse-277-apres.png'});
  console.log('fosse',JSON.stringify({morsures,duree,fin}));
  if(g.err.length) echec(g.err.join(' | '));
  await g.ferme();
})().catch(e=>{console.log('ECHEC',e.message);process.exit(1)});
