// une étoile déjà gagnée une autre fois, mais pas dans cette partie, doit être proposée aussi
(async()=>{let ko=0;for(const n of (process.argv[2]||'desert,mer,bethesda').split(',')){const{b,p}=await require('./tete.js')(900,500,n);const J=c=>p.evaluate(c=>__jeu(c),c);
await J("partie.et.forEach((e,i)=>{tresor.uniques.add(partie.scene.key+i);if(i)e.pris=1});jeuPts.n=90;partie.stop();partie.confirme_(()=>{},()=>partie.va());0");await p.waitForTimeout(1500);
const t=await p.evaluate(()=>document.querySelector('#montre168')?.textContent||'rien');console.log(n,t);if(!/50 points/.test(t))ko=1;await b.close()}
console.log(ko?'ECHEC':'OK');process.exit(ko)})()
