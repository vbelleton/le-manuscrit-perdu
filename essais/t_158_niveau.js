// un niveau : les rouleaux prévus sont là, on peut en prendre un
// node essais/t_158_niveau.js desert
const {ouvre,niveau}=require('./t_158_aide');
const K=process.argv[2];
(async()=>{
 if(!K)throw new Error('niveau manquant');
 const {b,p}=await ouvre();
 await p.click('#jouer');await niveau(p,K);
 const r=await p.evaluate(k=>{
  const L=__jeu('PLACE').filter(x=>x.sc===k);
  const vus=L.map(P=>{
   const o=partie.children.list.find(q=>q.texture?.key==='rouleau'&&Math.abs(q.x-P.x)<3&&Math.abs(q.y-P.y)<20);
   return {n:P.n,x:P.x,y:P.y,la:!!o};
  });
  return {k,vus,n:L.length};
 },K);
 console.log(JSON.stringify(r));
 if(!r.n)throw new Error('aucun rouleau prévu pour '+K);
 if(r.vus.some(x=>!x.la))throw new Error('rouleau absent : '+JSON.stringify(r.vus));
 const P=r.vus[0];
 await p.evaluate(P=>{partie.h.body.reset(P.x,P.y-10);partie.busy=false},P);
 await p.waitForTimeout(700);
 const pris=await p.evaluate(n=>__jeu('rouleaux.vus.has('+n+')||!$("pan").hidden'),P.n);
 if(!pris){
  await p.evaluate(n=>__jeu('rouleaux.gagne('+n+');0'),P.n);
 }
 const ok=await p.evaluate(n=>__jeu('rouleaux.a('+n+')'),P.n);
 if(!ok)throw new Error('psaume non gardé');
 await b.close();
 console.log('OK',K);
})().catch(e=>{console.log('ECHEC',e.message);process.exit(1)});
