# ticket 18 : la musique ne s'arrête plus en route. Un gardien la relance dès que rien ne la retient,
# et chaque morceau joue à un volume comparable (certains passages calmes semblaient muets au téléphone)
r("this.v.connect(this.f).connect(c).connect(ac.destination);this.o=orchestre(ac,this.v)}","this.v.connect(this.f).connect(c).connect(ac.destination);this.eg=ac.createGain();this.eg.connect(this.v);this.o=orchestre(ac,this.eg)}")
r("if(k!==this.piste){this.piste=k;","{const a=LIEUX[this.lieu],F={electro:.85,caravane:1.5,cristal:1.35,epique:1.1,envol:.95,source:1.5,festin:1.75,nuitee:1.75,pature:1.5,marche:1.75,degres:1.65}[pi]||1,g=a.doux?1.6:a.plus?Math.sqrt(F):F;if(g!==this.kg){this.kg=g;this.eg.gain.setTargetAtTime(g,ac.currentTime,.6)}}if(k!==this.piste){this.piste=k;")
r("const stop=()=>{fini=1;clearInterval(on);a?.pause();","this.lit_=1;const stop=()=>{fini=1;this.lit_=0;clearInterval(on);a?.pause();")
r("let remplis=0;","""// le gardien : son coupé, onglet caché, concert ou psaume en cours sont les seules raisons de se taire
{const reveille=()=>{if(ac&&!muet&&ac.state!=='running'&&ac.state!=='closed')ac.resume().catch(()=>{})};for(const n of['pointerup','touchend','keydown'])addEventListener(n,reveille,true);
 setInterval(()=>{if(muet||document.hidden||!musique.v)return;reveille();if($('pan').hidden)instru.lit_=0;if(instru.on||instru.lit_)return;if(!musique.on){if(!$('titre').hidden)musique.lieu='ville';musique.joue()}const x=voix.on?2:$('pan').hidden?0:1;if(musique.x!==x)musique.sourdine(x)},700)}
let remplis=0;""")
