# tickets du 27/12, 22 h 25 : écrans, commandes, manette, musique
# 24 : versets plus gros, plus gras, sur une feuille au bord net ; messages du bas sur parchemin
r("if(b)this.papyrus=2;const c=y.color,e=y.strokeThickness;","if(b)this.papyrus=2;if(!this.gros_){this.gros_=1;y.fontStyle='700';y.fontSize=Math.round(parseFloat(y.fontSize)*1.12)+'px';this.muet_=1;y.update(true);this.muet_=0}const c=y.color,e=y.strokeThickness;")
r("x.lineTo(10,H-5);x.closePath();x.fill();x.restore();","x.lineTo(10,H-5);x.closePath();x.fill();x.lineWidth=4;x.lineJoin='round';x.strokeStyle='#4a2a18';x.stroke();x.restore();")
r("P.updateText=function(){const y=this.style,","P.updateText=function(){if(this.muet_)return this;const y=this.style,")
css="""#dit{background:linear-gradient(#f8ebc9,#ecd39d);color:#2a1a10;font-weight:700;font-size:19px;line-height:1.4;border:3px solid #6b3f22;border-radius:8px;padding:11px 20px;box-shadow:0 6px 18px #0008;text-wrap:balance}
@media(pointer:coarse){#dit{font-size:17px;padding:8px 14px}}
.cmds{list-style:none;margin:0 0 14px;padding:0;display:grid;gap:7px}.cmds li{display:flex;align-items:center;gap:14px;background:#fff6e080;border:2px solid #c9a56d;border-radius:10px;padding:7px 12px;font-size:18px}.cmds b{flex:none;min-width:148px;display:flex;flex-wrap:wrap;gap:5px;align-items:center}
kbd.t{display:inline-block;min-width:26px;text-align:center;background:#fff;color:#2a2047;border:2px solid #5a4a8a;border-bottom-width:5px;border-radius:8px;padding:2px 9px;font:700 18px Rubik,sans-serif}
#lecon{position:fixed;left:50%;top:84px;transform:translateX(-50%);z-index:3;pointer-events:none;display:flex;align-items:center;gap:14px;background:linear-gradient(#f8ebc9,#ecd39d);color:#2a1a10;border:3px solid #6b3f22;border-radius:12px;padding:11px 22px;font-size:21px;font-weight:700;box-shadow:0 8px 22px #0009;max-width:calc(100% - 28px);box-sizing:border-box}#lecon[hidden]{display:none}#lecon.ok{background:#bfeccb;border-color:#2c7a4b}#lecon kbd.t{font-size:23px;animation:touche 1s ease-in-out infinite}
@keyframes touche{50%{transform:translateY(4px);border-bottom-width:2px}}@media(prefers-reduced-motion:reduce){#lecon kbd.t,#tact .ici{animation:none}}#tact .ici{border-color:#ffd34d;box-shadow:0 0 0 6px #ffd34d66;animation:ici 1s ease-in-out infinite}@keyframes ici{50%{box-shadow:0 0 0 14px #ffd34d00}}
#tact>div:first-child{position:relative}#tact #tz{position:absolute;left:50%;bottom:calc(100% + 10px);margin-left:-29px;width:58px;height:58px}
.depart button.moi{outline:5px solid #35c9b5;outline-offset:3px}
@media(max-height:460px){#lecon{top:62px;font-size:17px;padding:6px 14px}#lecon kbd.t{font-size:18px}.cmds{grid-template-columns:1fr 1fr}.cmds li{font-size:16px;padding:4px 10px}.cmds b{min-width:104px}}
@media(min-width:700px){.cmds{grid-template-columns:1fr 1fr}}@media(max-width:520px){.cmds b{min-width:92px}.cmds li{font-size:17px}}@media(pointer:coarse) and (orientation:portrait){#dit{left:136px;right:10px;width:auto;max-width:none;transform:none;bottom:114px;font-size:16px;padding:8px 10px}}
</style>"""
i=s.rindex("</style>");s=s[:i]+css+s[i+8:]
r("e.ms=Math.max(e.ms,1300+e.t.length*55)","e.ms=Math.max(e.ms,1700+e.t.length*68)")
# 21 : la musique se tait pendant la pause et reprend au même endroit ; régler la musique la fait entendre
r("style:'auto',joue(){if(this.on||muet)return;","style:'auto',pause_:0,joue(){if(this.on||muet||this.pause_)return;")
r("document.querySelectorAll('[data-m]').forEach(b=>b.setAttribute('aria-pressed',b.dataset.m===k));this.joue()}","document.querySelectorAll('[data-m]').forEach(b=>b.setAttribute('aria-pressed',b.dataset.m===k));this.pause_=0;this.joue()}")
r("if(instru.on||instru.lit_)return;if(!musique.on)","if(instru.on||instru.lit_)return;if($('pan').hidden&&!fermant)musique.pause_=0;if(musique.pause_)return;if(!musique.on)")
r("i.oninput=()=>{o.vol=i.value/100;","i.oninput=()=>{if(o===musique&&musique.pause_){musique.pause_=0;musique.joue()}o.vol=i.value/100;")
r("try{suite?.()}finally{ligne.suit()}","try{suite?.()}finally{if(p.hidden&&musique.pause_){musique.pause_=0;if(!instru.on&&!instru.lit_)musique.joue()}ligne.suit()}")
# 25 : les commandes en grand dans la pause, et un apprentissage au premier départ
r("const commandes_={saute:0,","""const touche_c=(...L)=>L.flatMap((t,i)=>i?[' ',el('kbd',t,'t')]:[el('kbd',t,'t')]);
const commandes_={saute:0,
 // chaque action, avec ce qu'il faut presser selon l'appareil ; un pouvoir n'apparaît qu'une fois obtenu
 liste(){const m=manette.active(),d=!m&&matchMedia('(pointer:coarse)').matches,n=k=>[manette.nomme(k)],s=window.partie,p=s?.p||{};
  return[['Courir',m?['Croix ←','Croix →']:d?['◀','▶']:['←','→']],['Sauter',m?n('s'):d?['Saut']:['Espace','↑'],'Reste appuyé : plus haut'],['Se baisser',m?['Croix ↓']:d?['▼']:['↓'],'En courant : une glissade'],['Libérer la lumière',m?n('e'):d?['La sphère']:['V']],
   ...(s?.fronde||p.lumiere&&OMBRES?[['Lancer',m?n('l'):d?[$('tl').textContent]:['X']]]:[]),...(p.bouclier?[['Bouclier',m?n('b'):d?['Le bouclier']:['C']]]:[])]},
 table(){const u=el('ul',null,'cmds');for(const[t,k,x]of this.liste()){const l=el('li'),b=el('b');b.append(...touche_c(...k));l.append(b,el('span',t));if(x){const i=el('small',x);i.style.opacity='.8';l.lastChild.append(el('br'),i)}u.append(l)}return u},""")
r("c.append(el('p',commandes_.texte()));const b=el('button','Reprendre','go');","musique.pause_=1;musique.arrete();c.append(commandes_.table());const b=el('button','Reprendre','go');")
i=s.index("{ // le rappel des touches, au tout début de la visite");j=s.index("400)}",i)+5
s=s[:i]+"""{ // apprendre en jouant : une commande à la fois, tout au début de la visite ; chacune s'efface dès qu'elle est faite
 const p=el('div');p.id='lecon';p.hidden=true;p.setAttribute('role','status');document.body.append(p);let n=0,vu=-1,fait=0,app='',depuis=0;
 const E=[[0,'courir',s=>Math.abs(s.h.body.velocity.x)>120,'gd'],[1,'sauter',s=>s.h.body.velocity.y<-300,'s'],[1,'rester appuyé pour sauter plus haut',s=>s.monte&&s.time.now-s.tsaut>260,'s'],[2,'se baisser',s=>s.bas,'z']];
 const lu=()=>{try{return localStorage.lecon||localStorage.sanschoix}catch{return 1}},fin=()=>{n=E.length;p.hidden=true;try{localStorage.lecon=1}catch{}};
 commandes_.apprend=()=>{try{localStorage.removeItem('lecon')}catch{}n=0;vu=-1;fait=0};
 setInterval(()=>{const s=window.partie,ok=s?.scene?.key==='jerusalem'&&!s.busy&&s.h?.body&&$('titre').hidden&&$('pan').hidden&&$('intro').hidden&&n<E.length&&!lu();document.querySelectorAll('#tact .ici').forEach(b=>{if(!ok||fait)b.classList.remove('ici')});if(!ok){p.hidden=true;return}
  if(s.h.x>3200)return fin();const e=E[n],m=manette.active()?'m':matchMedia('(pointer:coarse)').matches?'d':'c';
  if(fait){if(performance.now()>fait){fait=0;if(++n>=E.length)fin()}return}
  if(vu!==n||app!==m||p.hidden){vu=n;app=m;depuis=performance.now();p.classList.remove('ok');p.replaceChildren(...touche_c(...commandes_.liste()[e[0]][1]),el('span',e[1]));p.hidden=false;if(m==='d')for(const k of e[3])document.querySelector('#tact [data-k='+k+']')?.classList.add('ici')}
  if(e[2](s)&&performance.now()-depuis>500){p.classList.add('ok');p.append(el('b','✓'));son(784,.12,'sine',.07,1.3);fait=performance.now()+800}},60)}"""+s[j:]
r("<ul id=\"clav\"><li><kbd>←</kbd> <kbd>→</kbd> ou <kbd>Q</kbd> <kbd>D</kbd> courir</li>","<ul id=\"clav\"><li><kbd>←</kbd> <kbd>→</kbd> ou <kbd>Q</kbd> <kbd>D</kbd> courir</li><li><kbd>↓</kbd> ou <kbd>S</kbd> : se baisser</li>")
# 32 : le bouton « se baisser » sur téléphone
r("<div id=\"tact\"><div>","<div id=\"tact\"><div><button data-k=\"z\" id=\"tz\" aria-label=\"Se baisser\"><svg viewBox=\"0 0 24 24\"><path d=\"M4 8h16l-8 10z\" fill=\"#fff4dc\"/></svg></button>")
r("const T={g:0,d:0,s:0,l:0,b:0};","const T={g:0,d:0,s:0,l:0,b:0,z:0};")
r("of'gdslb'","of'gdslbz'",4)
# 22 : « Commencer » demande toujours qui part ; le choix précédent est entouré
r("if(vue||!A3)return va();if(moi)return intro(va);","const suite=()=>vue||!A3?va():intro(va);let sans=0;try{sans=localStorage.sanschoix}catch{}if(!A3||sans)return suite();")
r("son(660,.2);fermer(()=>intro(va))};d.append(b)","son(660,.2);fermer(suite)};if(moi&&(elle_()?'elle':'toi')===k)b.classList.add('moi');d.append(b)")
# 31 : A valide et B revient en arrière dans les menus, y compris sur Mega Drive et Nintendo où A n'est pas en bas
r("l:['b2','b1'],x:['b3','b8'],b:['b4','b6'],e:['b5','b7'],st:['b9']}","v:['b0'],l:['b2','b1'],x:['b3','b8'],b:['b4','b6'],e:['b5','b7'],st:['b9']}",2)
r("s:['b1','b5'],r:['b2'],l:['b2'],","s:['b1','b5'],v:['b2'],r:['b1'],l:['b2'],")
r(" const NOMS={std:['Bouton du bas','Bouton de droite','bouton de gauche','gâchette'],sony:['Croix','Rond','carré','gâchette'],sega:['B ou C','A','A','bas'],perso:['Ton bouton de saut','Ton bouton de retour','ton bouton de tir','bas']};",
  " PLANS.nin={...PLANS.std,v:['b1'],r:['b0'],l:['b2']};\n const NOMS={std:['Bouton du bas (A)','Bouton de droite (B)','bouton de gauche','gâchette','Bouton du bas (A)'],nin:['B','B','Y','gâchette','A'],sony:['Croix','Rond','carré','gâchette','Croix'],sega:['B ou C','B','A','bas','A'],perso:['Ton bouton de saut','Ton bouton de retour','ton bouton de tir','bas','Ton bouton pour valider']};")
r("plan=q||(sega?PLANS.sega:p.mapping==='standard'?PLANS.std:","const nin=p.mapping==='standard'&&(/^057e/.test(n)||/nintendo|joy-con|pro controller/i.test(p.id));if(q&&!q.v){q.v=sega?['b2']:nin?['b1']:q.s;if(q.r?.some(e=>q.v.includes(e)))q.r=sega?['b1']:nin?['b0']:q.r}plan=q||(sega?PLANS.sega:nin?PLANS.nin:p.mapping==='standard'?PLANS.std:")
r("noms=q?NOMS.perso:sega?NOMS.sega:","noms=q?NOMS.perso:sega?NOMS.sega:nin?NOMS.nin:")
r("s:L(x(0)),r:L(x(1)),","s:L(x(0)),v:L(x(0)),r:L(x(1)),")
r("noms[0]+' : sauter et valider. '+noms[1]+' : retour. Start : pause. '","noms[0]+' : sauter. '+noms[4]+' : valider. '+noms[1]+' : retour. Start : pause. '")
r("['z','Bas (menus, bouclier)'],['s','Sauter et valider'],","['z','Bas (menus, se baisser)'],['s','Sauter'],['v','Valider (menus)'],")
r("x!==e||q==='l'&&k==='r'","x!==e||(q==='v'?k!=='r':k==='v'&&q!=='r')||q==='r'&&k==='s'||q==='s'&&k==='r'||q==='l'&&k==='r'")
r("if(neuf('s')||neuf('d'))$('introv').click()","if(neuf('v')||neuf('d'))$('introv').click()")
r("if(neuf('s'))valide(z);","if(neuf('v'))valide(z);")
r("b:A.b||A.z&&!A.g&&!A.d};if(neuf('s')&&partie.gel)","b:A.b||!!partie.p?.bouclier&&noms===NOMS.sega&&!six&&A.z&&!A.g&&!A.d,z:A.z};if((neuf('s')||neuf('v'))&&partie.gel)")
