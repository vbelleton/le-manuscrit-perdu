// Essai des difficultés : mesure dans le jeu ce que Facile, Normal et Difficile changent vraiment.
// Usage : node essais/difficultes.js facile|normal|difficile|choix   (RACINE=dossier pour une autre construction)
const {ouvre}=require('./aide-dist'),fs=require('fs');
const k=process.argv[2]||'normal',OUT=process.env.SORTIE||'/tmp/captures',R={};fs.mkdirSync(OUT,{recursive:true});
(async()=>{const g=await ouvre('jerusalem',{w:900,h:520}),{p}=g;
 if(k==='choix'){ // un réglage choisi à la main reste, même si la difficulté change ensuite
  const b=()=>p.evaluate(()=>{const b=__jeu('betes');return b.f+' '+b.n}),c=s=>p.evaluate(s=>document.querySelector('#styles '+s).click(),s),o=[];
  for(const d of['facile','normal','difficile']){await c(`[data-diff=${d}]`);o.push(d+' : '+await b()+' / affiché '+await p.evaluate(()=>[...document.querySelectorAll('#styles [data-force][aria-pressed=true],#styles [data-nombre][aria-pressed=true]')].map(x=>x.textContent).join(' ')))}
  await c('[data-force=calme]');await c('[data-nombre=beaucoup]');await c('[data-diff=facile]');await c('[data-diff=difficile]');o.push('choix à la main puis difficile : '+await b());console.log(o.join('\n'),'erreurs',g.err.length);await g.ferme();return}
 await p.evaluate(k=>document.querySelector(`#styles [data-diff=${k}]`).click(),k);
 await p.evaluate(()=>{window.libre=()=>{const P=document.getElementById('pan');if(partie.busy||!P.hidden){P.hidden=true;document.body.classList.remove('pause-ouverte');__jeu('ligne').vide();partie.va();partie.invu=0;for(const c of['ArrowRight','ArrowLeft','Space'])t(c,0)}};window.pas=()=>{libre();T_+=16.667;const a=[T_,16.667];for(const e of['prestep','step'])jeu.events.emit(e,...a);jeu.scene.update(...a);jeu.events.emit('poststep',...a)};
  window.va=(ms,f)=>{for(let i=Math.round(ms/16.667);i>0;i--){pas();if(f?.())return 1}return 0};const E={};
  window.t=(c,on)=>{if(!!E[c]===!!on)return;E[c]=on;const n={ArrowRight:39,ArrowLeft:37,Space:32}[c];document.body.dispatchEvent(new KeyboardEvent(on?'keydown':'keyup',{code:c,key:c==='Space'?' ':c,keyCode:n,which:n,bubbles:true,cancelable:true}))}});
 const scene=async s=>{await p.evaluate(s=>{jeu.loop.wake();jeu.registry.set('direct',1);partie.scene.start(s)},s);await p.waitForFunction(s=>partie.scene.key===s&&partie.h&&!partie.busy,s);await p.evaluate(()=>{jeu.loop.sleep();window.T_=partie.time.now;__jeu('ligne').vide()})};
 const photo=async n=>{await p.evaluate(()=>{__jeu('ligne').vide();for(let i=0;i<110;i++)jeu.step(T_+=16.667,16.667)});await p.screenshot({path:`${OUT}/diff-${n}-${k}.jpg`,type:'jpeg',quality:80})};

 await scene('grotte');
 R.grotte=await p.evaluate(()=>{const s=partie,h=s.h,r={};r.serpents=s.ombres.length;va(50);r.vitesses=[...new Set(s.ombres.map(o=>Math.abs(Math.round(o.body.velocity.x))))];s.invu=1e12;let n=0,v=0;const vus=new Set();va(12000,()=>{h.body.reset(4200,500);for(const f of s.fleches.getChildren())if(!vus.has(f)){vus.add(f);n++;v=Math.round(f.body.velocity.x)}});r.fleches12s=n;r.vitesseFleche=v;return r});
 await scene('vallee');
 R.vallee=await p.evaluate(()=>{const s=partie,h=s.h,r={},L=[];s.relais=s.RL.length-1;s.coeur=3;s.g.e=1;s.g.c=0;s.serp.length=0;
  const coup=garde=>{s.coeur=3;s.invu=0;const T=__jeu('T');T.b=0;let v=0;const ok=va(16000,()=>{s.invu=Math.min(s.invu,T_);h.body.reset(s.g.x-420,966);s.garde=garde;const l=s.lances.getChildren()[0];if(l){v=Math.round(l.body.velocity.x);return 0}return v&&1});return{vitesse:v,perdu:3-s.coeur}};
  r.sansBouclier=coup(0);r.avecBouclier=(()=>{s.p.bouclier=1;const T=__jeu('T');T.b=1;s.coeur=3;s.invu=0;let v=0;s.g.c=0;s.g.tour=-1;s.g.e=1;va(16000,()=>{T.b=1;h.body.reset(s.g.x-420,966);if(s.lances.getChildren()[0])v=1;else if(v)return 1});T.b=0;return{perdu:3-s.coeur,lanceVue:v,g:[s.g.e,s.g.c|0,s.g.tour,s.busy,s.garde,h.x|0,s.g.x|0].join()}})();return r});
 await p.evaluate(()=>{const s=partie;s.invu=1e12;s.coeur=3;s.g.c=0;s.g.tour=-1;s.h.body.reset(s.g.x-420,966);va(50)});await photo('geant');
 await scene('temple');
 R.temple=await p.evaluate(()=>{const s=partie,h=s.h,o=s.tables[0];let n=0,v=0;const vus=new Set();s.invu=1e12;va(12000,()=>{h.body.reset(Math.max(1710,o.x-400),500);for(const q of s.pieces.getChildren())if(q.x<=o.x&&q.x>o.x-90&&!vus.has(q)){vus.add(q);n++;v=Math.round(q.body.velocity.x)}});return{pieces12s:n,vitesse:v}});
 // désert : un robot saute de rebord en rebord, sans aide
 await scene('desert');
 R.desert=await p.evaluate(()=>{const s=partie,h=s.h,b=h.body,D=s.children.list.filter(o=>o.texture?.key==='rebord').sort((a,b)=>a.x-b.x),r={largeurs:D.map(d=>Math.round(d.body.width)),serpents:s.serp.length};s.relais=2;s.coeur=3;
  const sol=()=>b.blocked.down||b.touching.down,saute=(de,a,la)=>{let air=0,haut=0;return va(3500,()=>{if(h.y>1100)return 1;const aT=sol();if(!air){t('ArrowRight',h.x<de);if(h.x>=de-14&&aT){t('ArrowRight',1);t('Space',1);air=1;haut=T_}}else{const v=b.velocity.x,dx=a-h.x;t('ArrowRight',dx>v*v/4400+6);t('ArrowLeft',dx<-10);if(T_-haut>420)t('Space',0);if(T_-haut>200&&aT&&Math.abs(h.x-a)<la){t('ArrowRight',0);t('ArrowLeft',0);t('Space',0);return 1}}})&&h.y<1000};
  const essai=(x0,y0,i,j,arr)=>{h.body.reset(x0,y0-40);va(400);let de=i?3908:3054;const suite=[];for(let n=i;n<=j;n++){const d=D[n];const ok=saute(de,d.x,d.body.width/2+20);suite.push(ok);if(!ok){suite.push(h.x|0,h.y|0,s.busy);return suite}de=d.x+d.body.width/2-4}suite.push(saute(de,arr,70));return suite};
  s.invu=1e12;r.saut1=essai(2990,700,0,2,3800);for(const d of D){d.body.enable=true}va(4600);/* la jarre posée sur le chemin se casse d'un coup ; ici on l'écarte */for(const o of s.children.list)if(o.texture?.key==='jarre'&&Math.abs(o.x-3872)<40&&o.body)o.body.enable=false;r.saut2=essai(3790,660,3,4,4400);return r});
 await p.evaluate(()=>{partie.h.body.reset(3060,660);va(300)});await photo('rebords');
 // mer : le robot court devant l'eau, saute ce qui le bloque
 await scene('mer');
 R.mer=await p.evaluate(()=>{const s=partie,h=s.h,b=h.body,MX=__jeu('MX');s.ouvre_(1);s.apaise(1);s.relais=s.RL.length-2;const r={MX};s.coeur=3;h.body.reset(MX[0]+60,900);const tr=[];let px=0,pt=0,mini=1e9,t0=0,sautT=0,vit=0,av=0;
  const fin=va(40000,()=>{if(s.busy)return 1;t('ArrowRight',1);if(T_>pt){pt=T_+900;tr.push([h.x|0,h.y|0,s.referme|0].join('/'))}const sol=b.blocked.down||b.touching.down;if(sol&&Math.abs(h.x-px)<.5&&T_>sautT+500){t('Space',1);sautT=T_}else if(T_>sautT+380)t('Space',0);px=h.x;if(s.referme){const q=h.x-s.referme;if(av&&s.referme>av)vit=Math.max(vit,Math.round((s.referme-av)/.016667));av=s.referme;mini=Math.min(mini,q)}return h.x>MX[1]+20});
  t('ArrowRight',0);t('Space',0);r.sorti=h.x>MX[1];r.ecartMini=Math.round(mini);r.eauMax=vit;r.coeurs=s.coeur;r.occupe=s.busy;r.trace=tr;
  // puis le héros s'arrête au milieu : à quelle vitesse l'eau le rattrape-t-elle ?
  return r});
 console.log(k,JSON.stringify(R,null,0).replace(/"/g,''),'erreurs :',g.err.join()||'aucune');await g.ferme()
})().catch(e=>{console.log('ÉCHEC',k,e.message.slice(0,400),JSON.stringify(R));process.exit(1)});
