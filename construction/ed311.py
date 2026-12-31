# ticket 143 : journal des vibrations.
# Chaque demande de vibration est consignée même si elle n'est pas jouée :
# moment, motif, durée, déclencheur, sortie (manette ou navigateur), et raison
# quand elle est refusée (réglage sur Non, anti-répétition, tactile absent).
# Aucun nouveau réglage, aucun changement du comportement : le journal est en mémoire
# (500 dernières demandes) et lisible avec window.__journalVibrations() ou window.__vibreTexte().
r(" va(k){if(!this.on)return;const t=performance.now();if(t<(this.t||0)&&k!=='alarme')return;const f=this.F[k];this.t=t+350;try{if(manette.active())return manette.secoue(Math.min(420,f.reduce((a,b)=>a+b)),k);if(matchMedia('(pointer:coarse)').matches)navigator.vibrate?.(f)}catch{}},",
r''' journal:[],
 declencheur:{mal:'danger (blessure)',alarme:'danger (alarme)',noir:'danger (ténèbres)',chasse:'danger (chasse)',sceau:'parchemin',juste:'mot juste ou choix',pouvoir:'pouvoir',gain:'gain'},
 va(k,quoi){
  const f=this.F[k]||[],moment=Date.now(),duree=f.reduce((a,b)=>a+b,0),t=performance.now();
  const e={n:(this.total=(this.total||0)+1),temps:moment,quand:new Date(moment).toISOString(),motif:k,declencheur:quoi||this.declencheur[k]||k,duree,effectue:false,raison:null,sortie:null};
  if(!this.on){e.raison='reglage_non';this.journal.push(e);if(this.journal.length>500)this.journal.shift();return}
  if(t<(this.t||0)&&k!=='alarme'){e.raison='anti_repetition';this.journal.push(e);if(this.journal.length>500)this.journal.shift();return}
  this.t=t+350;
  try{
   if(manette.active()){e.sortie='manette';manette.secoue(Math.min(420,duree),k);e.effectue=true}
   else if(matchMedia('(pointer:coarse)').matches){e.sortie='navigateur';if(typeof navigator.vibrate==='function'){const ok=navigator.vibrate(f);e.effectue=ok!==false;if(ok===false)e.raison='refuse_par_navigateur'}else e.raison='pas_de_vibration'}
   else e.raison='pas_tactile'
  }catch(err){e.raison='erreur';e.erreur=String(err?.message||err)}
  this.journal.push(e);if(this.journal.length>500)this.journal.shift();
 },
 texte(){return this.journal.map(e=>e.quand+' | '+e.motif+' | '+e.declencheur+' | '+e.duree+' ms | '+(e.effectue?'oui':('non'+(e.raison?' ('+e.raison+')':'')))+(e.sortie?' | '+e.sortie:'')).join('\n')},''')
r("return d}};\nconst S={oui:","return d}};\nwindow.__journalVibrations=()=>vibre.journal;window.__vibreTexte=()=>vibre.texte();\nconst S={oui:")
r("this.n++;jeuPts.gagne();vibre.va('gain');","this.n++;jeuPts.gagne();vibre.va('gain','étoile');")
r(" soigne(){if(this.coeur<3){this.coeur++;coeurs(this.coeur);vibre.va('gain')}}"," soigne(){if(this.coeur<3){this.coeur++;coeurs(this.coeur);vibre.va('gain','cœur')}}")
