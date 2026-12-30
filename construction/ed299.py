# 2.35.0 : un joystick à gauche sur téléphone (un peu : il marche ; à fond : il court ; vers le bas : il se baisse) ; les flèches restent au choix dans les réglages
def r(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:100])
    s=s.replace(a,b)
r("#tact .seul,#tact [data-k=s]{position:relative}","#tact #manche{display:none}#manche{position:relative;pointer-events:auto;touch-action:none;width:clamp(104px,29vw,140px);height:clamp(104px,29vw,140px);flex:none;border-radius:50%;background:#211a3a90;border:2px solid #fff4dc88;transform:translate(var(--bx,0),var(--by,0))}#manche i{position:absolute;left:50%;top:50%;width:46%;height:46%;margin:-23% 0 0 -23%;border-radius:50%;background:#fff4dcd0;box-shadow:0 3px 8px #0008;transform:translate(var(--x,0),var(--y,0));pointer-events:none}#manche::before,#manche::after{content:'◂';position:absolute;left:7px;top:50%;font-size:17px;line-height:20px;margin-top:-10px;color:#fff4dc;opacity:.75;pointer-events:none}#manche::after{content:'▸';left:auto;right:7px}#manche b{position:absolute;left:0;right:0;bottom:4px;text-align:center;font-size:15px;line-height:16px;color:#fff4dc;opacity:.75;pointer-events:none}#manche.tenu{border-color:#ffd34d}#manche.tenu i{background:#ffd34d}#manche.ici{border-color:#ffd34d;box-shadow:0 0 0 6px #ffd34d66;animation:ici 1s ease-in-out infinite}.joy #tact #manche{display:block}.joy #tact>div:first-child button{display:none}#tact .seul,#tact [data-k=s]{position:relative}")
r('<div id="tact"><div>','<div id="tact"><div><div id="manche" role="img" aria-label="Joystick : pousse pour avancer, vers le bas pour se baisser"><i></i><b>▾</b></div>')
# le choix, gardé sur l'appareil
r(" let arret=0,verrou=0,att_=0,jet_=null;",""" window.joy_={on:1,met(v){this.on=v;try{localStorage.joy=v?'1':'0'}catch{}document.body.classList.toggle('joy',!!v);window.releve_?.()},
  choix(){const d=el('div',null,'choix styles');d.append(el('span','Déplacement'));for(const[v,n]of[[1,'Joystick'],[0,'Flèches']]){const b=el('button',n);b.type='button';b.setAttribute('aria-pressed',v===this.on);b.onclick=()=>{this.met(v);[...d.querySelectorAll('button')].forEach(x=>x.setAttribute('aria-pressed',x===b));b.blur()};d.append(b)}return d}};
 try{joy_.on=localStorage.joy==='0'?0:1}catch{}document.body.classList.toggle('joy',!!joy_.on);
 let arret=0,verrou=0,att_=0,jet_=null,man_=null;""")
# le joystick : le pouce peut se poser n'importe où dans la moitié gauche, le centre vient sous lui
r(" suit=e=>{const k=doigts.get(e.pointerId);if(k==='s')return vise_(e);",""" mancheMontre_=()=>{const m=$('manche'),o=man_;m.classList.toggle('tenu',!!o);for(const[c,v]of[['--x',o?.kx],['--y',o?.ky],['--bx',o?.bx],['--by',o?.by]])m.style.setProperty(c,(v||0)+'px')},
 mancheFin_=()=>{doigts.delete('bas_');man_=null;T.px=0;mancheMontre_()},
 manchePose_=e=>{finGarde();mancheFin_();const m=$('manche'),q=m.getBoundingClientRect(),R=q.width/2,cx=q.left+R,cy=q.top+R,bord=(v,a,b)=>Math.max(a,Math.min(b,v)),X=bord(e.clientX,R*.8,innerWidth/2),Y=bord(e.clientY,R,innerHeight-R*.8),pres=Math.hypot(e.clientX-cx,e.clientY-cy)<R;
  man_={id:e.pointerId,x:pres?cx:X,y:pres?cy:Y,bx:pres?0:X-cx,by:pres?0:Y-cy,R:R*.62};doigts.set(e.pointerId,'c');mancheBouge_(e)},
 mancheBouge_=e=>{const o=man_;if(!o)return;const dx=e.clientX-o.x,dy=e.clientY-o.y,l=Math.hypot(dx,dy)||1,m=Math.min(l,o.R)/l;o.kx=dx*m;o.ky=dy*m;const x=dx/o.R,a=Math.abs(x),y=dy/o.R,av=doigts.get(o.id),k=a>(av==='c'?.24:.16)?(x<0?'g':'d'):'c',bas=y>(doigts.has('bas_')?.45:.6)&&y>a*.55;
  // à fond il court, à moitié il marche
  T.px=k==='c'?0:Math.max(.12,Math.min(1,(Math.min(1,Math.hypot(x,bas?y:0))-.2)/.62));if(k!==av||bas!==doigts.has('bas_')){doigts.set(o.id,k);bas?doigts.set('bas_','z'):doigts.delete('bas_');montre()}mancheMontre_()},
 suit=e=>{if(man_?.id===e.pointerId)return mancheBouge_(e);const k=doigts.get(e.pointerId);if(k==='s')return vise_(e);""")
r("if(!b&&!toile)return;if(toile&&partie.touche_","const mch=joy_.on&&!souris&&e.target.closest?.('#manche');if(!b&&!toile&&!mch)return;if(toile&&partie.touche_")
r("let k=b?.dataset.k;if(toile)","if(mch||toile&&joy_.on&&!souris&&e.clientX<=innerWidth*.5){e.preventDefault();if(man_&&doigts.has(man_.id))return;note('pose',e.pointerId);manchePose_(e);montre();return}let k=b?.dataset.k;if(toile)")
# doigt levé : tout s'arrête ; doigt coupé par le téléphone : le héros garde son allure jusqu'au prochain toucher
r("if(!doigts.delete(e.pointerId))return;if(TOUCHE&&","if(!doigts.delete(e.pointerId))return;if(man_?.id===e.pointerId){const px=T.px,o=man_;mancheFin_();if(e.type==='pointercancel'&&(k==='g'||k==='d')){T.px=px;garde(k);man_={...o,id:'coupe'};mancheMontre_();}montre();return}if(TOUCHE&&")
r("finGarde=()=>{if(doigts.delete('garde'))montre()}","finGarde=()=>{if(doigts.delete('garde')){if(man_?.id==='coupe')mancheFin_();montre()}}")
r("montre=()=>{for(const k of'gdslbz')","montre=()=>{if(man_&&man_.id!=='coupe'&&!doigts.has(man_.id))mancheFin_();for(const k of'gdslbz')")
r("&&id!=='garde'&&!","&&id!=='garde'&&id!=='bas_'&&!")
r("window.releve_=()=>{T.zv=0;finJet_();","window.releve_=()=>{T.zv=0;finJet_();if(man_){doigts.delete(man_.id);mancheFin_()}")
r(":this.elanVol?355:jx?110+245*Math.abs(jx):275;",":this.elanVol?355:jx?110+245*Math.abs(jx):T.px&&(T.g||T.d)?70+205*T.px:275;")
# aide, tutoriel, réglage
r("d?['◀','▶']:[clavier.nomAction('g')","d?joy_.on?['Joystick']:['◀','▶']:[clavier.nomAction('g')")
r("d?'Appui long : il continue seul. Un toucher : il s’arrête':''","d?joy_.on?'Un peu : il marche. À fond : il court':'Appui long : il continue seul. Un toucher : il s’arrête':''")
r("d?['▼']:[clavier.nomAction('z')]","d?joy_.on?['Joystick','▼']:['▼']:[clavier.nomAction('z')]")
r("?'Les flèches en bas pour courir. Le gros","?(joy_.on?'Le joystick à gauche pour avancer : un peu pour marcher, à fond pour courir, vers le bas pour se baisser.':'Les flèches en bas pour courir.')+' Le gros")
r("if(x<900&&!this.arret_&&commandes_.liste()[0][2])","if(x<520&&joy_.on&&commandes_.liste()[0][2])return[0,'Pousse vers la droite : un peu pour marcher, à fond pour courir.'];\n  if(x<900&&!joy_.on&&!this.arret_&&commandes_.liste()[0][2])")
r("if(!ok||fait)b.classList.remove('ici')});","if(!ok||fait)b.classList.remove('ici')});if(!ok||fait)$('manche').classList.remove('ici');")
r("for(const k of e[3])document.querySelector('#tact [data-k='+k+']')?.classList.add('ici')","for(const k of e[3])(joy_.on&&'gdz'.includes(k)?$('manche'):document.querySelector('#tact [data-k='+k+']'))?.classList.add('ici')")
r("R_.append(definition.choix(),","R_.append(...(matchMedia('(pointer:coarse)').matches?[joy_.choix()]:[]),definition.choix(),",2)
