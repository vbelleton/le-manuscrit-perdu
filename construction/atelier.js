/* ---- réglages du jeu (page d'admin, onglet Réglages) */
const REGL=/*REGL*/{};
/* ---- l'accès de test : ajouter #atelier à l'adresse, ou taper « atelier » sur l'accueil. #joueur le referme. */
let essai=0;const visites=new Set((()=>{try{return JSON.parse(localStorage.lieuxvus||'[]')}catch{return[]}})());
const atelierMet=x=>{essai=x;try{x?localStorage.atelier=1:delete localStorage.atelier}catch{}document.body.classList.toggle('atelier',!!x)};
{let v=0;try{v=localStorage.atelier}catch{}atelierMet(v?1:0);const lit=()=>{const h=location.hash;if(h==='#atelier')atelierMet(1);if(h==='#joueur')atelierMet(0)};lit();addEventListener('hashchange',lit);
 let m='';addEventListener('keydown',e=>{if($('titre').hidden||e.key.length>1)return;m=(m+e.key.toLowerCase()).slice(-7);if(m==='atelier'){atelierMet(1);[523,784,1047].forEach((f,i)=>son(f,.3,'triangle',.1,1,i*.1))}})}
const NOMSCENE={jerusalem:'Jérusalem',desert:'Le désert',grotte:'La grotte',mer:'La mer',ciel:'La montagne',bethesda:'Béthesda',fosse:'Le palais bleu',vallee:'La vallée',jericho:'Jéricho',temple:'Le Temple'};
const visite=k=>{if(!NOMSCENE[k]||visites.has(k))return;visites.add(k);try{localStorage.lieuxvus=JSON.stringify([...visites])}catch{}};
// un nom de lieu ne se lit qu'une fois le lieu visité
const lieuSu=n=>essai||!n||Object.keys(NOMSCENE).some(k=>visites.has(k)&&n.toLowerCase().includes(NOMSCENE[k].toLowerCase().replace(/^l[ea] /,'')))?n:'Plus loin';
