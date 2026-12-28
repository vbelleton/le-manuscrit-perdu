# ticket 77 : détection de la manette et touches gauche/droite sur la page titre et dans le menu Pause.
# Victor : « La détection de la manette serait intéressante à faire figurer sur la page d'accueil
# directement sur le page titre du jeu et l'autorisation. Pour les touches gauche et droite devrait
# être là aussi. Ça serait mieux et tout ça ça devrait aussi être dans le menu. »
# Précision de Victor : le jeu ne doit pas pouvoir être lancé s'il reste une autorisation manette
# en attente, avec un texte rappelant d'aller autoriser ce qu'il faut pour la manette.
# État existant réutilisé : manette.manque() (manette détectée, non standard, gauche/droite via
# WebHID pas encore autorisés) et manette.branche() (bouton « Activer gauche et droite »).
# Jusqu'ici, #mano n'était visible que dans les réglages (ed121 l'y a rangé).
# Quatre états : aucune manette (lancement libre, clavier/tactile jamais bloqués), navigateur qui
# bloque la manette (lancement libre), autorisation en attente (lancement bloqué depuis la page
# titre : Commencer, Reprendre, Niveaux, Parties), manette détectée et utilisable (lancement
# libre). Si le joueur a remappé ses touches, l'autorisation n'est plus nécessaire : pas de blocage.
# Sortie du blocage : autoriser, ou débrancher la manette pour jouer au clavier ou au tactile.
# Dans Pause : mêmes informations ; le bouton d'activation déjà présent (ed79) est conservé sans
# doublon, et Reprendre n'est pas bloqué (la partie est déjà lancée).
r("</style>", """#etat-manette{max-width:660px;margin:12px 0 0;padding:12px 16px;background:#211a3ad9;border:2px solid #fff4dc33;border-radius:14px;font-size:16px;line-height:1.35;color:#fff6e0;text-shadow:none}
#etat-manette.attente{border-color:#ffd34d}
#etat-manette button{display:block;min-height:48px;margin-top:10px;padding:10px 18px;border-radius:12px;font-size:16px}
#carte .etat-manette-pause{font-size:17px}
@media(max-height:460px){#etat-manette{margin-top:8px;padding:8px 12px;font-size:14px}#etat-manette button{min-height:44px;margin-top:6px}}
</style>""")
r("musique.note_('pause-ouverte');c.append(commandes_.table());",
  "musique.note_('pause-ouverte');c.append(commandes_.table());blocManettePause_(c);")
r("manette.lance();", """manette.lance();
// ticket 77 : état de la manette sur la page titre, lancement bloqué si autorisation en attente
const etatManette_=(on,bloque,manque,perso)=>bloque&&!on?'bloquee':!on?'aucune':manque&&!perso?'attente':'ok';
const texteManette_=(e,pause)=>({
 aucune:'Manette non détectée : appuie sur un de ses boutons pour la connecter. Gauche et droite au clavier : ← → ou Q et D pour courir.',
 bloquee:'Manette : ton navigateur la bloque sur cette page. Gauche et droite au clavier : ← → ou Q et D pour courir.',
 ok:'Manette détectée. Gauche et droite : la croix de la manette pour courir.',
 attente:'Manette détectée, mais gauche et droite attendent ton autorisation. Autorise la manette pour pouvoir lancer le jeu : '+(pause?'utilise le bouton « Activer gauche et droite » ci-dessous, puis choisis ta manette dans la petite fenêtre.':'clique sur « Activer gauche et droite », puis choisis ta manette dans la petite fenêtre.')+' Ou débranche la manette pour jouer au clavier ou au tactile.'})[e];
const etatManetteActuel_=()=>{let perso=false;try{perso=!!JSON.parse(localStorage.manettes||'{}')[manette.nom]}catch{}return etatManette_(manette.on,manette.bloque,manette.manque(),perso)};
const blocManettePause_=c=>{const p=el('p',texteManette_(etatManetteActuel_(),1),'info etat-manette-pause');p.setAttribute('aria-live','polite');c.append(p)};
{const zone=el('p',null);zone.id='etat-manette';zone.setAttribute('aria-live','polite');$('jouer').parentNode.after(zone);
 const LANCE=['jouer','suite','niveaux','bparties'];let dernier='',bloques=new Set();
 const maj=()=>{const e=etatManetteActuel_(),attente=e==='attente',actif=document.activeElement;
  for(const id of LANCE){const b=$(id);if(!b)continue;
   if(attente){if(!b.disabled){b.disabled=true;bloques.add(id)}b.setAttribute('aria-describedby','etat-manette')}
   else{if(bloques.has(id)&&(id!=='jouer'||window.partie)){b.disabled=false;bloques.delete(id)}b.removeAttribute('aria-describedby')}}
  if(e===dernier)return;dernier=e;zone.className=attente?'attente':'';zone.textContent=texteManette_(e,0);
  if(attente){const b=manette.branche(()=>{dernier='';maj()});b.className='go';zone.append(b);
   if(actif&&LANCE.includes(actif.id))b.focus({preventScroll:true})}};
 document.addEventListener('click',e=>{if(etatManetteActuel_()!=='attente')return;
  if(e.target.closest?.('#jouer,#suite,#niveaux,#bparties')){e.preventDefault();e.stopPropagation();
   zone.scrollIntoView({block:'nearest'});zone.querySelector('button')?.focus({preventScroll:true})}},true);
 window.__manetteTitre={etat:etatManetteActuel_,etatManette_};
 maj();setInterval(maj,300)}""")
