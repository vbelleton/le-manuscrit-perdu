/* ---- journal d'essai : reste sur l'appareil, sans nom ; le joueur décide de l'envoyer */
const journal=(()=>{const vide=()=>({id:Math.random().toString(36).slice(2,8),v:'VERSION_',debut:Date.now(),fin:0,ecran:innerWidth+'x'+innerHeight,doigt:+matchMedia('(pointer:coarse)').matches,pad:0,niv:{},lu:{n:0,vite:0,s:0},notes:{},avis:{}});
 let J;try{J=JSON.parse(localStorage.journal)}catch{}if(!J?.niv)J=vide();
 let mort=0;const garde=()=>{if(mort)return;J.fin=Date.now();try{localStorage.journal=JSON.stringify(J)}catch{}};
 let sc=null,co=3,er=0,ouv=0,mots=0,n=0,der=0;
 const niv=k=>J.niv[k]||(J.niv[k]={e:0,t:0,x:0,ch:0,pa:0,er:0,fin:0,z:{}});
 const suit=s=>{sc=s;const N=niv(s.scene.key);N.e++;co=s.coeur??3;er=jeuPts.err;for(const m of['tombe','retour']){const f=s[m];if(typeof f!=='function'||m==='retour'&&typeof s.tombe==='function')continue;s[m]=function(...a){N.ch++;return f.apply(this,a)}}};
 // quatre fois par seconde : où en est le joueur ?
 setInterval(()=>{const s=window.partie,t=performance.now(),dt=Math.min(1,(t-der)/1000);der=t;if(!s?.h||document.hidden)return;const pan=!$('pan').hidden;
  if(pan&&!ouv){ouv=t;mots=($('carte').textContent||'').split(/\s+/).length}else if(!pan&&ouv){const d=(t-ouv)/1000;J.lu.n++;J.lu.s+=d;if(mots>25&&d<Math.min(6,mots/9))J.lu.vite++;ouv=0}
  if(!$('titre').hidden||!$('intro').hidden)return;if(s!==sc||s.t0!==undefined&&s.jno!==s.t0){s.jno=s.t0;suit(s)}
  const N=niv(s.scene.key);if(!pan){N.t+=dt;const h=s.h.x,z=Math.floor(h/600);N.x=Math.max(N.x,h|0);N.a=h|0;N.z[z]=(N.z[z]||0)+dt}
  if(s.coeur<co)N.pa+=co-s.coeur;co=s.coeur??co;if(jeuPts.err>er)N.er+=jeuPts.err-er;er=jeuPts.err;if(manette.on)J.pad=1;if(++n%20===0)garde()},250);
 addEventListener('pagehide',garde);
 // Mode test optionnel : active seulement avec ?test=1, #test=1 ou localStorage.testPoum=1.
 // Aucun état, puissance ou surprise n'est ajouté au jeu normal ; aucun texte ni audio n'est modifié.
 const testActif=new URLSearchParams(location.search).get('test')==='1'||location.hash.includes('test=1')||(()=>{try{return localStorage.testPoum==='1'}catch{return false}})();
 if(testActif){
  const evenements=[],debut=Date.now(),t0=performance.now();
  const ou=()=>{const s=window.partie,h=s?.h;return{niveau:s?.scene?.key||null,position:h?{x:Math.round(h.x),y:Math.round(h.y)}:null}};
  const ajoute=(type,detail={})=>{const ms=Math.round(performance.now()-t0);evenements.push({temps:debut+ms,ms,type,...ou(),...detail});if(evenements.length>5000)evenements.shift()};
  const vu=q=>{const e=document.querySelector(q);return!!e&&e.getClientRects().length>0};
  // une voix est finie si elle a joué toute sa durée ; sinon, elle a été coupée
  let son_=null;const voixFin=()=>{const v=son_;son_=null;const reste=v.duree-(performance.now()-v.t);ajoute(reste>250?'voice_cut':'voice_finished',{texte:v.texte,...(reste>250?{reste:Math.round(reste)}:{})})};
  const voix_=()=>{const s=voix.s||null;if(son_&&son_.s!==s)voixFin();if(s&&!son_){son_={s,t:performance.now(),duree:(s.buffer?.duration||0)*1000,texte:String(voix.e?.t||'').slice(0,80)};ajoute('voice_started',{texte:son_.texte,qui:voix.e?.qui??null})}};
  // ce qu'on voit à l'écran : un événement à l'apparition, un autre à la disparition
  const vues={parchment:['#pan .carte',['opened','closed']],quiz_question:['#carte [data-rep]:not([disabled]),#intror .reps button',['shown','hidden']],talk_prompt:['#parle',['shown','hidden']],light_prompt:['#libere',['shown','hidden']],missing_star_option:['#partir',['shown','hidden']]},etat={};
  let scene=null,fini=0,etoilesPrises=0,sceaux=new Set(),mots=new Set(),musiqueOn=null;
  const observe=()=>{voix_();{const m=!!musique.on;if(musiqueOn!==null&&m!==musiqueOn)ajoute(m?'music_started':'music_cut');musiqueOn=m}
   for(const k in vues){const[q,[a,b]]=vues[k],v=vu(q);if(v!==!!etat[k]){etat[k]=v;ajoute(k+'_'+(v?a:b))}}
   const s=window.partie;if(!s?.h||!$('titre').hidden)return;const O=s.children?.list||[],E=(s.et||[]).filter(e=>e.pris).length;
   if(s!==scene?.s||s.h!==scene.h){scene={s,h:s.h};fini=0;etoilesPrises=E;sceaux=new Set(O.filter(o=>o.g?.brise).map(o=>o.g));mots=new Set(O.filter(o=>o.g&&o.fait));ajoute('level_started')}
   if(s.fini&&!fini){fini=1;ajoute('level_finished')}
   if(E>etoilesPrises)ajoute('star_collected',{nombre:E,total:s.et.length});etoilesPrises=E;
   for(const o of O)if(o.g){if(o.g.brise&&!sceaux.has(o.g)){sceaux.add(o.g);ajoute('seal_broken')}if(o.fait&&!mots.has(o)){mots.add(o);ajoute('word_validated',{mot:String(o.m||'')})}}};
  setInterval(()=>{try{observe()}catch(e){if(!observe.err){observe.err=1;console.warn('journal de test',e)}}},100);
  document.addEventListener('click',e=>{const b=e.target?.closest?.('button');if(!b)return;
   if(b.id==='jouer')ajoute('game_started');
   else if(b.id==='rester'||b.id==='partir')ajoute('missing_star_answered',{option:b.id});
   else if(b.hasAttribute('data-mot'))ajoute('scroll_word_chosen',{juste:b.dataset.mot==='1'});
   else if(b.hasAttribute('data-rep')||b.closest('.reps'))ajoute('quiz_answered');
   else if(/^Continuer/.test(b.textContent))ajoute('continue_pressed');
  },true);
  const texte=()=>['Journal des événements',...evenements.map(({temps,ms,type,niveau,position,...d})=>new Date(temps).toISOString()+' | '+type+' | niveau '+(niveau||'-')+(position?' | x '+position.x+' y '+position.y:'')+(Object.keys(d).length?' | '+JSON.stringify(d):''))].join('\n');
  const json=()=>JSON.stringify({debut:new Date(debut).toISOString(),evenements},null,2);
  const telecharger=(format='json')=>{const t=format==='text',a=document.createElement('a');a.href=URL.createObjectURL(new Blob([t?texte():json()],{type:t?'text/plain;charset=utf-8':'application/json'}));a.download='journal-evenements-'+new Date().toISOString().replace(/[:.]/g,'-')+(t?'.txt':'.json');a.click();setTimeout(()=>URL.revokeObjectURL(a.href),1000)};
  window.__journalTest={actif:true,evenements,ajoute,texte,json,etat:ou,telecharger};
  addEventListener('keydown',e=>{if(e.ctrlKey&&e.shiftKey&&e.key?.toLowerCase()==='j'){e.preventDefault();telecharger()}});
  ajoute('test_mode_started');
 }
 const etoiles=(val,dit,quoi)=>{const d=el('div',null,'noter'),l=[];d.setAttribute('role','radiogroup');d.setAttribute('aria-label',quoi);const maj=v=>l.forEach((b,i)=>{b.classList.toggle('oui',i<v);b.setAttribute('aria-checked',i+1===v)});for(let i=1;i<=5;i++){const b=el('button','★');b.type='button';b.setAttribute('role','radio');b.setAttribute('aria-label',i+' sur 5');b.onclick=()=>{maj(i);dit(i);son(440+i*90,.15,'sine',.08)};l.push(b);d.append(b)}maj(val||0);return d};
 const choix=(liste,val,dit)=>{const d=el('div',null,'choix'),l=liste.map(([k,t])=>{const b=el('button',t);b.type='button';b.setAttribute('aria-pressed',k===val);b.onclick=()=>{l.forEach(x=>x.setAttribute('aria-pressed',x===b));dit(k)};d.append(b);return b});return d};
 const leger=J=>{const o=JSON.parse(JSON.stringify(J));for(const k in o.niv){const q=o.niv[k];q.t=Math.round(q.t);for(const z in q.z){q.z[z]=Math.round(q.z[z]);if(q.z[z]<4)delete q.z[z]}}o.lu.s=Math.round(o.lu.s);return o};
 const texteDe=J=>{const N=NIVEAUX.filter(k=>J.niv[k]),mi=s=>Math.max(1,Math.round(s/60));const l=['Mon avis sur « Le manuscrit perdu »',J.avis.note?'Note : '+J.avis.note+' sur 5':'','Niveaux terminés : '+N.filter(k=>J.niv[k].fin).length+' sur '+NIVEAUX.length+', en '+mi(N.reduce((a,k)=>a+J.niv[k].t,0))+' min',J.avis.plu?'Ce que j’ai préféré : '+J.avis.plu:'',J.avis.gene?'Ce qui m’a gêné : '+J.avis.gene:'',J.avis.appris?'Ce que j’ai appris : '+J.avis.appris:''].filter(Boolean);
   const o=leger(J);const b=new TextEncoder().encode(JSON.stringify(o));let c='';for(const x of b)c+=String.fromCharCode(x);return l.join('\n')+'\n\nCode pour les créateurs du jeu :\nMP1.'+btoa(c)+'.FIN'};
 return{get J(){return J},garde,
  fini(k){niv(k).fin++;garde()},
  // sous le bilan de chaque niveau : une note, et la difficulté
  note(k){const d=el('div',null,'avis'),o=J.notes[k]||(J.notes[k]={});d.append(el('b','Ton avis sur ce niveau'),etoiles(o.n,v=>{o.n=v;garde()},'Ton avis sur ce niveau'),choix([['facile','Trop facile'],['bien','Juste bien'],['dur','Trop dur']],o.d,v=>{o.d=v;garde()}));return d},
  texte(){garde();return texteDe(J)},
  // le même avis, serré dans un lien : c'est lui que porte le QR code
  async lien(){garde();const f=new Blob([JSON.stringify(leger(J))]).stream().pipeThrough(new CompressionStream('deflate-raw')),b=new Uint8Array(await new Response(f).arrayBuffer());let c='';for(const x of b)c+=String.fromCharCode(x);return partage.adresse()+'#avis-'+btoa(c).replaceAll('+','-').replaceAll('/','_').replace(/=+$/,'')},
  async recoit(h){let o;try{const c=atob(h.slice(6).replaceAll('-','+').replaceAll('_','/')),u=Uint8Array.from(c,x=>x.charCodeAt(0)),t=await new Response(new Blob([u]).stream().pipeThrough(new DecompressionStream('deflate-raw'))).text();if(t.length>60000)throw 0;o=JSON.parse(t);if(!o.niv||!o.avis)throw 0}catch{return}history.replaceState(null,'',location.pathname);// les avis scannés s'ajoutent les uns aux autres sur le téléphone de la personne qui les recueille
   const L=this.recus().filter(x=>x.id!==o.id);L.unshift(o);try{localStorage.recus=JSON.stringify(L.slice(0,80))}catch{}this.liste()},
  recus(){try{const L=JSON.parse(localStorage.recus||'[]');return Array.isArray(L)?L.filter(x=>x&&x.niv&&x.avis):[]}catch{return[]}},
  liste(suite){const L=this.recus(),N=L.map(x=>+x.avis.note).filter(Boolean);panneau(c=>{tete(c,L.length>1?L.length+' avis reçus':'L’avis d’un joueur');if(N.length>1)c.append(el('p','Note moyenne : '+(N.reduce((a,b)=>a+b,0)/N.length).toFixed(1).replace('.',',')+' sur 5','info'));
   const u=el('div',null,'recus');L.forEach((o,i)=>{const p=el('p',texteDe(o).split('\n\nCode')[0].split('\n').slice(1).join('\n')||'Partie tout juste commencée');p.style.whiteSpace='pre-line';if(L.length>1)p.prepend(el('b','Joueur '+(L.length-i)),'\n');u.append(p)});
   const m=el('p','Les avis scannés restent sur cet appareil.','info'),b=el('button',L.length>1?'Copier tous les avis':'Copier cet avis','go'),f=el('button','Fermer'),w=el('div',null,'choix');m.setAttribute('role','status');b.onclick=async()=>{b.blur();const t=L.map(texteDe).join('\n\n');try{await navigator.clipboard.writeText(t);m.textContent='Copié : colle-le dans l’onglet Joueurs de la page d’admin.'}catch{const a=el('textarea');a.value=t;a.readOnly=true;a.rows=4;c.append(a);a.select()}};f.onclick=()=>fermer(suite);w.append(b,f);c.append(u,m,w)})},
  ouvre(suite){garde();panneau(c=>{tete(c,'Ton avis sur le jeu');c.append(el('p','Le jeu est en cours de fabrication : ton avis aide à l’améliorer. N’écris pas ton nom.','info'));const A=J.avis,z=el('div',null,'questions');
   const Q=(t,...e)=>{const d=el('div');d.append(el('b',t),...e);z.append(d)},T=(k,ph)=>{const a=el('textarea');a.rows=2;a.maxLength=400;a.placeholder=ph;a.value=A[k]||'';a.oninput=()=>{A[k]=a.value.trim();garde()};return a};
   Q('Ta note',etoiles(A.note,v=>{A.note=v;garde()},'Ta note pour le jeu'));Q('As-tu envie de continuer à jouer ?',choix([['oui','Oui, beaucoup'],['peu','Un peu'],['non','Pas trop']],A.envie,v=>{A.envie=v;garde()}));
   const vus=NIVEAUX.filter(k=>J.niv[k]);if(vus.length>1)Q('Ton niveau préféré',choix(vus.map(k=>[k,NOMSCENE[k]]),A.niveau,v=>{A.niveau=v;garde()}));
   Q('Qu’est-ce que tu as préféré ?',T('plu','Un moment, un personnage, une énigme…'));Q('Qu’est-ce qui t’a gêné ou ennuyé ?',T('gene','Trop dur, pas compris, trop long…'));Q('Qu’as-tu appris sur les Psaumes ?',T('appris','Un verset, une histoire, un mot…'));
   const m=el('p','','info'),b=el('button','Envoyer mon avis','go'),f=el('button','Fermer'),w=el('div',null,'choix');m.setAttribute('role','status');b.onclick=async()=>{b.blur();const t=this.texte();if(navigator.share&&matchMedia('(pointer:coarse)').matches)try{await navigator.share({text:t});m.textContent='Merci !';return}catch(e){if(e?.name==='AbortError')return}
     try{await navigator.clipboard.writeText(t);m.textContent='Merci ! Ton avis est copié : colle-le dans un message à la personne qui t’a donné le jeu.'}catch{const a=el('textarea');a.value=t;a.readOnly=true;a.rows=4;z.append(a);a.focus();a.select();m.textContent='Copie ce texte, puis colle-le dans un message à la personne qui t’a donné le jeu.'}};
   f.onclick=()=>{clearInterval(tm);fermer(suite)};
   // le QR code de l'avis : toujours là, et refait dès qu'une réponse change
   const qd=el('div',null,'monqr'),ql=el('p','','info');let vu='';const refait=async()=>{if(!qd.isConnected&&vu)return clearInterval(tm);const e=JSON.stringify(A);if(e===vu)return;vu=e;try{const v=partage.dessin(await this.lien(),'QR code de ton avis');qd.querySelector('canvas')?.remove();qd.append(v);ql.textContent='Fais scanner ce code à la personne qui t’a donné le jeu : ton avis s’ouvre sur son téléphone.'}catch{qd.querySelector('canvas')?.remove();ql.textContent='Ton avis est trop long pour un QR code : utilise « Envoyer mon avis ».'}};qd.append(el('b','Ton avis en QR code'),ql);const tm=setInterval(refait,700);refait();
   const re=this.recus().length;w.append(b,f);if(re){const l=el('button','Avis reçus ('+re+')');l.onclick=()=>{clearInterval(tm);fermer(()=>this.liste(()=>this.ouvre(suite)))};w.append(l)}c.append(z,qd,m,w)})},
  stop(){garde();mort=1}}})();
