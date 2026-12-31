// demandes 206, 207, 208, 212 : node t_208.js NIVEAU [L H]
const n=process.argv[2],L=+process.argv[3]||900,H=+process.argv[4]||500;let ko=0;const dit=(m,ok,x='')=>{if(!ok)ko=1;console.log(ok?'ok ':'MAL',n,m,x)};
(async()=>{const{b,p}=await require('./tete.js')(L,H,n);const J=c=>p.evaluate(c=>__jeu(c),c),W=ms=>p.waitForTimeout(ms);
await J("partie.blesse=()=>{};0");
// 206 : jamais une colonne étroite, jamais hors de l'écran
const D=await p.evaluate(()=>{const d=document.querySelector('#dit'),tb=document.querySelector('#tb'),o=[];const t0=tb.hidden;for(const tbv of[0,1])for(const bas of[0,1]){tb.hidden=!tbv;d.className=bas?'bas':'';d.textContent='Les ténèbres te barrent la route. Le rouleau scellé te donnera la lumière qu’il faut.';const r=d.getBoundingClientRect();o.push([r.x,r.right,r.width,r.height].map(Math.round))}tb.hidden=t0;d.className='off';return o});
dit('phrase du haut',D.every(([x,r,w,h])=>x>=0&&r<=L&&w>=Math.min(300,L-30)&&h<100),JSON.stringify(D));
// 212
const S=await J("(()=>{const P=[...(partie.sols||[]),...(partie.plats_||[])].filter(q=>q[2]>=60&&q[2]<=470&&(q[3]||34)<=40),o=[];for(const[x,y,w]of P){const L=partie.et.filter(e=>!e.cache&&e.x>x-6&&e.x<x+w+6&&e.y<y-20&&e.y>y-130);for(const Y of new Set(L.map(e=>Math.round(e.y)))){const X=L.filter(e=>Math.round(e.y)===Y).map(e=>e.x),d=(Math.min(...X)+Math.max(...X))/2-x-w/2;if(Math.abs(d)>4)o.push([x,Y,Math.round(d)])}}return[P.length,o]})()");
dit('étoiles centrées',!S[1].length,JSON.stringify(S));
// 208
const E=await J("(()=>{const jer=partie.scene.key==='jerusalem',g=jer?partie.gl_:partie.en?.g;if(!g)return null;window.g_=g;return{la:g.b.every(b=>b.active&&b.dep<.1&&b.co.visible),gele:g.gele,q:g.q?g.q.t.text:null,x:g.x,y:g.y}})()");
if(E){dit('rouleaux là et roulés',E.la&&E.gele===1&&!E.q,JSON.stringify(E));
 await J("(()=>{const g=window.g_;let Y=0;for(const q of partie.sols)if(g.x>q[0]&&g.x<q[0]+q[2]&&q[1]>g.y&&(!Y||q[1]<Y))Y=q[1];partie.h.body.reset(g.x,Y-50);if(partie.scene.key==='jerusalem'){partie.lp.on=true;partie.dits={j:1,c:1,m:1,a:1}}})()");
 let k=0;for(;k<32;k++){await W(500);if(k===1)dit('fermés pendant la lecture',await J("!g_.ouvert"));if(await J("g_.ouvert&&g_.b.every(b=>b.dep>.9)"))break}dit('ouverts en restant au milieu',k<32,k/2+' s');await p.screenshot({path:'/tmp/kk/208_'+n+'.png'})}
if(n==='mer'){await J("partie.apaise(1);partie.ouvre_(1);partie.h.body.reset(4850,900);0");await W(300);await J("window.d_=[];const v=dit;partie.h.body.reset(4960,1030);0");await W(300);const a=await J("[partie.referme,!!partie.al_,partie.chr]");dit('alarme dès l’entrée',a[0]>4580&&a[0]<4600&&a[1],JSON.stringify(a));let v=0;for(;v<24;v++){await W(400);await J('partie.h.body.reset(4960,1030);0');if(await J("!!ligne.vu?.t.startsWith('Attention')"))break}dit('la voix prévient',v<24,(v*.4+.4).toFixed(1)+' s');await p.screenshot({path:'/tmp/kk/208_mer2.png'});dit('l’eau attend',await J("partie.referme<4600"));await W(2700);dit('puis avance',await J("partie.referme>4650"),await J("partie.referme|0"))}
if(n==='desert'){await J("partie.h.body.reset(1800,1200);0");await W(900);dit('chute : retour au bord',await J("partie.h.x>1500&&partie.h.x<1640"),await J("partie.h.x|0"))}
console.log(ko?'ECHEC':'OK');await b.close();process.exit(ko)})().catch(e=>{console.log(n,'ECHEC',e.message.slice(0,200));process.exit(1)})
