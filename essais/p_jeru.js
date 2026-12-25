// Jérusalem d'un bout à l'autre, au pas de course
require('./pilote')('desert',0,async g=>{const js=g.js;g.js=c=>g.p.evaluate(c=>__jeu(c),c);
await g.js(`partie.registry.set('direct',1);partie.scene.start('jerusalem');0`);await g.p.evaluate(()=>{for(let i=0;i<4;i++){const s=window.partie;jeu.headlessStep(performance.now()+i*16,16)}});await g.dodo(200);
const e=()=>g.js(`JSON.stringify([partie.scene.key,partie.h.x|0,partie.h.y|0,partie.coeur,!!partie.po?.o,partie.lu,!!partie.sait,partie.et?.filter(e=>e.pris).length])`);
console.log('départ',await e());console.log(await g.va(4820,3000),await e());console.log(await g.va(5330,900),await e());console.log(await g.sous(5550),await e());
for(let i=0;i<4;i++){const r=await g.va(7690,3000);console.log(r,await e(),await g.js("document.querySelector('#carte').innerText.slice(0,80)+partie.gel"));if(r.stop!=='pan')break;await g.ferme()}console.log(await g.va(7740,400));await g.attends(260);console.log(await e());console.log(await g.sous(7700),await e());await g.va(7820,500);await g.attends(60);console.log(await e())});
