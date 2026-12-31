# ticket 140 : journal audio et voix, vérifiable en mode test
import json,re,glob,os
def r(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:100]);s=s.replace(a,b)
assert 'window.__journalTest' in s
def mot_est(t):
    return bool(t) and re.search(r'(?<![a-zà-ÿ])est(?![a-zà-ÿ])',str(t).lower()) is not None
prises=[]
for f in sorted(glob.glob('/tmp/w/tts/prises/*.json')):
    try:o=json.load(open(f))
    except Exception:continue
    hit=mot_est(o.get('k',''))
    vars_=[]
    for c,v in (o.get('p') or {}).items():
        if isinstance(v,dict) and isinstance(v.get('e'),str):
            if mot_est(v['e']):hit=True
            vars_.append({'c':c,'texte':v['e'],'duree_s':v.get('s')})
    if hit:prises.append({'fichier':'construction/tts/prises/'+os.path.basename(f),'cle':o.get('k',''),'choix':o.get('choix'),'variantes':vars_})
CODE=r'''(()=>{
 const JT=window.__journalTest;
 if(!JT||!JT.actif)return;
 const PRISES_EST=__PRISES_EST__;
 const max=2500,evs=[],alertes=[];
 let seq=0;
 let actifVoix=null,evtProc=null,evtVraie=null,actifAmbiance=null,evtConcert=null;
 const actifsTempo=new Set(),evtAirs=new Set(),audiosActifs=new Set(),ratesVus=new Set();
 let raisonVoix='arret_voix',raisonVraie='piste_arretee',raisonAudio='pause',nomEffet='son',attenteSilence=0;
 const maintenant=()=>{try{return performance.now()}catch(e){return Date.now()}};
 const db=v=>v>0?Math.round(2000*Math.log10(v))/100:null;
 const niv=v=>{v=Number(v);return isFinite(v)&&v>0?v:0};
 const pousser=(type,phase,nom,o={})=>{
  const e={n:++seq,temps:Date.now(),ms:Math.round(maintenant()),type,phase,nom:String(nom==null?'':nom)};
  for(const k of ['id','raison','duree_ms','duree_prevue_ms','restant_ms','retard_ms','frequence','glisse','gain_piste','style','piste','lieu','fichier','qui','texte','detail','boucle','muet_media','lecteur'])if(o[k]!==undefined)e[k]=o[k];
  if(e.niveau!==undefined||o.niveau!==undefined){e.niveau=+niv(o.niveau!==undefined?o.niveau:e.niveau).toFixed(4);e.niveau_db=db(e.niveau)}
  evs.push(e);if(evs.length>max)evs.shift();
  try{JT.ajoute('audio_'+phase,{categorie:type,nom:e.nom,raison:e.raison||null,niveau:e.niveau??null})}catch(err){}
  return e;
 };
 const signaler=(genre,o={})=>{
  const a={n:++seq,temps:Date.now(),ms:Math.round(maintenant()),genre};
  Object.assign(a,o);alertes.push(a);if(alertes.length>400)alertes.shift();
  try{JT.ajoute('audio_alerte',{genre,...o})}catch(err){}
  return a;
 };
 const etatAudio=()=>({
  voix:actifVoix&&!actifVoix.fini?actifVoix.nom:null,
  musique:(evtProc&&!evtProc.fini?evtProc.nom:null)||(evtVraie&&!evtVraie.fini?evtVraie.nom:null),
  ambiance:actifAmbiance&&!actifAmbiance.fini?actifAmbiance.nom:null,
  concert:evtConcert&&!evtConcert.fini?evtConcert.nom:null,
  effets:[...actifsTempo].filter(e=>!e.fini).length,
  airs:[...evtAirs].filter(e=>!e.fini).length,
  audio:[...audiosActifs].filter(e=>!e.fini).length
 });
 const fermer=(e,phase='termine',raison='',o={})=>{
  if(!e||e.fini)return null;
  e.fini=1;
  const dt=Math.max(0,Math.round(maintenant()-e.debut));
  const det={id:e.id,duree_ms:dt,raison:raison||''};
  if(e.niveau!==undefined)det.niveau=e.niveau;
  for(const k of ['duree_prevue_ms','fichier','qui','style','piste','lieu','texte','detail'])if(e[k]!==undefined)det[k]=e[k];
  Object.assign(det,o);
  if(phase==='coupe'&&e.type==='voix'){
   let prevue=e.duree_prevue_ms;
   if(prevue==null&&typeof voix!=='undefined'&&voix.s&&voix.s.buffer&&voix.s.buffer.duration)prevue=Math.round(voix.s.buffer.duration*1000);
   if(prevue){det.duree_prevue_ms=prevue;det.restant_ms=Math.max(0,prevue-dt);if(dt<prevue-250)signaler('voix_coupee_avant_fin',{nom:e.nom,raison,duree_ms:dt,duree_prevue_ms:prevue,restant_ms:Math.max(0,prevue-dt)})}
   else signaler('voix_coupee_avant_fin',{nom:e.nom,raison,duree_ms:dt,duree_prevue_ms:null});
  }
  pousser(e.type,phase,e.nom,det);
  if(e.minuteur)try{clearTimeout(e.minuteur)}catch(err){}
  audiosActifs.delete(e);actifsTempo.delete(e);evtAirs.delete(e);
  if(actifVoix===e)actifVoix=null;if(evtProc===e)evtProc=null;if(evtVraie===e)evtVraie=null;if(actifAmbiance===e)actifAmbiance=null;if(evtConcert===e)evtConcert=null;
  return e;
 };
 const ouvrir=(type,nom,o={},sansAlerte=false)=>{
  const e={id:++seq,type,nom:String(nom==null?'':nom),debut:maintenant(),fini:0};
  for(const k of Object.keys(o))if(o[k]!==undefined)e[k]=o[k];
  if(e.niveau!==undefined)e.niveau=niv(e.niveau);
  if(type==='voix'&&!sansAlerte&&actifVoix&&!actifVoix.fini){const old=actifVoix;signaler('deux_voix_en_meme_temps',{precedente:old.nom,nouvelle:e.nom});fermer(old,'coupe','remplacee_par_une_autre_voix')}
  pousser(type,'commence',e.nom,{id:e.id,...o});
  if(type==='voix')actifVoix=e;
  return e;
 };
 const signalerManquant=(type,nom,o={})=>{pousser(type,'manquant',nom,o);signaler('fichier_audio_manquant',{categorie:type,nom,...o})};
 const signalerErreur=(type,nom,raison,o={})=>{pousser(type,'erreur',nom,{...o,raison});signaler('fichier_audio_illisible',{categorie:type,nom,raison,...o})};
 let attente=0;
 const controleSilence=o=>{
  if(o.masque||o.muet||!o.devrait){attenteSilence=0;return null}
  if(o.actif){attenteSilence=0;return null}
  attenteSilence+=Number(o.pas_ms)||250;
  if(attenteSilence>=(Number(o.seuil_ms)||3500)){const d=attenteSilence;attenteSilence=0;return signaler('silence_anormal',{duree_ms:d,voix_on:!!o.voix_on,musique_on:!!o.musique_on})}
  return null;
 };
 // ---- voix : une seule à la fois, durée connue pour repérer une coupure avant la fin
 if(typeof voix!=='undefined'&&voix){
  const oUn=voix.un_,oAr=voix.arrete_,oTait=voix.tait,oCoupe=voix.coupe,oAtt=voix.attend,oLaisse=voix.laisse_;
  voix.un_=async function(e){
   const t=String(e&&e.t!=null?e.t:''),qui=e&&e.qui;
   const k=typeof cleVoix==='function'?cleVoix(t):t;
   let b=null;try{b=(qui==='heros'&&typeof voixelle_==='function'&&voixelle_()&&CLIPS['heroine|'+k])||CLIPS[qui+'|'+k]||CLIPS[k]}catch(err){}
   if(!b){
    if(this.moteur==='claude'&&this.c){
     const ev=ouvrir('voix',t.slice(0,90),{qui:qui??null,fichier:'synthese:'+this.moteur,niveau:this.vol??0,texte:t});
     try{const r=await oUn.call(this,e);fermer(ev,'termine','synthese_navigateur');return r}catch(err){fermer(ev,'erreur','synthese_erreur');throw err}
    }
    signalerManquant('voix',t.slice(0,90),{qui:qui??null,fichier:'CLIPS '+(qui||'')+'|'+k,texte:t});
    return oUn.call(this,e);
   }
   if(actifVoix&&!actifVoix.fini){fermer(actifVoix,'coupe','arretee_pour_nouvelle_voix');actifVoix=null}
   const ev=ouvrir('voix',t.slice(0,90),{qui:qui??null,fichier:'CLIPS['+k+']',niveau:(this.vol??0)*1.7,texte:t},true);
   actifVoix=ev;this.__demarrage=ev;e.__audioEvt=ev;
   try{
    const r=await oUn.call(this,e);
    if(!ev.fini)fermer(ev,ev.erreur?'erreur':'termine',ev.erreur?'fichier_audio_illisible':'fin_naturelle',ev.erreur?{raison_detail:'decodeAudioData'}:{});
    return r;
   }catch(err){fermer(ev,'erreur','lecture_audio_erreur: '+(err&&err.message||err));throw err}
   finally{if(actifVoix===ev)actifVoix=null;if(this.__demarrage===ev)this.__demarrage=null}
  };
  const couper=raison=>{const e=actifVoix;if(e&&!e.fini){try{if(voix.s&&voix.s.buffer&&voix.s.buffer.duration)e.duree_prevue_ms=Math.round(voix.s.buffer.duration*1000)}catch(err){}fermer(e,'coupe',raison);actifVoix=null}};
  voix.tait=function(){couper(raisonVoix);return oTait.apply(this,arguments)};
  voix.arrete_=function(){if(!(this.__demarrage&&actifVoix===this.__demarrage))couper(raisonVoix==='arret_voix'?'arretee_pour_nouvelle_voix':raisonVoix);return oAr.apply(this,arguments)};
  voix.coupe=function(){const a=raisonVoix;raisonVoix='coupe_demandee';try{return oCoupe.apply(this,arguments)}finally{raisonVoix=a}};
  voix.attend=function(){const a=raisonVoix;raisonVoix='mise_en_attente';try{return oAtt.apply(this,arguments)}finally{raisonVoix=a}};
  voix.laisse_=function(){const a=raisonVoix;raisonVoix='laisse_utile';try{return oLaisse.apply(this,arguments)}finally{raisonVoix=a}};
 }
 // ---- musique : synthèse en direct, vraie piste enregistrée, relais entre les deux
 if(typeof musique!=='undefined'&&musique){
  const oJoue=musique.joue,oAr=musique.arrete,oNote=musique.note_,oAv=musique.avance;
  musique.joue=function(){return oJoue.apply(this,arguments)};
  musique.avance=function(){
   const p=this.pas;
   const r=oAv.apply(this,arguments);
   if(this.on&&!this.vr&&this.pas!==p){
    if(evtVraie&&!evtVraie.fini)fermer(evtVraie,'coupe','piste_vraie_arretee');
    if(!evtProc||evtProc.fini){const f=this.x===2?.5:this.x?.6:1;evtProc=ouvrir('musique','procedurale:'+(this.piste||this.style||'auto'),{style:this.style,piste:this.piste||null,niveau:(typeof NIV==='number'?NIV:0)*2*(this.vol??0)*f,fichier:'procedurale'})}
   }
   return r;
  };
  musique.arrete=function(){
   if(evtProc&&!evtProc.fini)fermer(evtProc,'coupe','arret_musique');
   if(evtVraie&&!evtVraie.fini)fermer(evtVraie,'coupe','arret_musique');
   evtProc=null;evtVraie=null;const a=raisonVraie;raisonVraie='arret_musique';
   try{return oAr.apply(this,arguments)}finally{raisonVraie=a}
  };
  musique.note_=function(q){
   try{if(typeof q==='string'&&q.indexOf('vraie-erreur:')===0)signaler('fichier_audio_manquant_ou_illisible',{categorie:'musique',nom:'vraie_piste',detail:q});else if(typeof q==='string'&&(q.indexOf('joue-erreur:')===0||q.indexOf('avance-erreur:')===0))signaler('erreur_musique',{detail:q})}catch(err){}
   return oNote.apply(this,arguments);
  };
  if(typeof vraie!=='undefined'&&vraie){
   const oMaj=vraie.maj,oStop=vraie.stop;
   vraie.maj=function(){
    const av=this.s&&this.s.q;
    let r;const a=raisonVraie;raisonVraie='changement_de_piste';
    try{r=oMaj.apply(this,arguments)}finally{raisonVraie=a}
    const ap=this.s&&this.s.q;
    if(!av&&ap){
     if(evtProc&&!evtProc.fini){fermer(evtProc,'coupe','relayee_par_piste_vraie');evtProc=null}
     evtVraie=ouvrir('musique','vraie:'+ap.f,{fichier:'musique/'+ap.f+'.mp3',piste:ap.nom,gain_piste:ap.g,niveau:(ap.g||0)*(typeof NIV==='number'?NIV:0)*2*(musique.vol??0)});
    }
    try{if(this.rate)for(const f in this.rate){if(!ratesVus.has(f)){ratesVus.add(f);signaler('fichier_audio_manquant_ou_illisible',{categorie:'musique',nom:'vraie:'+f,fichier:'musique/'+f+'.mp3',raison:'chargement_impossible'})}}}catch(err){}
    return r;
   };
   vraie.stop=function(){
    const s=this.s;const r=oStop.apply(this,arguments);
    if(s&&evtVraie&&!evtVraie.fini)fermer(evtVraie,'coupe',raisonVraie||'piste_arretee');
    return r;
   };
  }
 }
 // ---- ambiance du lieu (vent, eau, oiseaux)
 if(typeof nature!=='undefined'&&nature){
  const oLieu=nature.lieu;
  nature.lieu=function(k){
   const r=oLieu.apply(this,arguments);
   if(actifAmbiance&&!actifAmbiance.fini)fermer(actifAmbiance,'coupe',k?'changement_de_lieu':'fin_ambiance');
   actifAmbiance=null;
   if(k&&this.L&&this.L[k]){
    let fac=1.8;try{if(typeof muet!=='undefined'&&muet||document.hidden)fac=0;else fac=(typeof voix!=='undefined'&&voix.on)?.7:(!$('pan').hidden)?1.5:1.8}catch(err){}
    actifAmbiance=ouvrir('ambiance','lieu:'+k,{lieu:k,niveau:(typeof musique!=='undefined'?musique.vol:0)*fac});
   }
   return r;
  };
 }
 // ---- effets courts : chaque oscillateur, avec sa durée et son niveau
 if(typeof son==='function'){
  const oSon=son;
  son=function(f,d=.18,type='triangle',v=.12,glisse=1,ret=0){
   try{
    if(typeof muet!=='undefined'&&muet){pousser('effet','refuse',nomEffet||'son',{raison:'muet',niveau:v,frequence:+f});return oSon.apply(this,arguments)}
    const nom=(nomEffet&&nomEffet!=='son'?nomEffet+':':'')+'son_'+Math.round(+f)+'Hz_'+type;
    const ev=ouvrir('effet',nom,{niveau:v,frequence:+f,duree_prevue_ms:Math.round(((+d)||0)*1000),retard_ms:Math.round((+ret)||0)*1000,glisse:+glisse});
    actifsTempo.add(ev);const ms=Math.max(0,Math.round((((+ret)||0)+((+d)||0))*1000));
    if(typeof setTimeout==='function')ev.minuteur=setTimeout(()=>{actifsTempo.delete(ev);fermer(ev,'termine','duree_ecoulee')},ms+40);
   }catch(err){}
   return oSon.apply(this,arguments);
  };
 }
 if(typeof S==='object'&&S){for(const k of Object.keys(S)){const f=S[k];if(typeof f==='function')S[k]=function(){const a=nomEffet;nomEffet=k;try{return f.apply(this,arguments)}finally{nomEffet=a}}}}
 // ---- instruments : air, concert et silence
 if(typeof instru!=='undefined'&&instru){
  const oAir=instru.air,oCon=instru.concert,oSil=instru.silence;
  instru.air=function(I){
   const r=oAir.apply(this,arguments);
   try{
    const dur=I&&Array.isArray(I.air)?I.air.reduce((s,q)=>s+(+q[1]||0),0)*.46+.9:null;
    const ev=ouvrir('musique','instrument:'+((I&&I.k)||'?')+' (air)',{fichier:'procedurale',duree_prevue_ms:dur?Math.round(dur*1000):null,niveau:(typeof musique!=='undefined'?musique.vol:0)*.35});
    evtAirs.add(ev);if(dur&&typeof setTimeout==='function')ev.minuteur=setTimeout(()=>{evtAirs.delete(ev);fermer(ev,'termine','fin_air')},Math.round(dur*1000)+80);
   }catch(err){}
   return r;
  };
  instru.concert=function(L){
   if(evtConcert&&!evtConcert.fini)fermer(evtConcert,'coupe','nouveau_concert');
   evtConcert=null;const r=oCon.apply(this,arguments);
   if(this.on)evtConcert=ouvrir('musique','concert:'+((L||[]).join('+')||'instruments'),{fichier:'procedurale',niveau:(typeof musique!=='undefined'?musique.vol:0)*.35});
   return r;
  };
  instru.silence=function(){
   if(evtConcert&&!evtConcert.fini)fermer(evtConcert,'coupe','instrument_silence');
   evtConcert=null;return oSil.apply(this,arguments);
  };
 }
 // ---- fichiers audio lus par une balise Audio (psaumes, versets)
 const AN=window.Audio;
 if(typeof AN==='function'){
  const AT=function(){
   const args=Array.prototype.slice.call(arguments),el=new AN(...args);
   if(!JT.actif)return el;
   let ev=null;
   const source=()=>{try{const u=new URL(el.src,location.href);return u.pathname+u.search}catch(err){return String(el.src||args[0]||'audio')}};
   el.addEventListener('play',()=>{
    if(!JT.actif)return;
    if(ev&&!ev.fini)fermer(ev,'coupe','reprise_lecture');
    ev=ouvrir('audio',String(args[0]||source()).split('/').pop(),{fichier:source(),niveau:el.volume??1,muet_media:!!el.muted,boucle:!!el.loop,lecteur:(typeof lecteur!=='undefined'&&lecteur.a===el)?(lecteur.nom||'psaume'):null});
    audiosActifs.add(ev);
   });
   el.addEventListener('ended',()=>{if(ev&&!ev.fini){fermer(ev,'termine','fin_naturelle');ev=null}});
   el.addEventListener('error',()=>{
    const code=el.error&&el.error.code!=null?el.error.code:null,msg=el.error&&el.error.message||'erreur_media',nom=String(args[0]||source()).split('/').pop();
    if(ev&&!ev.fini){fermer(ev,'erreur','fichier_audio_illisible');ev=null}else{pousser('audio','erreur',nom,{fichier:source(),raison:'fichier_audio_illisible'})}
    signaler('fichier_audio_manquant_ou_illisible',{categorie:'audio',nom,fichier:source(),raison:'erreur_media_'+code+(msg?': '+msg:'')});
   });
   const pauseN=el.pause.bind(el);
   el.pause=function(){if(ev&&!ev.fini&&!el.ended)fermer(ev,'coupe',raisonAudio||'pause');return pauseN()};
   return el;
  };
  AT.prototype=AN.prototype;
  try{window.Audio=AT}catch(err){}
 }
 if(typeof lecteur!=='undefined'&&lecteur){
  const oStop=lecteur.stop,oTour=lecteur.tour;
  lecteur.stop=function(){const a=raisonAudio;raisonAudio='lecteur_arrete';try{return oStop.apply(this,arguments)}finally{raisonAudio=a}};
  lecteur.tour=function(){const a=raisonAudio;raisonAudio='lecteur_pause_priorite';try{return oTour.apply(this,arguments)}finally{raisonAudio=a}};
 }
 // ---- fichiers décodés par Web Audio : un échec est signalé
 try{
  const AC=window.AudioContext||window.webkitAudioContext;
  if(AC&&AC.prototype&&AC.prototype.decodeAudioData&&!AC.prototype.__audioTest140){
   const oDec=AC.prototype.decodeAudioData;
   AC.prototype.decodeAudioData=function(){
    let p;try{p=oDec.apply(this,arguments)}catch(err){if(JT.actif)signaler('fichier_audio_illisible',{categorie:actifVoix?'voix':'audio',nom:actifVoix?actifVoix.nom:null,raison:'decodeAudioData: '+(err&&err.message||err)});throw err}
    if(p&&typeof p.catch==='function')p.catch(err=>{if(!JT.actif)return;if(actifVoix&&!actifVoix.fini)actifVoix.erreur='decode';signaler('fichier_audio_illisible',{categorie:actifVoix?'voix':'audio',nom:actifVoix?actifVoix.nom:null,raison:'decodeAudioData: '+(err&&err.message||err)})});
    return p;
   };
   AC.prototype.__audioTest140=1;
  }
 }catch(err){}
 if(typeof sortie_!=='undefined'&&sortie_&&sortie_.refait){
  const oRef=sortie_.refait;
  sortie_.refait=function(){
   if(actifAmbiance&&!actifAmbiance.fini)fermer(actifAmbiance,'coupe','sortie_audio_refaite');
   for(const e of [...actifsTempo])fermer(e,'coupe','sortie_audio_refaite');
   return oRef.apply(this,arguments);
  };
 }
 if(typeof setInterval==='function')setInterval(()=>{
  try{
   if(!JT.actif)return;
   const a=etatAudio();
   const voix_on=typeof voix!=='undefined'&&!!voix.on;
   const devait=(voix_on&&voix.vol>0)||(typeof musique!=='undefined'&&musique.on&&musique.vol>0&&!voix_on);
   const actif=!!(a.voix||a.musique||a.ambiance||a.concert||a.effets||a.airs||a.audio||(typeof lecteur!=='undefined'&&lecteur.on&&lecteur.on()));
   controleSilence({devrait:!!devait,actif,muet:typeof muet!=='undefined'&&muet,masque:typeof document!=='undefined'&&document.hidden,pas_ms:250,seuil_ms:3500,voix_on,musique_on:typeof musique!=='undefined'&&!!musique.on});
  }catch(err){}
 },250);
 const resume=()=>({actifs:etatAudio(),evenements:evs.length,alertes:alertes.length,par_type:evs.reduce((o,e)=>{o[e.type]=o[e.type]||{};o[e.type][e.phase]=(o[e.type][e.phase]||0)+1;return o},{}),genres:alertes.reduce((o,e)=>{o[e.genre]=(o[e.genre]||0)+1;return o},{}),prises_est:PRISES_EST.length,silence_ms:attenteSilence});
 const texte=()=>{
  const L=['Journal audio : '+evs.length+' événements, '+alertes.length+' alertes'];
  for(const e of evs)L.push(new Date(e.temps).toISOString()+' | '+e.type+' | '+e.phase+' | '+e.nom+(e.raison?' | '+e.raison:'')+' | niveau '+(e.niveau_db==null?'-':e.niveau_db+' dB ('+e.niveau+')')+(e.duree_ms!=null?' | '+e.duree_ms+' ms':''));
  if(alertes.length){L.push('','Alertes audio');for(const a of alertes)L.push(new Date(a.temps).toISOString()+' | '+a.genre+' | '+JSON.stringify(a))}
  L.push('','Prises contenant « est/c’est » : '+PRISES_EST.length);
  for(const p of PRISES_EST)L.push(p.fichier+' | '+p.variantes.map(v=>v.c+': '+v.texte+' ('+v.duree_s+' s)').join(' ; '));
  return L.join('\n');
 };
 const scenario=()=>{
  const cas=[],memo={ev:evs.length,al:alertes.length,v:actifVoix,p:evtProc,t:evtVraie,a:actifAmbiance,c:evtConcert,at:attenteSilence,jt:Array.isArray(JT.evenements)?JT.evenements.length:null};
  actifVoix=null;evtProc=null;evtVraie=null;actifAmbiance=null;evtConcert=null;attenteSilence=0;
  try{
   const n0=alertes.length;const a=ouvrir('voix','scenario_voix_A',{niveau:.5});const b=ouvrir('voix','scenario_voix_B',{niveau:.5});
   const ok1=alertes.slice(n0).some(x=>x.genre==='deux_voix_en_meme_temps');fermer(b,'termine','fin_scenario');
   cas.push({nom:'deux_voix_en_meme_temps',ok:ok1,detail:ok1?'première voix fermée et alerte posée':'alerte absente'});
   const n1=alertes.length;const c=ouvrir('voix','scenario_voix_longue',{niveau:.5});c.duree_prevue_ms=5000;fermer(c,'coupe','arret_scenario');
   const al1=alertes.slice(n1).find(x=>x.genre==='voix_coupee_avant_fin');
   cas.push({nom:'voix_coupee_avant_fin',ok:!!al1,detail:al1?'restant '+(al1.restant_ms||0)+' ms':'alerte absente'});
   const n2=alertes.length;attenteSilence=0;let al2=null;
   for(let i=0;i<5&&!al2;i++)al2=controleSilence({devrait:true,actif:false,muet:false,masque:false,pas_ms:500,seuil_ms:1000,voix_on:true,musique_on:false});
   const ok3=!!al2&&alertes.slice(n2).some(x=>x.genre==='silence_anormal');attenteSilence=0;
   cas.push({nom:'silence_anormal',ok:ok3,detail:ok3?'silence détecté après 1000 ms':'alerte absente'});
   const n3=alertes.length;signalerManquant('audio','scenario_manquant.mp3',{fichier:'scenario/manquant.mp3'});signalerErreur('audio','scenario_illisible.mp3','decodeAudioData: test',{fichier:'scenario/illisible.mp3'});
   const ok4=alertes.slice(n3).some(x=>x.genre==='fichier_audio_manquant')&&alertes.slice(n3).some(x=>x.genre==='fichier_audio_illisible');
   cas.push({nom:'fichier_audio_manquant_ou_illisible',ok:ok4,detail:ok4?'manquant et illisible signalés':'alerte absente'});
  }finally{evs.length=memo.ev;alertes.length=memo.al;actifVoix=memo.v;evtProc=memo.p;evtVraie=memo.t;actifAmbiance=memo.a;evtConcert=memo.c;attenteSilence=memo.at;if(memo.jt!=null&&Array.isArray(JT.evenements))JT.evenements.length=memo.jt}
  return {ok:cas.every(c=>c.ok),nombre:cas.length,reussis:cas.filter(c=>c.ok).length,cas};
 };
 const API={etat:etatAudio,resume,journal:()=>evs,alertes:()=>alertes,texte,prisesEst:()=>PRISES_EST,scenario,verifier:resume};
 window.__journalAudio=()=>evs;window.__audioAlertes=()=>alertes;window.__audioTexte=()=>texte();window.__testAudio=API;
 try{window.__journalTest.audio=API}catch(err){}
})();'''
CODE=CODE.replace('__PRISES_EST__',json.dumps(prises,ensure_ascii=False,separators=(',',':')))
end=s.rindex('</script>');j=s.rfind('}',0,end)
assert s[j:end].strip()=='}'
assert 'window.__testAudio=API' not in s
s=s[:j]+"\n/* ---- ticket 140 : journal audio de test ---- */\n"+CODE+"\n"+s[j:]
print('ticket 140 : %d prises est, code %d octets'%(len(prises),len(CODE)))
