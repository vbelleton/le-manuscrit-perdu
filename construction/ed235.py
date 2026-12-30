def r(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:100])
    s=s.replace(a,b)
# Ticket 168 : montrer une étoile manquante contre 50 points, sans toucher au
# réglage de difficulté des mots. La flèche des niveaux terminés suit aussi
# les trois choix d'aide.
etoile="""const COUT_AIDE_ETOILE=50;
const aideEtoiles={k:(()=>{try{return['jamais','fin','toujours'].includes(localStorage.aideEtoiles)?localStorage.aideEtoiles:'fin'}catch{return'fin'}})(),
 choix(){const d=el('div',null,'choix styles');d.append(el('span','Aide pour les étoiles'));for(const[k,n]of[['jamais','Jamais'],['fin','À la fin du niveau'],['toujours','Toujours']]){const b=el('button',n);b.type='button';b.dataset.aideEtoiles=k;b.setAttribute('aria-pressed',k===this.k);b.onclick=()=>{this.k=k;try{localStorage.aideEtoiles=k}catch{}document.querySelectorAll('[data-aide-etoiles]').forEach(x=>x.setAttribute('aria-pressed',x.dataset.aideEtoiles===k));if(window.partie?.h&&$('titre').hidden){if(k==='jamais'){partie.cherche_=0;cap.cache()}else partie.manquees_()}b.blur()};d.append(b)}return d}};
"""
r("class Base extends Phaser.Scene{",etoile+"class Base extends Phaser.Scene{")
r("difficulte.choix(),betes.choix(),vibre.choix(),soustitres.choix()",
  "difficulte.choix(),betes.choix(),vibre.choix(),aideEtoiles.choix(),soustitres.choix()",2)
r("'lumiere','courage','notes5','vibre','combat'",
  "'lumiere','courage','notes5','vibre','aideEtoiles','combat'")
# même compte que le bilan : une étoile gagnée une autre fois mais pas dans cette partie manque aussi
r(" manqueN_(){return"," etoilesManquantes_(){return(this.et||[]).filter(e=>!e.pris)}\n manqueN_(){return")

i=s.index(" confirme_(suite,reste){")
j=s.index("\n // retour dans le niveau",i)
assert s.count(" confirme_(suite,reste){")==1
s=s[:i]+""" confirme_(suite,reste){const M_=this.etoilesManquantes_(),n_=M_.length;if(!n_||this.etoilesOK)return suite();this.cherche_=0;
  const ret_=et=>retourEtoile_({sols:this.sols,etoiles:et,hero:{x:this.h.x,y:this.h.y,pieds:this.h.body?.bottom},double:this.p?.double,portes:[this.d1,this.d2,this.d3,this.d4,this.po,this.mur].filter(p=>p&&typeof p.x==='number'),referme:this.referme||0,mobiles:[...(this.barques||[]),...(this.nues||[])]}),
   la_=M_.filter(e=>ret_([e])),retour=la_.length>0,cible_=[...(retour?la_:M_)].sort((a,b)=>Math.hypot(a.x-this.h.x,a.y-this.h.y)-Math.hypot(b.x-this.h.x,b.y-this.h.y))[0];
  const panneauFin_=(vue=false)=>panneau(c=>{tete(c,vue?(retour?'La voilà !':'Tu ne peux pas revenir la chercher'):retour?'Tu pars déjà ?':n_>1?'Des étoiles restent derrière':'Une étoile reste derrière');
   c.append(el('p',vue?(retour?'Tu as vu où elle est. Tu peux encore aller la chercher.':'Tu as vu où elle est. Tu pourras la chercher en rejouant ce niveau.')
    :(n_>1?'Il te manque '+n_+' étoiles.':MANQUE[1])+(retour?' Es-tu '+(elle_()?'sûre':'sûr')+' de vouloir '+(this.scene.key==='temple'?'terminer le voyage':'passer au niveau suivant')+' ?':' On ne peut plus revenir en arrière d’ici : tu pourras '+(n_>1?'les':'la')+' chercher en rejouant ce niveau.')));
   const d=el('div',null,'choix'),o=el('button','Oui, je continue','go');o.id='partir';o.onclick=()=>fermer(suite);d.append(o);
   if(retour){const n=el('button','Non, je cherche encore');n.id='rester';n.onclick=()=>{if(this.attend_){this.attend_.length=0;voix.tient=0}if(aideEtoiles.k!=='jamais'){this.cherche_=la_;cap.suit(this)}fermer(reste)};d.append(n)}
   if(!vue&&aideEtoiles.k!=='jamais'){const b=el('button','Me la montrer (− '+COUT_AIDE_ETOILE+' points)');b.type='button';b.id='montre168';b.disabled=jeuPts.n<COUT_AIDE_ETOILE;if(b.disabled)b.textContent='Me la montrer (il faut '+COUT_AIDE_ETOILE+' points)';
    // la fenêtre se referme pour laisser voir l'étoile ; le jeu reste arrêté, puis la question revient
    b.onclick=()=>{const cam=this.cameras.main,e=cible_,h=this.h;if(jeuPts.n<COUT_AIDE_ETOILE||!e?.active)return;jeuPts.n-=COUT_AIDE_ETOILE;jeuPts.montre();fermer(()=>{this.busy=true;$('hud').style.visibility='hidden';
     const ox=cam.followOffset.x,oy=cam.followOffset.y,lx=cam.lerp.x,ly=cam.lerp.y,sx=cam.scrollX,sy=cam.scrollY,H=this.add.image(e.x,e.y,'halo').setBlendMode('ADD').setTint(0xffd34d).setDepth(6).setScale(1.2).setAlpha(0);
     cam.stopFollow();if(e.cache){e.cache=0;e.sec=1;e.setVisible(true);this.tourne_(e)}
     const va=(x,y,ms,f)=>{const o={k:0},x0=cam.scrollX,y0=cam.scrollY;this.tweens.add({targets:o,k:1,duration:ms,ease:'Sine.inOut',onUpdate:()=>cam.setScroll(x0+(x-x0)*o.k,y0+(y-y0)*o.k),onComplete:f})};
     va(e.x-cam.width/2,e.y-cam.height/2,900,()=>{son(1319,.3,'sine',.08);son(1568,.4,'sine',.07,1,.12);this.eclat(e.x,e.y,0xfff3b8,24);this.tweens.add({targets:H,alpha:.9,scale:2,duration:450,yoyo:true,repeat:1});
      this.time.delayedCall(1900,()=>va(sx,sy,800,()=>{H.destroy();cam.startFollow(h,true,lx,ly,ox,oy);$('hud').style.visibility='';panneauFin_(true)}))})})};
    d.append(b)}
   if(retour&&aideEtoiles.k!=='jamais')c.append(el('p',cap.phrase(this.h,cap.proche(this.h,la_),n_===1)));c.append(d)});
  panneauFin_()}"""+s[j:]

# Le mode « À la fin » garde la flèche des niveaux terminés ; « Toujours »
# l'active aussi dans les autres niveaux, et « Jamais » la désactive partout.
r("manquees_(){let f=0;const k=this.scene.key;try{f=JSON.parse(localStorage.notes5||'{}')[k==='jerusalem'||k==='desert'?'grotte':k]}catch{}const L=f?(this.et||[]).filter((e,i)=>!e.pris&&!tresor.uniques.has(k+i)):[];if(!L.length||L.length===this.et.length)return;this.cherche_=L;cap.suit(this);dit(L.length>1?'Il te manque '+L.length+' étoiles ici. Suis la flèche.':'Il te manque une étoile ici. Suis la flèche.',4800,undefined,1)}",
  "manquees_(){if(aideEtoiles.k==='jamais')return;let f=0;const k=this.scene.key;try{f=JSON.parse(localStorage.notes5||'{}')[k==='jerusalem'||k==='desert'?'grotte':k]}catch{}const L=(aideEtoiles.k==='toujours'||f)?(this.et||[]).filter((e,i)=>!e.pris&&!tresor.uniques.has(k+i)):[];if(!L.length||aideEtoiles.k!=='toujours'&&L.length===this.et.length)return;this.cherche_=L;cap.suit(this);if(f&&L.length<this.et.length)dit(L.length>1?'Il te manque '+L.length+' étoiles ici. Suis la flèche.':'Il te manque une étoile ici. Suis la flèche.',4800,undefined,1)}")
