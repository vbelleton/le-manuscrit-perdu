// mode test (#137) : absent en partie normale, événements justes en mode test. node essais/t_137.js
process.env.JTEST=1;require('./pilote')('jerusalem',0,async g=>{const p=g.p;console.log('absent sans mode test',await g.js('window.__journalTest===undefined'));
await p.evaluate(()=>{localStorage.testPoum='1'});await p.addInitScript(()=>{window.morts=0});await p.reload();await p.waitForFunction('window.partie');await p.waitForFunction('window.__journalTest');await p.waitForTimeout(300);await p.click('#suite');await p.waitForTimeout(1500);
await p.evaluate(()=>__jeu("voix.lit(['Coucou !'],{qui:1});0"));await p.waitForTimeout(3500);await p.evaluate(()=>__jeu("dit('x');voix.lit([ [...Object.keys(CLIPS)].map(k=>k.split('|').pop()).find(k=>k.length>60) ]);0"));await p.waitForTimeout(900);await p.evaluate(()=>__jeu("voix.coupe();0"));await p.waitForTimeout(300);
await p.evaluate(()=>{const s=partie,e=s.et.find(e=>!e.pris);s.h.body.reset(e.x,e.y)});await p.waitForTimeout(900);
await p.evaluate(()=>{const g=partie.children.list.find(o=>o.g&&o.m)?.g;if(g){g.brise=1;partie.children.list.find(o=>o.g===g).fait=1}const r=document.getElementById('parle');r.hidden=false});await p.waitForTimeout(500);
console.log(await p.evaluate(()=>__journalTest.texte()));console.log('json',await p.evaluate(()=>JSON.parse(__journalTest.json()).debut))});
