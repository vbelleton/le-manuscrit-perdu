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
r("manque_(){const n=(this.et||[]).filter(e=>!e.pris).length;return MANQUE[Math.min(n,MANQUE.length-1)]}",
  "etoilesManquantes_(){const k=this.scene.key;return(this.et||[]).filter((e,i)=>!e.pris&&!tresor.uniques.has(k+i))}\n"
  " manque_(){const n=this.manqueN_();return MANQUE[Math.min(n,MANQUE.length-1)]}")
r("manqueT_(){const n=(this.et||[]).filter(e=>!e.pris).length;return n>1?'Il te manque '+n+' étoiles.':MANQUE[n]}",
  "manqueT_(){const n=this.manqueN_();return n>1?'Il te manque '+n+' étoiles.':MANQUE[n]}")
r("manqueN_(){return(this.et||[]).filter(e=>!e.pris).length}",
  "manqueN_(){return this.etoilesManquantes_().length}")

i=s.index(" confirme_(suite,reste){")
j=s.index("\n // retour dans le niveau",i)
assert s.count(" confirme_(suite,reste){")==1
s=s[:i]+""" confirme_(suite,reste){const M_=this.etoilesManquantes_(),n_=M_.length;if(!n_||this.etoilesOK)return suite();this.cherche_=0;
  const ret_=et=>retourEtoile_({sols:this.sols,etoiles:et,hero:{x:this.h.x,y:this.h.y,pieds:this.h.body?.bottom},double:this.p?.double,portes:[this.d1,this.d2,this.d3,this.d4,this.po,this.mur].filter(p=>p&&typeof p.x==='number'),referme:this.referme||0,mobiles:[...(this.barques||[]),...(this.nues||[])]}),
   la_=M_.filter(e=>ret_([e])),retour=la_.length>0,cible_=[...(retour?la_:M_)].sort((a,b)=>Math.hypot(a.x-this.h.x,a.y-this.h.y)-Math.hypot(b.x-this.h.x,b.y-this.h.y))[0];
  const panneauFin_=(vue=false)=>panneau(c=>{tete(c,vue?(retour?'Étoile révélée':'Tu ne peux pas revenir la chercher'):retour?'Tu pars déjà ?':n_>1?'Des étoiles restent derrière':'Une étoile reste derrière');
   c.append(el('p',vue?(retour?'Voici l’étoile manquante. Tu peux encore la chercher avant de continuer.':'Voici l’étoile manquante. Le chemin du retour est fermé : tu pourras la chercher en rejouant ce niveau.')
    :this.manqueT_()+(retour?' Es-tu '+(elle_()?'sûre':'sûr')+' de vouloir '+(this.scene.key==='temple'?'terminer le voyage':'passer au niveau suivant')+' ?':' On ne peut plus revenir en arrière d’ici : tu pourras '+(n_>1?'les':'la')+' chercher en rejouant ce niveau.')));
   const d=el('div',null,'choix'),o=el('button','Oui, je continue','go');o.id='partir';o.onclick=()=>fermer(suite);d.append(o);
   if(retour){const n=el('button','Non, je cherche encore');n.id='rester';n.onclick=()=>{if(this.attend_){this.attend_.length=0;voix.tient=0}this.cherche_=la_;cap.suit(this);fermer(reste)};d.append(n)}
   if(!vue&&aideEtoiles.k!=='jamais'){const b=el('button','Me la montrer (− '+COUT_AIDE_ETOILE+' points)');b.type='button';b.disabled=jeuPts.n<COUT_AIDE_ETOILE;if(b.disabled)b.title='Il te faut '+COUT_AIDE_ETOILE+' points.';
    b.onclick=()=>{if(jeuPts.n<COUT_AIDE_ETOILE)return;jeuPts.n=Math.max(0,jeuPts.n-COUT_AIDE_ETOILE);this.sauve?.();jeuPts.montre();
     const cam=this.cameras?.main,e=cible_,h=this.h,visible=e.visible,cache=e.cache,sx=e.scaleX,sy=e.scaleY;
     if(!cam||!e?.active)return panneauFin_(true);
     const cx=cam.worldView.centerX,cy=cam.worldView.centerY,ox=cam.followOffset?.x||0,oy=cam.followOffset?.y||0,lx=cam.lerp?.x??.12,ly=cam.lerp?.y??.1;
     if(!visible)e.setVisible(true);cam.stopFollow();
     const revient_=()=>{cam.pan(cx,cy,650,'Sine.inOut',true,()=>{this.tweens.killTweensOf(e);e.setScale(sx,sy);if(!e.pris&&cache&&e.cache)e.setVisible(false);else if(!e.pris&&!visible&&!e.cache)e.setVisible(false);cam.startFollow(h,true,lx,ly,ox,oy);panneauFin_(true)})};
     this.tweens.add({targets:e,scaleX:sx*1.5,scaleY:sy*1.5,duration:350,yoyo:true,repeat:1});
     cam.pan(e.x,e.y,750,'Sine.inOut',true,()=>this.time.delayedCall(900,revient_))};
    d.append(b)}
   if(retour)c.append(el('p',cap.phrase(this.h,cap.proche(this.h,la_),n_===1)));c.append(d)});
  panneauFin_()}"""+s[j:]

# Le mode « À la fin » garde la flèche des niveaux terminés ; « Toujours »
# l'active aussi dans les autres niveaux, et « Jamais » la désactive partout.
r("manquees_(){let f=0;const k=this.scene.key;try{f=JSON.parse(localStorage.notes5||'{}')[k==='jerusalem'||k==='desert'?'grotte':k]}catch{}const L=f?(this.et||[]).filter((e,i)=>!e.pris&&!tresor.uniques.has(k+i)):[];if(!L.length||L.length===this.et.length)return;this.cherche_=L;cap.suit(this);dit(L.length>1?'Il te manque '+L.length+' étoiles ici. Suis la flèche.':'Il te manque une étoile ici. Suis la flèche.',4800,undefined,1)}",
  "manquees_(){if(aideEtoiles.k==='jamais')return;let f=0;const k=this.scene.key;try{f=JSON.parse(localStorage.notes5||'{}')[k==='jerusalem'||k==='desert'?'grotte':k]}catch{}const L=(aideEtoiles.k==='toujours'||f)?(this.et||[]).filter((e,i)=>!e.pris&&!tresor.uniques.has(k+i)):[];if(!L.length)return;this.cherche_=L;cap.suit(this);dit(L.length>1?'Il te manque '+L.length+' étoiles ici. Suis la flèche.':'Il te manque une étoile ici. Suis la flèche.',4800,undefined,1)}")
