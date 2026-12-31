# ticket 138 : mode test lisible — état complet exposé, mappage réel, saut direct.
# Tout reste inactif sans ?test=1, #test=1 ou localStorage.testPoum=1.
# Aucune sauvegarde normale n'est modifiée : les écritures automatiques sont coupées
# pendant la session de test et les clés de partie sont remises comme avant à la sortie.
r("const garde_=o=>{const{n,et,err,chasse,ca,fa,pc,ep,mal,t0}=jeuPts;let anc=null;",
  "const garde_=o=>{if(window.__testSansSauve)return;const{n,et,err,chasse,ca,fa,pc,ep,mal,t0}=jeuPts;let anc=null;")
r("  window.__journalTest={actif:true,evenements,ajoute,texte,json,etat:ou,telecharger};", r'''  // --- ticket 138 : état lisible, commandes réelles et saut direct ---
  let mode_=matchMedia('(pointer:coarse)').matches?'tactile':'clavier';
  addEventListener('keydown',()=>{if(!manette.active())mode_='clavier'},true);
  addEventListener('pointerdown',e=>{if(!manette.active()&&e.pointerType==='touch')mode_='tactile'},true);
  const CLES_SAUVE=['manuscrit1','etoiles','decouverts','heros','uniques','instruments','psaumes','lieuxvus','record','reponses','don','double','lumiere','courage','bouclier','combat','jn15','liresph','livre','reve','film','repos','aide','journal'];
  const avant_={};for(const k of CLES_SAUVE){try{avant_[k]=localStorage.getItem(k)}catch{avant_[k]=undefined}}
  let rendu_=0;const rend=()=>{if(rendu_)return;rendu_=1;for(const k of CLES_SAUVE){try{const v=avant_[k];if(v===undefined)continue;if(v===null)localStorage.removeItem(k);else localStorage.setItem(k,v)}catch{}}};
  window.__testSansSauve=true;addEventListener('pagehide',rend);addEventListener('beforeunload',rend);
  const arrondi_=v=>Math.round((+v||0)*100)/100;
  const noms_=k=>{try{if(k==='clavier'&&typeof clavier!=='undefined')return Object.fromEntries(['g','d','s','z','e','l','b'].map(a=>[a,clavier.noms(a)]));if(k==='manette'&&manette.active())return Object.fromEntries(['g','d','s','z','e','l','b'].map(a=>[a,manette.nomme(a)]))}catch{}const L={};document.querySelectorAll('#tact [data-k]').forEach(b=>{L[b.dataset.k]=(b.textContent||'').trim()||b.dataset.k});return L};
  const etatTest=()=>{
    const s=window.partie,h=s?.h,b=h?.body;
    const et=(s?.et||[]).map((e,i)=>({index:i,x:Math.round(e.x),y:Math.round(e.y),ramassee:!!e.pris,cachee:!!e.cache,seconde:!!e.sec}));
    const ramassees=et.filter(e=>e.ramassee).length;
    const O=s?.children?.list||[];
    const parchemins=O.filter(o=>o.g&&o.active!==false).map(o=>{const g=o.g;return{ouvert:!!g.ouvert,brise:!!g.brise,progres:g.n||0,total:(g.ordre||[]).length,x:Math.round(o.x),y:Math.round(o.y),mots_valides:(g.b||[]).filter(q=>q.fait).map(q=>String(q.m||'')),mots:(g.b||[]).map(q=>({mot:String(q.m||''),valide:!!q.fait,x:Math.round(q.x),y:Math.round(q.y)}))}});
    const vx=b?.velocity?.x||0,vy=b?.velocity?.y||0;
    const au_sol=!!(b&&(b.blocked?.down||b.touching?.down));
    const mode=manette.active()?'manette':mode_;
    const cle=s?.scene?.key||null;
    return{
      niveau:cle,
      numero:cle?(typeof numero==='function'?numero(cle):((typeof NIVEAUX!=='undefined'?NIVEAUX.indexOf(cle)+1:0)||null)):null,
      position:h?{x:arrondi_(h.x),y:arrondi_(h.y)}:null,
      vitesse:h?{x:arrondi_(vx),y:arrondi_(vy),norme:Math.round(Math.hypot(vx,vy))}:null,
      au_sol:h?au_sol:null,
      en_l_air:h?!au_sol:null,
      etoiles:{ramassees,manquantes:et.length-ramassees,total:et.length,positions:et},
      parchemin_ouvert:!!$('pan')&&!$('pan').hidden,
      panneau:!$('pan')||$('pan').hidden?null:{texte:(($('carte')?.innerText||'').replace(/\s+/g,' ').trim()).slice(0,1200)},
      parchemins,
      parchemins_ouverts:parchemins.filter(p=>p.ouvert).length,
      mots_valides:parchemins.flatMap(p=>p.mots_valides),
      voix:{en_cours:!!(voix.on||voix.s),texte:String(voix.e?.t||ligne.vu?.t||'').slice(0,160)||null,qui:voix.e?.qui??null,file:(voix.q||[]).map(q=>String(q.t||'').slice(0,80))},
      musique:{en_cours:!!musique.on,piste:musique.piste||null,style:musique.style||null,lieu:musique.lieu||null,pause:!!musique.pause_},
      controle:{mode,mapping:noms_(mode)}
    };
  };
  window.__testEtat=etatTest;
  const niveaux_test=(typeof NIVEAUX!=='undefined'?[...NIVEAUX]:['jerusalem','desert','grotte','mer','ciel','bethesda','fosse','vallee','jericho','temple']).concat('tuto');
  window.__testAller=(niveau,x,y)=>{
    let k=String(niveau??'').trim().toLowerCase();
    if(/^\d+$/.test(k)){const n=+k;k=n>=1&&n<=NIVEAUX.length?NIVEAUX[n-1]:k}
    if(!niveaux_test.includes(k))return{ok:false,erreur:'Niveau inconnu',niveaux:niveaux_test};
    const px=x==null?null:+x,py=y==null?null:+y;
    if((px!=null&&!Number.isFinite(px))||(py!=null&&!Number.isFinite(py)))return{ok:false,erreur:'Position invalide'};
    const av=window.partie,avH=av?.h,sc=av||window.jeu?.scene?.getScenes?.(true)?.[0];
    if(!sc)return{ok:false,erreur:'Jeu non lancé'};
    try{fermer?.(()=>{})}catch{}
    try{voix.coupe();ligne.vide()}catch{}
    try{$('titre').hidden=true;$('intro').hidden=true}catch{}
    try{jeuPts.raz();jeu.registry.set('direct',1);jeu.registry.remove('charge');musique.joue();sc.scene.start(k)}catch(e){return{ok:false,erreur:String(e?.message||e)}}
    ajoute('test_jump',{vers:k,x:px,y:py});
    const debut=performance.now();
    const pose=()=>{const s=window.partie;if(!s||s.scene?.key!==k||!s.h||s.h===avH||!s.h.body)return false;if(px!=null||py!=null){const X=px!=null?px:s.h.x,Y=py!=null?py:s.h.y;s.h.body.reset(X,Y);s.h.setPosition?.(X,Y);try{s.cameras?.main?.centerOn?.(X,Y)}catch{}}return true};
    if(pose()){const e=etatTest();return{ok:true,niveau:k,position:e.position}}
    return new Promise(res=>{const iv=setInterval(()=>{if(pose()){clearInterval(iv);const e=etatTest();res({ok:true,niveau:k,position:e.position})}else if(performance.now()-debut>8000){clearInterval(iv);res({ok:false,niveau:k,erreur:'Le niveau ne démarre pas'})}},50)});
  };
  window.__journalTest={actif:true,evenements,ajoute,texte,json,etat:etatTest,telecharger,aller:window.__testAller,restaurer:rend};''')
