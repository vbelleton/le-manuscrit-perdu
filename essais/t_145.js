// ticket #145 : captures aux tailles réelles + mesure des textes (nombre, longueur, chevauchements). Usage : J=<dossier du jeu> node t_145.js
const {chromium,devices}=require('/opt/node22/lib/node_modules/playwright');
const fs=require('fs');
const SORTIE=process.env.SORTIE||'rapport145';
const TAILLES=[
 {nom:'ordinateur',o:{viewport:{width:1280,height:720}}},
 {nom:'iphone-portrait',o:{...devices['iPhone 13']}},
 {nom:'iphone-paysage',o:{...devices['iPhone 13 landscape']}},
 {nom:'petit-ecran',o:{viewport:{width:320,height:568}}},
];
// écrans : identifiants INTRO (confirmé par p_intro.js) ; PARCHEMIN et FIN à confirmer contre le code du jeu
const ECRANS=[['intro','INTRO'],['parchemin','PARCHEMIN'],['fin','FIN']];
// règle #132 : un texte principal, une consigne courte, environ deux lignes maximum
const MAX_LIGNES=2;

// mesure : seul le texte propre à chaque élément compte (pas celui de ses enfants), pour éviter les doublons
const mesure=(maxLignes)=>{
 const propre=e=>[...e.childNodes].filter(n=>n.nodeType===3).map(n=>n.textContent).join(' ').replace(/\s+/g,' ').trim();
 const zones=[...document.querySelectorAll('body *')].map(e=>{const t=propre(e);if(!t)return null;const r=e.getBoundingClientRect(),s=getComputedStyle(e);if(r.width<=0||r.height<=0||s.visibility==='hidden'||s.display==='none'||+s.opacity===0)return null;const lh=parseFloat(s.lineHeight)||parseFloat(s.fontSize)*1.2;return{txt:t.slice(0,60),long:t.length,lignes:Math.round(r.height/lh),x:r.left,y:r.top,w:r.width,h:r.height}}).filter(Boolean);
 let chevauchements=0;const paires=[];
 for(let i=0;i<zones.length;i++)for(let j=i+1;j<zones.length;j++){const a=zones[i],b=zones[j];const ox=Math.min(a.x+a.w,b.x+b.w)-Math.max(a.x,b.x),oy=Math.min(a.y+a.h,b.y+b.h)-Math.max(a.y,b.y);if(ox>2&&oy>2){chevauchements++;paires.push([a.txt,b.txt])}}
 return{textesAffiches:zones.length,longueurMax:Math.max(0,...zones.map(z=>z.long)),depassentMaxLignes:zones.filter(z=>z.lignes>maxLignes).map(z=>z.txt),chevauchements,paires};};

(async()=>{const b=await chromium.launch({args:['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader']});const H={'access-control-allow-origin':'*'};
fs.mkdirSync(SORTIE,{recursive:true});const rapport=[];
try{
for(const t of TAILLES)for(const[nom,id]of ECRANS){ // une page neuve par couple taille/écran : pas de contamination d'état
 const c=await b.newContext(t.o),p=await c.newPage();p.setDefaultTimeout(40000);const erreurs=[];p.on('pageerror',e=>erreurs.push(e.message.slice(0,300)));
 try{
  await p.route('**/phaser.min.js',r=>r.fulfill({path:'/tmp/npmph/package/dist/phaser.min.js',headers:H}));await p.route('**/three@*/**',r=>r.fulfill({path:'/tmp/npm3/package/build/'+r.request().url().split('/').pop(),headers:H,contentType:'text/javascript'}));
  await p.addInitScript(()=>{localStorage.sansintro=0;localStorage.sanschoix=1});
  await p.goto('file:///tmp/w/'+(process.env.J||'jeu')+'/vite.html');await p.waitForFunction('window.partie&&partie.m',null,{timeout:60000});
  // mode test : appel explicite à __jeu, rien n'est activé en partie normale
  const etat=await p.evaluate(([id])=>{try{const J=__jeu;J('cinema')(J(id),()=>{});return 'ok'}catch(e){return 'ECHEC '+e.message.slice(0,200)}},[id]);
  await p.waitForTimeout(3000);
  const img=SORTIE+'/'+t.nom+'-'+nom+'.jpg';await p.screenshot({path:img,type:'jpeg',quality:85});
  const m=await p.evaluate(mesure,MAX_LIGNES);
  rapport.push({taille:t.nom,ecran:nom,etat,capture:img,...m,erreursPage:erreurs});
 }catch(e){rapport.push({taille:t.nom,ecran:nom,etat:'ECHEC '+e.message.slice(0,300)})}
 finally{await c.close()}
}
}finally{
 fs.writeFileSync(SORTIE+'/rapport.json',JSON.stringify(rapport,null,1));
 console.log(JSON.stringify(rapport.map(r=>({taille:r.taille,ecran:r.ecran,etat:r.etat,textesAffiches:r.textesAffiches,longueurMax:r.longueurMax,depassentMaxLignes:r.depassentMaxLignes&&r.depassentMaxLignes.length,chevauchements:r.chevauchements,erreurs:r.erreursPage&&r.erreursPage.length})),null,1));
 await b.close();
}
})().catch(e=>{console.log('ECHEC',e.message.slice(0,600));process.exit(1)});
