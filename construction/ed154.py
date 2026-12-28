# demande 62 : jouer sans connexion (sw.js, copié à la racine du site par construire.sh) et installer le jeu ; bouton rangé dans les réglages
r('<script src="https://cdn.jsdelivr.net/npm/phaser','''<script>
(()=>{if(self!==top||!location.protocol.startsWith('http')||!('serviceWorker' in navigator))return;
const S=navigator.serviceWorker,seul=matchMedia('(display-mode: standalone)').matches||navigator.standalone===true;
let inv=null;addEventListener('beforeinstallprompt',e=>{e.preventDefault();inv=e});
const mot=document.createElement('div');mot.id='reseau';mot.setAttribute('role','status');document.body.append(mot);
const dit=(t,ms=4500)=>{mot.textContent=t;mot.classList.add('on');clearTimeout(mot.w);mot.w=setTimeout(()=>mot.classList.remove('on'),ms)};
// jeu installé : on range aussi tous les décors et tous les psaumes, un par un, une fois par version
const tout=async()=>{try{const v=await(await fetch('VERSION')).text();if(localStorage.horsligne===v)return;for(const f of await(await fetch('fichiers.json')).json())if(!(await fetch(f)).ok)return;localStorage.horsligne=v}catch{}};
addEventListener('load',()=>S.register('sw.js').then(()=>S.ready).then(()=>{if(seul)setTimeout(tout,8000)}).catch(()=>{}));
addEventListener('offline',()=>{if(S.controller)dit('Hors ligne : le jeu continue sans connexion.')});addEventListener('online',()=>dit('Connexion retrouvée.'));
addEventListener('load',()=>{if(seul)return;const place=document.querySelector('#plus>.choix');if(!place)return;
const b=document.createElement('button');b.id='installer';b.textContent='Installer le jeu';place.append(b);b.hidden=!inv;
addEventListener('beforeinstallprompt',()=>{b.hidden=false});addEventListener('appinstalled',()=>{b.hidden=true;setTimeout(tout,3000)});
b.onclick=async()=>{if(!inv)return dit('Touche « Partager », puis « Sur l’écran d’accueil ». Le jeu marchera ensuite sans connexion.',12000);inv.prompt();const c=await inv.userChoice.catch(()=>0);inv=null;b.hidden=c?.outcome==='accepted'};
if(/iphone|ipad|ipod/i.test(navigator.userAgent)||navigator.platform==='MacIntel'&&navigator.maxTouchPoints>1)b.hidden=false})})();
</script><script src="https://cdn.jsdelivr.net/npm/phaser''')
r('</style>','''#reseau{position:fixed;left:50%;top:max(66px,env(safe-area-inset-top));transform:translateX(-50%);z-index:60;max-width:min(88vw,460px);background:linear-gradient(#f8ebc9,#ecd39d);color:#2a1a10;border:3px solid #6b3f22;border-radius:8px;padding:9px 16px;font:700 16px Rubik,Arial,sans-serif;text-align:center;opacity:0;pointer-events:none;transition:opacity .3s}#reseau.on{opacity:1}
</style>''')
