// Une seule musique à la fois : mesure le son qui sort vraiment de la musique du lieu et des instruments.
// node essais/une_seule_musique.js            (RACINE=dossier pour comparer avec une autre construction)
const {ouvre}=require('./aide-dist.js');let mal=0;
const SEUIL=.003,dit=(q,ok,x)=>{if(!ok)mal++;console.log(ok?'ok ':'MAL',q,x||'')};
const sonde=()=>{const J=window.__jeu,S={m:[],i:[]};window.S_=S;
 const tap=(L,n)=>{if(!n||L.some(x=>x.n===n))return;const a=n.context.createAnalyser();a.fftSize=2048;n.connect(a);L.push({n,a})};
 const fort=L=>{let r=0;const x=new Float32Array(2048);for(const{a}of L){a.getFloatTimeDomainData(x);r=Math.max(r,Math.sqrt(x.reduce((s,v)=>s+v*v,0)/2048))}return r};
 window.releve=[];setInterval(()=>{tap(S.m,J('musique.v'));tap(S.i,J('instru.g'));window.releve.push([fort(S.m),fort(S.i)])},50)};
// pour chaque temps : musique du lieu et instruments audibles ensemble ?
const suite=async(p,ms)=>{await p.evaluate(()=>{window.releve.length=0});await p.waitForTimeout(ms);const R=await p.evaluate(()=>window.releve);
 const n=f=>R.filter(f).length;return{lieu:n(r=>r[0]>SEUIL),instr:n(r=>r[1]>SEUIL),deux:n(r=>r[0]>SEUIL&&r[1]>SEUIL),sur:R.length}};
const peu=r=>r.deux<=.15*r.sur,ent=x=>x>=3;
const txt=r=>`deux à la fois ${r.deux}/${r.sur}, lieu ${r.lieu}, instruments ${r.instr}`;
const J=(p,c)=>p.evaluate(c=>{window.__jeu('{'+c+'};0')},c);
const pret=async p=>{await p.evaluate(sonde);await p.waitForFunction(()=>window.releve.slice(-10).filter(r=>r[0]>.003).length>7,null,{timeout:20000})};
const ferme=async p=>{await p.waitForTimeout(600);await J(p,"fermer(()=>partie.va?.())");await p.waitForTimeout(1900)};
const revient=async(p,q)=>{const r=await suite(p,3500);dit(q+' : la musique du lieu revient',ent(r.lieu)&&!r.deux,txt(r))};
const A=async()=>{const o=await ouvre('jerusalem'),p=o.p;await pret(p);
 await J(p,"partie.stop();instru.trouve(0,()=>partie.va())");await p.waitForTimeout(600);let r=await suite(p,3000);dit('instrument trouvé, son air',ent(r.instr)&&peu(r),txt(r));
 await p.waitForTimeout(4000);await ferme(p);await revient(p,'instrument trouvé, fenêtre fermée');
 await J(p,"partie.stop();instru.trouve(1,()=>partie.va())");await p.waitForTimeout(900);await p.evaluate(()=>[...document.querySelectorAll('#carte button')].pop().click());await p.waitForTimeout(500);r=await suite(p,3500);dit('fenêtre fermée pendant l’air',peu(r)&&ent(r.lieu),txt(r));
 await p.waitForTimeout(1500);await J(p,"partie.stop();instru.lecture(INSTR[0],()=>partie.va())");await p.waitForTimeout(1100);await p.evaluate(()=>[...document.querySelectorAll('#carte button')].find(b=>b.textContent==='Fermer').click());await p.waitForTimeout(500);r=await suite(p,3500);dit('psaume fermé pendant l’air',peu(r)&&ent(r.lieu),txt(r));
 await p.waitForTimeout(1500);await J(p,"fanfare()");await p.waitForTimeout(500);await J(p,"musique.sourdine(1)");r=await suite(p,2600);dit('fanfare de fin : la musique du lieu se tait',r.lieu<=.1*r.sur,txt(r));
 await p.waitForTimeout(1500);await revient(p,'après la fanfare');dit('aucune erreur',!o.err.length,o.err.join());await o.ferme()};
const B=async()=>{const o=await ouvre('temple'),p=o.p;await pret(p);
 await J(p,"instru.concert(['trompette','luth','harpe'])");await p.waitForTimeout(700);let r=await suite(p,2000);dit('Temple, concert seul',ent(r.instr)&&peu(r),txt(r));
 await p.evaluate(()=>document.dispatchEvent(new Event('visibilitychange')));await p.waitForTimeout(500);r=await suite(p,3000);dit('Temple, retour sur la page pendant le concert',ent(r.instr)&&peu(r),txt(r));
 await p.click('#son');await p.waitForTimeout(400);await p.click('#son');await p.waitForTimeout(500);r=await suite(p,2500);dit('Temple, son coupé puis remis',peu(r),txt(r));
 await p.click('#pause');await p.waitForTimeout(900);await ferme(p);r=await suite(p,2500);dit('Temple, après la pause',peu(r),txt(r));
 await J(p,"instru.silence()");await p.waitForTimeout(1500);await revient(p,'Temple, concert fini');dit('aucune erreur',!o.err.length,o.err.join());await o.ferme()};
Promise.all([A(),B()].map(x=>x.catch(e=>{mal++;console.log('ÉCHEC',e.message.slice(0,300))}))).then(()=>process.exit(mal?1:0));
