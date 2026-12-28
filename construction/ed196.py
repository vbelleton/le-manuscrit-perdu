# ticket 112 : aux pains, l'enfant en jaune glissait debout, sautait d'un coup derrière le héros et flottait au-dessus du trou.
# Il court maintenant (huit images de la course des camarades), à vitesse limitée, saute les marches et le trou,
# et ne change de place que hors de l'écran, si le héros est très loin devant.
r("m.pose({q:-1.2,f:X,...POSES[p]})","m.pose({q:-1.2,f:X,...POSES[p]||p})")
r("toile(this,'gamin',230,300,x=>pose_(x,ENFANT,'debout',.6,115,292,290));",
  "toile(this,'gamin',230,300,x=>pose_(x,ENFANT,{...POSES.debout,cil:0,q:-1},.6,115,292,290));if(A3)for(let i=0;i<9;i++)toile(this,'gamin'+i,230,300,x=>pose_(x,{...ENFANT,bas:ENFANT.p},i<8?course(i/8,.8):{j1:.9,p1:1,j2:-.3,p2:.6,b1:1.5,b2:-.3,c1:.4,c2:.6,l:.1},1.1,115,292,290));")
r("if(this.pris===7&&this.enfant.x<3800){const e=this.enfant,x=Math.min(3800,Math.max(e.x,h.x-620)+Math.max(0,Math.min(330,h.x+70-e.x))*s);e.x=x;const y=this.bas_(x);e.y+=(y-e.y)*Math.min(1,dt*.02);e.setAngle(Math.sin(t*.014)*4)}else this.enfant.setAngle(0);",
  "this.suit_(Math.min(dt,50));")
r(" bas_(x){return Math.min(...PS_.filter(s=>s[1]>0&&x>=s[0]&&x<s[0]+s[2]).map(s=>s[1]),1000)}",
  """ bas_(x){return Math.min(...PS_.filter(s=>s[1]>0&&x>=s[0]&&x<s[0]+s[2]).map(s=>s[1]),1000)}
 suit_(d){const e=this.enfant,h=this.h,V=this.cameras.main.worldView;let v=0;
  if(this.pris===7&&(e.x<3800||e.vol)){const but=h.x>3150?3800:Math.min(3800,h.x-80),bord=V.x-90,trou=x=>x>1492&&x<1648;
   if(!e.vol&&e.x<bord-700&&bord<3800){e.x=trou(bord)?1470:bord;e.y=this.bas_(e.x)}
   const reste=but-e.x;v=e.vol?e.va_:reste<4?0:Math.min(.3,Math.max(.06,reste/260));e.va_=(e.va_||0)+(v-(e.va_||0))*(1-Math.exp(-d/110));if(!v&&e.va_<.012)e.va_=0;
   if(!e.vol&&e.va_>.03){const ici=this.bas_(e.x),la=this.bas_(e.x+44);if(!trou(e.x)&&trou(e.x+20)){e.vol=1;e.va_=.3;e.vy=-.66}else if(la<ici-8){e.vol=1;e.va_=Math.max(e.va_,.16);e.vy=-Math.sqrt(.0042*(ici-la+34))}}
   e.x=Math.min(3800,e.x+e.va_*d);const sol=this.bas_(e.x);
   if(!e.vol&&sol>e.y+6){e.vol=1;e.vy=0}
   if(e.vol){e.vy+=.0021*d;e.y+=e.vy*d;if(e.vy>0&&e.y>=sol&&!trou(e.x)){e.vol=0;e.y=sol}}else e.y=sol;e.pas_=(e.pas_||0)+e.va_*d}
  else e.va_=0;
  const k=!A3?'gamin':e.vol?'gamin8':e.va_>.03?'gamin'+(Math.floor(e.pas_/15)%8):'gamin';if(e.texture.key!==k)e.setTexture(k)}""")
