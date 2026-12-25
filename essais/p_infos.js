// les infos s'enchaînent ; récompense du premier coup
require('./pilote')('desert',0,async g=>{const {p}=g;g.js=c=>p.evaluate(c=>window.__jeu?__jeu(c):eval(c),c);
 await g.js(`partie.registry.set('direct',1);partie.scene.start('jerusalem');for(let i=0;i<4;i++){jeu.headlessStep(performance.now(),16)}0`);await g.dodo(300);
 await g.js(`ligne.vide();window.jo=[];new MutationObserver(()=>{const d=$('dit');jo.push([performance.now()|0,d.classList.contains('off')?'-':d.textContent])}).observe($('dit'),{attributes:true,childList:true,characterData:true,subtree:true});muet=true;0`);
 await g.js(`dit('Premier message',1500);dit('Deuxième message',1500);partie.parole(0,'Bulle au milieu',0,1500);partie.time.update;pas({});pas({});0`);
 await g.dodo(500);await g.js(`bravo('Bravo !');0`);console.log('bravo au-dessus',await g.js(`[$('bravo').style.bottom,$('dit').getBoundingClientRect().top]`));await g.js(`dit('Troisième message',1500)`);
 await g.dodo(700);await g.js(`partie.stop();panneau(c=>{c.append(el('p','fenêtre'))});0`);await g.dodo(1200);console.log('fenêtre ouverte',await g.js(`[ligne.vu,ligne.q.map(e=>e.t)]`));await g.js(`fermer(()=>partie.va());0`);
 for(let i=0;i<9;i++){await g.dodo(1100);await g.js(`jo.push([performance.now()|0,partie.texte.visible?'BULLE '+partie.texte.text:'.'])`)}
 const j=await g.js('jo');let d='';for(const[t,x]of j)if(x!==d){d=x;console.log(((t-j[0][0])/1000).toFixed(1),x)}
 console.log('tresor',await g.js(`tresor.n`));console.log(await g.js(`(()=>{const a=tresor.n,q=[jeuPts.n,jeuPts.pc,jeuPts.ep];partie.epreuve(0,partie.h.x,partie.h.y-90);partie.epreuve(1,0,0);return JSON.stringify([a,tresor.n,q,[jeuPts.n,jeuPts.pc,jeuPts.ep]])})()`));
 await g.js(`partie.stop();trous(V.berger,'L’Éternel est mon [berger]',['roi'],[],()=>partie.va());0`);await g.dodo(300);await g.js(`[...document.querySelectorAll('#carte .choix button')].find(b=>b.textContent==='berger').click()`);await g.dodo(900);console.log(await g.js(`$('carte').innerText.slice(0,90)+' | '+tresor.n+' '+jeuPts.pc`))});
