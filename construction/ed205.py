# le jeu s'ouvre avant ses voix : la page en ligne ne garde que celles du début (alleger.js), le reste arrive juste après
r("const CLIPS=JSON.parse($('clips').textContent);","""const CLIPS=JSON.parse($('clips').textContent);
// dans l'atelier, toutes les voix sont dans la page ; en ligne, le fichier voix.json se charge pendant l'accueil
const voixPret=$('clips').dataset.suite?(async()=>{for(let i=0;i<6;i++){try{const r=await fetch($('clips').dataset.suite,{cache:'no-cache'});if(r.ok){Object.assign(CLIPS,await r.json());break}}catch{}await new Promise(f=>setTimeout(f,2000+i*3000))}voixPret.fait=1})():Promise.resolve();if(!$('clips').dataset.suite)voixPret.fait=1;""")
r(" async un({t,qui}){const k="," async un(e){if(!voixPret.fait&&!this.a_(e.t,e.qui)){const n=this.n;await voixPret;if(n!==this.n)return}return this.un_(e)}, async un_({t,qui}){const k=")
# sous-titres : éteints au départ (ticket 87) ; sans eux, une petite bulle montre quel camarade parle
r("const ligne={q:[]","""const soustitres={on:(()=>{try{return localStorage.soustitres==='1'}catch{}})(),
 choix(){const d=el('div',null,'choix styles');d.append(el('span','Sous-titres'));for(const[v,n]of[[true,'Oui'],[false,'Non']]){const b=el('button',n);b.type='button';b.setAttribute('aria-pressed',v===!!this.on);b.onclick=()=>{this.on=v;try{localStorage.soustitres=v?'1':'0'}catch{}[...d.querySelectorAll('button')].forEach(x=>x.setAttribute('aria-pressed',x===b));b.blur()};d.append(b)}return d}};
// trois points qui sautent au-dessus de celui dont on entend la voix
const parlant={o:null,cache(){this.o?.destroy();this.o=null},montre(s,e){this.cache();if(!s?.sys?.isActive()||!e?.active)return;
 if(!s.textures.exists('bulledit'))toile(s,'bulledit',116,84,c=>{c.scale(2,2);c.fillStyle='#fff6e0';c.strokeStyle='#3a2418';c.lineWidth=2.4;c.beginPath();c.moveTo(12,2);c.lineTo(46,2);c.quadraticCurveTo(56,2,56,12);c.lineTo(56,20);c.quadraticCurveTo(56,30,46,30);c.lineTo(35,30);c.lineTo(29,40);c.lineTo(23,30);c.lineTo(12,30);c.quadraticCurveTo(2,30,2,20);c.lineTo(2,12);c.quadraticCurveTo(2,2,12,2);c.closePath();c.fill();c.stroke()});
 const g=this.o=s.add.container(e.x,e.y).setDepth(24),y0=e.pied!==undefined;g.add(s.add.image(0,0,'bulledit').setScale(.5).setOrigin(.5,1));
 [-14,0,14].forEach((x,i)=>{const p=s.add.circle(x,-24,3.6,0x8a2f10);g.add(p);s.tweens.add({targets:p,y:-30,duration:260,yoyo:true,repeat:-1,repeatDelay:260,delay:i*130,ease:'Sine.inOut'})});
 const suit=()=>{if(!e.active)return this.cache();g.setPosition(e.x,(y0?e.pied-34:e.y)-(D3?62:46)+Math.sin(s.time.now/220)*2)};suit();s.events.on('postupdate',suit);g.once('destroy',()=>s.events.off('postupdate',suit))}};
const ligne={q:[]""")
r("if(e.qui!=null&&!muet&&voix.vol>.02&&voix.a_(e.t,e.qui)){$('dit').classList.add('off')}","if(e.qui!=null&&!muet&&!soustitres.on&&voix.vol>.02&&voix.a_(e.t,e.qui)){$('dit').classList.add('off');const c=e.de?.()||(bavarde.dern?.t===e.t?bavarde.dern.e:0);if(c)parlant.montre(window.partie,c)}")
r("cache(){const e=this.vu;this.vu=null;e?.cache?.();","cache(){const e=this.vu;this.vu=null;parlant.cache();e?.cache?.();")
r("ligne.ajoute({t,ms:dure,qui:muette?null:i,montre:","ligne.ajoute({t,ms:dure,qui:muette?null:i,de:()=>this.classe.find(e=>e.n===VOIX_[i]),montre:")
r("dit(P[e.e?2:1],4600,P[0]);return 1}","this.dern={t:P[e.e?2:1],e};dit(P[e.e?2:1],4600,P[0]);return 1}")
r("betes.choix(),vibre.choix())","betes.choix(),vibre.choix(),soustitres.choix())",s.count("betes.choix(),vibre.choix())"))
