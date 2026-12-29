# demande 169 : dans le bus (et partout), l'image semblait s'étirer d'une réplique à l'autre.
# Cause : le cadre de l'image suivait la hauteur de la carte de texte ; decorPeint prend la forme de ce cadre, donc il recadrait
# et changeait d'échelle dès qu'un texte était plus long ou qu'une question arrivait. Un ResizeObserver écrivait en plus une autre valeur.
# Correctif : la place de la carte est calculée une fois pour toute la cinématique (la plus haute des répliques sans réponses) ;
# une question, plus haute, recouvre simplement le bas de l'image. La caméra ne recule plus quand personne ne parle.
r("new ResizeObserver(()=>{const b=document.querySelector('#intro .bas');if(b.offsetHeight)$('intros').style.bottom=b.offsetHeight-4+'px'}).observe(document.querySelector('#intro .bas'));\n","")
r("const cadreBas=()=>{const b=d.querySelector('.bas');if(b){const h=b.offsetHeight-6+'px';if($('intros').style.bottom!==h)$('intros').style.bottom=h}};addEventListener('resize',cadreBas);",
"""const cadreBas=()=>{const b=d.querySelector('.bas');if(!b)return;const c=b.cloneNode(true),z=i=>c.querySelector('#'+i);c.style.cssText='visibility:hidden;min-height:0;transition:none';c.setAttribute('aria-hidden','true');z('intror').replaceChildren();z('introv').hidden=z('introa').hidden=false;z('introv').textContent='Continuer →';d.append(c);let m=0;const vus=new Set();
  for(const e of L){if(e.c)continue;for(const x of[e.t||' ',e.g]){const k=x+'|'+(e.ref||'');if(!x||vus.has(k))continue;vus.add(k);z('introq').textContent=e.t?nomme_(e):'';z('introt').textContent=insec(x);z('introf').textContent=e.ref||'';m=Math.max(m,c.offsetHeight)}}
  c.remove();m=Math.min(m||b.offsetHeight,Math.round(innerHeight*.5));b.style.minHeight=m+'px';$('intros').style.bottom=m-6+'px'};addEventListener('resize',cadreBas);cadreBas();""")
r("+(lieux_?1100:0));cadreBas()};","+(lieux_?1100:0))};")
r("const b=cible?[bx,H/2+H*(1-1/zo)/2-4,zo]:[bx,H/2,1.02];","const b=cible||!vise_?[bx,H/2+(cible?H*(1-1/zo)/2-4:0),cible?zo:1.02]:vise_;if(cible)vise_=b;")
r("let tl=0,lk=0,tc=0;\n return{o,cv:z,peint:1","let tl=0,lk=0,tc=0,vise_=null;\n return{o,cv:z,peint:1")
r("</style>","""@media(min-height:460.02px){#intro .bas{display:flex;flex-direction:column}#intro .bas>.choix{margin-top:auto}}
</style>""")
