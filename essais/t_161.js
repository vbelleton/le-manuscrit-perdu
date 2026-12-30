// Toutes les cinématiques : pauses après les répliques (demande 161).
// node essais/t_161.js [index.html]
const fs=require('fs'),vm=require('vm'),assert=require('assert');
const html=fs.readFileSync(process.argv[2]||'index.html','utf8');
const debut=html.indexOf('const pauseVoix=k=>');
const fin=html.indexOf(' let parle_=0,lieux_=0;const pause_=',debut);
assert(debut>=0&&fin>debut,'Code des pauses introuvable');
const code=html.slice(debut,fin)+'\n({veille});';

function sim(lignes,{audio=1000,silence=1,minimum=5000,pause=0,cache=0,stop=0}={}){
 let now=0,id=0,advanced=null;
 const timers=new Map();
 const voix={on:audio>0?1:0,q:[]};
 const c={L:lignes,n:0,w:0,fini:0,parle_:0,voix,REGL:{silence},
   performance:{now:()=>now},document:{hidden:false},
   pause_:()=>!!pause&&now<pause,
   setTimeout:(f,ms)=>{timers.set(++id,{f,at:now+ms});return id},
   clearTimeout:i=>timers.delete(i),
   avance:()=>{advanced=now}};
 c.cachee=()=>!!c.document.hidden;
 vm.createContext(c);
 const api=vm.runInContext(code,c);
 api.veille(0,0,minimum);
 while(timers.size){
   const [i,t]=[...timers].sort((a,b)=>a[1].at-b[1].at)[0];
   timers.delete(i);now=t.at;
   voix.on=audio>0&&now<audio?1:0;
   c.document.hidden=!!cache&&now<cache;
   if(stop&&now>=stop)c.fini=1;
   t.f();
 }
 return advanced;
}
const ligne=(t,a='ami')=>({t,a});
const cas=[['Suite,',350],['Suite :',350],['Suite',350],['Fin.',650],['« Fin. »',650],['Quoi ?',850],['« Quoi ? »',850],['Oui !',800],['Et puis…',1000],['Et puis...',1000],['',650]];
for(const [t,base] of cas){
 for(const change of [false,true]){
  const r=sim([ligne(t),ligne('Après.',change?'mere':'ami')]);
  const attendu=base+(change&&t?150:0);
  assert(r-1000>=attendu&&r-1000<=attendu+75,JSON.stringify({t,change,r}));
 }
}
for(const silence of [0,.5,1,2]){
 const r=sim([ligne('Fin.'),ligne('Après.')],{silence});
 const attendu=Math.round(650*(900+800*silence)/1700);
 assert(r-1000>=attendu&&r-1000<=attendu+75);
}
// La voix est toujours attendue, même après l'ancienne durée minimale.
assert(sim([ligne('Fin.')],{audio:7000})>=7000+650);
// Sans voix : ancienne durée minimale × 1,35.
assert(sim([ligne('Fin.')],{audio:0,minimum:2000})>=2700+650);
assert(sim([ligne(''),ligne('Après.')],{audio:0,minimum:4200})>=4200*1.35+650);
// Traduction affichée entièrement avant de passer.
assert(sim([{t:'Ne crains point.',a:'jesus',g:'ΜΗ ΦΟΒΟΥ'}])>=3000+650);
assert(sim([ligne('Fin.')],{pause:3000})>=3000+650);
assert(sim([ligne('Fin.')],{cache:3000})>=3000+650);
assert.equal(sim([ligne('Fin.')],{stop:500}),null);
assert.equal(sim([ligne('Fin.')],{stop:1200}),null);
console.log('OK : pauses selon la ponctuation, changement d’interlocuteur, réglage, voix, silence, traduction et arrêt.');
