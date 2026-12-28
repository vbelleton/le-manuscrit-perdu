# tickets 18 et 21 (musique) : l'essentiel était déjà là, vérifié sur main 2.20.1.
# 21 : ed138 coupe déjà la musique à l'ouverture de Pause (pause_=1, arrete()), le gardien
# d'ed130 ne la relance pas tant que pause_ tient, et fermer() la reprend à la sortie.
# Reste un trou : régler le volume dans Pause relançait la musique et effaçait pause_,
# donc elle continuait ensuite pendant toute la pause. Ici l'aperçu dure 2,5 s puis le
# gardien recoupe ; pause_ n'est plus effacé par le curseur.
# 18 : ed130 a déjà le gardien (relance si rien ne retient, réveil du contexte audio).
# Reste un trou : si l'intervalle de 50 ms est étranglé (onglet en arrière-plan, iPhone)
# ou si avance() lève une erreur, musique.on reste vrai mais plus rien n'est programmé
# d'avance, et le gardien ne voyait rien. Ici avance() est protégée, le gardien détecte
# le séquenceur « affamé » (t en retard sur le contexte) et resynchronise.
# Instrumentation demandée au ticket 18 : journal circulaire de 120 entrées, une par
# transition (joue, arrete, piste, pause ouverte/fermée, aperçu, recoupe, relance du
# gardien, affamé, erreur, changement d'état du contexte, onglet caché/visible), avec
# piste, lieu, scène, pas, temps du contexte, avance programmée, paused, ended (plus
# rien de programmé devant le temps du contexte : il n'y a pas de fichier audio, la
# musique est un séquenceur WebAudio), état du contexte, muet, onglet caché, panneau.
# Lecture : __musiqueJournal() dans la console ; les 40 dernières entrées sont aussi
# gardées dans localStorage.musiqueJournalDernier à l'ouverture de Pause et sur anomalie.
# Console en direct seulement si localStorage.musiqueJournalConsole est posé.
r("style:'auto',pause_:0,joue(){if(this.on||muet||this.pause_)return;",
"""style:'auto',pause_:0,journal:[],note_(q){try{const a=typeof ac!=='undefined'?ac:null,e={q,quand:new Date().toISOString(),piste:this.piste||null,lieu:this.lieu,scene:window.partie?.scene?.key||null,pas:this.pas,temps:a?+a.currentTime.toFixed(2):null,avance:a&&this.t?+(this.t-a.currentTime).toFixed(2):null,paused:!!this.pause_||!this.on,ended:!!(a&&this.t&&this.t<=a.currentTime),ctx:a?a.state:null,muet:!!muet,cache:document.hidden,pan:!$('pan').hidden,vol:this.vol};this.journal.push(e);if(this.journal.length>120)this.journal.splice(0,this.journal.length-120);window.__musiqueJournal=()=>this.journal;try{if(localStorage.musiqueJournalConsole)console.debug('[musique]',e)}catch{}if(q==='pause-ouverte'||q==='gardien-affame'||q.startsWith('avance-erreur')||q.startsWith('joue-erreur'))try{localStorage.musiqueJournalDernier=JSON.stringify(this.journal.slice(-40))}catch{}if(a&&!this.ctx_){this.ctx_=1;a.addEventListener?.('statechange',()=>this.note_('contexte'));document.addEventListener('visibilitychange',()=>this.note_(document.hidden?'onglet-cache':'onglet-visible'))}}catch{}},
 joue(){if(this.on||muet||this.pause_)return;this.note_('joue');""")
r("this.on=setInterval(()=>this.avance(),50);this.t=Math.max(this.t||0,ac.currentTime+.08);this.sourdine($('pan').hidden?0:1)}catch{}}",
"this.on=setInterval(()=>{try{this.avance()}catch(e){this.note_('avance-erreur:'+(e?.message||e));this.arrete()}},50);this.t=Math.max(this.t||0,ac.currentTime+.08);this.sourdine($('pan').hidden?0:1)}catch(e){this.note_('joue-erreur:'+(e?.message||e))}}")
r(" arrete(){clearInterval(this.on);this.on=0;",
" arrete(){if(this.on)this.note_('arrete');clearInterval(this.on);this.on=0;")
r("if(k!==this.piste){this.piste=k;this.pas=pi==='electro'&&this.style==='auto'?0:64}",
"if(k!==this.piste){this.piste=k;this.pas=pi==='electro'&&this.style==='auto'?0:64;this.note_('piste')}")
# le gardien : recoupe après l'aperçu volume en pause, resynchronise un séquenceur affamé, journalise ses relances
r("setInterval(()=>{if(muet||document.hidden||!musique.v)return;reveille();if($('pan').hidden)instru.lit_=0;if(instru.on||instru.lit_)return;if($('pan').hidden&&!fermant)musique.pause_=0;if(musique.pause_)return;if(!musique.on){if(!$('titre').hidden)musique.lieu='ville';musique.joue()}",
"setInterval(()=>{if(muet||document.hidden||!musique.v)return;reveille();if(musique.pause_&&musique.on&&Date.now()>(musique.apercu_||0)){musique.note_('pause-recoupe');musique.arrete()}if($('pan').hidden)instru.lit_=0;if(instru.on||instru.lit_)return;if($('pan').hidden&&!fermant)musique.pause_=0;if(musique.pause_)return;if(musique.on&&ac&&musique.t<ac.currentTime-.25){musique.note_('gardien-affame');try{musique.avance()}catch(e){musique.note_('avance-erreur:'+(e?.message||e));musique.arrete()}}if(!musique.on){musique.note_('gardien-relance');if(!$('titre').hidden)musique.lieu='ville';musique.joue()}")
# 21 : aperçu volume dans Pause, sans effacer pause_ (le gardien recoupe après 2,5 s)
r("i.oninput=()=>{if(o===musique&&musique.pause_){musique.pause_=0;musique.joue()}o.vol=i.value/100;",
"i.oninput=()=>{if(o===musique&&musique.pause_){musique.apercu_=Date.now()+2500;musique.pause_=0;musique.joue();musique.pause_=1;musique.note_('pause-apercu-volume')}o.vol=i.value/100;")
r("musique.pause_=1;musique.arrete();c.append(commandes_.table());",
"musique.pause_=1;musique.arrete();musique.note_('pause-ouverte');c.append(commandes_.table());")
r("try{suite?.()}finally{if(p.hidden&&musique.pause_){musique.pause_=0;if(!instru.on&&!instru.lit_)musique.joue()}ligne.suit()}",
"try{suite?.()}finally{if(p.hidden&&musique.pause_){musique.pause_=0;musique.note_('pause-fermee');if(!instru.on&&!instru.lit_)musique.joue()}ligne.suit()}")
