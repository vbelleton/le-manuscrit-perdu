# ticket 220 : aux pains, l'enfant suit le héros. S'il faut se baisser, l'enfant se baisse aussi.
r("toile(this,'gamin',230,300,x=>pose_(x,ENFANT,{...POSES.debout,cil:0,q:-1},.6,115,292,290));",
  "toile(this,'gamin',230,300,x=>pose_(x,ENFANT,{...POSES.debout,cil:0,q:-1},.6,115,292,290));toile(this,'gaminbas',230,300,x=>pose_(x,ENFANT,{j1:1.15,p1:1.25,j2:-.15,p2:1.05,b1:.35,b2:.25,c1:.85,c2:.85,y:22,q:-1},.6,115,292,250));")
r("const k=!A3?'gamin':e.vol?'gamin8':e.va_>.03?'gamin'+(Math.floor(e.pas_/15)%8):'gamin';if(e.texture.key!==k)e.setTexture(k)",
  "const bas_=this.bas||this.plafondEnfant_(e.x,e.y);e.setScale(.3,bas_?.22:.3);const k=!A3?(bas_?'gaminbas':'gamin'):e.vol?'gamin8':bas_?'gaminbas':e.va_>.03?'gamin'+(Math.floor(e.pas_/15)%8):'gamin';if(e.texture.key!==k)e.setTexture(k)")
r("bas_(x){return Math.min(...PS_.filter(s=>s[1]>0&&x>=s[0]&&x<s[0]+s[2]).map(s=>s[1]),1000)}",
  "bas_(x){return Math.min(...PS_.filter(s=>s[1]>0&&x>=s[0]&&x<s[0]+s[2]).map(s=>s[1]),1000)}\n plafondEnfant_(x,y){const W=this.physics.world;for(const o of[...W.staticBodies,...W.bodies])if(o.enable&&o.checkCollision.down&&o.right>x-16&&o.left<x+16&&o.bottom<y-8&&o.bottom>y-78)return 1;return 0}")
