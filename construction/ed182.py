# ticket 90 : au début du jeu, le joueur peut assigner les touches aux différents contrôles.
# Demande : « au début du jeu, le joueur doit pouvoir assigner les touches aux différents contrôles ».
# Existant réutilisé : l'assignation manette (manette.reglage, gardée par manette) n'est pas
# dupliquée ; le panneau ci-dessous y renvoie quand une manette est détectée. Elle n'était
# accessible que dans les Réglages de la page titre ou dans Pause, et le clavier n'était pas
# assignable du tout (touches fixes dans touches()).
# Ici : bouton « Touches » sur la page titre (avant de lancer) et dans Pause, assignation
# clavier pour gauche, droite, sauter, se baisser, lumière/parler, lancer, bouclier.
# Une touche choisie remplace les touches d'origine de cette commande ; si elle servait à une
# autre commande, les deux s'échangent ou l'autre perd cette touche (dit à l'écran).
# Choix gardé dans localStorage.clavier, « Remettre comme au début » pour revenir.
# Touches réservées aux menus, non assignables : Entrée, Échap, Tab, L (lexique),
# F (plein écran), P (pause de l'introduction), 1 à 4 (combat).
# Les rappels (page titre #clav, tableau de Pause, leçon, boutons Parler/Libère, fronde)
# montrent les touches assignées. Ne touche pas aux boutons d'origine de la manette (#31).
r("</style>", """#btouches{min-height:48px}
#carte .touches button{min-height:48px}
</style>""")
r("function panneau(remplir,de=partie.h){", r"""const clavier=(()=>{const ACTIONS=[['g','Gauche'],['d','Droite'],['s','Sauter'],['z','Se baisser'],['e','Libérer la lumière / parler'],['l','Lancer'],['b','Bouclier']];
 const DEFAUT={g:['ArrowLeft','KeyQ','KeyA'],d:['ArrowRight','KeyD'],s:['Space','ArrowUp','KeyZ','KeyW'],z:['ArrowDown','KeyS'],e:['KeyV'],l:['KeyX','KeyJ'],b:['KeyC','KeyK']};
 const RESERVE={Enter:'Entrée sert à valider dans les fenêtres.',Escape:'Échap sert à ouvrir et fermer Pause.',Tab:'Tab sert à se déplacer dans les fenêtres.',KeyL:'L sert à ouvrir le lexique.',KeyF:'F sert au plein écran.',KeyP:"P sert à mettre l'introduction en pause.",Digit1:'1 à 4 servent pendant les combats.',Digit2:'1 à 4 servent pendant les combats.',Digit3:'1 à 4 servent pendant les combats.',Digit4:'1 à 4 servent pendant les combats.',Numpad1:'1 à 4 servent pendant les combats.',Numpad2:'1 à 4 servent pendant les combats.',Numpad3:'1 à 4 servent pendant les combats.',Numpad4:'1 à 4 servent pendant les combats.'};
 let perso={};try{perso=JSON.parse(localStorage.clavier||'{}')||{}}catch{}
 perso=Object.fromEntries(ACTIONS.filter(([k])=>typeof perso[k]==='string'&&/^[A-Za-z0-9]+$/.test(perso[k])&&!RESERVE[perso[k]]).map(([k])=>[k,perso[k]]));
 const codes=k=>perso[k]?[perso[k]]:DEFAUT[k].filter(c=>!Object.values(perso).includes(c));
 const NOM={ArrowLeft:'←',ArrowRight:'→',ArrowUp:'↑',ArrowDown:'↓',Space:'Espace',Enter:'Entrée',Escape:'Échap',ShiftLeft:'Maj gauche',ShiftRight:'Maj droite',ControlLeft:'Ctrl gauche',ControlRight:'Ctrl droit',AltLeft:'Alt gauche',AltRight:'Alt droit',Backspace:'Retour arrière',CapsLock:'Verr. maj',Semicolon:';',Comma:',',Period:'.',Slash:'/',Backslash:'\\',BracketLeft:'[',BracketRight:']',Quote:"'",Minus:'-',Equal:'=',Backquote:'`'};
 const nom=c=>NOM[c]||c.replace(/^Key/,'').replace(/^Digit/,'').replace(/^Numpad/,'Pavé ');
 const noms=k=>codes(k).map(nom),nomAction=k=>noms(k)[0]||'—';
 const bas=new Set(),enJeu=()=>$('titre').hidden&&$('pan').hidden&&$('intro').hidden;
 addEventListener('keydown',e=>{if(e.ctrlKey||e.metaKey||e.altKey)return;if(enJeu()){bas.add(e.code);if(!e.repeat&&codes('l').includes(e.code)&&window.partie?.h&&!partie.busy)T.lj=1}},true);
 addEventListener('keyup',e=>bas.delete(e.code),true);addEventListener('blur',()=>bas.clear());
 const garde=()=>{try{localStorage.clavier=JSON.stringify(perso)}catch{}majClav()};
 const majClav=()=>{const u=$('clav');if(!u)return;const li=(ks,t)=>{const l=el('li');ks.forEach((x,i)=>{if(i)l.append(' ');l.append(el('kbd',x))});l.append(' '+t);return l};
  u.replaceChildren(li([nomAction('g'),nomAction('d')],'courir'),li([nomAction('z')],'se baisser'),li([nomAction('s')],'ou un clic : sauter'))};
 const ouvre=ret=>{let attend=null;panneau(c=>{tete(c,'Choisir les touches');
  const n=el('p','Choisis une commande, puis appuie sur la touche que tu veux. Échap annule.','info');n.setAttribute('aria-live','polite');
  const d=el('div',null,'touches'),bas_=el('div',null,'choix'),o=el('button','Remettre comme au début'),f=el('button','Fermer','go');o.type=f.type='button';bas_.append(f,o);c.append(n,d,bas_);
  if(window.manette?.on){const m=el('button','Touches de la manette','relire');m.type='button';m.onclick=()=>{fini();fermer(()=>manette.reglage(ret))};c.insertBefore(m,bas_)}
  const B={},montre=()=>{for(const[k]of ACTIONS){B[k].lastChild.textContent=attend===k?'Appuie…':noms(k).join(' ou ');B[k].classList.toggle('attend',attend===k)}};
  for(const[k,t]of ACTIONS){const b=B[k]=el('button');b.type='button';b.append(el('span',t),el('b',''));b.onclick=()=>{attend=attend===k?null:k;n.textContent=attend?t+' : appuie sur la touche que tu veux. Échap annule.':'Choisis une commande, puis appuie sur la touche que tu veux.';montre()};d.append(b)}
  const touche=e=>{if(!attend)return;e.preventDefault();e.stopPropagation();const k=attend,t=ACTIONS.find(a=>a[0]===k)[1];
   if(e.code==='Escape'){attend=null;n.textContent='Rien n’a changé.';montre();B[k].focus();return}
   if(/^(Control|Alt|Meta)/.test(e.code))return;
   if(RESERVE[e.code]){n.textContent=RESERVE[e.code]+' Choisis une autre touche pour '+t.toLowerCase()+'.';return}
   const ancien=perso[k],autre=ACTIONS.map(a=>a[0]).find(q=>q!==k&&perso[q]===e.code);
   const servait=ACTIONS.filter(([q])=>q!==k&&codes(q).includes(e.code)).map(([,x])=>x.toLowerCase());
   if(autre){if(ancien)perso[autre]=ancien;else delete perso[autre]}
   perso[k]=e.code;attend=null;garde();montre();son(660,.15);
   n.textContent=t+' : '+nom(e.code)+'. C’est gardé.'+(servait.length?' Elle ne servira plus pour '+servait.join(' ni ')+'.':'');B[k].focus()};
  const fini=()=>removeEventListener('keydown',touche,true);
  addEventListener('keydown',touche,true);
  o.onclick=()=>{perso={};attend=null;garde();montre();n.textContent='Les touches d’origine sont revenues.'};
  f.onclick=()=>{fini();fermer(ret)};montre()})};
 majClav();
 return{codes,nom,noms,nomAction,down:k=>codes(k).some(c=>bas.has(c)),ouvre,
  bouton(){const b=el('button','Touches');b.type='button';b.id='btouches';b.style.background='#fff4dc26';b.setAttribute('aria-label','Choisir les touches');b.onclick=()=>{if(!window.partie?.h)return;b.blur();ouvre()};return b}}})();
function panneau(remplir,de=partie.h){""")
# accès depuis la page titre, avant de lancer, à côté de Réglages
r("$('jouer').parentNode.append(o);","$('jouer').parentNode.append(o,clavier.bouton());")
# accès aussi depuis Pause, sous le tableau des commandes
r("c.append(commandes_.table());","""c.append(commandes_.table());{const b=el('button','Choisir les touches','relire');b.type='button';b.onclick=()=>fermer(()=>clavier.ouvre(()=>partie.va()));c.append(b)}""")
# le jeu lit les touches assignées, plus les touches fixes de Phaser
r("g=k.g.isDown||k.q.isDown||k.a.isDown||T.g,d=k.d.isDown||k.d2.isDown||T.d;",
  "g=clavier.down('g')||T.g,d=clavier.down('d')||T.d;")
r("appui=[k.s,k.s2,k.s3,k.s4].map(x=>J(x)).some(Boolean)||T.sj",
  "appui=T.sj")
r("tenu=k.s.isDown||k.s2.isDown||k.s3.isDown||k.s4.isDown||T.s||commandes_.tenues.size>0",
  "tenu=clavier.down('s')||T.s||commandes_.tenues.size>0")
r("k.b.isDown||k.b2.isDown||T.b","clavier.down('b')||T.b")
r("[k.l,k.l2].map(x=>J(x)).some(Boolean)||T.lj","T.lj")
r("[this.k.l,this.k.l2].map(x=>J(x)).some(Boolean)||T.lj","T.lj")
r("k.z.isDown||k.z2.isDown||T.z","clavier.down('z')||T.z")
r("this.k.s.isDown||T.s","clavier.down('s')||T.s",2)
r("e.code==='KeyV'","clavier.codes('e').includes(e.code)")
r("!/^(Space|ArrowUp|KeyZ|KeyW)$/.test(e.code)","!clavier.codes('s').includes(e.code)")
r("if(e.code==='Space'||e.code==='ArrowUp')e.preventDefault()",
  "if(['Space','ArrowUp','ArrowDown','ArrowLeft','ArrowRight'].includes(e.code))e.preventDefault()")
# les rappels montrent les touches assignées
r("d?['◀','▶']:['←','→']","d?['◀','▶']:[clavier.nomAction('g'),clavier.nomAction('d')]")
r("d?['Saut']:['Espace','↑']","d?['Saut']:[clavier.nomAction('s')]")
r("d?['▼']:['↓']","d?['▼']:[clavier.nomAction('z')]")
r("d?['La sphère']:['V']","d?['La sphère']:[clavier.nomAction('e')]")
r("d?[$('tl').textContent]:['X']","d?[$('tl').textContent]:[clavier.nomAction('l')]")
r("d?['Le bouclier']:['C']","d?['Le bouclier']:[clavier.nomAction('b')]")
r("'Flèches ← → ou Q et D pour courir. Pour sauter : Espace, flèche ↑, Z ou un clic. Reste appuyé pour sauter plus haut. V libère la lumière de ta sphère.'",
  "'Courir : '+clavier.noms('g').join(' ou ')+' et '+clavier.noms('d').join(' ou ')+'. Sauter : '+clavier.noms('s').join(' ou ')+' ou un clic, reste appuyé pour sauter plus haut. '+clavier.nomAction('e')+' libère la lumière de ta sphère.'")
r("['V'],n:'parler","[clavier.nomAction('e')],n:'parler")
r("'Touche V'","'Touche '+clavier.nomAction('e')",3)
r("'la touche V'","'la touche '+clavier.nomAction('e')")
r("matchMedia('(pointer:coarse)').matches?'Fronde':'X'","matchMedia('(pointer:coarse)').matches?'Fronde':clavier.nomAction('l')")
r("'Lance : X'","'Lance : '+clavier.nomAction('l')")
# compatibilité ed175 (ticket 77, pas encore fusionné) : son texte gauche/droite suit aussi
if "Gauche et droite au clavier : ← → ou Q et D pour courir." in s:
    s=s.replace("Gauche et droite au clavier : ← → ou Q et D pour courir.",
                "Gauche et droite au clavier : '+clavier.noms('g').join(' ou ')+' et '+clavier.noms('d').join(' ou ')+' pour courir.")
# le nom affiché est la lettre imprimée sur la touche (clavier français compris), pas sa place sur un clavier américain
r(" const nom=c=>NOM[c]||"," let lettres={};try{lettres=JSON.parse(localStorage.clavierLettres||'{}')||{}}catch{}\n const nom=c=>(typeof lettres[c]==='string'&&lettres[c].slice(0,2))||NOM[c]||")
r("perso[k]=e.code;attend=null;garde();","perso[k]=e.code;if(e.key?.length===1&&e.key.trim()){lettres[e.code]=e.key.toUpperCase();try{localStorage.clavierLettres=JSON.stringify(lettres)}catch{}}attend=null;garde();")
