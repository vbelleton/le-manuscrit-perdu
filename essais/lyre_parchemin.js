// Au Temple, un parchemin ouvert coupe la musique du lieu : on entend sa lyre seule, puis la musique revient à la fermeture.
const {ouvre}=require('./aide-dist.js');
(async()=>{const o=await ouvre('temple'),p=o.p,J=c=>p.evaluate(c=>window.__jeu(c),c);let mal=0;
 await J("window.N_=[];for(const k of['lyre','harpe','braise']){const f=nature.B[k];nature.B[k]=function(t){N_.push([k,!!musique.on||!!instru.on]);return f.call(this,t)}};for(const k of['parchemin','temple'])nature.L[k].e=nature.L[k].e.map(([e])=>[e,.4,.6]);nature.k='';0");
 const voit=async(q,veut)=>{await p.waitForTimeout(3500);const n=await J("(()=>{const r=N_.filter(x=>x[0]!=='braise');const b=[r.length,r.filter(x=>x[1]).length,N_.length];N_.length=0;return b})()");const ok=veut?n[0]>0&&!n[1]:!n[0];if(!ok)mal++;console.log(ok?'ok ':'MAL',q,`notes ${n[0]}, par-dessus une musique ${n[1]}`)};
 await voit('Temple, musique du lieu');await J("partie.stop();panneau(c=>{tete(c,'Essai');continuer(c,()=>partie.va())});0");await p.waitForTimeout(500);await J("N_.length=0;0");await voit('parchemin ouvert : la lyre seule',1);
 await J("fermer(()=>partie.va());0");await p.waitForTimeout(3000);{const m=await J('!!musique.on&&!!vraie.s');if(!m)mal++;console.log(m?'ok ':'MAL','parchemin fermé : la musique du lieu revient')}
 await J("partie.stop();panneau(c=>{tete(c,'Essai');continuer(c,()=>partie.va())});0");
 await J("instru.concert(['harpe','luth']);0");await J("N_.length=0;0");await voit('parchemin ouvert, concert');
 await J("instru.silence();musique.pause_=1;musique.arrete();0");await p.waitForTimeout(300);await J("N_.length=0;0");await voit('Pause, aucune musique : la lyre reste',1);
 if(o.err.length){mal++;console.log('ERREUR',o.err)}await o.ferme();process.exit(mal?1:0)})().catch(e=>{console.log('ÉCHEC',e.message);process.exit(1)});
