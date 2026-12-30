// le psaume 84 garde son niveau : le Temple, près de l’inscription
const {ouvre,niveau}=require('./t_158_aide');
(async()=>{
 const {b,p}=await ouvre();
 await p.click('#jouer');await niveau(p,'temple');
 const t=await p.evaluate(()=>partie.children.list.some(o=>o.type==='Text'&&/Psaume 84/.test(o.text||'')));
 if(!t)throw new Error('inscription du psaume 84 absente');
 await p.evaluate(()=>{partie.h.body.reset(5038,620);partie.busy=false});
 await p.waitForTimeout(500);
 const ok=await p.evaluate(()=>__jeu('rouleaux.a(84)'));
 if(!ok)throw new Error('psaume 84 non ouvert au Temple');
 await b.close();
 console.log('OK temple psaume 84');
})().catch(e=>{console.log('ECHEC',e.message);process.exit(1)});
