# 2.2.0 : le jeu s'ajuste au joueur (savoir.js), scènes dont on est témoin (decors_t.js)
r(" if(nom==='car'){",open('/tmp/w/decors_t.js').read()+" if(nom==='car'){")
r("const reve={vus:",open('/tmp/w/savoir.js').read()+"const reve={vus:")
r("const intro=suite=>{$('introp').textContent='Passer l’intro';cinema(INTRO,suite)};","const intro=suite=>{$('introp').textContent='Passer l’intro';const i=INTRO.findIndex(x=>x.d==='jerusalem');cinema(savoir.fait()?INTRO:[...INTRO.slice(0,i),...savoir.defi(),...INTRO.slice(i)],suite)};")
r("if(li.t&&!li.c&&!li.muet)voix.lit([li.t]","if(li.t&&(!li.c||li.dit)&&!li.muet)voix.lit([li.t]")
r("/^(?:Digit|Numpad)([1-3])$/.exec(e.code),i=B","/^(?:Digit|Numpad)([1-4])$/.exec(e.code),i=B")
r("if(k)B[k[1]-1].click()","if(k)B[k[1]-1]?.click()")
for a in('FAITS[i],{x,y}','FAITS[3],{x:jx','FAITS[f],{x,y:'):r('jarre('+a,'jarre(savoir.fait_('+a[6]+')'+a[8:])
# les textes à trous : un piège de plus pour qui connaît, un de moins pour qui découvre
r("const p=el('p',null,'vers'),t=[];modele.split(","{const n=savoir.niv('psaumes');if(n===0)leurres=leurres.slice(0,1);else if(n===2)leurres=[...leurres,...['montagne','silence','demeure','vallée','promesse'].filter(x=>!modele.includes(x)&&!leurres.includes(x)).slice(0,1)]}const p=el('p',null,'vers'),t=[];modele.split(")
r("fermer(()=>reve.montre(N,()=>{if(!B.suite)","fermer(()=>reve.montre(N,()=>temoin.montre(this.scene.key,()=>{if(!B.suite)")
r("setTimeout(()=>p.classList.remove('on'),600)},900)}))};ba.append(b)","setTimeout(()=>p.classList.remove('on'),600)},900)})))};ba.append(b)")
r("mi.onclick=()=>fermer(()=>instru.ouvre(()=>partie.va()));d.append(mi)}","mi.onclick=()=>fermer(()=>instru.ouvre(()=>partie.va()));d.append(mi);const sv=el('button','Scènes vues');sv.onclick=()=>fermer(()=>temoin.ouvre(()=>partie.va()));d.append(sv)}")
# un mot déjà regardé n'est plus souligné
r("n=s;if(!e||vus.has(e))continue;","n=s;if(!e||vus.has(e)||motsvus.has(e[0]))continue;")
r("function explique(c,e){","const motsvus=new Set((()=>{try{return JSON.parse(localStorage.motsvus||'[]')}catch{return[]}})());\nfunction explique(c,e){motsvus.add(e[0]);try{localStorage.motsvus=JSON.stringify([...motsvus])}catch{}")
r("'repos','aide','journal']","'repos','aide','journal','savoir','temoin','motsvus']")
# les avis disent ce que le joueur savait avant, et après
r("const o=JSON.parse(JSON.stringify(J));","const o=JSON.parse(JSON.stringify(J));if(J===journal.J)o.sav={avant:savoir.compte('avant'),apres:savoir.compte('apres')};")
r("Q('Qu’est-ce que tu as préféré ?'","if(savoir.fait()&&savoir.compte('apres')===null&&A3){const b=el('button','Refaire le défi du bus');b.onclick=()=>fermer(()=>savoir.refait(()=>this.ouvre(suite)));Q('As-tu appris des choses ? Six questions pour le savoir.',b)}Q('Qu’est-ce que tu as préféré ?'")
# chaque épreuve corrige l'idée que le jeu se fait du joueur
r("if(sf!=null)jeuPts.ep++;","if(sf!=null)jeuPts.ep++;if(sf===0)savoir.bouge('psaumes',1);else if(sf>1)savoir.bouge('psaumes',-1);")
# l'ami est assis dans le bus, lui aussi : il pose une question sur deux
r("perso('prof',FAMILLE.prof,1010,690,430,-.7);const h=perso('toi',TENUE,470,740,400,.45);h.sansOmbre=1;perso('eleve',TENUES[1],160,750,390,.4).sansOmbre=1;","perso('prof',FAMILLE.prof,1100,690,430,-.7);const h=perso('toi',TENUE,470,740,400,.45);h.sansOmbre=1;perso('eleve',TENUES[1],160,750,390,.4).sansOmbre=1;perso('ami',TENUES[2],780,744,380,-.3).sansOmbre=1;")
r("for(const x of[40,350]){X.fillStyle='#b5482f'","for(const x of[40,350,660]){X.fillStyle='#b5482f'")
# Jésus dans le nouveau style : cheveux ondulés, longue tunique claire, manteau drapé, regard doux
r("jesus:{v:'#fff8ea',v2:'#d9b98a',z:'#b98a52',e:'#fff8ea',s:'#d9b98a',p:'#b87a4e',c:'#4a2c1a',barbe:'#4a2c1a',coif:'longs',iris:'#5a3a1e'}","jesus:{v:'#fff6e2',v2:'#e6d2a4',z:'#e0b04a',e:'#fff8ea',s:'#8a5a34',p:'#c08656',c:'#5a321c',barbe:'#5a321c',coif:'ondes',iris:'#6a4422',manteau:'#b5523a',doux:1,bas:'#fff6e2'}")
# tous les personnages d'une scène sont dessinés dans une seule image : chacun a sa case, aucun ne peut prendre la place d'un autre
r(" return{bonhomme,ombre,aspic,brebis,photo}}",""" function photos(L,wu,hu,px,X){const W=wu*px,H=hu*px,n=L.length;if(W*n!==tw||H!==th){rd.setSize(W*n,H,false);tw=W*n;th=H}const h=hu*K*1.1,w=wu*K*1.1,cy=h/2-4*K;cam.left=-w/2;cam.right=w/2;cam.top=h/2;cam.bottom=-h/2;cam.updateProjectionMatrix();cam.position.set(0,cy+2.6,12);cam.lookAt(0,cy,0);
  rd.setScissorTest(true);L.forEach((o,i)=>{rd.setViewport(i*W,0,W,H);rd.setScissor(i*W,0,W,H);contours(o);sc.add(o);rd.render(sc,cam);sc.remove(o)});rd.setScissorTest(false);tw=0;X.clearRect(0,0,W*n,H);X.drawImage(rd.domElement,0,0,W*n,H,0,0,W*n,H)}
 // un objet entier, cadré d'après sa vraie taille
 function entier(o,t,x){if(t!==tw||t!==th){rd.setSize(t,t,false);tw=th=t}o.updateMatrixWorld(true);const b=new T.Box3().setFromObject(o),c=b.getCenter(new T.Vector3()),s=b.getSize(new T.Vector3()),h=Math.max(s.x,s.y*.98+s.z*.22)*1.1/2;cam.left=-h;cam.right=h;cam.top=h;cam.bottom=-h;cam.updateProjectionMatrix();cam.position.set(c.x,c.y+2.6,c.z+12);cam.lookAt(c);sc.add(o);rd.render(sc,cam);sc.remove(o);x.drawImage(rd.domElement,0,0)}
 return{bonhomme,ombre,aspic,brebis,photo,photos,entier}}""")
r("const G=new g.constructor();G.add(g);c.width=72*t;c.height=76*t;A3.photo(G,72,76,t,c.getContext('2d'));x.drawImage(c,6*t,8*t,60*t,60*t,0,0,60*t,60*t);","const G=new g.constructor();G.add(g);A3.entier(G,60*t,x);")
r("x=v.getContext('2d'),c=document.createElement('canvas');const G=","x=v.getContext('2d');const G=")
r("P.f=u*2;g.m.pose(P);g.x2.clearRect(0,0,432,456);A3.photo(g.m.g,72,76,6,g.x2);","P.f=u*2;g.m.pose(P)}")
r("const joue=(X,t,parle)=>{for(const g of gens){const p=g.cle===parle,","const joue=(X,t,parle)=>{if(!gens.length)return;for(const g of gens){const p=g.cle===parle,")
r("   if(!g.sansOmbre){X.fillStyle='#1c143044'","   if(!plan){plan=el('canvas');plan.width=432*gens.length;plan.height=456}A3.photos(gens.map(g=>g.m.g),72,76,6,plan.getContext('2d'));gens.forEach((g,i)=>{g.x2.clearRect(0,0,432,456);g.x2.drawImage(plan,i*432,0,432,456,0,0,432,456)});\n   for(const g of gens){const u=t/1000+g.ph;if(!g.sansOmbre){X.fillStyle='#1c143044'")
r(" let devant=null,vie=null;\n"," let devant=null,vie=null,plan=null;\n")
# d'une scène à l'autre, l'ancienne image s'éteint avant que la nouvelle apparaisse : on ne voit jamais deux personnages l'un sur l'autre
r("$('intros').append(D.cv);while($('intros').children.length>2)$('intros').firstChild.remove();","for(const v of[...$('intros').children]){if(v.classList.contains('sort'))v.remove();else{v.classList.add('sort');setTimeout(()=>v.remove(),360)}}$('intros').append(D.cv);")
r("animation:ivu 1.1s ease-out,ipan","animation:ivu .7s ease-out .3s backwards,ipan")
r("@keyframes ivu{from{opacity:0}}","#intros canvas.sort{opacity:0;transition:opacity .3s ease-in}@keyframes ivu{from{opacity:0}}")
# l'avis en QR code se trouve dès l'accueil
r("$('jouer').parentNode.append(b,pj,f);","const av=el('button','Mon avis en QR code');av.id='bavis';av.style.background='#fff4dc26';av.onclick=()=>{if(!window.partie?.h)return;av.blur();journal.ouvre()};$('jouer').parentNode.append(b,av,pj,f);")
r("el('button','Donner mon avis');av.onclick","el('button','Mon avis en QR code');av.onclick")
r(".etapes{margin:8px 0;",".monqr{margin-top:14px}.recus{max-height:46vh;overflow:auto}.recus p{padding:8px 0;border-bottom:1px solid #0002}.etapes{margin:8px 0;")
# les constellations du rêve restent entières dans l'image
r("const PLACES=[null,[40,130],[185,215],[340,115],[500,170],[640,105],[930,110],[1070,190],[1140,340]]","const PLACES=[null,[90,215],[232,330],[330,190],[478,268],[590,185],[930,190],[1060,268],[1092,430]]")
# deux scènes peuvent se suivre : la première ne referme plus la seconde
r("function cinema(L,suite){const d=$('intro'),t=$('introt');","let cineN=0;function cinema(L,suite){const cn=++cineN,d=$('intro'),t=$('introt');d.classList.remove('part');$('intros').replaceChildren();")
r("$('introv').hidden=false;suite();d.classList.add('part');setTimeout(()=>{d.hidden=true;","$('introv').hidden=false;suite();if(cineN!==cn)return;d.classList.add('part');setTimeout(()=>{if(cineN!==cn)return;d.hidden=true;")
r(".monqr{margin-top:14px}",".monqr{margin-top:14px}#titre div:has(>#jouer){max-width:660px}")
