// Suite de modeles.html : exécuté dans la page du jeu.
(()=>{const dodo=t=>new Promise(f=>setTimeout(f,t)),attends=async(f,ms=90000)=>{const t=performance.now();for(;;){try{const v=f();if(v)return v}catch{}if(performance.now()-t>ms)throw Error('trop long');await dodo(80)}};
const st=document.createElement('style');st.textContent='body>*:not(#visio){visibility:hidden!important}#visio{position:fixed;inset:0;z-index:99999;background:#5d6478;touch-action:none;cursor:grab}#visio canvas{display:block}#visio p{position:absolute;left:12px;bottom:8px;margin:0;color:#fff;font:14px system-ui,sans-serif;text-shadow:0 1px 3px #000;pointer-events:none}';document.head.append(st);
const boite=document.createElement('div');boite.id='visio';const mot=document.createElement('p');mot.textContent='Le jeu se charge…';boite.append(mot);document.body.append(boite);
let T,D,rd,sc,piv,cam,R=1,ry=-.5,rx=.15,zoom=1,cx=0,cy=0,libre=false,anime=null,bouge=true,retour=null,scene=null,vitesse=1,vt=0;
const prete=(async()=>{await attends(()=>__jeu('typeof partie!=="undefined"&&!!partie.m'));await __jeu('persos').tous?.catch?.(()=>{});T=await import('https://cdn.jsdelivr.net/npm/three@0.187.0/build/three.module.js');D=await attends(()=>__jeu('D3'));
 await attends(()=>{const j=document.getElementById('jouer');return !j||!j.disabled});document.getElementById('jouer')?.click();await dodo(500);
 rd=new T.WebGLRenderer({antialias:true});rd.setPixelRatio(Math.min(2,devicePixelRatio));boite.prepend(rd.domElement);
 cam=new T.PerspectiveCamera(20,1,1,1e4);const taille=()=>{rd.setSize(innerWidth,innerHeight);cam.aspect=innerWidth/innerHeight;cam.updateProjectionMatrix()};addEventListener('resize',taille);taille();
 let der=performance.now();const tour=t=>{requestAnimationFrame(tour);const dt=Math.min(50,t-der);der=t;if(!scene||document.hidden)return;vt+=dt*vitesse;
  if(bouge&&anime)try{anime(vt,dt*vitesse)}catch(e){console.log('mouvement',e.message);anime=null}
  if(!libre){const d=R*5.9/zoom*Math.max(1,.9/cam.aspect);sc.rotation.set(0,0,0);piv.rotation.set(rx,ry,0);cam.position.set(-cx,-cy,d);cam.near=d*.05;cam.far=d*8+R*8;cam.lookAt(-cx,-cy,0)}
  else{const d=1500/zoom;cam.position.set(cx+Math.sin(ry)*Math.cos(rx)*d,cy+Math.sin(rx)*d,Math.cos(ry)*Math.cos(rx)*d);cam.near=10;cam.far=12000;cam.lookAt(cx,cy,0)}
  cam.updateProjectionMatrix();rd.render(scene,cam)};requestAnimationFrame(tour)})();
// gestes : un doigt ou la souris tourne, deux doigts ou Maj déplace, molette ou pincement rapproche
const P=new Map();let ec=0;boite.addEventListener('pointerdown',e=>{P.set(e.pointerId,[e.clientX,e.clientY]);boite.setPointerCapture(e.pointerId);ec=0;e.stopPropagation()},true);
boite.addEventListener('pointermove',e=>{const p=P.get(e.pointerId);if(!p)return;const dx=e.clientX-p[0],dy=e.clientY-p[1];p[0]=e.clientX;p[1]=e.clientY;const u=(libre?1500*.36:R*2.1)/zoom/innerHeight/P.size;
 if(P.size>1){const[a,b]=[...P.values()],n=Math.hypot(a[0]-b[0],a[1]-b[1]);if(ec)zoome(n/ec);ec=n}
 if(P.size>1||e.shiftKey||e.buttons===2||libre&&!e.altKey){cx+=(libre?-1:1)*dx*u;cy+=(libre?1:-1)*dy*u}else{ry+=dx*.01;rx=Math.max(-1.4,Math.min(1.4,rx+dy*.01))}},true);
for(const n of['pointerup','pointercancel'])boite.addEventListener(n,e=>{P.delete(e.pointerId);ec=0},true);boite.addEventListener('contextmenu',e=>e.preventDefault());
const zoome=k=>{zoom=Math.max(libre?.25:.4,Math.min(12,zoom*k))};boite.addEventListener('wheel',e=>{e.preventDefault();zoome(Math.exp(-e.deltaY*.0015))},{passive:false});
const studio=M=>{sc=new T.Scene();sc.background=new T.Color('#5d6478');const s=new T.DirectionalLight('#fff1d8',2.4);s.position.set(-420,700,800);sc.add(new T.HemisphereLight('#fff6e6','#6a5a80',1.7),s);const de=new T.Group();piv=new T.Group();piv.add(de);sc.add(piv);for(const o of M)de.add(o);sc.updateMatrixWorld(true);const B=new T.Box3();
 de.traverse(o=>{if(o.isMesh&&o.visible&&o.renderOrder!==2&&!o.isSprite&&!(o.material?.map&&o.material.depthWrite===false&&!o.userData.de))B.expandByObject(o)});if(B.isEmpty())throw Error('modèle vide');const c=B.getCenter(new T.Vector3()),z=B.getSize(new T.Vector3());de.position.copy(c).negate();R=Math.max(Math.hypot(z.x,z.z),z.y)*.56+.02;scene=sc};
const va=async l=>{if(partie.scene.key!==l||!partie.h){partie.scene.start(l);await attends(()=>partie.scene.key===l&&partie.h&&!partie.busy)}await dodo(250);partie.physics.world.pause();partie.invu=1e12};
const refait=()=>D.rendu(Object.create(partie),performance.now(),16);
const FAIT={
 perso({n,anim}){const L=__jeu(`[TENUE,TENUE_F,...TENUES,...TROUPE.filter(t=>t.k!=='toi'&&t.k!=='elle').map(t=>t.q),{peint:'ange'},{peint:'geant'},{peint:'malade0'},{peint:'malade1'}]`),i=L.findIndex((q,i)=>(q.peint||'perso'+i)===n);if(i<0)throw Error('personnage inconnu');const m=__jeu('A3').bonhomme(L[i]),course=__jeu('course'),debout=__jeu('debout_'),baisse=__jeu('baisse_'),C=__jeu('CORPS_()');const sty=n==='heros'?'toi':n==='heroine'?'elle':n;let mode=anim||'auto';studio([m.g]);const baseY=m.g.position.y;
  const pose=t=>{if(mode==='marche')return course(t/900,.58,.12);if(mode==='course')return course(t/560,.95);if(mode==='baisse')return baisse(m,sty,1,0,false,t);if(mode==='glissade'){const l=-.42,A=m.jambes(.27,.36,.36,l),B=m.jambes(.3,.02,.02,l);return{j1:A.j1,p1:A.p1,j2:B.j2,p2:B.p2,e1:0,e2:0,l,t:.22,z:0,tw:0,tz:0,b1:-1.1,b2:.9,c1:.5,c2:.9,oa:.35,oj:.06,q:-1.2,v:0}}return t%8000<4000?debout(m,t,0):course(t/560,.9)};
  anime=(t,dt)=>{let w,h=0;if(mode==='saut'){const u=(t%2200)/2200;if(u<.2||u>.8)w=debout(m,t,0);else{const j=(u-.2)/.6;h=Math.sin(j*Math.PI)*.55;const d=Math.cos(j*Math.PI)*2.2,a=Math.max(0,-d),e=Math.max(0,d);w={j1:1.1*a+.55*e+.2,p1:1.3*a+.6*e+.2,j2:-.3*a-.15*e,p2:.4*a+.5*e+.2,b1:1.9*a+1.3*e,b2:-.7*a+.9*e,c1:.4,c2:.6,oa:.1*a+.3*e,l:.1,q:-1+e,m1:.15,m2:.15,e1:.3*a,e2:.6*a+.2*e,v:0}}}else w=pose(t);const k=1-Math.exp(-dt/60);for(const c in w)if(typeof w[c]==='number')C[c]=(C[c]||0)+(w[c]-(C[c]||0))*k;m.g.position.y=baseY+(mode==='saut'?h:0);m.pose({...C,f:t*.009,be:0})};
  window.anim=d=>{mode=d||'auto'}},
 async objet({l,n,anim}){await va(l);refait();const o=await attends(()=>partie.children.list.find(o=>o.texture?.key===n&&o.active),8000),m=D.OBJ[n](o),v=o.visible;o.visible=true;for(let i=0;i<40;i++)m.maj?.length&&m.maj(o,0,16);o.visible=v;m.g.visible=true;const p=m.g.position.clone(),sy0=o.scaleY;
  anime=m.maj?.length?(t,dt)=>{
   if(anim==='ecrase'){const p0=t%4200;o.scaleY=p0<3000?sy0:sy0*(1-.95*Math.max(0,Math.min(1,(p0-3000)/700)))}
   if(anim==='rugir'){if(!o._rug||t-o._rug>2400){o.rug=t;o._rug=t}if(!o._pat||t-o._pat>3600){o.pat=t;o._pat=t}}
   if(anim==='goliath'){const p0=t%7200;if(p0<5000){if(o.e===2){o.e=1;o.tb=0}}else if(o.e!==2){o.e=2;o.tb=t-(p0-5000)}o.leve=p0>1800&&p0<3800;o.va=p0<1800}
   m.maj(o,t,dt);
   m.g.visible=true;m.g.position.x=p.x;m.g.position.z=p.z}:null},
 async decor({l,n}){await va(l);const E=D.E,o={...E},A=[];for(const k in o)if(typeof o[k]==='function')E[k]=(...a)=>{A.push([k,a]);return o[k].apply(E,a)};try{refait()}finally{Object.assign(E,o)}
  // même tri que essais/t_inv.js : trois variantes au plus de chaque élément
  const vu={},nb={};let bon=null;for(const[k,a]of A){const c=k+'|'+JSON.stringify(a.slice(k==='maison'?6:4).filter(x=>typeof x!=='number'));if(vu[c]||(nb[k]||0)>=3)continue;vu[c]=1;nb[k]=(nb[k]||0)+1;if(k+(nb[k]>1?nb[k]:'')===n)bon=[k,a]}if(!bon&&n!=='plateforme')throw Error('élément introuvable');
  const L=D.LIEUX3,q=partie.lieu3||l,v=L[q];L[q]=()=>{bon?o[bon[0]].apply(E,[...bon[1]]):D.roc(0,0,220,34,{z0:-58,z1:42})};try{refait()}finally{L[q]=v}
  const M=D.scene().children.filter(o=>o.userData.st!==undefined&&o.isMesh||o.userData.de);for(let i=0;i<60&&M.some(o=>o.userData.de&&!o.material.map?.image?.width);i++)await dodo(50);for(const m of M)if(m.userData.de&&m.material.map)m.material.map.needsUpdate=true;studio(M)},
 async niveau({l}){await va(l);refait();libre=true;scene=D.scene();const s=partie.sols.find(s=>s[1]>200)||[0,600];cx=(partie.h?.x||400)+200;cy=-(partie.h?.y||s[1])+60;ry=.35;rx=.12;zoom=1}};
let suite=Promise.resolve();window.montre=q=>suite=suite.catch(()=>{}).then(async()=>{mot.textContent='Le jeu se charge…';await prete;scene=null;anime=null;vt=0;window.anim=null;libre=false;ry=-.5;rx=.15;zoom=1;cx=cy=0;mot.textContent='Le modèle arrive…';try{await FAIT[q.g](q);mot.textContent=q.g==='niveau'?'Glisser : avancer. Alt + glisser : tourner. Molette : approcher.':'Glisser : tourner. Molette ou pincer : approcher. Maj + glisser : déplacer.';return true}catch(e){console.log('montre',q.l,q.n,e.message);mot.textContent='Ce modèle ne s’affiche pas : '+e.message;return false}});
window.bouge=v=>{bouge=v};window.vitesse=v=>{vitesse=Math.max(.05,Math.min(1,Number(v)||1))};window.rejouer=()=>{vt=0};parent!==window&&parent.postMessage('modeles-prets','*');
if(parent===window&&location.hash)montre(JSON.parse(decodeURIComponent(location.hash.slice(1))))})();
