# ticket 320 : la musique d'accueil part dès l'arrivée si le navigateur l'autorise, sinon au tout premier geste.
# Un son coupé par le joueur le reste à la visite suivante.
def r(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:120])
    s=s.replace(a,b)
r("let ac,muet=false;","let ac,muet=(()=>{try{return localStorage.muet==='1'}catch{return false}})();")
r("addEventListener('pointerup',va);addEventListener('keydown',va)}",
"""for(const n of['pointerdown','mousedown','pointerup','touchend','click','keydown'])addEventListener(n,va,true);
 // essai sans geste : une sortie de son à part, adoptée seulement si le navigateur la laisse marcher
 let sonde=null;const finit=()=>{const a=sonde;sonde=null;if(a){a.onstatechange=null;if(a!==ac)a.close().catch(()=>{})}},
  adopte=()=>{const a=sonde;if(!a||a.state!=='running')return;if(ac||muet||cachee()||$('titre').hidden)return finit();ac=a;finit();va({})},
  essaie=()=>{if(ac||sonde||muet||cachee()||$('titre').hidden)return;try{sonde=new (window.AudioContext||webkitAudioContext)();sonde.onstatechange=adopte;adopte();sonde?.resume?.().then(adopte).catch(()=>{});setTimeout(finit,2500)}catch{finit()}};
 for(const n of['pointerdown','touchend','keydown'])addEventListener(n,finit,true);
 document.addEventListener('visibilitychange',essaie);essaie();$('son').setAttribute('aria-pressed',!muet)}""")
r("$('son').onclick=()=>{muet=!muet;$('son').setAttribute('aria-pressed',!muet);if(muet){musique.arrete();voix.coupe()}else if($('titre').hidden)musique.joue();",
  "$('son').onclick=()=>{muet=!muet;try{muet?localStorage.muet=1:localStorage.removeItem('muet')}catch{}$('son').setAttribute('aria-pressed',!muet);if(muet){musique.arrete();voix.coupe()}else{if(!$('titre').hidden)musique.lieu='ville';musique.joue()}")
