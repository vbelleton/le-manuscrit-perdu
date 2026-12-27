require('./pilote')('desert',0,async g=>{await g.p.evaluate(()=>__jeu(`partie.registry.set('direct',1);partie.scene.start('jerusalem');0`));await g.p.evaluate(()=>{for(let i=0;i<4;i++)jeu.headlessStep(performance.now()+i*16,16)});await g.dodo(200);
const S=()=>g.js("[partie.h.x|0,partie.h.y|0,...partie.classe.map(e=>e.n+':'+(e.x|0)+','+(e.y|0)+(e.visible?'':'x'))].join(' ')");console.log(await S());
for(const x of [900,1500,2200,2900,3500,4000,4700,5300]){const r=await g.va(x,1500,{});if(r.stop==='pan')await g.ferme();console.log(x,r.stop||'',await S());await g.attends(150);console.log('   +2,5 s',await S())}
await g.sous(5550);for(const x of[5900,6400,7000,7600]){const r=await g.va(x,1500);if(r.stop==='pan')await g.ferme();await g.attends(150);console.log(x,await S())}})
