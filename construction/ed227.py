# tactile : on suit les doigts réellement posés (touches), plus les « pointeurs ». Sur iPhone, un appui long peut annuler le pointeur (pointercancel) alors que le pouce n'a pas bougé : le héros s'arrêtait.
def r(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:100])
    s=s.replace(a,b)
r("for(const n of['touchend','touchcancel'])addEventListener(n,e=>{const q=performance.now();if(!e.touches.length&&doigts.size)setTimeout(()=>{if(der_<q&&doigts.size){doigts.clear();montre()}},60)});",
"""const TOUCHE='ontouchstart'in window,ou=new Map(),faux=(t,type,e)=>({pointerId:'t'+t.identifier,pointerType:'touch',type,target:t.target,clientX:t.clientX,clientY:t.clientY,preventDefault(){if(e.cancelable)e.preventDefault()}}),
  // un doigt qui n'est plus sur l'écran ne commande plus, même si le téléphone a oublié de le dire
  trie=e=>{let n=0;for(const id of[...doigts.keys()])if(typeof id==='string'&&![...e.touches].some(t=>'t'+t.identifier===id)){doigts.delete(id);ou.delete(id);n=1}if(n)montre()};
 if(TOUCHE){const o={passive:false,capture:true};
  addEventListener('touchstart',e=>{trie(e);for(const t of e.changedTouches){ou.set('t'+t.identifier,[t.clientX,t.clientY]);prend(faux(t,'pointerdown',e))}},o);
  addEventListener('touchmove',e=>{for(const t of e.changedTouches){const f=faux(t,'pointermove',e);if(!doigts.has(f.pointerId))continue;f.preventDefault();ou.set(f.pointerId,[t.clientX,t.clientY]);suit(f)}},o);
  for(const n of['touchend','touchcancel'])addEventListener(n,e=>{for(const t of e.changedTouches){const f=faux(t,n==='touchend'?'pointerup':'pointercancel',e);if(doigts.has(f.pointerId))f.preventDefault();lache(f);ou.delete(f.pointerId)}trie(e)},o);
  // secours : le pointeur dit que ce doigt-là s'est levé, mais l'évènement tactile n'est pas venu
  addEventListener('pointerup',e=>{if(e.pointerType!=='touch')return;const x=e.clientX,y=e.clientY;setTimeout(()=>{for(const[id,[a,b]]of ou)if(doigts.has(id)&&nes.get(id)<e.timeStamp&&Math.hypot(a-x,b-y)<30){doigts.delete(id);ou.delete(id);montre();break}},80)},true);
  document.addEventListener('visibilitychange',()=>{if(document.hidden){doigts.clear();ou.clear();T.zv=0;montre()}})}""")
r("{let der_=0;const B=k=>","{const nes=new Map();const B=k=>")
r("prend=e=>{if(e.pointerType==='touch')der_=performance.now();if(!window.partie?.h","prend=e=>{nes.set(e.pointerId,performance.now());if(nes.size>40)nes.clear(),nes.set(e.pointerId,performance.now());if(!window.partie?.h")
r("addEventListener('pointerdown',prend,{passive:false});addEventListener('pointermove',e=>{const k=doigts.get(e.pointerId);if(k!=='g'&&k!=='d')return;const n=sens(e);if(n!==k){doigts.set(e.pointerId,n);montre()}});\n for(const n of['pointerup','pointercancel'])addEventListener(n,lache);addEventListener('blur',()=>{doigts.clear();T.zv=0;montre()});",
"const pas_=f=>e=>{if(TOUCHE&&e.pointerType==='touch')return;f(e)};addEventListener('pointerdown',pas_(prend),{passive:false});addEventListener('pointermove',pas_(e=>suit(e)));\n for(const n of['pointerup','pointercancel'])addEventListener(n,pas_(lache));addEventListener('blur',()=>{for(const id of[...doigts.keys()])if(typeof id!=='string')doigts.delete(id);T.zv=0;montre()});")
r(" lache=e=>{const k=doigts.get(e.pointerId);"," suit=e=>{const k=doigts.get(e.pointerId);if(k!=='g'&&k!=='d')return;const n=sens(e);if(n!==k){doigts.set(e.pointerId,n);montre()}},\n lache=e=>{const k=doigts.get(e.pointerId);")
# ni menu, ni loupe, ni sélection sur un appui long pendant le jeu
r("#tact svg{width:28px;height:28px}","#tact svg{width:28px;height:28px;pointer-events:none}html{-webkit-touch-callout:none}")
