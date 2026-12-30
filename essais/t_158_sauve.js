// une sauvegarde d’avant l’étape 1 garde étoiles, lieu et psaumes déjà rencontrés
const {ouvre,niveau}=require('./t_158_aide');
(async()=>{
 const {b,p}=await ouvre();
 await p.evaluate(()=>{localStorage.etoiles='42';localStorage.heros='ruth';localStorage.psaumes='[23,84]';localStorage.instruments='[0]';localStorage.lieuxvus=JSON.stringify(['jerusalem','desert']);localStorage.manuscrit1=JSON.stringify({sc:'desert',r:1,p:{lumiere:1},f:[],e:[0,2],n:120,et:4})});
 await p.reload();await p.waitForSelector('#jouer:enabled');await p.waitForFunction('partie.m');
 await p.click('#jouer');await niveau(p,'jerusalem');
 const avant=await p.evaluate(()=>__jeu("JSON.stringify({e:tresor.n,q:tresor.qui,ps:[...psautier.vus].sort((a,b)=>a-b),ins:instru.vus,rl:[...rouleaux.vus],sc:partie.scene.key})"));
 console.log('avant',avant);
 const o=JSON.parse(avant);
 if(o.e!==42||o.q!=='ruth'||o.ps.join()!=='23,84'||!o.ins.includes(0))throw new Error('progression perdue : '+avant);
 await p.evaluate(()=>__jeu('rouleaux.gagne(23);0'));
 await p.reload();await p.waitForSelector('#jouer:enabled');await p.waitForFunction('partie.m');
 const apres=await p.evaluate(()=>__jeu("JSON.stringify({e:tresor.n,q:tresor.qui,ps:[...psautier.vus].sort((a,b)=>a-b),rl:[...rouleaux.vus],garde:localStorage.rouleaux,etoiles:localStorage.etoiles})"));
 console.log('apres',apres);
 const a=JSON.parse(apres);
 if(a.e!==42||a.q!=='ruth'||a.ps.join()!=='23,84'||!a.rl.includes(23)||!JSON.parse(a.garde).includes(23))throw new Error('progression ou rouleau perdu après rechargement');
 await b.close();
 console.log('OK sauvegarde');
})().catch(e=>{console.log('ECHEC',e.message);process.exit(1)});
