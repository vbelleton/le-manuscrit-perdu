r("const ECRITS={","""Object.assign(V,{soir:{ref:'Psaume 55.18',t:"Le soir, le matin, et à midi,\\nje soupire et je gémis,\\nEt il entendra ma voix."},lions:{ref:'Psaume 57.5',t:"Mon âme est parmi des lions."},campe:{ref:'Psaume 34.8',t:"L’ange de l’Éternel campe\\nautour de ceux qui le craignent,\\nEt il les arrache au danger."},
 verts:{ref:'Psaume 23.2',t:"Il me fait reposer dans de verts pâturages,\\nIl me dirige près des eaux paisibles."},rocher:{ref:'Psaume 144.1',t:"Béni soit l’Éternel, mon rocher,\\nQui exerce mes mains au combat."},chars:{ref:'Psaume 20.8',t:"Ceux-ci s’appuient sur leurs chars,\\nceux-là sur leurs chevaux ;\\nNous, nous invoquons le nom de l’Éternel, notre Dieu."},choisit:{ref:'Psaume 78.70',t:"Il choisit David, son serviteur,\\nEt il le tira des bergeries."}});
const ECRITS={""")
r('pour expliquer la coutume."\n]','pour expliquer la coutume.",\n "Les rois d’Assyrie gardaient des lions en cage pour la chasse. À Babylone, des lions en briques émaillées décoraient la grande avenue de la ville.",\n "La fronde était une arme redoutable : un lanceur entraîné pouvait toucher une cible à plus de cinquante mètres. Les bergers s’en servaient pour défendre leur troupeau."\n]')
r("/* ------------------------------------------------------------------ démarrage */",rd('niv2.js').replace('JEAU',eau)+"/* ------------------------------------------------------------------ démarrage */")
r(" return{rendu,scene:()=>sc,THEMES",rd('niv23.js')+" return{rendu,scene:()=>sc,THEMES")
r("scene:[Jerusalem,Desert,Grotte,Mer,Ciel,Bethesda]","scene:[Jerusalem,Desert,Grotte,Mer,Ciel,Bethesda,Fosse,Vallee]")
r("['bethesda','Béthesda']]","['bethesda','Béthesda'],['fosse','Le palais bleu'],['vallee','La vallée']]")
r("'mer','ciel','bethesda']","'mer','ciel','bethesda','fosse','vallee']")
r("[ETJ,ETD,ETG,ETM,ETC,ETB]","[ETJ,ETD,ETG,ETM,ETC,ETB,ETF,ETV]")
r("4:{v:[V.guerit,V.anges,V.cri,V.parole],fin:'Tu as porté ceux que personne ne portait. Le dernier morceau du manuscrit, lui, manque toujours. À suivre…'}","4:{suite:'fosse',v:[V.guerit,V.anges,V.cri,V.parole],fin:'Tu as porté ceux que personne ne portait. Le dernier morceau du manuscrit, lui, manque toujours.'},\n 5:{suite:'vallee',v:[V.soir,V.lions,V.campe],fin:'Tu as vécu une nuit dans les habits de Daniel. Et si d’autres habits t’attendaient ?'},\n 6:{v:[V.verts,V.rocher,V.chars,V.choisit],fin:'Un berger devenu roi, et l’auteur de nombreux psaumes. Le dernier morceau du manuscrit manque toujours. À suivre…'}")
r("bethesda:'source'};","bethesda:'source',fosse:'nuitee',vallee:'pature'};")
r(" source:{bpm:106,",""" nuitee:{bpm:100,acc:[[45,57,60,64],[46,58,62,65],[43,55,58,62],[45,57,61,64]],air:[[69,0,70,73,74,0,73,70],[69,0,0,0,65,0,64,0],[67,0,70,0,74,0,72,70],[69,0,73,0,76,0,0,0],[81,0,77,76,74,0,73,0],[74,0,70,0,69,0,0,65],[67,70,74,0,79,0,77,74],[73,0,76,0,69,0,0,0]],
  joue(o,m,p,t,a,d){const c=this.acc[m%4],fort=m%16>3;if([0,3,8,10].includes(p))o.tambour(t,(p?.2:.36)*a.tam);if([4,12].includes(p)&&fort)o.claque(t,.14*a.tam);if(p%2)o.cymb(t,.035*a.tam,.03);if([0,3,6,8,11,14].includes(p))o.note(c[0]-(p%8?0:12),t,.17,d*1.800,{type:'triangle',cut:700});if(p%4===2)c.slice(1).forEach(n=>o.note(n,t,.04,.16,{type:'sawtooth',cut:1500}));
   const n=this.air[m%8][p/2];if(p%2===0&&n&&fort)o.note(n,t,.085*a.air,.34,{type:'square',cut:2200,att:.012,ech:1})}},
 pature:{bpm:128,acc:[[43,55,59,62],[48,55,60,64],[43,55,59,62],[50,57,62,66]],air:[[79,0,83,81,79,0,74,0],[76,0,79,0,84,0,83,79],[78,79,0,83,0,86,0,83],[81,0,78,0,74,0,0,0],[86,0,83,0,79,81,83,0],[84,0,88,0,84,0,79,0],[83,0,81,79,0,76,74,0],[78,0,81,0,79,0,0,0]],
  joue(o,m,p,t,a,d){const c=this.acc[m%4],fort=m%16>3;if(p%8===0||p===10)o.caisse(t,.44*a.tam);if(p%8===4&&fort)o.claque(t,.19*a.tam);if(p%2===0)o.cymb(t,(p%4?.07:.03)*a.tam,.035);if(p%4===0)o.note(c[0]-(p%8?-7:0),t,.2,d*2.200,{type:'triangle',cut:900});if([2,6,7,10,14,15].includes(p))for(const n of c.slice(1))o.note(n+12,t,.03,.09,{type:'triangle',cut:5200});
   const n=this.air[m%8][p/2];if(p%2===0&&n&&fort){o.note(n,t,.1*a.air,.26,{type:'sine',cut:7000,att:.02,ech:1});if(m%16>9)o.note(n-12,t,.035*a.air,.24,{type:'square',cut:2600})}}},
 source:{bpm:106,""")
r("if(cs==='mer'||cs==='ciel'){const dd=cs==='mer'?s.paix:Math","if(DUO[cs]&&cs!=='grotte'){const dd=cs==='mer'?s.paix:cs==='fosse'?Math.max(0,Math.min(1,(s.h.x-6050)/350)):Math")
# ---- personnages : deux se découvrent en jouant, les autres arrivent plus vite
r("prix:25,dit:'Berger","prix:0,niv:'La vallée',dit:'Berger")
r(" {k:'ruth',nom:'Ruth',prix:60"," {k:'daniel',nom:'Daniel',prix:0,niv:'Le palais bleu',dit:'Emmené à Babylone tout jeune, il a continué à prier son Dieu, même quand un roi l’a interdit (Daniel 6).',q:{v:'#2f6fc0',v2:'#e0b04a',z:'#e0b04a',e:'#7a3fa0',s:'#5b3a7a',p:'#d9a070',c:'#1d1420',bandeau:'#e0b04a'}},\n {k:'ruth',nom:'Ruth',prix:20")
for a,b in [("nom:'Moïse',prix:110","nom:'Moïse',prix:60"),("nom:'Anne',prix:170","nom:'Anne',prix:110"),("nom:'Salomon',prix:240","nom:'Salomon',prix:170"),("nom:'Asaph',prix:320","nom:'Asaph',prix:240")]: r(a,b)
r("const tresor={","""const ouvert_=p=>p.niv?tresor.vus.includes(p.k):p.prix<=tresor.n;
const tresor={vus:(()=>{try{const v=localStorage.vus;if(v)return JSON.parse(v);if(+localStorage.tresor>=25)return['david']}catch{}return[]})(),
 // le nom et le portrait n'apparaissent qu'une fois deviné
 revele(k,suite){const p=TROUPE.find(q=>q.k===k),neuf=!this.vus.includes(k);if(neuf)this.vus.push(k);try{localStorage.vus=JSON.stringify(this.vus)}catch{}S.gros();panneau(c=>{tete(c,'Tu es '+p.nom+' !');const d=el('div',null,'revele');if(A3){const v=el('canvas');v.width=432;v.height=456;const m=A3.bonhomme(p.q);m.g.rotation.y=.45;m.pose({j1:.08,p1:.08,j2:-.08,p2:.08,b1:.4,b2:2.300,c1:.5,c2:.5,q:-1.200});A3.photo(m.g,72,76,6,v.getContext('2d'));d.append(v)}const x=el('div');x.append(el('p',p.dit));if(k==='david')x.append(el('p','« '+V.choisit.t.replace('\\n',' ')+' » '+V.choisit.ref));x.append(el('p',p.nom+' rejoint tes personnages. Tu peux jouer avec lui dans tous les niveaux.'));d.append(x);c.append(d);voix.lit(['Tu es '+p.nom+' !',...(k==='david'?[V.choisit]:[])]);continuer(c,suite)})},""")
r("TROUPE.find(p=>p.prix===this.n)","TROUPE.find(p=>p.prix&&p.prix===this.n)")
r("TROUPE.find(p=>p.prix>this.n)","TROUPE.find(p=>!p.niv&&p.prix>this.n)")
r("(pro?'. Le prochain arrive à '+pro.prix+'.':'. Ils sont tous là !')","(pro?'. Le prochain arrive à '+pro.prix+'.':'.')")
r("const ok=p.prix<=this.n,b=el('button')","const ok=ouvert_(p),b=el('button')")
r("el('span',ok?'':p.prix+' étoiles')","el('span',ok?'':p.niv?'À découvrir : '+p.niv.toLowerCase():p.prix+' étoiles')")
r("'Personnage à découvrir, '+p.prix+' étoiles'","'Personnage à découvrir, '+(p.niv||p.prix+' étoiles')")
r("tete(c,'Tes compagnons')","tete(c,'Choisis ton personnage')")
i=s.index("b=A3.heros=A3.heros||A3.bonhomme(TROUPE.find(p=>p.k===tresor.qui&&p.prix<=tresor.n)?.q||TENUE)")
r("b=A3.heros=A3.heros||A3.bonhomme(TROUPE.find(p=>p.k===tresor.qui&&p.prix<=tresor.n)?.q||TENUE)","ro=sc.role&&!tresor.vus.includes(sc.role)?sc.role:0,b=A3.heros=A3.heros&&A3.hk===ro?A3.heros:A3.bonhomme(ro?{...TROUPE.find(p=>p.k===ro).q,harpe:0}:TROUPE.find(p=>p.k===tresor.qui&&ouvert_(p))?.q||TENUE)")
r("im=sc.add.image(0,0,cle).setOrigin(.5,72/76)","im=(A3.hk=ro,sc.hero3?.clear(),sc.add.image(0,0,cle).setOrigin(.5,72/76))")
r('<button id="revoir" hidden','<button id="persos" style="background:#fff4dc26">Personnages</button><button id="revoir" hidden')
r("$('niveaux').onclick=()=>{","$('persos').onclick=()=>{if(!window.partie?.h||!A3)return;$('persos').blur();tresor.ouvre()};$('niveaux').onclick=()=>{")
r("$('lexique').onclick=","$('lexique').onclick=")
r("if(n==='lumiere')$('tl').hidden=!OMBRES","if(n==='lumiere'){$('tl').hidden=!OMBRES;$('tl').textContent='Lumière'}")
r("</style></head>",""".revele{display:grid;grid-template-columns:minmax(120px,210px) 1fr;gap:22px;align-items:center}.revele canvas{width:100%}@media(max-width:560px){.revele{grid-template-columns:1fr}.revele canvas{width:150px;margin:auto}}
</style></head>""")
r(" bethesda:[['Portique'",""" fosse:[['Âme','Ce qui est au plus profond de toi : tes pensées, tes sentiments.','âme'],['Gémir','Se plaindre doucement parce qu’on souffre.','gémis'],['Camper','S’installer autour d’un endroit pour le garder.','campe'],['Craindre Dieu','Ici : le respecter et lui faire confiance.','craignent'],['Persévérance','Continuer sans abandonner.','persévérance'],['Babylone','Une très grande ville de l’Antiquité, dans l’Irak d’aujourd’hui.','Babylone']],
 vallee:[['Pâturage','Un champ d’herbe où mangent les moutons.','pâturages?'],['Paisible','Calme, tranquille.','paisibles'],['Invoquer','Appeler Dieu, lui demander de l’aide.','invoquons'],['Fronde','Une lanière qu’on fait tourner pour lancer une pierre.','fronde'],['Bergerie','La maison des moutons.','bergeries'],['Enclos','Un terrain fermé par une barrière.','enclos'],['Troupeau','Un groupe d’animaux gardés ensemble.','troupeaux?'],['Redoutable','Très dangereux.','redoutable']],
 bethesda:[['Portique'""")
c=json.load(open('/tmp/w/tts/plus3.json'));i=s.index('id="clips"');i=s.index('>',i)+1;j=s.index('</script>',i);d=json.loads(s[i:j]);d.update(c);s=s[:i]+json.dumps(d,ensure_ascii=False)+s[j:]
