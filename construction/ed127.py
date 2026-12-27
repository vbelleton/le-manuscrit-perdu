# demandes reçues sur GitHub le 27 décembre, et réglages de la Bible ouverte
# ticket 10 : dans le désert, la pierre à inscription passait derrière le mur de gauche ; la salle est élargie
r("const DL=6900,","const DL=7060,")
r("[6410,1000,490,500],[DL,","[6410,1000,650,500],[DL,")
r("desert:{v:'seul',x:6597,","desert:{v:'seul',x:6674,")
r("porte:[6795,1000]},\n mer:","porte:[6952,1000]},\n mer:")
# la Bible ouverte donnait sa lumière plusieurs fois de suite pendant qu'on la touchait : la sphère finissait toujours pleine
r("if(Math.abs(h.x-o.bx)<46&&Math.abs(h.y-o.b.y)<80&&!s.busy)this.lit(s,o)","if(Math.abs(h.x-o.bx)<46&&Math.abs(h.y-o.b.y)<80&&!s.busy&&!(o.encore>performance.now()))this.lit(s,o)")
r("if(menteur.vaut(o))return menteur.commence(s,o);o.lu=","if(menteur.vaut(o))return menteur.commence(s,o);o.encore=performance.now()+1100;o.lu=")
# demande de fusion 7 : une roue dentée à côté du plein écran, à la place du mot « Réglages »
r("o=el('button','Réglages');o.id='reglb';o.style.background='#fff4dc26';","o=el('button');o.id='reglb';o.innerHTML='<svg viewBox=\"0 0 24 24\" width=\"26\" height=\"26\" fill=\"none\" stroke=\"currentColor\" stroke-width=\"2\" stroke-linecap=\"round\" stroke-linejoin=\"round\" aria-hidden=\"true\"><circle cx=\"12\" cy=\"12\" r=\"3\"/><path d=\"M10.3 3.2h3.4l.5 2.5 1.7 1 2.4-.9 1.7 3-1.900 1.600v2l1.900 1.600-1.700 3-2.400-.9-1.700 1-.5 2.500h-3.400l-.5-2.500-1.700-1-2.400.9-1.700-3 1.900-1.600v-2l-1.900-1.600 1.700-3 2.400.9 1.700-1z\"/></svg>';o.setAttribute('aria-label','Réglages');o.title='Réglages';")
r("</style>","#reglb{display:none;position:fixed;top:max(12px,env(safe-area-inset-top));right:calc(max(12px,env(safe-area-inset-right)) + 56px);z-index:9;width:48px;height:48px;padding:0;place-items:center;border-radius:12px;background:#2a2047cc;color:#fff4dc}#reglb svg{display:block}body:has(#titre:not([hidden]):not(.regl)) #reglb{display:grid}\n</style>")
# demande de fusion 9 : la musique commence au premier geste sur l'écran titre
r("$('son').onclick=()=>{","{const va=e=>{if(!$('titre').hidden&&!muet&&!e.target?.closest?.('#son')){musique.lieu='ville';musique.joue()}};addEventListener('pointerup',va);addEventListener('keydown',va)}\n$('son').onclick=()=>{")
# une police qui ne se charge pas ne doit plus faire démarrer le jeu sans son décor en relief
r("Promise.race([Promise.all([three,document.fonts.load('500 20px Rubik')","Promise.race([Promise.allSettled([three,document.fonts.load('500 20px Rubik')")
# fenêtres modales : plus de blanc plat, parchemin et violet comme le reste du jeu
r("</style>",""".voile{background:radial-gradient(120% 120% at 50% 30%,#372b5cd9,#120d24e6)}
.carte{background:linear-gradient(160deg,#f8ebc9,#f3e2b8 55%,#e9d3a0);color:#2a2047;border:3px solid #b9854c;box-shadow:0 14px 0 #0005,0 24px 60px #0009,inset 0 0 0 2px #fff4dc66}
.carte h2{color:#372b5c}.carte button:focus-visible{outline-color:#a83417}
.carte .info{background:#ecd9a8;border-left:5px solid var(--turq);color:#2a2047;padding:10px 16px}
.carte .info:empty{display:none}
.carte .choix button{background:linear-gradient(#efe0ba,#e0c892);border:2px solid #b98d4e;color:#3a2418}
.carte .choix button:hover{border-color:var(--corail)}
.troupe button,.psautier button,.une,.avis,.depart button,.reps button{background:linear-gradient(#f3e5c0,#e9d3a0);border:2px solid #c9a56a;color:#3a2418}
.fiche{background:linear-gradient(160deg,#f8ebc9,#eedcae)}
.fiche blockquote{background:#ecd9a8}
.questions textarea{background:#f7ead0}
#intro .bas{background:linear-gradient(#f3e2b8,#e9d3a0)}
#combat button{background:linear-gradient(#f8ebc9,#e9d3a0);border:2px solid #b9854c}
</style>""")
