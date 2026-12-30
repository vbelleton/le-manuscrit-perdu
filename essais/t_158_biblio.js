// bibliothèque : 150 cases, rouleaux scellés, texte LSG, pages, commandes selon l’appareil
const {ouvre}=require('./t_158_aide');
(async()=>{
 const tel=process.argv[2]==='tel';
 const {b,p}=await ouvre({w:tel?390:900,h:tel?760:560,tel});
 await p.click('#jouer');await p.waitForTimeout(400);
 await p.evaluate(()=>__jeu('rouleaux.ouvre();0'));
 await p.waitForTimeout(400);
 const g=await p.evaluate(()=>{
  const B=[...document.querySelectorAll('#carte .psautier button')];
  return {n:B.length,scelles:B.filter(x=>x.disabled).length,ouverts:B.filter(x=>!x.disabled).length,cmd:document.querySelector('#carte')?.innerText||''};
 });
 console.log('grille',JSON.stringify({n:g.n,scelles:g.scelles,ouverts:g.ouverts}));
 if(g.n!==150)throw new Error('il faut 150 psaumes');
 if(g.ouverts)throw new Error('aucun psaume ne doit être ouvert au départ');
 if(!g.scelles)throw new Error('rouleaux scellés absents');
 const cmdOk=tel?/Touche/.test(g.cmd):/pages/.test(g.cmd);
 if(!cmdOk)throw new Error('commandes absentes : '+g.cmd.slice(-180));
 await p.evaluate(()=>__jeu('fermer(()=>{rouleaux.gagne(23);rouleaux.lit(23,()=>0,0)});0'));
 await p.waitForTimeout(800);
 const t=await p.evaluate(()=>document.querySelector('#carte')?.innerText||'');
 if(!/L’Éternel est mon berger/.test(t))throw new Error('texte LSG du psaume 23 absent');
 if(!/Louis Segond 1910/.test(t))throw new Error('mention LSG absente');
 if(!/Page 1 \//.test(t))throw new Error('pagination absente');
 await p.evaluate(()=>__jeu('fermer(()=>{rouleaux.gagne(78);rouleaux.lit(78,()=>0,0)});0'));
 await p.waitForTimeout(800);
 await p.evaluate(()=>[...document.querySelectorAll('#carte button')].find(b=>b.textContent==='Suivant').click());
 await p.waitForTimeout(800);
 const t2=await p.evaluate(()=>document.querySelector('#carte')?.innerText||'');
 if(!/Page 2 \//.test(t2))throw new Error('page suivante absente');
 await b.close();
 console.log('OK bibliothèque',tel?'téléphone':'clavier');
})().catch(e=>{console.log('ECHEC',e.message);process.exit(1)});
