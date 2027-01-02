# ticket 254 : les panneaux ne cachent plus ni un texte ni une porte.
# - Béthesda : la première et la dernière énigme s'écartent de la porte qu'elles recouvraient.
# - Les annonces du haut (« Psaume 119 : 1 / 52 », « Esprit Saint », « Amour »…) cherchent une place libre
#   quand un texte du décor, un parchemin ou une phrase se trouve dessous.
def r(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:120])
    s=s.replace(a,b)
r("s1=tx(1610,690,'')","s1=tx(1525,690,'')")
r("[['larmes',1480,850],['maladies',1610,850],['victoires',1740,850]]","[['larmes',1395,850],['maladies',1525,850],['victoires',1655,850]]")
r("const s4=tx(7850,690,","const s4=tx(7790,690,")
r("[['trois',7720,850],['cinq',7850,850],['sept',7980,850]]","[['trois',7660,850],['cinq',7790,850],['sept',7920,850]]")
r(" setInterval(place,140);\n",
""" const M=(o,x,y)=>({x:o.x-x,y:o.y-y,w:o.w+2*x,h:o.h+2*y}),avis=()=>{
  const A=['gagne','plusesprit','fruit'].map(i=>document.getElementById(i)).filter(e=>e&&e.classList.contains('vu')&&e.getAnimations().some(a=>a.playState==='running'));
  for(const i of['gagne','plusesprit','fruit']){const e=document.getElementById(i);if(e&&e.pose254&&!A.includes(e)){e.style.removeProperty('top');e.style.removeProperty('bottom');e.pose254=0}}
  if(!A.length||!window.partie||partie.busy)return;
  const R=genes().map(o=>M(o,18,12)),c=partie.cameras.main,v=c.worldView,j=partie.game.canvas.getBoundingClientRect(),k=j.width/v.width;
  for(const o of partie.children.list)if(o.type==='Container'&&o.visible&&o.alpha>.1){const b=o.getBounds(),x=j.left+(b.x-v.x)*k,y=j.top+(b.y-v.y)*k;if(b.width>0&&b.width*k<innerWidth*.92&&x<innerWidth&&x+b.width*k>0)R.push({x:x,y:y,w:b.width*k,h:b.height*k})}
  if(!D.classList.contains('off')&&D.textContent.trim()){const b=D.getBoundingClientRect();R.push({x:b.left,y:b.top,w:b.width,h:b.height})}
  for(const e of A){const b=e.getBoundingClientRect(),P=R.filter(o=>o.x<b.right+6&&o.x+o.w>b.left-6),f=y=>P.reduce((n,o)=>n+rec({x:b.left,y:y,w:b.width,h:b.height},o),0),s0=f(b.top);
   if(s0>1){let m=b.top,ms=s0;for(const o of P)for(const y of[o.y+o.h+4,o.y-b.height-4]){if(y<60||y>innerHeight*.72)continue;const s1=f(y);if(s1<ms-1||s1<ms+1&&Math.abs(y-b.top)<Math.abs(m-b.top)){m=y;ms=s1}}
    if(m!==b.top){e.style.setProperty('top',Math.round((parseFloat(getComputedStyle(e).top)||0)+m-b.top)+'px','important');e.style.setProperty('bottom','auto','important');e.pose254=1}}
   R.push(M({x:b.left,y:e.getBoundingClientRect().top,w:b.width,h:b.height},4,4))}};
 setInterval(()=>{place();avis()},140);
""")
