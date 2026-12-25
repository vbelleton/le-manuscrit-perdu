# ---- 1.8.0 : téléphone, fin du jeu, bilan par niveau, textes plus logiques
css="""
#tact{padding:12px max(14px,env(safe-area-inset-right)) max(12px,env(safe-area-inset-bottom)) max(14px,env(safe-area-inset-left))}#tact button{width:72px;height:72px;font-size:15px}
#aide{width:42px;height:42px;min-width:42px;min-height:42px;font-size:19px}.vol input{height:44px}
body:has(#titre:not([hidden])) :is(#tact,#hud,#dit,#libere,#niv),body:has(#pan:not([hidden])) :is(#tact,#dit),body:has(#intro:not([hidden])) #tact{visibility:hidden}
#plein,#tourne{display:none}#plein.peut{display:inline-block}
.recap .rc{font-weight:700}.finale{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1fr);gap:10px 30px;align-items:center}.finale canvas{width:100%;border-radius:12px;display:block}.finale .comptes{justify-content:flex-start;gap:10px 26px;margin:12px 0}.finale .comptes div{text-align:left}
@media(max-width:640px){.finale{grid-template-columns:minmax(0,1fr)}}
@media(pointer:coarse){#hud{padding-left:max(12px,env(safe-area-inset-left));padding-right:max(12px,env(safe-area-inset-right))}#dit{bottom:112px}.recap button,.choix button{min-height:46px}}
@media(pointer:coarse) and (orientation:landscape){#dit{bottom:12px;width:min(560px,calc(100% - 372px));padding:8px 14px;font-size:16px;line-height:1.35}body:has(#tb:not([hidden])) #dit{width:min(560px,calc(100% - 540px))}}
@media(pointer:coarse) and (orientation:portrait){#tourne{display:block;background:#35c9b5;color:#10302b;font-weight:700;border-radius:12px;padding:9px 14px;margin:0 0 14px!important}#lexique{display:none}#hud #pause{margin-left:auto}#libere{top:116px}}
@media(max-height:460px){#hud{height:50px}#jeu{inset:50px 0 0}.voile{padding:8px 16px}.voile#titre{padding:10px max(16px,env(safe-area-inset-right)) 10px max(26px,env(safe-area-inset-left));align-items:safe center}#titre h1{font-size:44px;white-space:nowrap}#titre h1 br{display:none}#titre p{margin:4px 0 10px;font-size:16px}#titre .go{font-size:19px;padding:8px 26px}#titre .choix{margin:8px 0;gap:8px}#titre .vol{grid-template-columns:auto minmax(0,170px) auto minmax(0,170px);margin:0}#titre #mano{margin:0}.version{bottom:8px}
 .carte{padding:14px 26px}.vers{line-height:1.4;margin:8px 0}.notes svg{width:52px}.comptes{margin:8px 0}.comptes dd{font-size:27px}#niv{font-size:46px;-webkit-text-stroke-width:7px}#pierres{top:58px;font-size:14px;padding:4px 10px}#libere{top:58px;font-size:17px}#touche2{top:54px}
 #intro .bas{min-height:0;padding:8px max(20px,env(safe-area-inset-right)) 8px max(20px,env(safe-area-inset-left));border-top-width:6px;display:grid;grid-template-columns:minmax(0,1fr) auto;gap:2px 18px;align-items:center}#introt{margin:0;font-size:18px;grid-column:1}#introf{margin:0;grid-column:1}#intror{grid-column:1/-1}#intro .bas>.choix{grid-column:2;grid-row:1/span 2}.bas:has(.reps)>.choix{grid-row:1!important}.reps{flex-wrap:nowrap;margin:4px 0 2px}.reps button{flex:1 1 0;font-size:16px;padding:8px 12px}
 #intros{background:linear-gradient(#2a2047,#4a3f7a)}#intros canvas{width:82%;left:9%;object-position:50% 82%;-webkit-mask:linear-gradient(90deg,#0000,#000 12% 88%,#0000);mask:linear-gradient(90deg,#0000,#000 12% 88%,#0000)}}
@media(orientation:portrait) and (max-width:700px){#intros{background:linear-gradient(#120d24,#3a2f60 60%,#5a4a8a)}#intros canvas{height:auto;aspect-ratio:16/9;top:auto;bottom:0;width:128vw;left:-14vw;-webkit-mask:linear-gradient(#0000,#000 16%);mask:linear-gradient(#0000,#000 16%)}#intros canvas.dreve{width:172vw;left:-36vw}}
</style><meta name="robots\""""
r('</style><meta name="robots"',css)
r('content="width=device-width,initial-scale=1"','content="width=device-width,initial-scale=1,viewport-fit=cover"><meta name="mobile-web-app-capable" content="yes"><meta name="apple-mobile-web-app-capable" content="yes"><meta name="apple-mobile-web-app-status-bar-style" content="black-translucent"><meta name="theme-color" content="#211a3a"')
# plein écran et sens du téléphone
r("$('lexique').onclick=()=>","""{const doigt=matchMedia('(pointer:coarse)').matches,E=document.documentElement,t=el('p','Tourne ton téléphone : le jeu sera plus grand.');t.id='tourne';$('jouer').parentNode.before(t);
 if(doigt&&E.requestFullscreen&&document.fullscreenEnabled){const b=el('button','Plein écran');b.id='plein';b.className='peut';b.onclick=async()=>{b.blur();try{if(document.fullscreenElement)await document.exitFullscreen();else{await E.requestFullscreen({navigationUI:'hide'});await screen.orientation?.lock?.('landscape')}}catch{}};document.addEventListener('fullscreenchange',()=>b.textContent=document.fullscreenElement?'Quitter le plein écran':'Plein écran');$('jouer').parentNode.append(b)}}
$('lexique').onclick=()=>""")
r("mal:()=>{manette.secoue();","mal:()=>{manette.secoue();try{if(matchMedia('(pointer:coarse)').matches)navigator.vibrate?.(45)}catch{}")
r("'Flèches ou Q et D pour courir, Espace pour sauter, V pour libérer la lumière de ta sphère.'","matchMedia('(pointer:coarse)').matches?'Les flèches en bas pour courir, Saut pour sauter, la sphère bleue en haut pour libérer sa lumière.':'Flèches ou Q et D pour courir, Espace pour sauter, V pour libérer la lumière de ta sphère.'")
r("el('span',this.fronde?'Fronde : '+t:","el('span',this.fronde?t==='Fronde'?'Fronde prête':'Fronde : '+t:")
r("const k='Lance : '+(manette.active()?manette.nomme('l'):matchMedia('(pointer:coarse)').matches?'Fronde':'X');","const k=manette.active()?'Lance : '+manette.nomme('l'):matchMedia('(pointer:coarse)').matches?'Lance !':'Lance : X';")
s=s.replace("Continuer sur un autre ordinateur ?","Continuer sur un autre appareil ?")
# --- le bilan compte ce niveau seulement (Jérusalem, le désert et la grotte ensemble)
r("const LE=[ETJ,ETD,ETG,ETM,ETC,ETB,ETF,ETV,ETH,ETT].slice(0,N+2).flat(),","const J=this.J_||(this.J_={...jeuPts}),LE=[[...ETJ,...ETD,...ETG],ETM,ETC,ETB,ETF,ETV,ETH,ETT][N-1],")
i=s.index(" bilan(N=1){");j=s.index("\n",s.index("setTimeout(()=>z.isConnected&&!$('pan').hidden&&lit(B.v,0),4300)",i));b=s[i:j]
b=b.replace("jeuPts.t0","J.t0").replace("jeuPts.err","J.err").replace("jeuPts.et","J.et").replace("jeuPts.ca","J.ca").replace("jeuPts.pc","J.pc").replace("jeuPts.ep","J.ep").replace("jeuPts.chasse","J.chasse").replace("jeuPts.fa","J.fa").replace("3*N","3")
b=b.replace("this.J_={...jeuPts}","(this.J_={...jeuPts,t1:Date.now()},jeuPts.raz(),this.J_)").replace("(Date.now()-J.t0)","(J.t1-J.t0)").replace("' sur '+(3+N)]","' sur '+(N>1?1:4)]").replace("['Du premier coup',J.pc+' sur '+J.ep],","...(J.ep?[['Réussi du premier coup',J.pc+' sur '+J.ep]]:[]),").replace("jeuPts.n)","J.n)")
u=b.index("const b=el('button',B.suite?");v=b.index("const z=el('p','Textes bibliques",u)
b=b[:u]+"""const b=el('button',B.suite?'Continuer l’aventure →':'Continuer →','go'),ba=el('div',null,'choix');b.onclick=()=>{voix.coupe();fermer(()=>reve.montre(N,()=>{if(!B.suite)return this.boutDuVoyage();const p=$('passage');p.classList.add('on');son(200,1.200,'sine',.12,4);setTimeout(()=>{this.registry.set('direct',1);this.scene.start(B.suite);setTimeout(()=>p.classList.remove('on'),600)},900)}))};ba.append(b);if(A3){const q=el('button','Personnages');q.onclick=()=>{voix.coupe();fermer(()=>tresor.ouvre(()=>this.bilan(N)))};ba.append(q)}c.append(ba);"""+b[v:]
b+="""
 // la fin du voyage : ce que l'on a rassemblé, ce qui reste à trouver, et où aller ensuite
 boutDuVoyage(){this.stop();musique.lieu='calme';const pers=TROUPE.filter(p=>ouvert_(p)).length;panneau(c=>{c.classList.add('rl');tete(c,'Fin du premier voyage');const g=el('div',null,'finale'),t=el('div'),cv=el('canvas');cv.width=640;cv.height=400;cv.setAttribute('role','img');cv.setAttribute('aria-label','Le manuscrit : 8 morceaux sur 9');dessineFragments(this,cv,8);
   t.append(el('p','Dix lieux traversés, de Jérusalem jusqu’au Temple. Huit images de ton voyage sont réunies. Celle du milieu manque encore : la suite de l’aventure commencera là.'));
   const d=el('dl',null,'comptes');for(const[a,b]of[['Psaumes trouvés',psautier.compte()+' sur '+psautier.tous().length],['Instruments',instru.vus.length+' sur '+INSTR.length],['Personnages',pers+' sur '+TROUPE.length],['Étoiles dans ton sac',tresor.n]]){const x=el('div');x.append(el('dt',a),el('dd',String(b)));d.append(x)}t.append(d);
   const re=[];if(!psautier.complet())re.push('des psaumes');if(instru.vus.length<INSTR.length)re.push('des instruments');if(pers<TROUPE.length)re.push('des personnages');t.append(el('p',re.length?'Il te reste '+(re.length>1?re.slice(0,-1).join(', ')+' et '+re.at(-1):re[0])+' à trouver : retourne dans les lieux que tu connais.':'Tu as tout trouvé. Bravo !','info'));g.append(cv,t);c.append(g);
   const ch=el('div',null,'choix'),bt=(n,f,k)=>{const q=el('button',n,k);q.onclick=()=>fermer(f);ch.append(q)},ret=()=>this.boutDuVoyage();bt('Choisir un lieu',()=>niveaux_(ret),'go');bt('Mes psaumes',()=>psautier.ouvre(ret));if(A3){bt('Revoir mon rêve',()=>reve.film(ret));bt('Personnages',()=>tresor.ouvre(ret))}
   bt('Retour à l’accueil',()=>{voix.coupe();ligne.vide();musique.arrete();$('titre').hidden=false;jeu.registry.set('direct',0);this.scene.start('jerusalem');reprise_();$('jouer').focus()});c.append(ch)})}"""
s=s[:i]+b+s[j:]
# --- textes qui manquaient de logique
r("C’est elle qui remplit ta sphère de lumière.","C’est cette Parole qui remplit ta sphère de lumière.")
r("dit('Une brebis manque encore. Elle te suivra si tu t’approches.'","dit('Il manque encore '+['','une brebis','deux brebis','trois brebis'][3-this.rentre]+'. Approche-toi, et '+(this.rentre>1?'elle te suivra.':'elles te suivront.')") if "dit('Une brebis manque encore" in s else r("'Une brebis manque encore. Elle te suivra si tu t’approches.'","'Il manque encore '+['','une brebis','deux brebis','trois brebis'][3-this.rentre]+'. Approche-toi : '+(this.rentre>1?'elle te suivra.':'elles te suivront.')")
r("Un berger devenu roi, et l’auteur de nombreux psaumes.","Un berger, un géant, une fronde. Ce berger est devenu roi, et beaucoup de psaumes portent son nom.")
# typographie des psaumes affichés : accents sur les capitales, « vœux », points de suspension
import re as _re
i=s.index('const PSAUMES=');j=s.index('\n',i);p=s[i:j]
for a,b_ in[('Egypte','Égypte'),('Elève-','Élève-'),('Elevez','Élevez'),('Ecoute','Écoute'),('A cause','À cause'),('A me faire','À me faire'),('voeux','vœux'),('...','…'),('montagnes…','montagnes…')]:p=p.replace(a,b_)
p=_re.sub(r' -Pause\.',' (Pause)',p);p=_re.sub(r' -"','"',p);s=s[:i]+p+s[j:]
r("D.cv.className='im'+(n%2?' b':'')","D.cv.className='im d'+li.d+(n%2?' b':'')")
r("if(L>1080){s*=1080/L;","const mx=innerHeight>innerWidth?640:1080;if(L>mx){s*=mx/L;")
r("<h1>Le manuscrit<br>perdu</h1>","<h1>Le manuscrit <br>perdu</h1>")
r("b.className='peut';b.onclick=async","b.className='peut';b.style.background='#fff4dc26';b.onclick=async")
# l'image occupe toujours toute la place au-dessus du texte, même quand trois réponses s'affichent
r("function cinema(L,suite){","new ResizeObserver(()=>{const b=document.querySelector('#intro .bas');if(b.offsetHeight)$('intros').style.bottom=b.offsetHeight-4+'px'}).observe(document.querySelector('#intro .bas'));\nfunction cinema(L,suite){")
s=s.replace("\\nElevez-vous","\\nÉlevez-vous")
