import json
def rd(f): return open('/tmp/w/'+f).read()
# ---- intro
r('<div id="titre" class="voile">','<div id="intro" hidden role="dialog" aria-modal="true" aria-label="Introduction"><div id="intros"></div><div class="bas"><p id="introt" aria-live="polite"></p><div class="choix"><button class="go" id="introv">Continuer →</button><button id="introp">Passer l’intro</button><span id="intron"></span></div></div></div>\n<div id="titre" class="voile">')
r('</style></head>','''#intro{position:fixed;inset:0;z-index:8;background:#120d24;overflow:hidden;transition:opacity .6s}#intro[hidden]{display:none}#intro.part{opacity:0;pointer-events:none}
#intros{position:absolute;inset:0 0 128px;overflow:hidden}#intros canvas{position:absolute;inset:0;width:100%;height:100%;object-fit:cover;object-position:50% 100%;animation:ivu 1.1s ease-out,ipan 16s ease-out forwards;transform-origin:45% 100%}#intros canvas.b{animation-name:ivu,ipan2}@keyframes ivu{from{opacity:0}}@keyframes ipan{from{transform:scale(1.02)}to{transform:scale(1.1)}}@keyframes ipan2{from{transform:scale(1.1)}to{transform:scale(1.02)}}
#intro .bas{position:absolute;left:50%;bottom:0;transform:translateX(-50%);width:100%;box-sizing:border-box;min-height:140px;background:#f3e3bb;color:#3a2418;border-top:10px solid #8a5630;padding:12px max(26px,calc(50% - 470px)) 12px;box-shadow:0 10px 34px #0008}#introt{margin:0 0 10px;font-size:clamp(18px,2.5vw,25px);line-height:1.35;font-weight:500;}#intro .choix{margin:0;align-items:center}#introp{background:#e3cd97;color:#3a2418}#intron{margin-left:auto;font-size:15px}
@media(prefers-reduced-motion:reduce){#intros canvas,#intros canvas.b{animation:none}}
</style></head>''')
r("$('jouer').onclick=()=>{if(!window.partie)return;$('titre').hidden=true;$('jouer').blur();musique.lieu='ville';musique.pas=0;musique.joue();son(440,.3);partie.depart()};",
 "$('jouer').onclick=()=>{if(!window.partie)return;$('jouer').blur();musique.joue();son(440,.3);const va=()=>{$('titre').hidden=true;musique.lieu='ville';musique.pas=0;partie.depart()};let vue=0;try{vue=localStorage.intro}catch{}vue||!A3?va():intro(va)};if(A3!==undefined){let v=0;try{v=localStorage.intro}catch{}$('revoir').hidden=!v}$('revoir').onclick=()=>{if(!window.partie||!A3)return;$('revoir').blur();musique.joue();intro(()=>{musique.lieu='ville'})};")
r('<button id="niveaux" style="background:#fff4dc26">Niveaux</button>','<button id="niveaux" style="background:#fff4dc26">Niveaux</button><button id="revoir" hidden style="background:#fff4dc26">Revoir l’intro</button>')
r("let bravoT;",rd('intro.js')+"let bravoT;")
# ---- Béthesda
r("const ECRITS={","""Object.assign(V,{guerit:{ref:'Psaume 103.3',t:"C’est lui qui guérit toutes tes maladies."},parole:{ref:'Psaume 107.20',t:"Il envoya sa parole et les guérit."},anges:{ref:'Psaume 91.11',t:"Car il ordonnera à ses anges\\nDe te garder dans toutes tes voies."},cri:{ref:'Psaume 30.3',t:"Éternel, mon Dieu ! J’ai crié à toi,\\net tu m’as guéri."}});
const ECRITS={""")
r('Notre galaxie en compte plus de cent milliards."','Notre galaxie en compte plus de cent milliards.",\n "Selon l’Évangile de Jean, on croyait qu’un ange venait agiter l’eau de Béthesda. Cette phrase manque dans les plus anciens manuscrits : un copiste l’a sans doute ajoutée pour expliquer la coutume."')
i=s.index("toile(this,'eau',90,128");j=s.index('\n',i);eau=s[i:j].rstrip(';')
r("/* ------------------------------------------------------------------ démarrage */",rd('beth.js').replace('JEAU',eau)+"/* ------------------------------------------------------------------ démarrage */")
r(" return{rendu,scene:()=>sc,THEMES",rd('beth3.js')+" return{rendu,scene:()=>sc,THEMES")
r("scene:[Jerusalem,Desert,Grotte,Mer,Ciel]","scene:[Jerusalem,Desert,Grotte,Mer,Ciel,Bethesda]")
r("['ciel','La montagne']]","['ciel','La montagne'],['bethesda','Béthesda']]")
r("'mer','ciel','fosse','vallee']","'mer','ciel','bethesda']")
r("this.fragment(this.n,{x:this.but,y:h.y-70})","this.n>3?this.bilan(this.n):this.fragment(this.n,{x:this.but,y:h.y-70})")
r("[ETJ,ETD,ETG,ETM,ETC]","[ETJ,ETD,ETG,ETM,ETC,ETB]")
r("3:{v:[V.yeux,V.secours,V.vent,V.etoiles],fin:'La montagne, le vent, les sept étoiles. Il ne manque plus qu’un seul morceau. À suivre…'}","3:{suite:'bethesda',v:[V.yeux,V.secours,V.vent,V.etoiles],fin:'La montagne, le vent, les sept étoiles. Il ne manque plus qu’un seul morceau.'},\n 4:{v:[V.guerit,V.anges,V.cri,V.parole],fin:'Tu as porté ceux que personne ne portait. Le dernier morceau du manuscrit, lui, manque toujours. À suivre…'}")
r("'Le manuscrit : '+N+(N>1?","'Le manuscrit : '+Math.min(N,3)+(N>1?");r("dessineFragments(this,cv,N)","dessineFragments(this,cv,Math.min(N,3))")
r("ciel:'envol'};","ciel:'envol',bethesda:'source'};")
r(" envol:{bpm:134,"," source:{bpm:106,acc:[[41,57,60,64],[48,55,60,64],[46,58,62,65],[43,58,62,65]],air:[[72,0,77,0,81,0,79,77],[76,0,0,72,0,0,67,0],[74,0,77,0,82,0,81,77],[79,0,0,77,74,0,0,0],[72,0,77,0,81,0,84,81],[79,0,76,0,79,0,0,72],[82,0,81,0,77,0,74,0],[76,77,79,0,77,0,0,0]],\n  joue(o,m,p,t,a,d){const c=this.acc[m%4],fort=m%16>3;if(p===0||p===6||p===10)o.caisse(t,.36*a.tam);if(p%8===4&&fort)o.claque(t,.13*a.tam);if(p%2===0)o.cymb(t,(p%4?.05:.025)*a.tam,.04);if(p===3||p===11)o.tambour(t,.1*a.tam);if(p===0||p===6||p===10)o.note(c[0]-(p===6?0:12),t,.2,d*3,{type:'triangle',cut:800});o.note(c[1+[0,1,2,1][p%4]]+12+(p%8>3?12:0),t,.036,.45,{type:'triangle',cut:5200,ech:1});if(p===0)c.slice(1).forEach(n=>o.note(n,t,.022,d*15,{type:'sawtooth',cut:900,att:.25}));\n   const n=this.air[m%8][p/2];if(p%2===0&&n&&fort)o.note(n,t,.1*a.air,.5,{type:'sine',cut:5200,att:.02,ech:1})}},\n envol:{bpm:134,")
c=json.load(open('/tmp/w/tts/plus2.json'));i=s.index('id="clips"');i=s.index('>',i)+1;j=s.index('</script>',i);d=json.loads(s[i:j]);d.update(c);s=s[:i]+json.dumps(d,ensure_ascii=False)+s[j:]
# ---- félicitations : la voix parle au moment où le message s'affiche, ou se tait
r("t=t||BRAVOS[bravoI++%BRAVOS.length];voix.lit([t],{leger:1});","t=t||BRAVOS[bravoI++%BRAVOS.length];if(!voix.on&&!voix.q.length)voix.lit([t]);")
r("bravoT=setTimeout(finBravo,1250)}","const d0=dire(t),n0=performance.now(),fin=()=>{if(voix.e?.t===d0&&performance.now()-n0<2600)bravoT=setTimeout(fin,120);else finBravo()};bravoT=setTimeout(fin,1250)}")
# ---- davantage d'ennemis, puisque chacun donne un cœur
r("for(const[a,b]of[[1240,1660],[2080,2320]]){const o=A.add.sprite((a+b)/2,970,","for(const[a,b,y]of[[560,860,1000],[1240,1660,1000],[1420,1690,1000],[2080,2320,1000],[4560,4860,690],[5470,5860,330],[6430,6560,1000]]){const o=A.add.sprite((a+b)/2,y-30,")
r("serp:[[5600,5810,1290]]","serp:[[2330,2500,960],[3480,3900,940],[4600,4890,960],[5600,5810,1290],[6700,6940,1000]]")
r("serp:[[830,1070,900],[2160,2440,420]]","serp:[[830,1070,900],[1230,1500,790],[1400,1780,790],[2160,2440,420],[3680,3880,420],[4300,4600,250],[5050,5500,430],[6320,6500,300]]")
r("[4950,1000,4720,5120,'o']]","[4950,1000,4720,5120,'o'],[3750,790,3600,3950,'a'],[4300,790,4200,4500,'a'],[5250,1000,5150,5450,'a']]")

# ---- le jeu se fige pendant les grandes félicitations, puis repart seul
r("finBravo();b.replaceChildren(el('b',t));","finBravo();if(bravo.gel&&partie.h&&!partie.busy){partie.stop();partie.gel=1}b.replaceChildren(el('b',t));")
r("for(const o of fetes.splice(0))if(o.active)o.setVisible(true)}","for(const o of fetes.splice(0))if(o.active)o.setVisible(true);if(window.partie?.gel){partie.gel=0;if($('pan').hidden)partie.va()}}bravo.gel=1;")
r(" stop(){this.busy=true;"," stop(){this.gel=0;this.busy=true;")
# ---- lexique
r("function tete(c,titre,ref)",rd('lexique.js')+"function tete(c,titre,ref)")
r('<button id="pause">Pause</button>','<button id="lexique">Lexique</button><button id="pause">Pause</button>')
r("$('pause').onclick=()=>{","$('lexique').onclick=()=>{$('lexique').blur();lexique()};addEventListener('keydown',e=>{if(e.code==='KeyL'&&!e.repeat&&$('pan').hidden&&$('intro').hidden&&$('titre').hidden)lexique()});$('pause').onclick=()=>{")
r('</style></head>','''.carte .mot{all:unset;cursor:pointer;border-bottom:2.5px dotted #a83417;font-weight:700}.carte .mot:hover,.carte .mot:focus-visible{background:#ffd34d88;border-radius:4px}
.def{position:sticky;bottom:0;background:#fff8e2;border:2px solid #c98a4e;border-radius:10px;padding:10px 16px;margin-top:12px;font-size:18px}.def b{color:#a83417;margin-right:6px}
.carte h3{font:400 23px/1.1 Lalezar,sans-serif;margin:14px 0 8px}.lex{display:grid;grid-template-columns:repeat(auto-fill,minmax(270px,1fr));gap:8px 22px;margin:0 0 14px}.lex dt{font-weight:700;color:#a83417;font-size:18px}.lex dd{margin:0;font-size:17px;line-height:1.35}
@media(max-width:560px){#son{display:none}}
</style></head>''')
r("let bravoT;","""// fin de niveau : roulement, trois appels de cuivres, puis un grand accord et une pluie de notes
function fanfare(){if(muet)return;son(98,.16,'triangle',.01);if(musique.v&&ac){const g=musique.v.gain,t=ac.currentTime;g.cancelScheduledValues(t);g.setTargetAtTime(.02,t,.05);setTimeout(()=>musique.sourdine($('pan').hidden?0:1),3900)}
 const cuivre=(f,d,v,r)=>{son(f,d,'sawtooth',v,1,r);son(f*1.004,d,'sawtooth',v*.7,1,r);son(f/2,d,'triangle',v*1.300,1,r)};
 for(let i=0;i<8;i++)son(70,.14,'sine',.05+i*.018,.7,i*.055);[[392,0],[392,.17],[392,.34],[523,.51]].forEach(([f,r],i)=>cuivre(f,i===3?.42:.14,.06,.46+r));
 for(const[f,r,d]of[[466,1.420,.26],[587,1.420,.26],[523,1.700,.26],[659,1.700,.26]])cuivre(f,d,.045,r);for(const f of[523,659,784,1047])cuivre(f,2,.05,2.020);son(65,1.500,'sine',.3,.6,2.020);son(130,.5,'triangle',.2,.5,2.020);
 [1047,1319,1568,2093,2637,2093,2637,3136].forEach((f,i)=>son(f,.7,'sine',.045,1,2.150+i*.09))}
let bravoT;""")
r("this.stop();if(B.suite)garde_({sc:B.suite","this.stop();fanfare();if(B.suite)garde_({sc:B.suite")
r("if(i<n)son(523+i*140,.4,'triangle',.12,1,.35+i*.35)","")
r("&&lit(B.v,0),1900)","&&lit(B.v,0),4300)")
r("remplir(c);p.scrollTop=0;","remplir(c);souligne(c);p.scrollTop=0;")
r("@media(max-width:480px){#hud{gap:6px;","@media(max-width:480px){#hud{gap:5px;")

# ---- la lumière de la salle ne s'allume qu'à la salle (elle suivait encore l'ancienne longueur du niveau)
r("(s.h.x-3120)/160","(s.h.x-ZJ(3120))/160")
# ---- on traverse par-dessous les planches et les nuages posés dans le ciel
r("for(const q of plats)this.plat_(...q);","for(const q of plats){const z=this.plat_(...q);if(this.scene.key==='ciel'){const k=z.body.checkCollision;k.left=k.right=k.down=false}}")
r("this.pont.body.enable=false;","this.pont.body.enable=false;{const k=this.pont.body.checkCollision;k.left=k.right=k.down=false}")
