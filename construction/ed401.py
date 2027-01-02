# tickets 265 et 273 : le puzzle du parchemin brisé.
# 265 : dans une fenêtre basse, le titre et la consigne se resserrent et le puzzle prend la place libre.
# 273 (décision de Victor, 1er janvier 2027) : trois cartes courtes avant le premier puzzle, selon la commande
# vraiment utilisée ; on peut les passer, elles ne reviennent pas d'elles-mêmes, et « ? » les remontre dans tout puzzle.
def r(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:120])
    s=s.replace(a,b)
r("@media(pointer:fine){#tact.derriere button{opacity:.38}",
""".puzt{display:flex;align-items:center;justify-content:space-between;gap:12px}.puzt h2{margin:0}#carte .puzaide{flex:none;width:44px;height:44px;min-height:44px;padding:0;border-radius:50%;background:#ffd34d;color:#2a2047;font-weight:800;font-size:22px;line-height:1}
.cartes3{display:none;flex-direction:column;justify-content:center;gap:12px;grid-column:1/-1}#carte.aide3>*{display:none!important}#carte.aide3>.cartes3{display:flex!important}
.cartes3 .vue{display:flex;align-items:center;justify-content:center;gap:28px;flex-wrap:wrap}.cartes3 .vue p{flex:1 1 230px;max-width:420px;margin:0;font-size:19px;line-height:1.4}.cartes3 h2{margin:0}
.cartes3 .mini{display:grid;grid-template-columns:repeat(3,64px);gap:4px}.cartes3 canvas{display:block;width:100%;border-radius:5px}.cartes3 .deux2{display:flex;gap:26px}.cartes3 .deux2 canvas,.cartes3 .un canvas{width:96px}
.cartes3 .deux2 canvas{animation:va3 2.8s ease-in-out infinite}.cartes3 .deux2 canvas+canvas{animation-name:vient3}@keyframes va3{0%,25%{transform:none}55%,100%{transform:translateX(122px)}}@keyframes vient3{0%,25%{transform:none}55%,100%{transform:translateX(-122px)}}
.cartes3 .un{display:flex;gap:16px;align-items:center}.cartes3 .un canvas.bon{outline:4px solid #e0a52a}
.cartes3 .bas3{display:flex;align-items:center;justify-content:space-between;gap:12px;margin-top:4px}.cartes3 .bas3 span{font-weight:700;color:#a83417}#carte .cartes3 button{min-height:46px}#carte .cartes3 button:not(.go){background:linear-gradient(#efe0ba,#e0c892);border:2px solid #b98d4e;color:#3a2418;padding:6px 18px}
@media(prefers-reduced-motion:reduce){.cartes3 .deux2 canvas{animation:none}}
@media(max-width:480px){.cartes3 .vue{flex-direction:column;gap:16px}.cartes3 .vue p{flex:none}}
@media(max-height:460px){#carte:has(.eclats){padding:10px 24px 12px;gap:6px 24px}#carte:has(.eclats) .rappel-modale{display:none}#carte:has(.eclats) h2{font-size:23px}#carte:has(.eclats) p{font-size:15px;line-height:1.3;margin:4px 0}#carte:has(.eclats) .puzaide{width:38px;height:38px;min-height:38px;font-size:19px}#carte .eclats{width:min(100%,calc((100dvh - 190px)*1.667))}.cartes3{gap:6px}.cartes3 .mini{grid-template-columns:repeat(3,54px)}.cartes3 .deux2 canvas,.cartes3 .un canvas{width:84px}#carte:has(.eclats) .cartes3 .vue p{font-size:17px}}
@media(max-height:350px){.cartes3 .mini{grid-template-columns:repeat(3,44px)}#carte .cartes3 .bas3{margin:0}#carte .cartes3 button{min-height:40px;padding:6px 16px}}
@media(max-height:460px) and (min-aspect-ratio:3/2){#carte.deux:has(.eclats){grid-template-columns:minmax(0,1fr) minmax(0,2.4fr)}#carte .eclats{width:min(100%,calc((100dvh - 96px)*1.667))}}
@media(pointer:fine){#tact.derriere button{opacity:.38}""")
r(" fragment_(N,de){if(N===9)",
r""" // les trois cartes : le but, le geste, la réussite. src : le dessin entier ; o : l'ordre mélangé des éclats
 cartes3_(c,src,o,fin){const A=manette.active()?'manette':geste3_.k,T3=[['Le but','Ce parchemin est cassé en six éclats mélangés. Remets-les à leur place pour retrouver le dessin.'],
   ['Déplacer un éclat',A==='manette'?'Avec la croix, choisis un éclat et valide avec '+manette.nomme('v')+'. Choisis-en un autre et valide : ils échangent leur place.':A==='clavier'?'Choisis un éclat avec les flèches, puis Entrée. Choisis-en un autre, puis Entrée : ils échangent leur place. La souris marche aussi.':A==='tactile'?'Avec le doigt, glisse un éclat sur un autre : ils échangent leur place. Tu peux aussi toucher l’un, puis l’autre.':'Glisse un éclat sur un autre avec la souris : ils échangent leur place. Tu peux aussi cliquer l’un, puis l’autre.'],
   ['Réussir','Un éclat bien placé a un bord doré. Quand les six sont à leur place, le dessin se recolle tout seul.']];
  const im=(k,cl)=>{const v=el('canvas',null,cl);v.width=200;v.height=180;v.getContext('2d').drawImage(src,(k%3)*200,(k/3|0)*180,200,180,0,0,200,180);return v},
   dessins=[()=>{const d=el('div',null,'mini');d.append(...o.map(k=>im(k)));return d},()=>{const d=el('div',null,'deux2');d.append(im(o[0]),im(o[1]));return d},()=>{const d=el('div',null,'un');d.append(im(o.find((k,i)=>k===i)??0,'bon'));return d}];
  const C=el('div',null,'cartes3');let n=0;
  const finir=()=>{try{localStorage.puzzleAppris=1}catch{}C.remove();c.classList.remove('aide3');c.style.minHeight='';c.querySelector('.rappel-modale')?.remove();rappelModale_(c);$('pan').scrollTop=0;fin()},
   montre=()=>{const[t,x]=T3[n],v=el('div',null,'vue'),b=el('div',null,'bas3'),p=el('button','Passer'),s=el('button',n<2?'Suivant →':'À toi !','go');v.append(dessins[n](),el('p',x));p.type=s.type='button';p.onclick=finir;s.onclick=()=>{if(++n>2)finir();else{froisse(.3);montre()}};b.append(p,el('span',(n+1)+' / 3'),s);C.replaceChildren(el('h2',t),v,b);s.focus({preventScroll:true})};
  if(c.offsetHeight>60&&!c.classList.contains('aide3'))c.style.minHeight=c.offsetHeight+'px';c.append(C);c.classList.add('aide3');montre();setTimeout(()=>C.isConnected&&C.querySelector('.go')?.focus({preventScroll:true}),0)}
 fragment_(N,de){if(N===9)""")
r("con=el('p',k);gau.append(c.firstChild,con);c.append(gau);",
  "con=el('p',k),ht=el('div',null,'puzt'),q3=el('button','?','puzaide');q3.type='button';q3.setAttribute('aria-label','Revoir comment faire le puzzle');ht.append(c.firstChild,q3);gau.append(ht,con);c.append(gau);")
r("bravo('Magnifique !');fini=1;con.remove();","bravo('Magnifique !');fini=1;con.remove();q3.remove();")
r("  pose();c.append(g)},de)}",
  "  pose();c.append(g);const aide3=()=>this.cartes3_(c,src,o,()=>g.children[ou]?.focus({preventScroll:true}));q3.onclick=()=>{if(!fini&&!c.classList.contains('aide3'))aide3()};let vu3=1;try{vu3=localStorage.puzzleAppris}catch{}if(!vu3)aide3()},de)}")
# la dernière commande utilisée : doigt, souris ou clavier (la manette est reconnue à part)
r("const rappelModale_=c=>{",
  "const geste3_={k:matchMedia('(pointer:coarse)').matches?'tactile':'souris'};addEventListener('keydown',()=>{geste3_.k='clavier'},true);addEventListener('pointerdown',e=>{geste3_.k=e.pointerType==='touch'?'tactile':'souris'},true);\n"
  "const rappelModale_=c=>{")
