// Essais des tickets 305 (réglages en haut), 306 (plein écran) et 259 (« Reste au milieu »).
// Usage : node essais/quatre-corrections.js reglages|plein|milieu [L H] [touch] [scène x]
// RACINE=dossier pour comparer avec une autre construction, NOM=suffixe et SORTIE=dossier des captures.
const {ouvre}=require('./aide-dist'),fs=require('fs');
const [quoi,L=1365,H=800,touch='',scene='bethesda',cx='1525']=process.argv.slice(2),NOM=process.env.NOM||'apres',OUT=process.env.SORTIE||'/tmp/captures';
fs.mkdirSync(OUT,{recursive:true});let mal=0;
const dit=(n,ok,x='')=>{if(!ok)mal++;console.log(ok?'ok ':'MAL',n,typeof x==='string'?x:JSON.stringify(x))};
(async()=>{
 const g=await ouvre(quoi==='milieu'?scene:'jerusalem',{w:+L,h:+H,touch:touch==='touch'}),{p}=g;
 const photo=n=>p.screenshot({path:`${OUT}/${n}-${L}x${H}-${NOM}.jpg`,type:'jpeg',quality:80});
 const clic=s=>p.evaluate(s=>document.querySelector(s).click(),s);
 if(quoi==='reglages'){
  await p.waitForTimeout(600);await clic('#pause');await p.waitForSelector('#menup');await p.waitForTimeout(500);await clic('#menup');await p.waitForFunction("!document.getElementById('titre').hidden");await p.waitForTimeout(1500);
  for(let i=0;i<2;i++){await p.click('#reglb');await p.waitForTimeout(500);
   const r=await p.evaluate(()=>{const T=document.getElementById('titre'),b=document.querySelector('#plus button').getBoundingClientRect();return{haut:T.scrollTop,max:T.scrollHeight-T.clientHeight,page:scrollY,premier:Math.round(b.top),focus:document.activeElement.textContent||document.activeElement.id}});
   dit('réglages ouverts en haut, fois '+(i+1),r.haut===0&&r.page===0&&r.premier>=0&&r.premier<+H,r);if(!i)await photo('reglages');
   await p.evaluate(()=>document.getElementById('titre').scrollTop=9999);await clic('#reglr');await p.waitForTimeout(300);dit('retour ferme les réglages',await p.evaluate(()=>!document.getElementById('titre').classList.contains('regl')&&document.activeElement.id==='reglb'))}
 }
 if(quoi==='plein'){
  // mode : 1 refuse l'option navigationUI, 2 refuse tout, 0 ordinaire
  await p.evaluate(()=>{const f=Element.prototype.requestFullscreen;window.mode_=0;window.appels=[];Element.prototype.requestFullscreen=function(o){appels.push(o?'option':'simple');return mode_===2||mode_===1&&o?Promise.reject(new TypeError('refus')):f.call(this,o)}});
  const plein=()=>p.evaluate(()=>!!document.fullscreenElement),etat=()=>p.evaluate(()=>({pan:!document.getElementById('pan').hidden&&document.getElementById('carte').innerText.slice(0,420),busy:partie.busy}));
  const bouton=async()=>{const b=p.locator('#carte button',{hasText:/^(Plein écran|Quitter le plein écran)$/});await b.scrollIntoViewIfNeeded();await (touch?b.tap():b.click())};
  for(const m of[0,1]){await p.evaluate(m=>{mode_=m;appels.length=0},m);await clic('#pause');await p.waitForTimeout(600);await bouton();await p.waitForTimeout(900);
   dit(m?'option refusée : plein écran au second essai':'plein écran depuis la pause',await plein(),await p.evaluate(()=>appels.join()));await p.evaluate(()=>document.exitFullscreen?.().catch(()=>0));await p.waitForTimeout(300);await clic('#reprendre').catch(()=>0);await p.waitForTimeout(1200)}
  await p.evaluate(()=>{mode_=2});await clic('#pause');await p.waitForTimeout(600);await bouton();await p.waitForTimeout(2600);let e=await etat();
  dit('tout refusé, en pause : explication affichée',/Jouer en plein écran/.test(e.pan)&&/⋮/.test(e.pan),e);await photo('plein-explique');
  await p.waitForTimeout(900);await p.evaluate(()=>{const b=[...document.querySelectorAll('#carte button')].pop();b.click()});await p.waitForTimeout(1300);e=await etat();dit('le jeu reprend après',!e.pan&&!e.busy,e);
  await p.evaluate(()=>partie.stop());await p.keyboard.press('f');await p.waitForTimeout(1200);e=await etat();dit('pendant une scène : elle n’est pas coupée',!e.pan&&e.busy,e);await p.evaluate(()=>partie.va());
 }
 if(quoi==='milieu'){
  // on avance la partie de 1/60 s en 1/60 s, sans redessiner : même résultat quelle que soit la vitesse de l'ordinateur
  await p.evaluate(x=>{const cx_=x;jeu.loop.sleep();window.T_=partie.time.now;
   window.pas=()=>{T_+=16.667;const a=[T_,16.667];for(const e of['prestep','step'])jeu.events.emit(e,...a);jeu.scene.update(...a);jeu.events.emit('poststep',...a)};
   window.va=(ms,f)=>{for(let i=Math.round(ms/16.667);i>0;i--){pas();if(f?.())return 1}};
   window.k=(on,c='ArrowRight',n=39)=>document.body.dispatchEvent(new KeyboardEvent(on?'keydown':'keyup',{code:c,key:c,keyCode:n,which:n,bubbles:true,cancelable:true}));
   window.photo_=()=>jeu.step(T_+=16.667,16.667);
   partie.invu=1e12;window.G=partie.groupes_.reduce((a,b)=>Math.abs(b.x-x)<Math.abs(a.x-x)?b:a);window.g0=Math.min(...G.b.map(b=>b.x));window.__jeu('ligne').vide();partie.h.body.reset(g0-(partie.scene.key==='grotte'||cx_===1525?75:160),G.y+100);va(300)},+cx);
  const dep=await p.evaluate(()=>({x:Math.round(partie.h.x-G.x),y:Math.round(partie.h.y-G.y),busy:partie.busy,mots:G.b.length,d:Math.round(G.bord)}));console.log('départ',dep);
  // le héros marche vers la droite et s'arrête sous le premier mot. Les autres messages sont retirés : la consigne attend toujours leur fin.
  const r=await p.evaluate(()=>{const h=partie.h,t0=T_;let arr=0,vu=0,fin=0;k(1);va(9000,()=>{window.__jeu('ligne').vide();if(!arr&&h.x>g0-22){k(0);arr=T_}if(G.mq?.active&&G.mq.text==='Reste au milieu'){vu=vu||T_;fin=T_}});k(0);return{apresArret:vu&&arr?Math.round(vu-arr):null,duree:Math.round(fin-vu),x:Math.round(h.x-G.x)}});
  dit('« Reste au milieu » dès l’arrivée',r.apresArret!==null&&r.apresArret<300&&r.duree>4500,r);
  await p.evaluate(()=>{partie.h.body.reset(G.x-G.bord-240,G.y+100);va(400);window.__jeu('ligne').vide();partie.h.body.reset(g0,G.y+100);window.__jeu('ligne').vide();va(200);for(let i=0;i<130;i++)photo_()});await photo('milieu-'+scene+cx);
  dit('les mots s’ouvrent au milieu',await p.evaluate(()=>{partie.h.body.reset(G.x,G.y+100);va(2500,()=>G.ouvert);va(300);for(let i=0;i<4;i++)photo_();return!!G.ouvert&&!(G.mq?.active&&G.mq.text==='Reste au milieu')}));await p.waitForTimeout(900);await p.evaluate(()=>{for(let i=0;i<60;i++)photo_()});await photo('ouvert-'+scene+cx);
 }
 dit('aucune erreur de page',!g.err.length,g.err.join());await g.ferme();process.exit(mal?1:0)
})().catch(e=>{console.log('ÉCHEC',e.message.slice(0,300));process.exit(1)});
