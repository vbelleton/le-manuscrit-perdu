# demande 71 : les phrases passent en haut, plus petites et un peu transparentes, pour voir arriver les ennemis ; si un verset du décor est déjà à cet endroit, la phrase reste en bas (aucun texte n'en cache un autre)
r("</style>","""body #dit:not(.bas){top:calc(var(--haut,0px) + 66px);bottom:auto}body:has(#chrono:not([hidden])) #dit:not(.bas){top:calc(var(--haut,0px) + 102px)}.combat #dit:not(.bas){top:160px}
body #dit,body.desert-phrases #dit{width:max-content;max-width:min(440px,calc(100% - 32px));font-size:16px;line-height:1.32;padding:7px 14px;background:linear-gradient(#f8ebc9e6,#ecd39de6);border-width:2px;box-shadow:0 3px 10px #0006}
@media(pointer:coarse) and (orientation:landscape){body #dit.bas{max-width:min(440px,calc(100% - 400px))}body:has(#tb:not([hidden])) #dit.bas{max-width:min(440px,calc(100% - 620px))}}
@media(pointer:coarse) and (orientation:portrait){body #dit:not(.bas),body.desert-phrases #dit:not(.bas){width:max-content;max-width:calc(100% - 24px);left:50%;right:auto;transform:translateX(-50%)}body #dit.bas{width:auto;max-width:none}}
</style>""")
r("else{$('dit').textContent=insec(e.t);","else{$('dit').textContent=insec(e.t);place_dit(1);")
r("const ligne={q:[],vu:null,","""// un texte du décor sous la phrase : elle descend, et n'y remonte pas avant la phrase suivante
function place_dit(neuve){const d=$('dit'),p=window.partie,c=p?.cameras?.main;if(neuve)d.classList.remove('bas');if(!c||d.classList.contains('bas'))return;const j=p.game.canvas.getBoundingClientRect(),r=d.getBoundingClientRect(),k=j.width/p.scale.width*c.zoom,w=c.worldView,x0=w.x+(r.left-j.left)/k-14,x1=w.x+(r.right-j.left)/k+14,y0=w.y+(r.top-j.top)/k-10,y1=w.y+(r.bottom-j.top)/k+22;
 for(const o of p.children.list)if((o.type==='Text'&&o.alpha>.1&&o.text.length>1||o.type==='Container')&&o.visible&&o.scrollFactorX===1){const b=o.getBounds();if(b.width>30&&b.x<x1&&b.right>x0&&b.y<y1&&b.bottom>y0){d.classList.add('bas');return}}}
setInterval(()=>{if(ligne.vu&&!ligne.vu.montre)place_dit()},150);
const ligne={q:[],vu:null,""")
