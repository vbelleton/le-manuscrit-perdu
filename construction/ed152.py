# niveau 2 (désert) : les phrases restent, mais gênent moins la vision
# - bulle #dit plus petite, fond semi-transparent, seulement au désert
# - durée d'affichage raccourcie au désert
# - versets peints dans le décor atténués (alpha, taille)
r("this.inscrit('desert');window.partie=this;",
  "document.body.classList.add('desert-phrases');this.events.once('shutdown',()=>document.body.classList.remove('desert-phrases'));this.inscrit('desert');window.partie=this;")
r("e.ms=Math.max(e.ms,1700+e.t.length*68)",
  "e.ms=Math.max(e.ms,1700+e.t.length*68);if(window.partie?.scene?.key==='desert')e.ms=Math.round(e.ms*.72)")
r("this.add.text(2690,540,V.pied.t,{...POLICE,fontSize:'22px',align:'center',color:'#4a2033'}).setOrigin(.5).setDepth(5);",
  "this.add.text(2690,540,V.pied.t,{...POLICE,fontSize:'19px',align:'center',color:'#4a2033'}).setOrigin(.5).setDepth(5).setAlpha(.72);")
r("this.sv=this.add.text(5000,462,'',{...POLICE,fontSize:'22px',align:'center',color:'#4a2033'}).setOrigin(.5).setDepth(5);",
  "this.sv=this.add.text(5000,462,'',{...POLICE,fontSize:'19px',align:'center',color:'#4a2033'}).setOrigin(.5).setDepth(5).setAlpha(.8);")
# style discret de la bulle, uniquement au désert
r("</style>",
  "body.desert-phrases #dit{width:min(440px,calc(100% - 48px));font-size:16px;line-height:1.32;padding:7px 13px;background:linear-gradient(rgba(248,235,201,.88),rgba(236,211,157,.88));border-width:2px;box-shadow:0 3px 10px #0006}\n</style>")
