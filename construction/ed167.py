# ticket 48 : vibrations aux moments utiles, courtes et désactivables dans les réglages
# Un cœur perdu (dégâts) : 60 ms. Un cœur ou une étoile gagné (bonne action) : 20 ms. Rien d'autre ne vibre.
# On observe les compteurs existants (partie.coeur, localStorage.etoiles) sans toucher au cœur du jeu,
# ni aux voix, ni à la 3D. Mobile : navigator.vibrate ; manette : vibrationActuator si présent.
# Changement de niveau : les compteurs repartent sans vibrer. Réglage : bouton « Vibrations : oui/non »
# rangé avec les autres réglages (#plus>.choix, comme le bouton d'installation de ed154).
r("setInterval(()=>{if(ligne.vu&&!ligne.vu.montre)place_dit()},150);",
"""setInterval(()=>{if(ligne.vu&&!ligne.vu.montre)place_dit()},150);
// ticket 48 : vibrations courtes aux moments utiles, désactivables dans les réglages
(()=>{let coeur=null,etoiles=null,scene=null,dernier=0;
 const actif=()=>{try{return localStorage.vibrations!=='0'}catch{return true}};
 const vibre=ms=>{const t=performance.now();if(!actif()||document.hidden||t-dernier<350)return;dernier=t;
  try{navigator.vibrate?.(ms)}catch{}
  try{for(const p of navigator.getGamepads?.()||[])p?.vibrationActuator?.playEffect('dual-rumble',{duration:ms,strongMagnitude:.6,weakMagnitude:.4})?.catch(()=>{})}catch{}};
 setInterval(()=>{try{const sc=window.partie?.scene?.key||null;
  if(sc!==scene){scene=sc;coeur=typeof window.partie?.coeur==='number'?window.partie.coeur:null;etoiles=parseInt(localStorage.etoiles);if(isNaN(etoiles))etoiles=null;return}
  const c=window.partie?.coeur;if(typeof c==='number'){if(coeur!==null&&c<coeur)vibre(60);else if(coeur!==null&&c>coeur)vibre(20);coeur=c}
  const e=parseInt(localStorage.etoiles);if(!isNaN(e)){if(etoiles!==null&&e>etoiles)vibre(20);etoiles=e}}catch{}},250);
 const bouton=()=>{const place=document.querySelector('#plus>.choix');if(!place||document.querySelector('#vibrations'))return;
  const b=document.createElement('button');b.id='vibrations';const maj=()=>b.textContent='Vibrations : '+(actif()?'oui':'non');maj();
  b.onclick=()=>{try{localStorage.vibrations=actif()?'0':'1'}catch{}maj();dernier=0;if(actif())vibre(20)};place.append(b)};
 if(document.readyState==='loading')addEventListener('DOMContentLoaded',bouton);else bouton()})();""")
