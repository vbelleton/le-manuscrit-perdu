# tickets 150 et 151 : dans le défi du bus, le cadre de l'image ne bouge plus pendant que la phrase s'écrit,
# et la carte de texte reste toujours accessible, même sur un petit écran.
# Cause : le lecteur d'histoire recalculait #intros.style.bottom toutes les 6 images à partir de la hauteur
# de la zone de texte ; or cette hauteur change quand la phrase passe sur une ligne de plus. La scène montait,
# puis redescendait, et sur un écran très court une carte trop haute pouvait cacher ses boutons.
# Correctif : on mesure une seule fois par réplique, avec le texte entier déjà en place et les réponses créées ;
# un changement de taille d'écran refait cette unique mesure. La carte peut en plus défiler si elle dépasse l'écran.
r("""if(D.peint&&(tour.n=(tour.n||0)+1)%6===1){const h=d.querySelector('.bas').offsetHeight-6+'px';if($('intros').style.bottom!==h)$('intros').style.bottom=h}""","")
r("const fin=()=>{if(fini)return;fini=1;clearTimeout(w);cancelAnimationFrame(raf);removeEventListener('keydown',tc,true);","const fin=()=>{if(fini)return;fini=1;clearTimeout(w);cancelAnimationFrame(raf);removeEventListener('keydown',tc,true);removeEventListener('resize',cadreBas);")
r("const fin=()=>{","const cadreBas=()=>{const b=d.querySelector('.bas');if(b){const h=b.offsetHeight-6+'px';if($('intros').style.bottom!==h)$('intros').style.bottom=h}};addEventListener('resize',cadreBas);\n const fin=()=>{")
r("if(li.c)repond(li);else veille(n,t1,(li.g?2600:0)+Math.max(li.ms||0,1500+(li.t||'').length*64)+(lieux_?1100:0))};","if(li.c)repond(li);else veille(n,t1,(li.g?2600:0)+Math.max(li.ms||0,1500+(li.t||'').length*64)+(lieux_?1100:0));cadreBas()};")
r("</style>", """#intro .bas{max-height:100%;overflow-y:auto;overscroll-behavior:contain;touch-action:pan-y}
#intros canvas.dcar{animation:ivu .7s ease-out .3s backwards}
</style>""")
