# iPhone : aucun geste du téléphone (sélection, loupe, défilement élastique) ne doit prendre un doigt posé ; et ?tactile affiche pourquoi une flèche s'éteint (rien n'est envoyé)
def r(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:100])
    s=s.replace(a,b)
r("html{-webkit-touch-callout:none}","html{-webkit-touch-callout:none}html,body{overscroll-behavior:none}body :not(input,textarea){-webkit-user-select:none;user-select:none;-webkit-touch-callout:none}#tact,#tact div,#tact button,#jeu,#jeu *{touch-action:none}#tactile_{position:fixed;left:8px;right:8px;top:max(96px,calc(env(safe-area-inset-top) + 80px));z-index:9;pointer-events:none;background:#000c;color:#fff;font:600 14px/1.45 system-ui,sans-serif;padding:8px 10px;border-radius:10px;white-space:pre-line}#tactile_ b{color:#ff8f7a}")
r("{const nes=new Map();const B=k=>","""{const nes=new Map();let note=()=>{};
 if(/[?&]tactile\\b/.test(location.search)){const L=[],debut=new Map(),brut=[];let bo=0,im=0,av=performance.now(),perdu=null;
  const ios=(/OS (\\d+)[_.](\\d+)/.exec(navigator.userAgent)||[]).slice(1).join('.'),ou_=(window.top!==window?'dans une autre page':navigator.standalone?'icône d’accueil':'navigateur')+(ios?', iOS '+ios:'')+(/Version\\/([\\d.]+)/.exec(navigator.userAgent)?.[1]?', Safari '+/Version\\/([\\d.]+)/.exec(navigator.userAgent)[1]:'');
  const montre_=()=>{if(!bo){bo=document.createElement('div');bo.id='tactile_';document.body.append(bo)}bo.replaceChildren('Test du tactile ('+ou_+')\\nGarde le pouce sur une flèche.',...L.slice(-4).flatMap(([t,m])=>['\\n',m?Object.assign(document.createElement('b'),{textContent:t}):t]))};
  (function tour(t){im=Math.max(im*.98,t-av);av=t;requestAnimationFrame(tour)})(performance.now());
  for(const n of['touchstart','touchmove','touchend','touchcancel','pointerdown','pointerup','pointercancel','blur','resize','scroll','contextmenu','selectionchange','gesturestart'])(n==='selectionchange'?document:window).addEventListener(n,e=>{const t=performance.now();if(n!=='touchmove'||brut.at(-1)?.[0]!==n)brut.push([n+(e.touches?e.touches.length:''),t]);if(brut.length>30)brut.shift();if(perdu&&n==='touchmove'&&t-perdu>60){L.push(['   le doigt était encore posé : il bouge '+((t-perdu)/1000).toFixed(1)+' s après',1]);perdu=null;montre_()}if(perdu&&n==='touchstart')perdu=null},true);
  note=(quoi,id,k)=>{const t=performance.now();if(quoi==='pose'){debut.set(id,t);return}if(k!=='g'&&k!=='d')return;const d=(t-(debut.get(id)??t))/1000,normal=quoi==='touchend';perdu=t;L.push([(normal?'Levé':'ÉTEINT')+' après '+d.toFixed(1)+' s : '+quoi+' ; avant : '+brut.slice(-5).map(([n,q])=>n+' '+Math.round(t-q)).join(', ')+' ; image '+Math.round(im)+' ms',!normal]);im=0;montre_()};
  if(document.body)montre_();else addEventListener('DOMContentLoaded',montre_)}
 document.addEventListener('selectionchange',()=>{const q=getSelection?.();if(q&&!q.isCollapsed&&$('titre').hidden&&$('pan').hidden&&!/^(TEXTAREA|INPUT)$/.test(document.activeElement?.tagName))q.removeAllRanges()});
 const B=k=>""")
r("doigts.set(e.pointerId,k);if(k==='s'){T.sj=1","doigts.set(e.pointerId,k);note('pose',e.pointerId);if(k==='s'){T.sj=1")
r("=>'t'+t.identifier===id)){doigts.delete(id)","=>'t'+t.identifier===id)){note('absent de la liste ('+e.type+')',id,doigts.get(id));doigts.delete(id)")
r("lache(f);ou.delete(f.pointerId)}trie(e)","note(n,f.pointerId,doigts.get(f.pointerId));lache(f);ou.delete(f.pointerId)}trie(e)")
r("Math.hypot(a-x,b-y)<30){doigts.delete(id)","Math.hypot(a-x,b-y)<30){note('pointerup seul',id,doigts.get(id));doigts.delete(id)")
r("if(document.hidden){doigts.clear();ou.clear()","if(document.hidden){for(const[id,k]of doigts)note('page cachée',id,k);doigts.clear();ou.clear()")
