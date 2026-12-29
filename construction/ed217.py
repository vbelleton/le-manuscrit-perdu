# écran éteint puis rallumé : le téléphone interrompt le son, parfois pour de bon. On le réveille au retour, puis au premier toucher ;
# s'il reste figé, on refait la sortie audio. Pendant le jeu, l'écran ne s'éteint plus tout seul.
def r(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:100])
    s=s.replace(a,b)
r("{const reveille=()=>{if(ac&&!muet&&ac.state!=='running'&&ac.state!=='closed')ac.resume().catch(()=>{})};for(const n of['pointerup','touchend','keydown'])addEventListener(n,reveille,true);\n",
"""const sortie_={t:-1,fige:0,essai:0,
 // l'horloge du son avance-t-elle ? certains téléphones disent « en marche » alors que tout est figé
 regarde(){if(!ac||muet||document.hidden){this.fige=0;this.t=-1;return}if(ac.currentTime===this.t)this.fige++;else{this.fige=0;this.essai=0}this.t=ac.currentTime;if(this.fige&&this.fige%3===0&&ac.state==='running'){const a=ac;a.suspend().then(()=>a.resume()).catch(()=>{})}},
 // appelé dans un geste du joueur : d'abord un simple réveil, puis une sortie toute neuve
 geste(){if(!ac||muet||ac.currentTime!==this.t||this.fige<2)return;const n=performance.now();if(!this.essai){this.essai=n;return}if(n-this.essai<900)return;this.essai=0;this.fige=0;this.refait()},
 refait(){musique.note_('sortie-refaite');voix.attend();const vieux=ac;musique.arrete();try{ac=new (window.AudioContext||webkitAudioContext)();ac.resume().catch(()=>{})}catch{ac=vieux;return}try{vieux.close().catch(()=>{})}catch{}
  this.t=-1;musique.v=musique.f=musique.eg=musique.o=musique.ve=null;musique.kg=musique.x=undefined;musique.t=0;musique.ctx_=0;instru.g=instru.o=null;nature.s=null;nature.on=[];nature.k='';if($('titre').hidden&&$('pan').hidden)musique.joue();voix.tourne()}};
{const reveille=()=>{if(ac&&!muet&&ac.state!=='running'&&ac.state!=='closed')ac.resume().catch(()=>{})};for(const n of['pointerup','touchend','keydown'])addEventListener(n,()=>{reveille();sortie_.geste()},true);
 setInterval(()=>sortie_.regarde(),500);
 let garde=null;const eveille=async()=>{if(document.hidden||garde||!navigator.wakeLock||!$('titre').hidden)return;try{garde=await navigator.wakeLock.request('screen');garde.addEventListener('release',()=>{garde=null})}catch{garde=null}};addEventListener('pointerup',eveille,true);addEventListener('keyup',eveille,true);document.addEventListener('visibilitychange',eveille);
""")
