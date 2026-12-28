# la partie ne doit plus être interrompue : images figées (ticket 76), manette, musique
# 1. Phaser ne redemande l'image suivante qu'APRÈS le calcul de l'image : la moindre erreur
#    figeait le jeu pour de bon. Une erreur est maintenant notée, et la partie continue.
r(" window.jeu=new Phaser.Game({",""" {const garde=(o,k,ou)=>{const f=o?.[k];if(typeof f==='function'&&!f.garde_){o[k]=function(...a){try{return f.apply(this,a)}catch(e){panne(ou,e)}};o[k].garde_=1}};
  for(const S of[Jerusalem,Desert,Grotte,Mer,Ciel,Bethesda,Pains,Fosse,Vallee,Jericho,Temple])for(let P=S.prototype;P&&P!==Phaser.Scene.prototype;P=Object.getPrototypeOf(P))if(Object.hasOwn(P,'update'))garde(P,'update','niveau');
  garde(Phaser.Core.TimeStep.prototype,'step','image');
  const sm=Phaser.Scenes.SceneManager.prototype,st=sm.start;sm.start=function(...a){try{if(musique.on)musique.avance(2.6)}catch{}return st.apply(this,a)}}
 window.jeu=new Phaser.Game({""")
r("D3.rendu(window.partie,n,Math.min(60,n-a));a=n","try{D3.rendu(window.partie,n,Math.min(60,n-a))}catch(e){panne('décor',e)}a=n")
r("const manette=(()=>{","""/* ---- pannes : les douze dernières restent sur l'appareil (localStorage.pannes), et s'ajoutent à l'avis si le joueur l'envoie */
const pannes={l:(()=>{try{const L=JSON.parse(localStorage.pannes||'[]');return Array.isArray(L)?L:[]}catch{return[]}})(),
 ajoute(ou,e){const m=String(e?.message||e).slice(0,160),s=window.partie,q=this.l.find(x=>x.ou===ou&&x.m===m);if(q){q.n++;q.le=Date.now();if(q.n%50)return}else{console.error('panne',ou,e);this.l.push({ou,m,n:1,le:Date.now(),v:'"""+open('/tmp/w/VERSION').read().strip()+"""',lieu:s?.scene?.key||'',x:s?.h?.x|0,pile:String(e?.stack||'').split('\\n').slice(1,4).map(t=>t.trim().slice(-90)).join(' < ')});this.l=this.l.slice(-12)}try{localStorage.pannes=JSON.stringify(this.l)}catch{}}},
 panne=(ou,e)=>pannes.ajoute(ou,e);
addEventListener('error',e=>{if(e.error)panne('page',e.error)});addEventListener('unhandledrejection',e=>{if(e.reason instanceof Error&&!/^(AbortError|NotAllowedError)$/.test(e.reason.name))panne('attente',e.reason)});
// la carte graphique a lâché le dessin : s'il ne revient pas seul, on garde la partie et on recharge la page
document.addEventListener('webglcontextlost',e=>{const c=e.target;if(!c.isConnected||!c.closest('#jeu'))return;panne('carte graphique',Error('dessin perdu'));setTimeout(()=>{const g=c.getContext('webgl2')||c.getContext('webgl');if(!g?.isContextLost?.())return;try{if(Date.now()-(+sessionStorage.repris||0)<60000)return;sessionStorage.repris=Date.now()}catch{return}try{partie.sauve?.()}catch{}location.reload()},3000)},true);
const manette=(()=>{""")
r("const leger=J=>{const o=JSON.parse(JSON.stringify(J));","const leger=J=>{const o=JSON.parse(JSON.stringify(J));if(J.id===journal.J.id&&pannes.l.length)o.pannes=pannes.l.slice(-6);")
# 2. la carte des ombres de chaque niveau (2048 x 2048) et les formes restaient dans la mémoire de la carte graphique
r("function vide(){if(sc){sc.traverse(o=>{if(o.isMesh&&(o.userData.st||o.userData.de)){o.geometry.dispose()}});","function vide(){if(sc){const jette=new Set();sc.traverse(o=>{if(o.geometry)jette.add(o.geometry);for(const m of[].concat(o.material||[]))for(const k in m)if(m[k]?.isTexture)jette.add(m[k]);if(o.isLight){o.shadow?.dispose?.();o.dispose?.()}});for(const x of jette)x.dispose();cur?.c2?.forEach(x=>x.dispose?.());")
# 3. manette : une coupure de moins de trois secondes n'ouvre plus la pause (qui coupait aussi la musique) ;
#    l'accès à gauche et droite se reprend seul quand la manette revient ; plus de demande en pleine partie
r("const p=lis();if(!p){if(M.on){M.on=0;","const p=lis();if(p)perdu=0;if(!p){if(M.on&&!perdu){perdu=performance.now();for(const k of'gdslbz')T[k]=0;for(const k in av)delete av[k]}if(M.on&&performance.now()-perdu>3000){const jouait=actif;M.on=0;")
r("mode(0);texte();if(window.partie&&$('titre').hidden","mode(0);texte();if(jouait&&window.partie&&$('titre').hidden")
r("let actif=0,index=-1;","let actif=0,index=-1,perdu=0,annonce={};")
r("texte();if($('titre').hidden)dit('Manette reconnue.',2500);","texte();if(!direct.on&&direct.peut())direct.reprend();if($('titre').hidden&&!annonce[p.id])dit('Manette reconnue.',2500);annonce[p.id]=1;")
r("if(!M.dit&&!partie.busy&&manque()){M.dit=1;dit('Gauche et droite ne répondent pas ? Ouvre Pause, puis « Activer gauche et droite ».',8000)}","")
r(" navigator.hid?.addEventListener?.('disconnect',()=>{"," navigator.hid?.addEventListener?.('connect',()=>{if(!direct.on)direct.reprend()});navigator.hid?.addEventListener?.('disconnect',()=>{")
# si la croix répond déjà (axes ou boutons), aucune autorisation n'est nécessaire
r("manque=()=>M.on&&!M.std&&!direct.on&&direct.peut();","manque=()=>M.on&&!M.std&&!direct.on&&!vu&&direct.peut();")
# 4. musique : plus d'avance, pour passer les moments où l'ordinateur est occupé
r(" avance(){if(ac.state!=='running')"," avance(av=1.6){if(ac.state!=='running')")
r("while(this.t<ac.currentTime+1.1)","while(this.t<ac.currentTime+av)")
# 5. relecture des demandes 85 et 89
r("const blocManettePause_=c=>{","const blocManettePause_=c=>{if(!manette.on&&matchMedia('(pointer:coarse)').matches)return;")
r(" async un({t,qui}){"," a_(t,qui){const k=cleVoix(t);return!!(CLIPS[qui+'|'+k]||CLIPS[k])}, async un({t,qui}){".replace("},  async","},\n async"))
r("if(e.qui!=null){$('dit').classList.add('off')}","if(e.qui!=null&&!muet&&voix.vol>.02&&voix.a_(e.t,e.qui)){$('dit').classList.add('off')}")
# sur un écran étroit, la leçon tient sur deux ou trois lignes : les consignes passent plus bas encore
r("#lecon kbd.t{font-size:19px}}\n</style>","#lecon kbd.t{font-size:19px}body:has(#lecon:not([hidden])) #dit:not(.bas){top:calc(var(--haut,0px) + 212px)}body:has(#lecon:not([hidden])) :is(#parle,#libere){top:212px}}\n</style>")
