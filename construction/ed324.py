# corrections venues de l'essai complet du lot 2.41 (tickets 250, 252, 253, 257, 260, 262, 269)
# 250 : au premier affichage, l'horloge pouvait être négative ; l'animation du héros s'arrêtait et une image « undefined » était demandée
r("const t=T-t0,act=v.parentElement?.matches(':hover,:focus-visible,:active');","const t=Math.max(0,T-t0),act=v.parentElement?.matches(':hover,:focus-visible,:active');")
# 253 : un camarade qui se remet en marche juste au moment de l'appui répond quand même
r("  this.e=c;const L=$('parle');","  this.e=c;if(c){this.ep=c;this.tp=performance.now()}const L=$('parle');")
r(" va(){const e=this.e,s=window.partie,h=s?.h,assis=e&&s?.rangs?.includes(e);if(!e||$('parle').hidden||!s||s.busy||ligne.vu||ligne.q.length||voix.on||!h||Math.abs(h.body.velocity.y)>=40||!e.visible||e.vol||(+e.va_||0)>.02||Math.abs(e.x-h.x)>=110||",
  " va(){const tard=!this.e&&performance.now()-(this.tp||-1e9)<700,e=this.e||(tard?this.ep:null),s=window.partie,h=s?.h,assis=e&&s?.rangs?.includes(e);if(!e||!tard&&$('parle').hidden||!s||s.busy||ligne.vu||ligne.q.length||voix.on||!h||Math.abs(h.body.velocity.y)>=40||!e.visible||e.vol||!tard&&(+e.va_||0)>.02||Math.abs(e.x-h.x)>=(tard?190:110)||")
r("$('parle').hidden=true;this.e=null;","$('parle').hidden=true;this.e=null;this.tp=-1e9;",2)
# 257 : dans la grotte aussi, le bouclier levé protège de tout, comme dans les autres niveaux
r(" blesse(x){if(souffle.on||this.time.now<this.invu||this.fini)return;this.invu=this.mal_"," blesse(x){if(souffle.on||this.time.now<this.invu||this.fini)return;if(this.garde){this.invu=this.time.now+500;this.pare();return}this.invu=this.mal_")
# 262 : un message déjà lu aux deux tiers, ou devenu inutile, ne revient pas après la fermeture d'une fenêtre
r("if(e&&performance.now()-e.t0<e.ms-900){","this.q=this.q.filter(o=>!/^Les ténèbres te barrent|^Le coup a baissé ta sphère/.test(o.t));if(e&&!/^Les ténèbres te barrent|^Le coup a baissé ta sphère/.test(e.t)&&performance.now()-e.t0<(e.qui==null?e.ms*.65:e.ms-900)){")
# 269 : une fenêtre prend la largeur de ce qu'elle contient ; 252 : touches lisibles sur le parchemin ; 260 : lignes du bilan plus écartées
r("</style>","""#pan .rl{width:fit-content;min-width:min(460px,100%);max-width:min(720px,100%);margin-left:auto;margin-right:auto}
#pan .rl:has(.deux,.recap,.finale,.eclats,.lex,canvas,textarea,input,iframe,.persos){width:100%;min-width:0;max-width:1000px}
.carte kbd{background:#fffaf0;color:#2a2047;border:1.5px solid #5a4a8a;font-weight:700}
.recap li{line-height:1.55}.recap b{margin-bottom:3px}
</style>""")
# 256 : la passerelle au-dessus de la plaque arrêtait le saut ; elle est un peu plus à gauche, on franchit la pierre d'un simple saut
r("[1760,800,120],[3830,640,130],","[1760,800,120],[3770,640,110],")
r("[1820,770],[3895,610]]","[1820,770],[3835,610]]")
# 225 : l'étoile de lumière se perdait sur la pierre claire de Jérusalem : or plus franc, un trait fin, un peu moins transparente
r("d?mat('#ffe680',{emissive:'#ffd34d',emissiveIntensity:.95,roughness:1,transparent:true,opacity:.72,depthWrite:false})","d?mat('#ffb01f',{emissive:'#d97a10',emissiveIntensity:.5,roughness:1,transparent:true,opacity:.86,depthWrite:false})")
r("if(d)m.castShadow=false;if(!d){const c=","if(d)m.castShadow=false;{const c=")
