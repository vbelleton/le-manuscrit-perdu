# ticket 55 : la leçon du début revient à chaque nouvelle partie, apprend aussi les étoiles et la parole, et peut se rejouer depuis la pause
r("const E=[[0,'courir'","const ETAPES=[{t:()=>['★'],n:'ramasser une étoile',v:()=>jeuPts.et>0},{t:m=>m==='d'?['Parler']:m==='m'?[].concat(manette.nomme('e')):['V'],n:'parler à un camarade, là où tu vois une bulle',v:s=>(s.classe||[]).some(e=>e.dit_!==undefined)}];const E=[[0,'courir'")
r("[2,'se baisser',s=>s.bas,'z']];","[2,'se baisser',s=>s.bas,'z'],...ETAPES.map(o=>[o.t,o.n,o.v,''])];")
r("touche_c(...commandes_.liste()[e[0]][1])","touche_c(...(typeof e[0]==='function'?e[0](m):commandes_.liste()[e[0]][1]))")
r("fait=0;if(++n>=E.length)fin()","fait=0;if(++n>=E.length){fin();dit('Tu sais l’essentiel. Le reste, tu vas le découvrir.',4200)}")
r("musique.pause_=1;musique.arrete();c.append(commandes_.table());","musique.pause_=1;musique.arrete();c.append(commandes_.table());if(partie.scene.key==='jerusalem'){const b=el('button','Revoir les commandes en jouant','relire');b.type='button';b.onclick=()=>fermer(()=>{commandes_.apprend();partie.va()});c.append(b)}")
r("const commencer=()=>{musique.joue();","const commencer=()=>{commandes_.apprend();musique.joue();")
