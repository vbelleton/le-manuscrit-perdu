# Didacticiel interactif dans le premier niveau (demande de Jonathan, 2 janvier 2027,
# sans ticket) : un vrai cours pour apprendre à jouer. À chaque nouvelle action,
# l'écran se fige, on voit quelle touche appuyer (clavier, tactile, manette),
# une petite animation montre le geste, et le joueur fait l'action pour continuer.
# Bouton « Passer le cours » ; mémorisé localement pour ne pas répéter le cours
# à chaque recommencement, sauf en mode atelier.
# Enchaînement cours par cours (confirmation de Jonathan, 2 janvier 2027) :
# après chaque cours, un vrai temps de jeu libre est garanti avant le suivant
# (au moins 8 s ET au moins 220 px parcourus depuis la fin du cours), même si
# le héros est déjà au-delà du seuil du cours suivant.
JS = r"""
/* ---- didacticiel interactif du premier niveau ---- */
(()=>{const CLE='didacticielReve';let fait=0;try{fait=+localStorage[CLE]||0}catch{}
const atelier=()=>{try{return!!localStorage.atelier}catch{return false}};
if(fait&&!atelier())return;
const ETAPES=[
 {t:'Avancer',d:'Pour marcher, appuie sur la touche de droite.',k:'→ ou D',tac:'le bouton de droite',man:'la croix, à droite',anim:'droite',ok:e=>e.key==='ArrowRight'||e.key.toLowerCase()==='d',poll:()=>typeof T!=='undefined'&&T.d},
 {t:'Sauter',d:'Pour sauter par-dessus un trou, appuie sur la touche de saut. Appuie deux fois pour sauter plus haut !',k:'Espace ou ↑',tac:'le bouton de saut',man:'le bouton de saut',anim:'saut',ok:e=>e.key===' '||e.key==='ArrowUp'||e.key.toLowerCase()==='z',poll:()=>typeof T!=='undefined'&&T.s},
 {t:'Parler',d:'Approche-toi d’un personnage et reste près de lui : il te parlera tout seul. Essaie avec tes camarades !',k:'→ pour t’approcher',tac:'avance vers lui',man:'avance vers lui',anim:'droite',ok:e=>e.key==='ArrowRight'||e.key.toLowerCase()==='d',poll:()=>typeof T!=='undefined'&&T.d},
 {t:'Les parchemins',d:'Marche sur un parchemin pour le ramasser : il contient des mots du psaume à retrouver. Bonne route !',k:'→ pour avancer',tac:'avance dessus',man:'avance dessus',anim:'droite',ok:e=>e.key==='ArrowRight'||e.key.toLowerCase()==='d',poll:()=>typeof T!=='undefined'&&T.d}];
let etape=0,x0=null,pan=null,attente=null,libreDepuis=0,xLibre=null;
const LIBRE_MS=8000,LIBRE_PX=220;
const style=document.createElement('style');style.textContent=
'#didac{position:fixed;left:50%;bottom:4%;transform:translateX(-50%);z-index:60;max-width:min(92vw,520px);background:rgba(24,18,48,.94);color:#fff6dc;border:2px solid #e8b64c;border-radius:18px;padding:16px 20px;text-align:center;font-family:inherit;box-shadow:0 8px 32px rgba(0,0,0,.5)}'+
'#didac h2{margin:0 0 6px;font-size:1.25rem}#didac p{margin:0 0 10px;line-height:1.4}'+
'#didac .touche{display:inline-block;background:#fff6dc;color:#241a3a;border-radius:10px;padding:8px 16px;font-weight:700;font-size:1.1rem;margin-bottom:10px;animation:didacPulse 1s infinite alternate}'+
'#didac .anim{font-size:2rem;line-height:1;margin-bottom:8px;display:block}'+
'#didac .anim.droite{animation:didacDroite 1.2s infinite}#didac .anim.saut{animation:didacSaut 1.2s infinite}'+
'@keyframes didacPulse{from{transform:scale(1)}to{transform:scale(1.08)}}'+
'@keyframes didacDroite{0%{transform:translateX(-26px)}70%{transform:translateX(26px)}100%{transform:translateX(26px);opacity:.2}}'+
'@keyframes didacSaut{0%,100%{transform:translateY(8px)}45%{transform:translateY(-22px)}}'+
'#didac button{background:transparent;color:#e8d9a8;border:1px solid #e8b64c;border-radius:10px;padding:6px 14px;cursor:pointer;font:inherit}';
document.head.append(style);
const tactile=()=>matchMedia('(pointer:coarse)').matches;
const manette=()=>{try{return[...navigator.getGamepads()].some(p=>p&&p.connected)}catch{return false}};
const termine=()=>{try{localStorage[CLE]=1}catch{}ferme();};
const ferme=()=>{if(pan){pan.remove();pan=null}if(attente){clearInterval(attente);attente=null}removeEventListener('keydown',touche,true);
 if(window.partie&&partie.busy&&partie.scene.key==='jerusalem')partie.va();};
const suivante=()=>{ferme();etape++;libreDepuis=Date.now();
 xLibre=(window.partie&&partie.h)?partie.h.x:null;
 if(etape>=ETAPES.length)termine();};
function touche(e){const E=ETAPES[etape];if(E&&E.ok(e)){e.preventDefault();suivante();}}
const montre=()=>{const E=ETAPES[etape];if(!E)return;partie.stop();
 pan=document.createElement('div');pan.id='didac';pan.setAttribute('role','dialog');pan.setAttribute('aria-label','Cours : '+E.t);
 const anim=document.createElement('span');anim.className='anim '+E.anim;anim.textContent=E.anim==='saut'?'⬆':'➡';
 const h=document.createElement('h2');h.textContent='Cours '+(etape+1)+' sur '+ETAPES.length+' : '+E.t;
 const p=document.createElement('p');p.textContent=E.d;
 const k=document.createElement('span');k.className='touche';
 k.textContent=manette()?E.man:tactile()?E.tac:E.k;
 const b=document.createElement('button');b.type='button';b.textContent='Passer le cours';b.onclick=termine;
 pan.append(anim,h,p,k,document.createElement('br'),b);document.body.append(pan);
 addEventListener('keydown',touche,true);
 attente=setInterval(()=>{if(E.poll&&E.poll())suivante();
  if(manette()){const g=[...navigator.getGamepads()].find(p=>p&&p.connected);
   if(g&&(g.buttons.some(x=>x.pressed)||Math.abs(g.axes[0]||0)>.6))suivante();}},150);};
const guet=setInterval(()=>{if(!window.partie||!partie.h||partie.scene.key!=='jerusalem'||partie.busy||pan)return;
 if(x0===null)x0=partie.h.x;
 /* temps de jeu libre garanti entre deux cours */
 if(etape>0&&(Date.now()-libreDepuis<LIBRE_MS||
   (xLibre!==null&&partie.h.x-xLibre<LIBRE_PX)))return;
 const dx=partie.h.x-x0;
 if(etape===0&&dx<40)montre();
 else if(etape===1&&dx>260)montre();
 else if(etape===2&&dx>620)montre();
 else if(etape===3&&dx>1050)montre();
 if(etape>=ETAPES.length)clearInterval(guet);},300);})();
"""
i = s.rindex('</script>')
s = s[:i] + JS + s[i:]
