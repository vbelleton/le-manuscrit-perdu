const garde_=o=>{const{n,et,err,chasse,ca,fa,pc,ep,t0}=jeuPts,g=JSON.stringify({...o,n,et,err,chasse,ca,fa,pc,ep,t:Date.now()-t0});copie.partie=g;try{localStorage.manuscrit1=g}catch{}};
/* ---- une copie de la partie dans un fichier : étoiles, personnages, niveau et dernière lampe */
const copie={partie:(()=>{try{return localStorage.manuscrit1}catch{}})()||null,SC:['jerusalem','desert','grotte','mer','ciel','fosse','vallee'],
 texte(){const g=(()=>{try{return JSON.parse(this.partie)}catch{}})();return JSON.stringify({jeu:'le-manuscrit-perdu',version:1,le:new Date().toISOString(),etoiles:tresor.n,perso:tresor.qui,decouverts:tresor.vus||[],partie:g||null},null,1)},
 // l'artefact demande l'accord du joueur ; ailleurs, un téléchargement ordinaire
 async enregistre(){const nom='manuscrit-perdu-'+new Date().toLocaleDateString('sv')+'.json',data=this.texte();const d=await this.dl;if(d){await d.save({filename:nom,data});return}
  const a=el('a');a.href=URL.createObjectURL(new Blob([data],{type:'application/json'}));a.download=nom;document.body.append(a);a.click();a.remove();setTimeout(()=>URL.revokeObjectURL(a.href),5000)},
 lit(t){let o;try{o=JSON.parse(t)}catch{return'Ce fichier n’est pas une sauvegarde du jeu.'}if(o?.jeu!=='le-manuscrit-perdu')return'Ce fichier n’est pas une sauvegarde du jeu.';
  const N=(x,m)=>Math.max(0,Math.min(m,Math.floor(Number(x))||0)),L=(a,m)=>Array.isArray(a)?[...new Set(a.map(x=>N(x,m)))].slice(0,200):[];tresor.n=N(o.etoiles,99999);tresor.vus=(Array.isArray(o.decouverts)?o.decouverts:[]).filter(k=>TROUPE.some(p=>p.k===k));tresor.qui=TROUPE.some(p=>p.k===o.perso)?o.perso:'toi';
  try{localStorage.tresor=tresor.n;localStorage.perso=tresor.qui;localStorage.vus=JSON.stringify(tresor.vus)}catch{}if(A3)A3.heros=null;
  const g=o.partie;if(!g||typeof g!=='object')return'';const p={};for(const k of['lumiere','double','bouclier','courage'])if(g.p?.[k])p[k]=1;const q={sc:this.SC.includes(g.sc)?g.sc:'grotte',r:N(g.r,20),p,f:L(g.f,20),e:L(g.e,300),j:g.j?1:0,t:N(g.t,1e9)};for(const k of['n','et','err','chasse','ca','fa','pc','ep'])q[k]=N(g[k],1e7);
  this.partie=JSON.stringify(q);try{localStorage.manuscrit1=this.partie}catch{}return q},
 boutons(seul){const d=el('div',null,'choix styles'),m=el('p','','err'),i=el('input');d.append(el('span','Sauvegarde'));i.type='file';i.accept='.json,application/json';i.hidden=true;
  if(!seul){const b=el('button','Télécharger');b.onclick=async()=>{b.blur();try{partie.sauve?.();await this.enregistre();m.textContent=''}catch{m.textContent='Le fichier n’a pas été enregistré.'}};d.append(b)}
  const c=el('button','Charger un fichier');c.onclick=()=>{c.blur();i.click()};i.onchange=async()=>{const f=i.files[0];i.value='';if(!f)return;if(f.size>200000){m.textContent='Ce fichier n’est pas une sauvegarde du jeu.';return}const q=this.lit(await f.text());if(typeof q==='string'&&q){m.textContent=q;return}
   fermer(()=>{$('titre').hidden=true;voix.coupe();ligne.vide();musique.joue();if(q){jeu.registry.set('charge',q);partie.scene.start(q.sc)}else{jeuPts.raz();jeu.registry.set('direct',1);partie.scene.start('jerusalem')}})};
  d.append(c,i);const w=el('div');w.append(d,m);return w}};
copie.dl=Promise.race([Promise.resolve(window.claude?.use?.('downloads')).catch(()=>null),new Promise(ok=>setTimeout(ok,window.claude?.use?65000:0))]);
