// ticket #145 : captures aux tailles réelles + mesure des textes (nombre, longueur, chevauchements) : J=dossier node t_145.js
const {chromium,devices}=require('/opt/node22/lib/node_modules/playwright');
const fs=require('fs');
const SORTIE=process.env.SORTIE||'rapport145';
const TAILLES=[
 {nom:'ordinateur',o:{viewport:{width:1280,height:720}}},
 {nom:'iphone-portrait',o:{...devices['iPhone 13']}},
 {nom:'iphone-paysage',o:{...devices['iPhone 13 landscape']}},
 {nom:'petit-ecran',o:{viewport:{width:320,height:568}}},
];
const ECRANS=['intro','parchemin','fin'];
// règle #132 : un texte principal, une consigne courte, environ deux lignes maximum
const MAX_LIGNES=2;

// mesure dans le DOM : textes visibles, longueur, chevauchements entre zones de texte
const mesure=()=>{const els=[...document.querySelectorAll('body *')].filter(e=>{const r=e.getBoundingClientRect(),s=getComputedStyle(e);const t=[...e.childNodes].some(n=>n.nodeType===3&&n.textContent.trim());return t&&r.width>0&&r.height>0&&s.visibility!=='hidden'&&s.display!=='none'&&+s.opacity>0});
 const zones=els.map(e=>{const r=e.getBoundingClientRect(),t=e.innerText.trim();const lh=parseFloat(getComputedStyle(e).lineHeight)||parseFloat(getComputedStyle(e).fontSize)*1.2;return{txt:t.slice(0,60),long:t.length,lignes:Math.round(r.height/lh),x:r.left,y:r.top,w:r.width,h:r.height}});
 let chevauche=0;const paires=[];for(let i=0;i<zones.length;i++)for(let j=i+1;j<zones.length;j++){const a=zones[i],b=zones[j];const ox=Math.min(a.x+a.w,b.x+b.w)-Math.max(a.x,b.x),oy=Math.min(a.y+a.h,b.y+b.h)-Math.max(a.y,b.y);if(ox>2&&oy>2){chevauche++;paires.push([a.txt,b.txt])}}
 return{visibles:zones.length,simultanes:zones.length,longueurMax:Math.max(0,...zones.map(z=>z.long)),tropLongs:zones.filter(z=>z.lignes>2).map(z=>z.txt),chevauchements:chevauche,paires};};

(async()=>{const b=await chromium.launch({args:['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader']});const H={'access-control-allow-origin':'*'};
fs.mkdirSync(SORTIE,{recursive:true});const rapport=[];
for(const t of TAILLES){const c=await b.newContext(t.o),p=await c.newPage();p.setDefaultTimeout(40000);const erreurs=[];p.on('pageerror',e=>erreurs.push(e.message.slice(0,300)));
 await p.route('**/phaser.min.js',r=>r.fulfill({path:'/tmp/npmph/package/dist/phaser.min.js',headers:H}));await p.route('**/three@*/**',r=>r.fulfill({path:'/tmp/npm3/package/build/'+r.request().url().split('/').pop(),headers:H,contentType:'text/javascript'}));
 await p.addInitScript(()=>{localStorage.sansintro=0;localStorage.sanschoix=1});
 await p.goto('file:///tmp/w/'+(process.env.J||'jeu')+'/vite.html');await p.waitForFunction('window.partie&&partie.m',null,{timeout:60000});
 for(const e of ECRANS){ // mode test : appel explicite, rien n'est activé en partie normale
  const etat=await p.evaluate(async([e])=>{const J=__jeu;const L=J(e==='intro'?'INTRO':e==='fin'?'FIN':'PARCHEMIN');
   J('cinema')(L,()=>{});await new Promise(f=>setTimeout(f,3000));return 'ok'},[e]).catch(err=>'ECHEC '+err.message.slice(0,200));
  await p.waitForTimeout(1500);
  const img=SORTIE+'/'+t.nom+'-'+e+'.jpg';await p.screenshot({path:img,type:'jpeg',quality:85});
  const m=await p.evaluate(mesure);
  rapport.push({taille:t.nom,ecran:e,etat,capture:img,...m,erreursPage:erreurs.length});
 }
 await c.close();}
fs.writeFileSync(SORTIE+'/rapport.json',JSON.stringify(rapport,null,1));
console.log(JSON.stringify(rapport.map(r=>({taille:r.taille,ecran:r.ecran,etat:r.etat,simultanes:r.simultanes,longueurMax:r.longueurMax,tropLongs:r.tropLongs.length,chevauchements:r.chevauchements,erreurs:r.erreursPage})),null,1));
await b.close()})().catch(e=>{console.log('ECHEC',e.message.slice(0,600));process.exit(1)});
