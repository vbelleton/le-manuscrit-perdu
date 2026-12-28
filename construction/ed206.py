# 2.28.0 : ouverture rapide. La page en ligne ne garde que l'accueil ; personnages et voix arrivent ensuite, dans l'ordre où l'on en a besoin
# parchemin qui se déroule pendant le chargement (visible dès les premiers octets de la page)
r("</style>","""#charge{position:fixed;inset:0;z-index:70;display:grid;place-content:center;justify-items:center;gap:22px;background:radial-gradient(circle at 50% 44%,#4a3a78 0,#2b2150 46%,#1b1531 100%);transition:opacity .45s,visibility .45s;font-family:Rubik,system-ui,sans-serif}
#charge.fini{opacity:0;visibility:hidden;pointer-events:none}
.cr{--p:0;position:relative;display:flex;align-items:center;height:132px;filter:drop-shadow(0 12px 16px #0009)}
.cr>b{flex:none;width:22px;height:132px;border-radius:11px;position:relative;z-index:1;background:linear-gradient(90deg,#7d5229,#f0cf94 38%,#c4935a 60%,#6b4220)}
.cr>b::before,.cr>b::after{content:"";position:absolute;left:5px;width:12px;height:13px;border-radius:6px;background:linear-gradient(90deg,#8a3a1c,#e8895a 45%,#7a3016)}.cr>b::before{top:-9px}.cr>b::after{bottom:-9px}
.cp{height:108px;width:calc(min(470px,68vw)*var(--p));margin:0 -4px;overflow:hidden;position:relative;transition:width .5s ease-out;background:linear-gradient(90deg,#a87a45 0,#ecd6a4 9%,#f8ebc8 30%,#f8ebc8 70%,#ecd6a4 91%,#a87a45 100%)}
.cp span{position:absolute;left:50%;top:50%;translate:-50% -50%;white-space:nowrap;color:#5b3414;font:500 clamp(19px,5vw,31px)/1 'Frank Ruhl Libre','Times New Roman',serif}
.cr>i{position:absolute;left:0;top:0;width:9px;height:9px;border-radius:50%;background:#dff4ff;box-shadow:0 0 10px 4px #8fd6ffb0,0 0 24px 9px #5bb8ff55;offset-path:ellipse(calc(50% + 26px) 88px at 50% 50%);offset-rotate:0deg;animation:tourne_ 5.5s linear infinite;z-index:2}.cr>i:nth-of-type(2){animation-delay:-1.9s;scale:.7}.cr>i:nth-of-type(3){animation-delay:-3.7s;scale:.85}
@keyframes tourne_{to{offset-distance:100%}}
#charge p{margin:14px 0 0;font-size:18px;color:#fff4dc;font-variant-numeric:tabular-nums}
@media(prefers-reduced-motion:reduce){.cr>i{animation:none}.cr>i:nth-of-type(1){offset-distance:12%}.cr>i:nth-of-type(2){offset-distance:45%}.cr>i:nth-of-type(3){offset-distance:78%}.cp{transition:none}}
#toile{position:fixed;inset:0;z-index:4;background:#211a3a url(peints/fond_jerusalem.webp) center/cover;transition:opacity .9s;pointer-events:none}#toile.fini{opacity:0}body:has(#titre[hidden]) #toile{display:none}
</style>""")
import re as _re
_b=_re.search(r"<body[^>]*>",s) if '<body' in s else None
_c="""<link rel="preload" as="image" href="peints/fond_jerusalem.webp"><div id="charge" role="progressbar" aria-label="Chargement du jeu" aria-valuemin="0" aria-valuemax="100"><div class="cr"><i></i><i></i><i></i><b></b><div class="cp"><span lang="he" dir="rtl">גל עיני ואביטה נפלאות מתורתך</span></div><b></b></div><p>Le manuscrit se déroule…</p></div>
<script>/* la barre avance avec ce qui est vraiment arrivé (sol) ; entre deux étapes, elle glisse sans jamais dépasser la suivante (plafond) */
window.charge_={v:0,sol:0,plafond:55,met(sol,plafond){this.sol=sol;this.plafond=plafond},tic(){this.v=Math.max(this.v,this.sol);this.v+=(this.plafond-this.v)*.035;const e=document.getElementById('charge'),n=Math.round(this.v);e.firstElementChild.style.setProperty('--p',this.v/100);e.lastElementChild.textContent='Le manuscrit se déroule… '+n+' %';e.setAttribute('aria-valuenow',n)},
montre(){this.v=this.sol=0;document.getElementById('charge').classList.remove('fini');clearInterval(this.i);this.i=setInterval(()=>this.tic(),90);this.tic()},cache(){this.v=this.sol=100;this.tic();clearInterval(this.i);document.getElementById('charge').classList.add('fini')}};charge_.montre()</script>
"""
_k=s.index('<div id="jeu"') ;s=s[:_k]+_c+s[_k:]
r('crossorigin="anonymous"></script>\n','crossorigin="anonymous"></script><script>charge_.met(55,92)</script>\n')
# ce qui manque à la page est cherché dans l'ordre : le héros et l'héroïne, les voix de l'introduction, la classe, puis tout le reste
r("const CLIPS=JSON.parse($('clips').textContent);","""const CLIPS=JSON.parse($('clips').textContent);
const persos=(()=>{const leger=$('clips').dataset.persos,P={leger,d:{},base:{},fait:{a3:!leger,jeu:!leger,complet:!leger},vus:new Set()},attente={},pr={};
 for(const k of['a3','jeu','complet'])pr[k]=new Promise(f=>attente[k]=f);
 P.pret=k=>{if(P.fait[k]!==1){P.fait[k]=1;attente[k]()}};if(!leger)for(const k in pr)P.pret(k);
 const lis=async u=>{for(let i=0;i<8;i++){try{const x=await fetch(u,{cache:'no-cache'});if(x.ok)return await x.json();if(x.status===404&&i>1)return null}catch{}await new Promise(f=>setTimeout(f,700+i*1500))}return null};P.lis=lis;
 let qui='',intro=1;try{qui=localStorage.heros||'';intro=!localStorage.sansintro}catch{}qui={toi:'heros',elle:'heroine'}[qui]||qui;
 const tous=(leger||'').split(','),G1=['base','heros','heroine'].concat(tous.includes(qui)&&!/^hero/.test(qui)?[qui]:[]),G2=['garcon','eleve','ami','prof','fille'],G3=tous.filter(n=>n&&!G1.includes(n)&&!G2.includes(n));
 const deja={},un=n=>deja[n]||=(async()=>{const x=await lis('persos/'+n+'.json');if(x)n==='base'?(Object.assign(P.base,x),Object.assign(CLIPS,x.VOIX)):P.d[n]=x;P.vus.add(n)})(),lot=L=>Promise.all(L.map(un)),voix=()=>lis('voix-debut.json').then(x=>{Object.assign(CLIPS,x||{});P.vus.add('voix')});
 P.listes={a3:[...G1,'moteur'],jeu:[...G1,'moteur',...(intro?['voix']:[]),...G2],complet:[...G1,'moteur',...(intro?['voix']:[]),...G2,...G3]};
 if(leger){P.a=lot(G1);P.voix=intro?P.a.then(()=>peints.prepare(['classe'])).then(voix):0;P.debut=(P.voix||P.a).then(()=>lot(G2));P.tous=P.debut.then(()=>lot(G3));P.voix||=P.tous.then(voix)}
 else P.a=P.voix=P.debut=P.tous=Promise.resolve();
 // ce que chaque lieu demande en plus de la classe et du héros ; un lieu absent de la liste n'attend rien
 const LIEUX={bethesda:['ange','malade0','malade1'],vallee:['geant','david'],fosse:['ange','daniel']};
 P.lieu=(k,f)=>{const L=LIEUX[k];if(!L||P.fait.complet||P.fait[k])return f();P.listes[k]=L;pr[k]||=lot(L).then(()=>A3?.bonhomme.pret()).then(()=>{P.fait[k]=1});P.quand(k,f)};
 // on n'attend que si le joueur va plus vite que la connexion : le parchemin revient, avec le vrai avancement
 P.quand=(k,f)=>{if(P.fait[k])return f();if(P.quand.on)return;P.quand.on=1;const L=P.listes[k],i=setInterval(()=>{const n=L.filter(x=>P.vus.has(x)).length;charge_.met(100*n/(L.length+1),100*(n+1)/(L.length+1))},90);charge_.montre();pr[k].then(()=>{clearInterval(i);P.quand.on=0;charge_.cache();f()})};
 if(leger)document.addEventListener('click',e=>{const b=e.target.closest?.('#jouer,#suite,#niveaux,#persos,#mespsaumes,#bparties,#bpartage,#bavis,#aide');if(!b||$('titre').hidden)return;const k=b.id==='jouer'&&$('suite').hidden?'a3':'jeu',va=()=>b.id==='persos'&&!P.fait.complet?P.quand('complet',()=>b.click()):b.click();
  if(P.fait[k]&&(b.id!=='persos'||P.fait.complet))return;e.preventDefault();e.stopImmediatePropagation();P.quand(k,va)},true);
 return P})();""")
r("Promise.resolve();if(!$('clips').dataset.suite)voixPret.fait=1;","Promise.resolve();if(!$('clips').dataset.suite)voixPret.fait=1;voixPret.then(()=>dispatchEvent(new Event('jeu-charge')));")
r("dataset.suite?(async()=>{for(","dataset.suite?(async()=>{await persos.tous;await persos.voix;for(")
r("const n=this.n;await voixPret;if(n!==this.n)return}","const n=this.n;await persos.voix;if(n!==this.n)return;if(!this.a_(e.t,e.qui)){await voixPret;if(n!==this.n)return}}")
# le jeu installé garde ses copies une fois tout arrivé, sans disputer la connexion au premier chargement
r("addEventListener('load',()=>S.register('sw.js').then(","const garde_=()=>{if(garde_.on)return;garde_.on=1;S.register('sw.js').then(")
r("if(seul)setTimeout(tout,8000)}).catch(()=>{}));","if(seul)setTimeout(tout,8000)}).catch(()=>{})};addEventListener('jeu-charge',garde_);addEventListener('load',()=>setTimeout(garde_,120000));")
# moteur 3D : portraits dès que le héros et l'héroïne sont là, décor quand la classe est arrivée
r("then(async T=>{const a=atelier(T);await Promise.race([a.bonhomme.pret(),new Promise(f=>setTimeout(f,4000))]);A3=a;D3=monde3d(T)}).catch(()=>{});","""then(async T=>{persos.vus.add('moteur');const sage=()=>Promise.race([a.bonhomme.pret(),new Promise(f=>setTimeout(f,4000))]);await persos.a;const a=atelier(T);await sage();if(persos.leger){A3=a;persos.pret('a3');await persos.debut;await sage()}A3=a;D3=monde3d(T)}).catch(()=>{}).finally(()=>persos.pret('a3'));if(persos.leger)import('https://cdn.jsdelivr.net/npm/three@0.187.0/build/three.core.js').catch(()=>{});
persos.tous.then(()=>three).then(()=>Promise.race([A3?.bonhomme.pret(),new Promise(f=>setTimeout(f,6000))])).finally(()=>persos.pret('complet'));""")
r("new Promise(r=>setTimeout(r,12000))]).then(demarre,demarre);","persos.debut.then(()=>new Promise(r=>setTimeout(r,12000)))]).then(demarre,demarre);")
r("st=sm.start;sm.start=","st=sm.start,pl=Phaser.Scenes.ScenePlugin.prototype,ps=pl.start;pl.start=function(k,d){persos.lieu(k,()=>ps.call(this,k,d));return this};sm.start=")
r("$('jouer').disabled=false;$('jouer').textContent='Commencer la visite';","$('jouer').disabled=false;$('jouer').textContent='Commencer la visite';persos.pret('jeu');{const t=$('toile');if(t)setTimeout(()=>{t.classList.add('fini');setTimeout(()=>t.remove(),1000)},350)}")
r("$('jouer').onclick=()=>{if(!window.partie)return;","$('jouer').onclick=()=>{if(!window.partie&&!(persos.leger&&persos.fait.a3))return;")
r("const va=()=>{$('titre').hidden=true;musique.lieu='ville';","const va=()=>{if(!persos.fait.jeu)return persos.quand('jeu',va);$('titre').hidden=true;musique.lieu='ville';")
r("cinema(L.slice(k),suite)};tuto_()})}","cinema(L.slice(k),suite)};persos.quand('jeu',()=>tuto_())})}")
r("A3.heros=null;partie.hero3?.clear();if(partie.m){","A3.heros=null;if(!window.partie)return;partie.hero3?.clear();if(partie.m){")
# l'accueil s'ouvre dès que la page est prête, devant Jérusalem peinte ; la vraie scène prend sa place quand elle arrive
r("const three=import(","""{const ouvre=()=>{charge_.cache();if(!persos.leger)return;$('jouer').disabled=false;$('jouer').textContent='Commencer la visite'};if(persos.leger){const t=el('div');t.id='toile';document.body.append(t)}
 Promise.race([Promise.all([document.fonts.load('30px Lalezar'),document.fonts.load('500 20px Rubik')]).catch(()=>{}),new Promise(f=>setTimeout(f,900))]).then(()=>persos.leger||window.partie?0:three.catch(()=>{})).then(ouvre)}
const three=import(""")
# les peintures de l'introduction laissent d'abord passer le premier décor, puis la classe
r("if(!l)peints.suite(INTRO.map(x=>x.d)).then(","if(!l)persos.a.then(()=>peints.prepare(['classe'])).then(()=>persos.debut).then(()=>peints.suite(INTRO.map(x=>x.d))).then(")
# un panneau peut s'ouvrir avant que le niveau existe (« Qui part en voyage ? »)
r("function panneau(remplir,de=partie.h){","function panneau(remplir,de=window.partie?.h){")
r("finBravo();for(const o of partie.children.list)if(o.type==='Text'&&o.visible)","finBravo();for(const o of window.partie?.children.list||[])if(o.type==='Text'&&o.visible)")
r("||calme.matches||!partie.h)return fin();fermant","||calme.matches||!window.partie?.h)return fin();fermant")
