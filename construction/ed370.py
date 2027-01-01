# cinématiques toujours peintes, même hors ligne (Victor, 01/01/2027) :
# - le jeu installé range les dessins en premier, saute un fichier qui échoue, le reprend ensuite, et complète ce qui manque à chaque lancement ;
# - une scène à qui il manque des dessins reste peinte avec ceux qui sont là, et se complète dès que les autres arrivent. L'ancien décor en 3D ne revient plus.
# Avec construction/sw.js : un dessin obtenu au deuxième essai (x.webp?1) est rangé sous son vrai nom.
def r(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:120])
    s=s.replace(a,b)
r("// jeu installé : on range aussi tous les décors et tous les psaumes, un par un, une fois par version\n",
  "// jeu installé : on range tous les fichiers, quatre à la fois, les dessins d'abord. Un échec n'arrête pas les suivants ; ce qui manque est repris plus tard\n")
r("const tout=async()=>{try{const v=await(await fetch('VERSION')).text();if(localStorage.horsligne===v)return;for(const f of await(await fetch('fichiers.json')).json())if(!(await fetch(f)).ok)return;localStorage.horsligne=v}catch{}};",
  """let inst=seul,range_=0;const manque=async F=>{const K=new Set((await(await caches.open('manuscrit-perdu-v1')).keys()).map(q=>{const u=new URL(q.url);return u.search?'':u.href}));return F.filter(f=>!K.has(new URL(f,location.href).href))},
 tout=async()=>{if(range_)return;range_=1;inst=true;try{navigator.storage?.persist?.().catch(()=>{});const v=await(await fetch('VERSION')).text(),F=await(await fetch('fichiers.json')).json(),rang=f=>['peints/','persos/','voix','ps/','musique/'].findIndex(p=>f.startsWith(p));
  F.sort((a,b)=>rang(a)-rang(b));let R=localStorage.horsligne===v?await manque(F):F;
  for(let k=0;R.length&&k<6;k++){if(k)await new Promise(f=>setTimeout(f,2500*2**k));const E=new Set;let i=0;await Promise.all([1,2,3,4].map(async()=>{while(i<R.length&&navigator.onLine){const f=R[i++];try{const q=await fetch(f);q.ok?await q.arrayBuffer():E.add(f)}catch{E.add(f)}}}));if(!navigator.onLine)return;const M=new Set(await manque(F));R=F.filter(f=>E.has(f)||M.has(f))}
  if(!R.length)localStorage.horsligne=v}catch{}finally{range_=0}};addEventListener('online',()=>{if(inst)setTimeout(tout,3000)});""")
# la scène peinte se contente des dessins arrivés
r("I=n=>peints.im.get(n).i,scene=el('canvas')","la=n=>!!peints.im.get(n)?.ok,I=n=>la(n)?peints.im.get(n).i:n.startsWith('fond_')?peints.brume():peints.rien,scene=el('canvas')")
r(" const gens=Object.entries(L.gens).map(([cle,p],i)=>({cle,...p,g0:p.g?1:0,n:peints.nom(cle),i,pose:'',t:-1e9,clin:1500+i*900}));let t0=0",
  " const poses=n=>Object.keys(PEINTS).filter(k=>k.length===n.length+1&&k.startsWith(n)&&la(k)).map(k=>k.slice(-1)),gens=Object.entries(L.gens).map(([cle,p],i)=>({cle,...p,g0:p.g?1:0,n:peints.nom(cle),i,pose:'',t:-1e9,clin:1500+i*900})).filter(g=>poses(g.n).length);let t0=0")
r("const il=(g,s)=>[...s].filter(q=>PEINTS[g.n+q])||[],","const il=(g,s)=>{const l=[...s].filter(q=>PEINTS[g.n+q]&&la(g.n+q));return l.length?l:poses(g.n)},")
r("const visage=(X,r,g,q,f,clin)=>{if(!r.P.at)return;","const visage=(X,r,g,q,f,clin)=>{if(!r.P.at||!la(g.n+q+'_b'))return;")
r(" // qui parle devient un nom de dessin\n",
  """ // dessin absent : rien ; fond absent : la peinture de Jérusalem très adoucie, ou à défaut un ciel du soir
 rien:(()=>{const c=el('canvas');c.width=c.height=8;return c})(),
 brume(){const e=this.charge('fond_jerusalem'),k=e.ok?'b1':'b0';if(this[k])return this[k];const c=this[k]=el('canvas'),x=c.getContext('2d');c.width=32;c.height=18;x.imageSmoothingQuality='high';const g=x.createLinearGradient(0,0,0,18);g.addColorStop(0,'#3a2a5e');g.addColorStop(.7,'#9a5a6a');g.addColorStop(1,'#5a3348');x.fillStyle=g;x.fillRect(0,0,32,18);if(e.ok){x.globalAlpha=.75;x.drawImage(e.i,0,0,32,18)}return c},
 // combien de dessins de ce lieu sont là
 combien(d){return(this.liste(d)||[]).filter(n=>this.im.get(n)?.ok).length},
 // qui parle devient un nom de dessin
""")
r("new Promise(f=>setTimeout(f,40000))]).then(()=>{attend=0;","new Promise(f=>setTimeout(f,navigator.onLine?40000:4000))]).then(()=>{attend=0;")
r("D=(peints.pret(li.d)?decorPeint:decor)(li.d,{f:li.f,f0:li.f0,vus:li.vus});","const nb_=peints.combien(li.d);D=(LIEUXP[li.d]?decorPeint:decor)(li.d,{f:li.f,f0:li.f0,vus:li.vus});if(!peints.pret(li.d))complete(li.d,D,nb_);")
r(" let attend=0;const avance=()=>{",""" // il manque des dessins : on les redemande, et la scène se redessine quand ils arrivent
 const complete=(d,D0,nb)=>peints.prepare([d]).then(()=>{if(fini||D!==D0)return;const m=peints.combien(d),p=peints.pret(d);if(m>nb){D=decorPeint(d,D0.o);D.cv.className=D0.cv.className;D0.cv.replaceWith(D.cv)}if(!p){const D1=D;setTimeout(()=>{if(!fini&&D===D1)complete(d,D1,m)},2500)}});
 let attend=0;const avance=()=>{""")
