# 2.5.0 : personnages en rendu « dessin animé » (cel-shading), ailes des anges, héroïne, cinématiques
r(" const M=(c,o={})=>new T.MeshStandardMaterial({color:c,roughness:.72,...o}),L=c=>new T.MeshBasicMaterial({color:c});",""" // hors des niveaux, les personnages sont peints à plat : une couleur, une ombre franche, un trait. Aucun reflet.
 let plat=0;const plate=(c,o)=>new T.ShaderMaterial({side:o.side??T.FrontSide,uniforms:{k:{value:new T.Color(c).multiplyScalar(1.14)}},vertexShader:'varying vec3 n;void main(){n=normalMatrix*normal;gl_Position=projectionMatrix*modelViewMatrix*vec4(position,1.);}',fragmentShader:'uniform vec3 k;varying vec3 n;void main(){vec3 m=normalize(n);if(!gl_FrontFacing)m=-m;float l=dot(m,vec3(-.46,.6,.655)),w=fwidth(l)*.8+.004;gl_FragColor=vec4(k*mix(vec3(.6,.5,.62),vec3(1.),smoothstep(-w,w,l-.02)),1.);\\n#include <colorspace_fragment>\\n}'});
 const M=(c,o={})=>plat?plate(c,o):new T.MeshStandardMaterial({color:c,roughness:.72,...o}),L=c=>new T.MeshBasicMaterial({color:c});""")
r(" function bonhomme(q){"," function bonhomme(q,pl=0){plat=pl;")
r("g.userData.perso=1;","g.userData.perso=1;g.userData.plat=pl;")
r("const contours=g=>{","const encre=contour.clone();encre.vertexShader=encre.vertexShader.replace('.0135','.022');encre.fragmentShader=encre.fragmentShader.replace('.075,.035,.06','.045,.014,.03');\n const contours=g=>{")
r("new T.Mesh(q.geometry,contour)","new T.Mesh(q.geometry,g.userData.plat?encre:contour)")
r("const meche=(pts,r,n=16,f=7,plat=1)=>{","const meche=(pts,r,n=16,f=7,aplati=1)=>{if(plat){f=14;n=Math.max(n,26)}")
r("(p.getZ(a)-o.z)*k*plat)","(p.getZ(a)-o.z)*k*aplati)")
r("new T.SphereGeometry(1,32,24)","new T.SphereGeometry(1,56,40)")
r("const h=hu*K*1.1,w=wu*K*1.1,cy=h/2-4*K;cam.left=-w/2;cam.right=w/2;cam.top=h/2;cam.bottom=-h/2;cam.updateProjectionMatrix();cam.position.set(0,cy+2.6,12);","const h=hu*K*1.1,w=wu*K*1.1,cy=h/2-4*K;cam.left=-w/2;cam.right=w/2;cam.top=h/2;cam.bottom=-h/2;cam.updateProjectionMatrix();cam.position.set(0,cy+(L[0]?.userData.plat?.9:2.6),12);")
r("cam.position.set(0,cy+2.600,12);cam.lookAt(0,cy,0);contours(o)","cam.position.set(0,cy+(o.userData.plat?.9:2.6),12);cam.lookAt(0,cy,0);contours(o)")
r("perso=(cle,q,x,y,h,ry,po={})=>{const m=A3.bonhomme(q);","perso=(cle,q,x,y,h,ry,po={})=>{const m=A3.bonhomme(q,1);")
r("mo=A3.bonhomme(p.q||TENUE);","mo=A3.bonhomme(p.q||TENUE,1);")
r("const m=A3.bonhomme(p.q||TENUE);m.g.rotation.y=.5;","const m=A3.bonhomme(p.q||TENUE,1);m.g.rotation.y=.5;")
r("const m=A3.bonhomme(p.q);m.g.rotation.y=.45;","const m=A3.bonhomme(p.q,1);m.g.rotation.y=.45;")
r("pose_=(x,q,p,ry,X,Y,h)=>{if(!A3)return;const m=A3.bonhomme(q),","pose_=(x,q,p,ry,X,Y,h,pl=0)=>{if(!A3)return;const m=A3.bonhomme(q,pl),")
# des ailes de plumes bien lisibles : un bras, de grandes plumes, puis deux rangs plus courts
a=s.index("  const ailes=[];if(q.ailes){");b=s.index("ailes.push(a)}}",a)+len("ailes.push(a)}}")
s=s[:a]+"""  const ailes=[];if(q.ailes){const pl=M(q.ailes),p2=M(teinte(q.ailes,q.z,.28)),p3=M(teinte(q.ailes,'#ffffff',.5));for(const x of[-1,1]){const a=gr(corps,x*.07,.3,-.17),bras=u=>[x*(.06+.62*u),.5*Math.sin(u*2.1)+.06,0],
   plume=(u,deg,l,w,mt,z)=>{const[X,Y]=bras(u),t=deg*Math.PI/180,o=m(bou,mt,a,X+x*Math.cos(t)*l*.46,Y+Math.sin(t)*l*.46,z,l*.5,w,.022);o.rotation.z=x>0?t:Math.PI-t};
   for(let i=0;i<7;i++){const k=i/6;plume(1-k*.62,18-k*92,.82-k*.26,.088,pl,-.05-i*.008)}for(let i=0;i<6;i++){const k=i/5;plume(.96-k*.72,2-k*84,.5-k*.1,.08,p2,.005-i*.004)}for(let i=0;i<6;i++){const k=i/5;plume(.95-k*.8,-14-k*66,.27,.07,p3,.04-i*.003)}
   m(trait_([0,.25,.5,.75,1].map(u=>{const b=bras(u);return[b[0],b[1]+.015,.05]}),.052,18),p3,a);ailes.push(a)}}"""+s[b:]
# ---- l'héroïne : même sac, même lampe, une grande tresse
r("const TENUE={v:'#25b8a5',","const TENUE={moi:1,v:'#25b8a5',")
r("\nfunction heros(c,ox,p,q0=TENUE)","\nconst TENUE_F={...TENUE,fille:1,coif:'tresse',c:'#3b2018',p:'#d99a6c',iris:'#6a4a1e',bas:'#3b3170',pieds:'#ff6b4a',e:'#ffb347'};\n// le visage du joueur dans les scènes : garçon ou fille, selon son choix\nconst elle_=()=>{let m='';try{m=localStorage.moi||''}catch{}return tresor.qui==='elle'||tresor.qui!=='toi'&&(m==='elle'||!m&&['ruth','anne'].includes(tresor.qui))},moi_=()=>elle_()?TENUE_F:TENUE,genre_=t=>elle_()?t.replace('tout petit','toute petite'):t;\nfunction heros(c,ox,p,q0=TENUE)")
r("toi=q===TENUE;","toi=!!q.moi;")
r("co=q.coif||(toi?'epis'","co=q.coif||(toi&&!fille?'epis'")
r("   if(co==='boucles')for(const[x,y,z,r]of","""   if(co==='tresse'){for(const[p,r]of[[[[.1,.25,.08],[.02,.32,.2],[-.13,.25,.225],[-.24,.08,.18],[-.265,-.07,.11]],.074],[[[.1,.25,.08],[.2,.25,.17],[.265,.1,.14],[.28,-.06,.08]],.056],[[[.05,.2,0],[-.12,.35,-.02],[-.27,.23,-.09],[-.29,.02,-.1]],.105],[[[.05,.2,0],[.19,.32,-.05],[.28,.17,-.1],[.29,-.02,-.1]],.1],[[[0,.2,-.05],[0,.35,-.16],[.03,.2,-.32],[.1,-.02,-.3]],.13]])H(p,r,18);
    const B=[[.13,-.05,-.27],[.21,-.13,-.23],[.265,-.21,-.15],[.285,-.29,-.05],[.275,-.37,.04],[.25,-.45,.1],[.235,-.53,.13],[.23,-.6,.14]];B.forEach(([a,b,z],i)=>{const k=.088-i*.0055;for(const d of[-1,1]){const o=m(bou,chev,traine,a+d*k*.42,b+(d>0?.02:-.015),z,k*.72,k*.95,k*.8);o.rotation.z=d*.55}});m(new T.TorusGeometry(.04,.02,8,16),ech,traine,.23,-.66,.145).rotation.x=1.5;Ht([[.23,-.66,.145],[.25,-.73,.15],[.21,-.8,.16],[.25,-.86,.15]],.055,12)}
   if(co==='boucles')for(const[x,y,z,r]of""")
r("const TROUPE=[{k:'toi',nom:'Toi',prix:0},","const TROUPE=[{k:'toi',nom:'Toi, garçon',prix:0},{k:'elle',nom:'Toi, fille',prix:0,q:TENUE_F},")
r("'Jouer avec '+(p.k==='toi'?'moi':p.nom)","(p.k==='toi'||p.k==='elle'?'C’est moi':'Jouer avec '+p.nom)")
r("'heros','uniques',","'heros','moi','uniques',")
i=s.index("choisit(p){")+len("choisit(p){");s=s[:i]+"if(p.k==='toi'||p.k==='elle')try{localStorage.moi=p.k}catch{}"+s[i:]
s=s.replace("perso('toi',TENUE,","perso('toi',moi_(),").replace("perso('dors',TENUE,","perso('dors',moi_(),")
r("if(q!==TENUE&&!q.barbe||o.sansSac)","if(!q.moi&&!q.barbe||o.sansSac)")
# ses répliques sont dites par une voix de fille
r("const k=cleVoix(t),b=CLIPS[qui+'|'+k]||CLIPS[k];","const k=cleVoix(t),b=qui==='heros'&&elle_()&&CLIPS['heroine|'+k]||CLIPS[qui+'|'+k]||CLIPS[k];")
s=s.replace("t:r[0]}","t:genre_(r[0])}").replace("t:r[0],ms:2000}","t:genre_(r[0]),ms:2000}").replace("voix.lit([r[0]],","voix.lit([genre_(r[0])],").replace("x.append(el('b',r[0])","x.append(el('b',genre_(r[0]))")
# au premier départ, on choisit qui part en voyage
r("let vue=0;try{vue=localStorage.sansintro}catch{}vue||!A3?va():intro(va)};","""let vue=0,moi=1;try{vue=localStorage.sansintro;moi=localStorage.moi||tresor.qui!=='toi'}catch{}if(vue||!A3)return va();if(moi)return intro(va);
 panneau(c=>{tete(c,'Qui part en voyage ?');const d=el('div',null,'depart');for(const k of['toi','elle']){const p=TROUPE.find(q=>q.k===k),b=el('button'),v=el('canvas');v.width=432;v.height=456;const m=A3.bonhomme(p.q||TENUE,1);m.g.rotation.y=k==='toi'?.4:-.4;m.pose({j1:.08,p1:.08,j2:-.08,p2:.08,b1:k==='toi'?.4:.3,b2:k==='toi'?.3:2.4,c1:.5,c2:.5,q:-1.2});A3.photo(m.g,72,76,6,v.getContext('2d'));b.type='button';b.setAttribute('aria-label',k==='toi'?'Un garçon':'Une fille');b.append(v,el('b',k==='toi'?'Lui':'Elle'));b.onclick=()=>{tresor.choisit(p);A3.heros=null;son(660,.2);fermer(()=>intro(va))};d.append(b)}c.append(d)})};""")
r("#dit{position:fixed;",".depart{display:flex;gap:18px;justify-content:center;margin:6px 0}.depart button{flex:0 1 230px;padding:10px;background:#fff8e4;border:3px solid #d9b777;border-radius:16px;color:#3a2418;font-size:22px}.depart button:hover,.depart button:focus-visible{border-color:#ff6b4a}.depart canvas{display:block;width:100%;height:auto;margin-bottom:4px}#introq{margin:0 0 2px;font-size:14px;font-weight:700;color:#a03a1c;min-height:1.1em}#dit{position:fixed;")
# ---- on sait toujours qui parle, et à qui
r('<p id="introt" aria-live="polite"></p>','<p id="introq"></p><p id="introt" aria-live="polite"></p>')
r("let cineN=0;function cinema(L,suite){","""const QUI={eleve:'Ta camarade',ami:'Ton camarade',prof:'Le professeur',mere:'Ta mère',pere:'Ton père',toi:'Toi',enfant:'L’enfant',ange:'Le premier ange',ange2:'Le second ange',ruth:'La plus jeune',noemi:'La plus âgée'},nomme_=li=>li.c?(li.vers?QUI[li.a]+' te demande :':'À toi de répondre'):li.nom||(li.a==='jesus'?reve.tout()?'Jésus':'Quelqu’un':QUI[li.a]||'');
let cineN=0;function cinema(L,suite){""")
r("$('intron').textContent=(n+1)+' / '","$('introq').textContent=li.t?nomme_(li):'';D.o.vers=li.vers;$('intron').textContent=(n+1)+' / '")
r(" return{cv:z,image(t,parle,grec){"," return{o,cv:z,image(t,parle,grec){")
r("gens.push({cle,x,y,h,m,s,","gens.push({cle,ry,x,y,h,m,s,")
r("g.k=(g.k||0)+((p?1:0)-(g.k||0))*.12,","g.k=(g.k||0)+((p?1:0)-(g.k||0))*.12,_=g.cle!=='dors'&&(g.m.g.rotation.y+=((o.vers&&g.cle!=='toi'?Math.sign(g.ry)*.12:g.ry)-g.m.g.rotation.y)*.12),")
# le défi du bus : la question est posée au joueur
r("L.push({d,q:V[a],a,t,dit:1,muet0:1,","L.push({d,q:V[a],a,vers:1,t,dit:1,muet0:1,")
r("return{d,q:V[a],a,t:(j?'Oui ! '","return{d,q:V[a],a,vers:1,t:(j?'Oui ! '")
# les scènes dont on est témoin : un narrateur situe, un personnage se tourne vers nous et pose sa question, puis répond
r("theme:'L’amour',l:[","theme:'L’amour',r:'ange2',l:[\n  {d:'anges',q:'n',a:'',t:'Cette nuit-là, au-dessus du village endormi, deux anges veillent. Derrière un rocher, tu les écoutes.'},")
r("t:'Chut… Il y a quelqu’un, derrière le rocher.',ms:900}],","t:'Chut… Il y a quelqu’un, derrière le rocher.',ms:900},\n  {d:'anges',q:'ange2',a:'ange2',vers:1,t:'N’aie pas peur, approche. Nous parlions de ceux que l’on va chercher.'}],")
r("theme:'Le pardon',l:[","theme:'Le pardon',r:'prof',l:[\n  {d:'cour',q:'n',a:'',t:'Pendant ce temps, à Jérusalem, ta classe s’aperçoit que tu n’es plus là.'},")
r("q:'Et toi, qu’est-ce qui est le plus dur ?'","q:'Et toi, qui nous écoutes : qu’est-ce qui est le plus dur, pour toi ?'")
r("theme:'La fidélité',l:[","theme:'La fidélité',r:'ruth',l:[\n  {d:'route',q:'n',a:'',t:'Sur une route de Moab, deux femmes s’arrêtent. Derrière un olivier, tu les entends.'},")
r("t:'Alors, marchons. Bethléhem est juste derrière la colline.'}],","t:'Alors, marchons. Bethléhem est juste derrière la colline.'},\n  {d:'route',q:'ruth',a:'ruth',vers:1,t:'Et toi, derrière l’arbre ! Tu nous suis depuis un moment, non ?'}],")
r("q:'Et toi, qui reste à tes côtés ?'","q:'Dis-moi : qui reste à tes côtés, quand la route est longue ?'")
r("{d,a:'',c:T.c,t:T.q,choisi:i=>({d,q:'n',a:'',t:T.c[i][1],ref:T.c[i][2],ms:2200})}","{d,q:T.r==='prof'?'0':T.r,a:T.r,vers:1,dit:1,c:T.c,t:T.q,choisi:i=>({d,q:T.r==='prof'?'0':T.r,a:T.r,vers:1,t:T.c[i][1],ref:T.c[i][2],ms:2200})}")
r("['Je suis trop jeune pour servir à quelque chose.',","['Même les plus petits comptent pour toi ?',")
# ---- la famille moins en gros plan, et des décors cernés comme les personnages
r("perso('pere',FAMILLE.pere,380,690,450,","perso('pere',FAMILLE.pere,390,676,392,");r("650,680,380,.1)","650,668,330,.1)");r("perso('mere',FAMILLE.mere,930,690,430,","perso('mere',FAMILLE.mere,930,676,376,")
r("boite=(x,y,l,h,k,ra=6)=>{c.fillStyle=k;c.beginPath();c.roundRect(x,y,l,h,ra);c.fill()}","boite=(x,y,l,h,k,ra=6)=>{c.fillStyle=k;c.beginPath();c.roundRect(x,y,l,h,ra);c.fill();if(ra&&h>12){c.strokeStyle='#2a1430cc';c.lineWidth=l<40?2:3.5;c.stroke()}}")
# ---- sur la colline, celui du rêve reste une silhouette de lumière tant que le rêve n'est pas revenu
r("perso('jesus',FAMILLE.jesus,860,694,450,-.6,{b1:.7,b2:.6,c1:.7,c2:.6});","{const q=.3+.7*reve.vus.filter(k=>REVES[k]).length/(REVES.length-1),j=perso('jesus',FAMILLE.jesus,860,694,430,-.6,{b1:.7,b2:.6,c1:.7,c2:.6});j.flou=(1-q)*12;j.al=.68+q*.32;vie=(X,u)=>{halo(860,470,330+Math.sin(u/1200)*16,'#fffbe6',1-q*.45,X);halo(860,400,150,'#ffffff',1-q*.6,X)};vie.apres=(X,u)=>{halo(860,430,190+Math.sin(u/1200)*10,'#fff6d2',(1-q)*.75,X)}}")
r("ref:'Matthieu 14.18'},","ref:'Matthieu 14.18'},{d:'pains',q:'heros',a:'toi',t:'Cette voix… Je l’ai déjà entendue, mais où ?'},")
r("toile(this,'maitre'+e,330,400,x=>pose_(x,FAMILLE.jesus,e,-.55,165,386,384));","toile(this,'maitre'+e,330,400,x=>{const q=.3+.7*reve.vus.filter(k=>REVES[k]).length/(REVES.length-1),v=el('canvas');v.width=330;v.height=400;pose_(v.getContext('2d'),FAMILLE.jesus,e,-.55,165,386,384);const w=el('canvas');w.width=330/(1+(1-q)*6)|0;w.height=400/(1+(1-q)*6)|0;const y=w.getContext('2d');y.imageSmoothingQuality='high';y.drawImage(v,0,0,w.width,w.height);y.globalCompositeOperation='source-atop';y.fillStyle='#fff6d6';y.globalAlpha=(1-q)*.8;y.fillRect(0,0,400,400);x.imageSmoothingQuality='high';x.drawImage(w,0,0,330,400)});")
r("a.rotation.z=(i?1:-1)*b*.06}","a.rotation.z=(i?1:-1)*b*.06;a.scale.setScalar(.82)}")
r("'Dernière : un psaume, c’est…'","'Dernière question : un psaume, qu’est-ce que c’est ?'")
r("y.globalAlpha=.6;y.drawImage(q,0,0,432,456)}","y.globalAlpha=.6;y.drawImage(q,0,0,432,456);y.globalCompositeOperation='source-atop';y.globalAlpha=Math.min(.55,g.flou*.05);y.fillStyle='#fff6dc';y.fillRect(0,0,432,456);y.globalCompositeOperation='source-over'}")
