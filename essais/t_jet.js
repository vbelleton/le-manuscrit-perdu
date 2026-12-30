// bouton de saut dirigé : glisser le pouce donne le sens et la force ; node t_jet.js largeur hauteur
const fs=require('fs');let s=fs.readFileSync('/tmp/w/t_tactile.js','utf8');const i=s.indexOf("for(const k of'gdslbz')");
s=s.slice(0,i)+`
const place=async()=>{await p.evaluate(()=>{window.releve_();partie.blesse=()=>{};for(const o of partie.serp||[])o.body&&(o.body.enable=false);if(partie.tnb)partie.tnb.length=0;partie.p.double=0;partie.h.body.reset(400,partie.h.y);partie.h.body.setVelocity(0,0)});await p.waitForTimeout(500)};
// dx, dy : glissement ; tient : durée de l'appui ; coupe : le téléphone annule le doigt
const jet=async(dx,dy=0,{lache=140,coupe=0,photo=0}={})=>{await place();const x0=(await T()).x;await p.evaluate(()=>{window.H0=partie.h.y;window.Hm=0;const f=()=>{Hm=Math.max(Hm,H0-partie.h.y)};partie.events.on('postupdate',f);window.fin_=()=>partie.events.off('postupdate',f)});D.set(1,P.s.slice(0,2));await env('touchStart');for(const k of[.5,1]){D.set(1,[P.s[0]+dx*k,P.s[1]+dy*k]);await env('touchMove')}await p.waitForTimeout(lache);if(photo)await p.screenshot({path:'/tmp/kk/jet_'+W+'.png'});D.clear();await(coupe?cdp.send('Input.dispatchTouchEvent',{type:'touchCancel',touchPoints:[]}):env('touchEnd'));await p.waitForFunction(()=>partie.h.body.blocked.down&&partie.h.body.velocity.y>=0,null,{timeout:4000});await p.waitForTimeout(350);const t2=await T();const h=await p.evaluate(()=>(fin_(),Hm|0));return{x:t2.x-x0,h,vx:t2.vx}};
await place();await p.screenshot({path:'/tmp/kk/jet0_'+W+'.png'});let r,a,b2;r=await jet(0);dit('simple appui : tout droit',Math.abs(r.x)<6,JSON.stringify(r));const h0=r.h;
a=await jet(22);dit('petit glissement à droite',a.x>25,JSON.stringify(a));b2=await jet(52,0,{photo:1});dit('grand glissement : plus loin et plus haut',b2.x>a.x*1.6&&b2.h>h0,JSON.stringify(b2));
r=await jet(-52);dit('à gauche',r.x<-120,JSON.stringify(r));dit('il s’arrête en se posant',Math.abs(r.vx)<20&&Math.abs(b2.vx)<20);
r=await jet(6);dit('le pouce qui tremble ne dévie pas',Math.abs(r.x)<6,JSON.stringify(r));r=await jet(3,-60);dit('glisser vers le haut : haut et droit',Math.abs(r.x)<6&&r.h>=125,JSON.stringify(r));
r=await jet(52,0,{coupe:1,lache:60});dit('coupé par le téléphone : le saut va au bout',r.x>120,JSON.stringify(r));
r=await jet(52,0,{lache:1300});dit('pouce resté posé : il s’arrête à terre',Math.abs(r.vx)<20,JSON.stringify(r));
await place();await bas(1,P.g);D.set(2,P.s.slice(0,2));await env('touchStart');D.set(2,[P.s[0]+50,P.s[1]]);await env('touchMove');await p.waitForTimeout(250);r=await T();dit('la flèche tenue garde la main',r.vx<-60,r.vx);D.clear();await env('touchEnd');
console.log(W+'x'+Hh,mal?mal+' ECHEC':'OK');await b.close()})().catch(e=>{console.log('ECHEC',e.message.slice(0,300));process.exit(1)})`;
fs.writeFileSync('/tmp/w/t_jet_'+(process.argv[2]||390)+'.js',s);require('/tmp/w/t_jet_'+(process.argv[2]||390)+'.js');
