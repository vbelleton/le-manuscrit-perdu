/* ---- manette de jeu (Gamepad API). Bas : sauter / valider ; droite : retour ; gauche : lancer ; haut : lexique ; gâchettes : bouclier ; Start : pause */
const manette=(()=>{const M={on:0,bloque:0,nom:''},av={},rep={d:'',t:0};let actif=0,index=-1;
 const lis=()=>{try{const L=[...navigator.getGamepads()].filter(Boolean);return L.find(p=>p.index===index&&p.buttons.some(b=>b.pressed))||L.find(p=>p.buttons.some(b=>b.pressed)||p.axes.slice(0,2).some(a=>Math.abs(a)>.5))||L.find(p=>p.index===index)||L[0]}catch{M.bloque=1}};
 const texte=()=>{const m=$('mano');if(!m)return;const sony=/054c|dualsense|dualshock|playstation/i.test(M.nom);m.textContent=M.bloque?'Manette : ton navigateur la bloque sur cette page.':M.on?'Manette reconnue. '+(sony?'Croix':'Bouton du bas')+' : sauter et valider. '+(sony?'Rond':'Bouton de droite')+' : retour. Start : pause.':'Manette : appuie sur un de ses boutons pour la connecter.'};
 const mode=v=>{if(actif===v)return;actif=v;document.body.classList.toggle('manette',!!v)};
 // les boutons visibles de la fenêtre la plus haute
 const zone=()=>!$('pan').hidden?$('carte').querySelector('.fiche')||$('carte'):!$('titre').hidden?$('titre'):null;
 const liste=z=>[...z.querySelectorAll('button,input[type=range]')].filter(b=>!b.disabled&&b.getClientRects().length),vise=b=>{b.focus({preventScroll:true});b.scrollIntoView({block:'nearest'})};
 const va=(z,dx,dy)=>{const L=liste(z),a=document.activeElement,i=L.indexOf(a);if(!L.length)return;if(i<0)return vise(L[0]);
  if(a.type==='range'&&dx){a.value=+a.value+dx*(+a.step>.02?+a.step:(a.max-a.min||1)/10);a.dispatchEvent(new Event('input',{bubbles:true}));a.dispatchEvent(new Event('change',{bubbles:true}));return}
  const c=b=>{const r=b.getBoundingClientRect();return[r.left+r.width/2,r.top+r.height/2,r]},[x,y,ra]=c(a);let m,n=1e9;for(const b of L){if(b===a)continue;const[X,Y,r]=c(b),d=dx?(X-x)*dx:(Y-y)*dy,cote=dx?Math.max(0,Math.abs(Y-y)-Math.min(r.height,ra.height)/2):Math.max(0,r.left-ra.right,ra.left-r.right);if(d<6)continue;if(dx&&cote>r.height*.6)continue;const s=d+cote*2+(dy?Math.abs(X-x)*.15:0);if(s<n){n=s;m=b}}if(m)vise(m);son(420,.05,'sine',.05)};
 const valide=z=>{const L=liste(z),a=document.activeElement;let i=L.indexOf(a);if(z!==$('titre')&&performance.now()-ouvert<900)return;if(i<0){(z.querySelector('.go:not([disabled])')||L[0])?.click();return}if(a.type==='range')return;a.click();setTimeout(()=>{const z2=zone();if(z2===z&&!z.contains(document.activeElement)&&z.isConnected){const b=liste(z)[i];if(b)vise(b)}},30)};
 const retour=()=>dispatchEvent(new KeyboardEvent('keydown',{code:'Escape',key:'Escape'}));
 const tic=()=>{requestAnimationFrame(tic);const p=lis();if(!p){if(M.on){M.on=0;for(const k of'gdslb')T[k]=0;for(const k in av)delete av[k];mode(0);texte();if(window.partie&&$('titre').hidden&&$('pan').hidden&&$('intro').hidden&&!partie.busy)$('pause').click()}else if(M.bloque===1){M.bloque=2;texte()}return}
  const b=i=>!!p.buttons[i]?.pressed||p.buttons[i]?.value>.5,ax=i=>p.axes[i]||0,std=p.mapping==='standard',hat=std?9:p.axes.length>9&&ax(9)!==0?Math.round((ax(9)+1)*3.5):9,A={g:ax(0)<-.35||b(14)&&std||[5,6,7].includes(hat),d:ax(0)>.35||b(15)&&std||[1,2,3].includes(hat),h:ax(1)<-.55||b(12)&&std||[7,0,1].includes(hat),z:ax(1)>.55||b(13)&&std||[3,4,5].includes(hat),s:b(0),r:b(1),l:b(2),x:b(3),b:b(4)||b(5)||b(6)||b(7),sel:b(8),st:b(9)};
  const neuf=k=>A[k]&&!av[k],un=Object.keys(A).some(neuf);if(!M.on||index!==p.index){M.on=1;index=p.index;M.nom=p.id;texte();if($('titre').hidden)dit('Manette reconnue.',2500);if(un)mode(1);for(const k in A)av[k]=A[k];return}if(un)mode(1);
  const z=zone(),intro_=!$('intro').hidden;
  if(intro_){for(const k of'gdslb')if(av['T'+k]){T[k]=0;av['T'+k]=0}if(neuf('s')||neuf('d'))$('introv').click();else if(neuf('r')||neuf('st'))$('introp').click()}
  else if(z){for(const k of'gdslb')if(av['T'+k]){T[k]=0;av['T'+k]=0}
   const D=A.g?'g':A.d?'d':A.h?'h':A.z?'z':'',t=performance.now();if(D&&(D!==rep.d||t>rep.t)){rep.t=t+(D!==rep.d?380:130);va(z,D==='g'?-1:D==='d'?1:0,D==='h'?-1:D==='z'?1:0)}rep.d=D;
   if(neuf('s'))valide(z);else if(z!==$('titre')&&(neuf('r')||neuf('st')))retour();const y=ax(3);if(std&&Math.abs(y)>.25)for(const q of[z,$('carte'),$('pan')])q.scrollTop+=y*14}
  else if(window.partie){const J={g:A.g&&!A.d,d:A.d,s:A.s,l:A.l||A.r,b:A.b};for(const k in J){const v=J[k]?1:0;if(v!==(av['T'+k]||0)){T[k]=v;av['T'+k]=v;if(v&&!partie.busy){if(k==='s')T.sj=1;if(k==='l')T.lj=1}}}if(neuf('st'))$('pause').click();else if((neuf('x')||neuf('sel'))&&!partie.busy)lexique()}
  for(const k in A)av[k]=A[k]};
 M.active=()=>!!actif;M.secoue=()=>{if(!actif)return;try{lis()?.vibrationActuator?.playEffect?.('dual-rumble',{duration:180,strongMagnitude:.6,weakMagnitude:.4})?.catch?.(()=>{})}catch{}};
 for(const n of['pointerdown','keydown'])addEventListener(n,e=>e.isTrusted&&mode(0),true);
 M.lance=()=>{if(!navigator.getGamepads||document.featurePolicy?.allowsFeature?.('gamepad')===false)M.bloque=1;texte();requestAnimationFrame(tic)};return M})();
